#!/usr/bin/env python3
"""
Keep the wiki's pull requests in step with their parents.

The parent of a wiki PR is the software PR that links to it in its
description, or that it names itself under "Pull request in Battery
Emulator". Called from .github/workflows/pr-parents.yml.

  Parent                       Wiki PR
  open                         gets `has parent`
  merged                       `has parent` becomes `next`
  closed without merging       `has parent` becomes `outdated`
  turned draft or ready        turns draft or ready too

With several parents, an open one keeps `has parent`, a draft one keeps the
wiki PR a draft, and one of them merged is enough for `next`. A draft state
set by hand on the wiki PR stays until the parent's changes again.
"""

from __future__ import annotations

import argparse
import os
import re
import sys
from urllib.error import HTTPError
from urllib.parse import quote

from pr_preview import github, github_list

WIKI = os.environ["GITHUB_REPOSITORY"]
SOFTWARE = os.environ["PARENT_REPO"]

HAS_PARENT = "has parent"
NEXT = "next"
OUTDATED = "outdated"

# The section of the wiki's PR template that names the software PR
PARENT_SECTION_RE = re.compile(
    r"^#+ Pull request in \[Battery Emulator\](.*?)(?=^#|\Z)",
    re.I | re.M | re.S)


# --------------------------------------------------------------------------
# Finding the parents
# --------------------------------------------------------------------------

def links(text: str | None, repo: str) -> set[int]:
    """Numbers of the PRs of `repo` a text links to, by URL or as repo#123."""
    return {int(n) for n in re.findall(
        rf"(?<![\w.-]){re.escape(repo)}(?:/pull/|/issues/|#)(\d+)\b",
        text or "", re.I)}


def software_prs() -> dict[int, dict]:
    """The open software PRs and those closed in the last couple of months."""
    prs = github_list(f"/repos/{SOFTWARE}/pulls?state=open")
    for page in (1, 2):
        prs += github("GET", f"/repos/{SOFTWARE}/pulls?state=closed"
                             "&sort=updated&direction=desc"
                             f"&per_page=100&page={page}")
    return {pr["number"]: pr for pr in prs}


def software_pr(number: int) -> dict | None:
    try:
        return github("GET", f"/repos/{SOFTWARE}/pulls/{number}")
    except HTTPError as error:
        if error.code == 404:                # an issue, not a PR
            return None
        raise


def find_parents(pr: dict, software: dict[int, dict]) -> list[dict]:
    parents = {n: p for n, p in software.items()
               if pr["number"] in links(p["body"], WIKI)}
    for section in PARENT_SECTION_RE.findall(pr["body"] or ""):
        for n in links(section, SOFTWARE) - parents.keys():
            parents[n] = software.get(n) or software_pr(n)
    return [p for p in parents.values() if p]


# --------------------------------------------------------------------------
# Working out the changes
# --------------------------------------------------------------------------

def events(repo: str, pr: dict) -> list[dict]:
    return github_list(f"/repos/{repo}/issues/{pr['number']}/events")


def draft_changed_at(repo: str, pr: dict) -> str:
    return max((e["created_at"] for e in events(repo, pr)
                if e["event"] in ("convert_to_draft", "ready_for_review")),
               default=pr["created_at"])


def draft_step(pr: dict, parents: list[dict], newly_linked: bool):
    draft = any(p["draft"] for p in parents)
    if draft == pr["draft"]:
        return
    if not (draft and newly_linked):
        parent_changed = max(draft_changed_at(SOFTWARE, p)
                             for p in parents if p["draft"] == draft)
        if parent_changed < draft_changed_at(WIKI, pr):
            return
    mutation = ("convertPullRequestToDraft" if draft
                else "markPullRequestReadyForReview")
    yield ("convert to draft" if draft else "mark ready for review",
           "POST", "/graphql",
           {"query": f"mutation($id: ID!) {{ {mutation}(input: "
                     "{pullRequestId: $id}) { clientMutationId } }",
            "variables": {"id": pr["node_id"]}})


def steps(pr: dict, parents: list[dict]):
    """The changes a wiki PR needs, as (description, method, path, body)."""
    labels = {label["name"] for label in pr["labels"]}
    path = f"/repos/{WIKI}/issues/{pr['number']}/labels"

    def add(name: str):
        return f"add `{name}`", "POST", path, {"labels": [name]}

    def remove(name: str):
        return f"remove `{name}`", "DELETE", f"{path}/{quote(name)}", None

    still_open = [p for p in parents if p["state"] == "open"]
    if still_open:
        newly_linked = HAS_PARENT not in labels
        yield from draft_step(pr, still_open, newly_linked)
        if newly_linked:
            yield add(HAS_PARENT)
            if OUTDATED in labels:
                yield remove(OUTDATED)
        return

    closed = [p for p in parents if p["closed_at"] > pr["created_at"]]
    if not closed:
        return
    if HAS_PARENT not in labels:
        # Linked and closed between two runs, unless it was handled already
        handled = {HAS_PARENT, NEXT, OUTDATED}
        if labels & handled or any(
                e["event"] == "labeled" and e["label"]["name"] in handled
                for e in events(WIKI, pr)):
            return
    merged = [p for p in closed if p["merged_at"]]
    yield from draft_step(pr, merged or closed, False)
    yield add(NEXT if merged else OUTDATED)
    if HAS_PARENT in labels:
        yield remove(HAS_PARENT)


# --------------------------------------------------------------------------

def report(error: Exception, where: str) -> int:
    """Print the error; 0 if it passes and the next run catches up, else 1."""
    passing = isinstance(error, OSError) and getattr(error, "code", 500) >= 500
    print(f"::{'warning' if passing else 'error'}::{where}: {error}")
    return 0 if passing else 1


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("--dry-run", action="store_true",
                    help="only print what would change")
    args = ap.parse_args()

    try:
        software = software_prs()
        wiki = github_list(f"/repos/{WIKI}/pulls?state=open")
    except OSError as error:
        return report(error, "Listing the pull requests")

    failed = 0
    for pr in wiki:
        try:
            parents = find_parents(pr, software)
            names = ", ".join(f"{SOFTWARE}#{p['number']}" for p in parents)
            for what, method, path, body in steps(pr, parents):
                print(f"#{pr['number']}: {what} ({names})")
                if args.dry_run:
                    continue
                result = github(method, path, body)
                if path == "/graphql" and result.get("errors"):
                    raise RuntimeError(result["errors"][0]["message"])
        except (OSError, RuntimeError) as error:
            failed |= report(error, f"#{pr['number']}")
    return failed


if __name__ == "__main__":
    sys.exit(main())
