#!/usr/bin/env python3
"""
Close pull requests that don't use the PR template.

Called from .github/workflows/pr-template.yml when a PR is opened or its
description changes. A description passes when it has

  * at least one checkbox of the template, ticked or not, and
  * something filled in: a ticked box, or any text that isn't the template's.

PRs are only closed right after they were opened. A closed one is reopened
once its description passes, because its author can't do that, unless
somebody else has closed it since.
"""

from __future__ import annotations

import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError

from pr_preview import BOT, github, github_list, set_output

TEMPLATE = Path(".github/PULL_REQUEST_TEMPLATE.md")
GUIDE = ("https://dalathegreat.github.io/Battery-Emulator-Wiki/setup/contributing/"
         "improving_documentation/#step-6-send-in-the-pull-request")
CHECKBOX_RE = re.compile(r"^\s*[-*+] \[.{0,3}\]\s*(.+?)\s*$", re.M)


def checkboxes(text: str) -> set[str]:
    return {label.casefold() for label in CHECKBOX_RE.findall(text)}


def problem(description: str, template: str) -> str | None:
    """What is wrong with the description, or None if it passes."""
    if not checkboxes(description) & checkboxes(template):
        return "its description doesn't use our template"
    blank = {line.strip() for line in template.splitlines()}
    if all(line.strip() in blank for line in description.splitlines()):
        return "the template in its description was left blank"
    return None


def closing_comment(why: str, template: str) -> str:
    return f"""\
Thanks for contributing! This pull request was closed automatically because {why}.

To reopen it, edit the description: use the template below, say what you changed and why, and tick the boxes that apply. It then reopens by itself, there's no need for a new pull request. Please don't force-push to the branch or delete it until then, because GitHub can't reopen the pull request after that.

<details><summary>The template, ready to copy</summary>

````markdown
{template.strip()}
````

</details>

More help: [Send in the pull request]({GUIDE})
"""


CANT_REOPEN = """\
Thanks for filling in the template! GitHub can't reopen this pull request though, because its branch was force-pushed or deleted since it was closed. Please open a new one with the same description.
"""


def main() -> int:
    repo, number = os.environ["GITHUB_REPOSITORY"], os.environ["PR_NUMBER"]
    pull = f"/repos/{repo}/pulls/{number}"
    issue = f"/repos/{repo}/issues/{number}"

    template = TEMPLATE.read_text(encoding="utf-8")
    if not checkboxes(template):
        sys.exit(f"::error::{TEMPLATE} has no checkboxes to recognise it by")

    # Read it now, the description may have changed since the event
    pr = github("GET", pull)
    why = problem(pr["body"] or "", template)
    print(f"#{number} is {pr['state']}, " + (why or "its description is fine"))

    if pr["state"] == "open":
        if why and os.environ["ACTION"] == "opened":
            github("POST", f"{issue}/comments",
                   {"body": closing_comment(why, template)})
            github("PATCH", pull, {"state": "closed"})
            print("Closed it")
        return 0

    if why:
        return 0
    closed = [e for e in github_list(f"{issue}/events") if e["event"] == "closed"]
    if (closed[-1]["actor"] or {}).get("login") != BOT:
        print("Somebody closed it by hand, leaving it closed")
        return 0
    try:
        github("PATCH", pull, {"state": "open"})
    except HTTPError as error:
        if error.code != 422:
            raise
        github("POST", f"{issue}/comments", {"body": CANT_REOPEN})
        print("GitHub can't reopen it any more")
        return 0
    set_output(reopened="true")
    print("Reopened it")
    return 0


if __name__ == "__main__":
    sys.exit(main())
