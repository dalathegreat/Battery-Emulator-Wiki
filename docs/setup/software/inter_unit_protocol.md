---
title: "Inter-Unit Protocol"
---

### What is this feature?

Inter-Unit lets you run **up to 24 battery packs in parallel** by giving each pack its own Battery-Emulator board. One extra board, the **Controller**, talks to the inverter. The other boards, the **Battery Nodes**, each talk to one battery. They connect over a shared CAN bus between the boards.

The inverter sees a single large battery, as with [Double Battery](battery_2x.md) and [Triple Battery](battery_3x.md).

--8<-- "snippets/small_flash.md"

| Role | Talks to | Does |
|---|---|---|
| **Controller** | The inverter, and all nodes over the inter-unit CAN bus | Combines the data from all nodes into one virtual battery for the inverter. Decides when each node may close its contactors. |
| **Battery Node** | One battery (or two/three with [Double/Triple Battery](#double-and-triple-battery-on-a-node)), and the controller over the inter-unit CAN bus | Runs the normal battery integration for its pack(s). Sends the pack data to the controller. Closes and opens its contactors only when the controller allows it. |

#### When to use this instead of Double/Triple Battery

| | Double / Triple Battery | Inter-Unit |
|---|---|---|
| Max packs | 2 / 3 | 24 nodes, each with 1, 2 or 3 packs |
| Boards | One board | One controller + one board per pack |
| CAN channels per board | One per battery, plus the inverter | Two per board (see [Hardware](#hardware-requirement)) |
| Packs physically far apart | Every battery CAN cable runs to the one board | Each node sits next to its pack. Only the inter-unit CAN bus runs between them. |

If two or three packs are enough and they sit next to each other, Double/Triple Battery is simpler. Use Inter-Unit when you need more packs, or when one board per pack is easier to wire. The two can also be combined: a node can run Double or Triple Battery itself, for example one node per pair of packs.

!!! info "IMPORTANT"
    The same rules as for [Double Battery](battery_2x.md#how-does-parallel-operation-work) apply. Packs are connected **in parallel only**. They must be the same model and size, and as close as possible in state of health. Read that page first; this page only describes what is different.

!!! danger "CAUTION"
    Each pack you add increases the energy that can be released in a fault. Connecting packs at different voltages dumps very large currents between them. Fuse every pack separately and fuse the shared DC link. Never connect packs in series.

!!! note "NOTE"
    This integration was tested so far with 3 batteries only.

## Hardware requirement

!!! warning "Not available on LilyGo T-CAN485 or ESP32 DevKit"
    These boards have too little flash for this feature, so their firmware does not include it. The **Inter-Unit Controller** battery type and the **Inter-Unit Node** inverter protocol don't appear in their Settings page.

Use one of these boards for the controller: [LilyGo T-2CAN](../../hardware/lilygo_t_2can.md), [Stark CMR](../../hardware/stark_cmr.md), [BECom](../../hardware/becom.md), [Waveshare ESP32-S3 RS485 CAN](../../hardware/waveshare_esp32_s3_rs485_can.md) or [DFRobot Edge101](../../hardware/dfrobot_edge101.md) - considering the inverter type you have. 

Since the nodes require two CAN connections (one for battery, and one for the bus) for every node your easiest choices are [LilyGo T-2CAN](../../hardware/lilygo_t_2can.md), [Stark CMR](../../hardware/stark_cmr.md), [BECom](../../hardware/becom.md).

```
        ┌───────────┐
        │  Inverter │
        └─────┬─────┘
              │ CAN / RS485 / Modbus
        ┌─────┴──────┐
        │ CONTROLLER │
        └─────┬──────┘
              │ (Controller's CAN interface intended for battery)
              │ 
   ═══════════╪═══════════════════╪═══════════════ ...  Inter-unit CAN bus, 500 kbps
              │                   │                     120 Ω at ends only!
              │ (Node's CAN interface intended for inverter)
        ┌─────┴──────┐      ┌─────┴──────┐
        │   NODE 1   │      │   NODE 2   │   ... up to NODE 24
        └─────┬──────┘      └─────┬──────┘
              │ CAN               │ CAN
        ┌─────┴─────┐       ┌─────┴─────┐
        │ Battery 1 │       │ Battery 2 │
        └───────────┘       └───────────┘
```

* **Controller:** the inverter connects to the controller's *inverter interface* as usual. The inter-unit bus connects to the controller's *battery interface*. If your inverter uses CAN, the controller needs two CAN channels. If it uses RS485/Modbus, one CAN channel is enough.
* **Each node:** the battery connects to the node's *battery interface* as usual. The inter-unit bus connects to the node's *inverter interface*. A node therefore needs two CAN channels. A [LilyGo T-2CAN](../../hardware/lilygo_t_2can.md) has two channels built in, and a [Stark CMR](../../hardware/stark_cmr.md) has CAN and CAN-FD.
* **Inter-unit CAN bus:** one shared bus at 500 kbps. Daisy-chain it from board to board. Terminate it with 120 Ω at **both physical ends** and nowhere else. Connect the grounds of all boards together. See [CAN wiring practices](../can_related/can_wiring_practices_and_troubleshooting.md).

!!! note "NOTE"
    Nothing else may share the inter-unit bus. The protocol uses CAN IDs `0x110`–`0x285` and `0x300`–`0x318`. A battery or inverter on the same bus would collide with those IDs.

### High voltage and contactors

Wire the high voltage side like a [Double Battery](battery_2x.md#high-voltage-connection-diagram) setup, with one branch per pack. Each node controls its own pack's contactors exactly as a single Battery-Emulator would, through the battery's own CAN-controlled contactors or through [GPIO contactor control](contactor_control_via_gpio_pins.md).

The difference is *when* a node is allowed to close: the node only closes once the controller says so. The controller only says so when that pack's voltage matches the packs already on the DC link (see [How packs join the DC link](#how-packs-join-the-dc-link)).

The advice on [CAN-controlled contactors](battery_2x.md#can-controlled-contactors) from the Double Battery page applies here too. A pack that joins later closes onto a live bus. Some BMSes don't accept that. If you are not sure about your battery, put an extra GPIO-controlled contactor in series with it.

---

## Which batteries are compatible?

A node runs the normal integration for its battery. All nodes must use the **same battery type**, and the controller blocks a node that reports a different one.

The controller decides when each pack closes onto the shared DC link, so every pack on a node must actually follow that decision **and** report back when its contactors are closed. There are two ways to do that:

* **GPIO:** the pack uses [GPIO contactor control](contactor_control_via_gpio_pins.md). The emulator switches external contactors and knows their state itself. This works with **every** battery type.
* **CAN:** the battery integration closes the pack's own contactors over CAN only while the controller allows it, opens them when it no longer does, and reports their state back. Only the integrations in the first table below do this.

If a pack on a node qualifies for neither, the node raises `EVENT_NODE_CONTACTOR_UNSUPPORTED` and the controller never allows it to close. Use GPIO contactor control for that pack instead.

### Batteries that can close their own contactors over CAN

The contactor state is taken either from the **BMS** (the pack reports whether its contactors are closed) or from the **command** (the pack gives no trusted feedback, so the node reports what it last told the pack to do). A BMS state is the safer of the two: with a command state, the controller believes a pack is connected as soon as the close command has been sent.

| Battery | Contactor state from | Double/Triple on a node | Tested as a node |
|---|---|---|---|
| [BMW i3](../../battery/bmw_i3.md) | BMS | Double | ✅ Confirmed working, including offline balancing (see below) |
| [Relion LV](../../battery/relion_lv.md) | Command | Double, Triple | ✅ Confirmed working (7 nodes) |
| [BYD Atto 3/Seal/Dolphin](../../battery/byd_vehicle_atto_3_seal_tang_dolphin_song_and_more.md) | BMS | Double | Not yet tested |
| [Kia/Hyundai E-GMP](../../battery/hyundai_e_gmp_platform_58_2_77_4_kwh.md) | BMS | – | Not yet tested |
| [MG Gen1 (HS/ZS/MG5/Marvel R)](../../battery/mg_hs_phev.md) | BMS | Double | Not yet tested |
| [Rivian R1T](../../battery/rivian_r1t.md) | BMS | – | Not yet tested |
| [Stellantis Pro One](../../battery/stellantis_pro_one.md) | BMS | – | Not yet tested |
| [Tesla Model 3/Y](../../battery/tesla_model_3_y.md) and [Tesla Model S/X 2021+](../../battery/tesla_model_s_x_2021.md) | BMS | Double | Not yet tested |
| [VW MEB](../../battery/vw_meb.md) and [VW MQB Evo 2024+](../../battery/vw_mqb.md) | BMS | – | Not yet tested |
| [Fisker Ocean](../../battery/wip/fisker_ocean.md) | Command | – | Not yet tested |
| [Kia/Hyundai 64/40 kWh](../../battery/kia_niro_hyundai_kona.md) | Command | Double | Not yet tested |
| [Tesla Model S/X 2012-2020](../../battery/tesla_model_s_x_2012_2020.md) | Command | – | Not yet tested |

**Double/Triple on a node** only shows what the battery type already supports as [Double](battery_2x.md) or [Triple](battery_3x.md) Battery on a single emulator. On a node, pack 2 and 3 close only after pack 1 has closed and their voltage is within 1.5 V of pack 1. Once closed, they stay closed while the controller allows it, even if the voltages drift apart.

A pack whose battery CAN goes silent is reported as open.

!!! warning "Not yet tested as a node"
    These integrations follow the controller's close/open decision in the code, but nobody has reported running them as a node yet. Start with one node at low power, watch the first time a second node joins an already live DC link, and fuse every pack separately. Please report success or failure on [the Inter-Unit pull request](https://github.com/dalathegreat/Battery-Emulator/pull/2464), and update this table.

### Batteries that need GPIO contactor control on a node

All other integrations need [GPIO contactor control](contactor_control_via_gpio_pins.md) on a node. Many of them do close the pack's contactors over CAN, but on their own as soon as the pack is awake, not on the emulator's command, so the controller cannot decide when the pack joins. These integrations follow the command partly, but not well enough:

* **Pylon / Dyness compatible battery:** withdrawing permission only stops charge and discharge, it does not open the contactor.
* **MG 5 battery:** does not report whether its contactors are closed. Use "MG Gen1 (HS/ZS/MG5/MarvelR)" instead, which is in the table above.
* **BMW iX/i4-7 and BMW PHEV:** they do not report whether their contactors are closed, and the Close Contactors button on their web page closes the pack even when the controller has not allowed it. The BMW PHEV close sequence is also not yet fully worked out.

| Battery | Double/Triple on a node |
|---|---|
| Nissan LEAF, CMFA platform (Dacia Spring), Stellantis ECMP | Double, Triple |
| BMW iX/i4-7, Chevrolet Bolt/Opel Ampera-e, Kia 64 kWh FD, Pylon / Dyness, Renault Zoe Gen1, Renault Zoe Gen2, Santa Fe PHEV, Stellantis CMP Smart Car, Stellantis ECMPv2/STLA | Double |
| All other battery types and BMSes | – |

A node can run Double or Triple Battery only if its battery type supports it (see [Double and Triple Battery on a node](#double-and-triple-battery-on-a-node)). The rules above then apply to each of its packs.

---

## Taking it into use

!!! warning "Flash every board with the same firmware version"
    The controller checks each node's firmware version. A node with a different version is not allowed to close its contactors. Update the controller and all nodes together. Older firmware versions of the inter-unit protocol cannot talk to newer ones: a node running an older protocol version is never verified by the controller, so its contactors stay open.

### Controller

In the Settings page:

1. **Battery:** `Inter-Unit Controller`
2. **Battery interface:** the CAN channel that is wired to the inter-unit bus
3. **Inverter protocol / Inverter interface:** your inverter, as usual

Example: the controller uses its native CAN for the inter-unit bus, and talks to a Kostal inverter over RS485.

![image](../../images/inter-unit-protocol-04.png)

### Each Battery Node

In the Settings page:

1. **Battery / Battery interface:** your battery, as usual. Optionally enable **Double battery** or **Triple battery** (see below).
2. **Inverter protocol:** `Inter-Unit Node`
3. **Battery node ID (1-24):** a number that is **unique** on the bus. Two nodes with the same ID will corrupt each other's data.
4. **Inverter interface:** the CAN channel that is wired to the inter-unit bus

Example: a LilyGo T-2CAN node with the BMW i3 on CAN B and the inter-unit bus on CAN A.

![image](../../images/inter-unit-protocol-05.png)

#### Double and Triple Battery on a node

A node can run two or three packs, exactly like a standalone Battery-Emulator with [Double Battery](battery_2x.md) or [Triple Battery](battery_3x.md). Enable it in the node's own Settings page and wire the extra pack(s) to the node as described on those pages. The option is only offered for battery types that support it, and each extra pack needs its own CAN channel on the node, in addition to the inter-unit bus.

The node sends the controller the **combined** data of its packs, the same values an inverter would get from that board:

* Capacity and current are the **sum** of the node's packs.
* SOC, charge/discharge power limits and state of health follow the node's **weakest** pack, as described on the [Double Battery](battery_2x.md#how-does-parallel-operation-work) page.
* Cell voltage and temperature min/max are taken across all of the node's packs.
* If any of the node's packs starts offline balancing or loses its battery CAN, the whole node reports it.

The extra packs join the node's DC link through the node's own voltage check, exactly as without a node. The controller sees and controls the node as **one** unit: its card shows the combined values, and it opens and closes the node as a whole.

Save and reboot each board. Configure WiFi on the nodes as well. They then report their IP address to the controller, and the controller's web page links to each node's own web page (see [Web interface](#web-interface)).

---

## How it works

### Startup sequence

1. The controller sends a heartbeat on the inter-unit bus every second. Every node replies with its pack's data. To avoid collisions, node *N* waits *N* × 5 ms before replying.
2. When the first node comes online, the controller starts a **20 second grace period**. During this time **all contactors stay open**, so every node has time to report its voltage.
3. When the grace period ends:
    * If all online packs are within **1.5 V** of each other, they all close together.
    * Otherwise the first node closes. The others join one by one as their voltage comes close enough to the packs already closed (see below).

A node that has not yet sent its firmware version and battery type is never allowed to close.

### How packs join the DC link

A pack that is not yet connected must match the voltage of the DC link. The controller takes that voltage from a node that **reports its contactors closed**, not from a node that has merely been allowed to close. While another node is still closing, a new join waits, so packs join one at a time.

* **Direct join:** the difference is **1.5 V or less** for **10 seconds**. This is the normal case, for example after a short disconnect.
* **Pre-join:** the difference is between 1.5 V and 1.8 V *and* the inverter is moving more than 300 W. The charge or discharge current will pull the packs closer together, so the controller waits for that. It allows the pack to close once the difference has been small enough for 2 seconds:
    * **Charging:** 0.5 V or less
    * **Discharging:** 0.7 V or less, and only if the joining pack is not lower than the bus

    If the load stays below 300 W for 30 seconds, pre-join is cancelled and the pack waits for a direct join. The pack's card on the controller shows **Prejoin** in orange while this is active.

If the difference is larger than 1.8 V, or the inverter is idle, the pack stays out until the voltages match. A pack that is already connected is **not** disconnected just because its voltage drifts.

A node that is allowed to close must report its contactors closed within **60 seconds**. If it does not, the controller withdraws the permission and tries again after another 60 seconds. After **3 failed attempts in a row** the node is left open, so a pack that will not close is not cycled open and closed again and again. It is tried again once that node has been offline or the controller restarts.

### How the packs become one virtual battery

Only nodes whose contactors are **actually closed** count. A node that is allowed to close but has not closed yet is left out. A node with Double or Triple Battery counts as one node, with the combined values of its packs (see [above](#double-and-triple-battery-on-a-node)).

| Value | How the nodes are combined |
|---|---|
| **Total / remaining capacity** | Sum |
| **Current** | Sum |
| **Voltage** | The first node's measurement (they share one bus) |
| **Max charge / discharge power** | The **lowest** node's limit × the number of connected nodes |
| **SOC** | The emptiest node. When the fullest node passes 95 %, the value blends smoothly towards the fullest, so the inverter sees a gradual rise to 100 % |
| **State of health** | Average of all nodes, rounded to whole percent |
| **Temperature min / max** | Lowest and highest of all nodes |
| **Cell voltage min / max** | Lowest and highest of all nodes |
| **Charge / discharge voltage limits** | Lowest ceiling and highest floor of all nodes |

!!! info "One pack can stop the whole installation"
    If any connected node (or any pack on a Double/Triple node) reports a charge or discharge limit of **0**, the inverter is told 0 for the whole installation. Current divides between parallel packs according to their internal resistance. It cannot be steered away from one pack, so this is the only safe option.

#### Offline balancing (BMW i3)

When a node's pack starts offline balancing, the node tells the controller. The controller then sets charge and discharge power to 0 until that pack has opened its contactors. That way the pack disconnects with no current flowing. The remaining packs then continue on their own. The controller blocks the balancing pack from reconnecting for 50 seconds, and the node card shows **Offline Balancing**.

---

## Safety behaviour

| Situation | What happens | Event |
|---|---|---|
| Node's data stops refreshing for 3 s (broken inter-unit cable, or node software hung) | See [Lost connection to a node](#lost-connection-to-a-node) below: all power goes to 0 so the node can open with no current flowing, then the other nodes continue | `EVENT_BATTERY_NODE_STATUS_STALE` |
| Node stops responding for 60 s | Node marked offline, its contactors are not allowed to close | `EVENT_BATTERY_NODE_MISSING` |
| Node reports a BMS fault, battery CAN timeout or contactor failure | Node's contactors are opened | `EVENT_BATTERY_NODE_FAULT` |
| Node reports cell over/under-voltage or over-temperature | Warning only, contactors stay as they are | `EVENT_BATTERY_NODE_WARNING` |
| Node has a different firmware version or battery type | A node that is not yet connected is not allowed to close. A pack that is already connected is not disconnected. | `EVENT_BATTERY_NODE_IDENT_MISMATCH` |
| Node has heard no heartbeat from the controller for 15 s | Node opens its contactors | `EVENT_CAN_CONTROLLER_MISSING` (on the node) |
| Node was told to open, but after 10 s it still reports its contactors closed or carries more than 2 A | All power is held at 0 until it opens. That pack is on the DC link without the controller being in control of it. | `EVENT_BATTERY_NODE_CONTACTOR_DISOBEYED` |
| A pack on the node can't be controlled by the controller (no GPIO contactor control, and the battery integration does not report its contactor state) | The node is never allowed to close | `EVENT_NODE_CONTACTOR_UNSUPPORTED` (on the node) |
| Equipment stop on the controller | All nodes are told to open | |

### Lost connection to a node

If the inter-unit cable to one node breaks, neither side can tell the other what it is doing. Both follow the same fixed timing, so the node opens its contactors with no current flowing:

| Time without data | Controller | Node |
|---|---|---|
| 3 s | Sets charge and discharge power to 0 for the whole installation, so the inverter ramps down | |
| 15 s | Tells the node to open (this reaches it if only its data froze) | Has heard no heartbeat for 15 s and opens its contactors |
| 20 s | Leaves the node out. The other nodes continue. | |

If the data comes back before 15 s, nothing opens and all nodes continue. Once the cable is fixed, the node joins again like any other pack. A controller restart that takes longer than 15 s also makes the nodes open; they join again after the startup grace period.

All events clear themselves when the condition goes away. Every frame on the inter-unit bus also carries a checksum. A corrupted frame is ignored and never makes anything less safe: a node that only sends corrupted frames ends up offline.

---

## Web interface

### On the controller

The main page shows the combined battery, which is what the inverter sees. Below it, the **Battery Nodes** section has one card per node. Each card shows SOC, SOH, voltage, current, power, temperature, cell delta, remaining capacity, charge/discharge limits and contactor state (**Engaged**, **Prejoin** or **Open**). If the node has reported its IP address, its name is shown as a link (**Battery 1 ↗**, **Battery 2 ↗** …). Click it to open that node's own web page in a new tab, for example to see its events, cell monitor or log. A node without WiFi is shown without a link.

When a node reports a problem, its card shows **⚠ FAULT** in red (an error, so its contactors are blocked) or **⚠ WARNING** in orange (advisory only). If the node has reported its IP address, the label is a link that opens the **Events** page on that node, so you go straight to the cause.

![image](../../images/inter-unit-protocol-01.png)

The colour of the Battery Nodes section shows the overall state:

| Colour | Meaning |
|---|---|
| Blue-grey | Normal operation |
| Yellow | Warning on at least one node |
| Red | Error on at least one node, so its contactors are blocked |
| Blue | Firmware update (OTA) in progress |

**More Battery Info** on the controller shows each node's firmware version, battery type and cell voltages. A green ✓ means the node matches the controller; a red ✗ means it is blocked by the firmware or battery type check. The **OTA Update** button opens that node's own firmware update page, so you can update every node from one place.

![image](../../images/inter-unit-protocol-02.png)

### On each node

The top of the main page shows the node ID, whether the controller is online, and whether the controller currently allows contactor closing. Below that, the node shows its own battery, or its two or three packs with Double/Triple Battery, as a normal setup would.

![image](../../images/inter-unit-protocol-03.png)

---

## Troubleshooting

* **Node never shows up on the controller.** Check the inter-unit bus wiring and termination. Check that the node's *inverter interface* and the controller's *battery interface* point at the CAN channel that is actually wired. Check that no two nodes share a node ID.
* **A node card shows ⚠ FAULT or ⚠ WARNING.** Click the label to open that node's Events page and see what its battery is reporting.
* **Node is online but its contactors never close.** Look at the events page on the controller. The usual causes are a voltage difference that is too large (charge or discharge the packs closer together first), an `IDENT_MISMATCH` (firmware or battery type differs), or a fault flag from that node's battery. If the node shows `EVENT_NODE_CONTACTOR_UNSUPPORTED`, see [Which batteries are compatible?](#which-batteries-are-compatible). If the node was allowed three times without ever reporting closed, it is left open: check the pack (HVIL, precharge, BMS faults) and restart the controller to try again.
* **All charge/discharge power drops to 0 for about 20 seconds.** A node's data stopped arriving (see [Lost connection to a node](#lost-connection-to-a-node)). Check the inter-unit cable and that node.
* **`EVENT_BATTERY_NODE_CONTACTOR_DISOBEYED`.** A node did not open when told to. Check that node's events and its battery integration. Power stays at 0 until it opens.
* **A second or third pack on a node never joins.** That is decided by the node itself, not the controller. Open the node's own web page and check its events: usually the voltage difference between its packs is too large.
* **All charge/discharge power is 0.** One of the connected packs is reporting a limit of 0, for example because it is full, empty, or starting offline balancing. Check each node card.

---

## Protocol reference

The message layouts, CAN IDs, timing and checksum are documented for developers in [INTER-UNIT-PROTOCOL-README.md](https://github.com/dalathegreat/Battery-Emulator/blob/main/INTER-UNIT-PROTOCOL-README.md) in the Battery-Emulator repository.
