---
title: "Power supply monitoring"
---

The Battery-Emulator board, the battery's BMS and the contactors all run from a 12 V supply. Fed from a power supply with UPS function - one that keeps a backup battery charged, and switches over to it when mains fails - they keep running through a mains outage, for as long as the backup battery lasts. Such supplies report their state on two alarm outputs, one for mains and one for a low backup battery, usually called like **AC OK** and **Bat. Low**. Wired to two inputs of the board, they let Battery-Emulator:

- raise a warning when mains fails, and another when the backup battery runs low
- pause charging and discharging when the backup battery runs low during a mains outage, before it gives out, so the battery carries no current when the emulator, the BMS and the contactors lose their power - and resume when mains is back
- show the state of the supply on the main page, and publish it over MQTT, to Home Assistant and to ESP-NOW receivers

This is needed to **prevent running into welded contactors**, which could occur opening them under load, due to the 12V battery giving up.

!!! note "Unified firmware only"
    The two inputs are ports of the board configuration file, [`powersupply_ac_ok`](unified_firmware.md#powersupply_ac_ok) and [`powersupply_bat_low`](unified_firmware.md#powersupply_bat_low), so this works with the [Unified firmware](unified_firmware.md) only.

!!! tip "Much more compatible power supplies"
    The [wiring](#example-wiring-mean-well-drc-40a) on this page shows example for one particular model. [Scroll down](#other-compatible-power-supplies) for suggestions of other power supplies that can be used with this functionality.

## How it works

### The inputs

Each alarm output goes to a GPIO input of the board, described in the configuration file by its own port. Either one can be used on its own:

| Port | Reads | Without it |
|---|---|---|
| [`powersupply_ac_ok`](unified_firmware.md#powersupply_ac_ok) | Whether AC mains is present | No mains failure warning. The pause relies on the backup battery alone, see [When it pauses](#when-it-pauses). |
| [`powersupply_bat_low`](unified_firmware.md#powersupply_bat_low) | Whether the backup battery is low | No low battery warning, and no pause. |

A new level counts once it has held for a second, so contact bounce and the short mains dips the supply rides through itself are ignored. At boot the inputs are taken as they read, so a board starting during an outage reports it at once.

### Main page

On the [main page](webserver_guide.md#system-status), the status card gets a **Power supply** row, between the contactor state and the time, with a part for each input the board has:

| Inputs | Shows |
|---|---|
| Both | **Power supply: on AC, Battery OK** |
| `powersupply_ac_ok` only | **Power supply: on AC** |
| `powersupply_bat_low` only | **Power supply: Battery OK** |

As with the contactor state, the state is colored: **AC** and **OK** in green, **Battery** and **Low** (as in **on Battery** and **Battery Low**) in red.

<img width="800" height="193" alt="image" src="https://github.com/user-attachments/assets/14b2863a-d816-46d9-beb2-8d53a8443136" />
<img width="800" height="193" alt="image" src="https://github.com/user-attachments/assets/56319a08-ca1c-4590-a390-50c2ce9b657e" />
<img width="800" height="193" alt="image" src="https://github.com/user-attachments/assets/a08a78ff-ae62-4118-8c0b-6b1dd760282b" />

### Pausing before the backup battery runs out

**Pause operation when power supply battery is low**, under [Hardware config](webserver_guide.md#hardware-config) on the Settings page, is on by default. It is only shown when the board configuration enables a `powersupply_bat_low` port. With it off, nothing pauses: only the warnings are raised.

<img width="750" height="137" alt="image" src="https://github.com/user-attachments/assets/af37a744-fd2d-490c-876a-547f3be2641b" /> 

#### When it pauses

With the setting on, what happens depends on which ports the board configuration has, and on what they read:

| Ports | Mains | Backup battery | What happens |
|---|---|---|---|
| Both | present | OK | Normal operation. |
| Both | missing | OK | `SUPPLY_AC_FAULT` warning. **No pause**: the supply runs everything from its battery. |
| Both | present | low | `SUPPLY_BATTERY_LOW` warning. **No pause**: the board still runs from mains. Normal for a while after an outage, as the supply recharges the battery. If it lasts, the backup battery is worn out or missing. |
| Both | missing | low | Both warnings, and charging and discharging **pause**. |
| `powersupply_bat_low` only | not known | OK | Normal operation. |
| `powersupply_bat_low` only | not known | low | `SUPPLY_BATTERY_LOW` warning, and charging and discharging **pause**, with or without mains. |
| `powersupply_ac_ok` only | present | not known | Normal operation. |
| `powersupply_ac_ok` only | missing | not known | `SUPPLY_AC_FAULT` warning. **Never pauses.** |

With both ports the order does not matter. Usually mains fails first, the supply runs on its battery, and the battery reports low some time later. If the battery already reads low on mains, the pause comes the moment mains fails.

#### When the pause ends

- **With both ports**, as soon as mains comes back, even if the backup battery still reads low - the supply is recharging it by then.
- **With `powersupply_bat_low` only**, once the backup battery no longer reads low. After an outage that is not when mains comes back, but when the recharging battery climbs back above the supply's threshold, which can take a while. A worn-out backup battery that reads low even on mains keeps the system paused until it is recharged or replaced.

Either way, the battery is then used again as before.

!!! tip "Use both ports"
    Wherever the supply has both outputs, configure both ports. Only `powersupply_ac_ok` lets the emulator tell a mains outage from a worn-out backup battery, and end the pause as soon as mains is back.

#### What the pause does

The pause works the way the [BMS reset](../hardware/periodic_bms_reset.md#reset-sequence) does it before cutting the BMS power: the maximum charge and discharge current and power sent to the inverter go to 0, while the communication with the battery and the inverter carries on. The contactors stay as they are, and the **Power status** on the main page reads **PAUSING**, then **PAUSED** once the current has stopped.

In a 12 V system with both ports, an outage goes like this:

1. Mains fails. `SUPPLY_AC_FAULT` is raised, the supply switches to its battery, and everything carries on.
2. The backup battery falls below the supply's low battery threshold, usually around 11 V. `SUPPLY_BATTERY_LOW` is raised, and charging and discharging pause. The inverter ramps down to zero.
3. If mains comes back now, the pause ends and operation resumes.
4. Otherwise the supply's deep discharge protection disconnects the battery, usually at around 10 V, and the emulator, the BMS and the contactors lose power with no current flowing.
5. When mains is back, the supply starts up, and the board boots and resumes normal operation.

!!! tip "Backup battery capacity"
    The pause only needs a few seconds to bring the current to zero, which the time between **Bat. Low** and the battery cut-off easily covers. What the backup battery's capacity decides is how long an outage the system rides through without stopping at all. Divide the battery's capacity by the current the emulator board, the BMS and the contactors draw together to get a rough idea.

A few details:

- **Other pauses are left alone.** If charging and discharging are already paused when the backup battery runs low - by the **Pause** button, MQTT, an [equipment stop](equipment_stop.md) or a BMS reset in progress - nothing more happens. If one of those pauses the battery while this pause is on, mains coming back does not lift it: whoever paused resumes.
- **A resume during the outage does not last.** If the battery is resumed while the reason for the pause still holds - with the **Resume** button, or by a BMS reset finishing - it is paused again within moments. To keep the battery running regardless, untick the setting and save: this setting takes effect straight away, without a reboot, and lifts a pause it started.

!!! tip "Feeding the supply"
    If the inverter backs up part of the house during a grid outage, consider feeding the supply from that backed-up circuit. The emulator then stays on mains for as long as the inverter runs, and the backup battery only has to bridge the inverter's switchover, or a shutdown.

### Events

| Event | Level | Raised | Cleared |
|---|---|---|---|
| [`SUPPLY_AC_FAULT`](events.md#supply_ac_fault) | Warning | when the supply reports AC mains failure | by itself, when mains is back |
| [`SUPPLY_BATTERY_LOW`](events.md#supply_battery_low) | Warning | when the supply reports its backup battery low | by itself, when the battery voltage is back above the supply's threshold |

Both show on the [Events page](events.md#the-events-page), and go out over [MQTT](mqtt.md#published-data) and the [remote syslog](webserver_guide.md#remote-syslog) like every other event. While one is active, the system status is a warning: the [status LED](../../hardware/index.md#status-led) pulses yellow and the battery card turns yellow. The log also says when mains comes back and when the battery is no longer low.

A Fronius inverter, on the **BYD HVS/HVM over Modbus** protocol, is told about `SUPPLY_BATTERY_LOW` as well: its event log lists it as `BYD2-47`, see [Faults in the inverter's event log](../../inverter/fronius.md#faults-in-the-inverter-event-log).

### MQTT, Home Assistant and ESP-NOW

Each input the board has is published as well:

| | `powersupply_ac_ok` | `powersupply_bat_low` |
|---|---|---|
| [MQTT](mqtt.md#published-data), key of the same name on `.../info` | `ON` with AC mains, `OFF` without | `ON` when the backup battery is low, `OFF` when not |
| [Home Assistant](mqtt.md#binary-sensor-discovery) binary sensor | **Power Supply AC**: **On** with AC mains, **Off** without | **Power Supply Battery**: **Low** or **Normal** |
| [ESP-NOW](espnow.md#emulator-wide-system), `SYSTEM` frame | `POWERSUPPLY_AC_OK` (0x13): true with AC mains | `POWERSUPPLY_BAT_LOW` (0x14): true when the backup battery is low |

An input whose port is not configured is left out everywhere rather than given a default value, so Home Assistant gets no entity for it. The two binary sensors are diagnostic entities, so Home Assistant lists them under the device's Diagnostic section.

## Example wiring: Mean Well DRC-40A

The DRC-40A ([datasheet](https://www.meanwell.com/upload/pdf/DRC-40/DRC-40-SPEC.PDF)) is a 40 W DIN rail supply with a 13.8 V output for 12 V systems, and charges a 12 V lead-acid backup battery that takes over the load when mains fails. Its alarm outputs are open collector transistors (a relay contact version is available as an option):

| Signal | Terminals | Transistor on (output low) | Transistor off (output high) |
|---|---|---|---|
| AC OK | TB2-5, TB2-6 | AC OK | AC failure, or supply off |
| Bat. Low | TB2-7, TB2-8 | Battery below 11 V | Battery above 11 V |

The datasheet suggests connecting TB2-6 and TB2-8 to the output -V, and applying an external voltage through a resistor to TB2-5 and TB2-7. On a Battery-Emulator board the GPIO input's own pull-up resistor to 3.3 V does that, so no external voltage source or resistor is needed:

![Wiring the Mean Well DRC-40A to a Battery-Emulator board](../../images/power-supply-monitoring-01.svg)

1. **Mains** to TB1-1 (L), TB1-2 (N) and TB1-3 (⏚, protective earth).
2. **Backup battery** to TB2-3 (Bat.+) and TB2-4 (Bat.-), with a fuse close to the battery's positive terminal.
3. **Loads** on TB2-2 (+V) and TB2-1 (-V): the board's 12 V supply input, the BMS supply and the contactors. The DRC-40A's load output is rated 1.9 A, so add up what they draw; for more, see the [larger supplies](#other-compatible-power-supplies) below.
4. **AC OK**: TB2-5 (-) to the GPIO of the `powersupply_ac_ok` port, TB2-6 (+) to GND.
5. **Bat. Low**: TB2-7 (-) to the GPIO of the `powersupply_bat_low` port, TB2-8 (+) to GND.

!!! warning "3.3 V inputs"
    The GPIO inputs take 3.3 V at most. Never pull the alarm outputs up to the 13.8 V output!

!!! note "Battery Low indication"
    Battery Low on Mean Well DRC-40A can only trigger while running on battery. While AC is OK, the battery is being constantly under charge, thus it can't detect a weak or a disconnected one.

The board's GND and the supply's -V are the same once the board runs from the supply, which is what lets TB2-6 and TB2-8 go to either.

### Configuration

Add the two ports to the board configuration file, with the IO numbers you wired - IO39 and IO40 here are only examples:

```json
{
  "type": "powersupply_ac_ok",
  "name": "Power supply AC OK",
  "enabled": true,
  "pull": "up",
  "active_low": true,
  "gpio": {
    "pin": 39
  }
},
{
  "type": "powersupply_bat_low",
  "name": "Power supply Bat. Low",
  "enabled": true,
  "pull": "up",
  "active_low": true,
  "gpio": {
    "pin": 40
  }
}
```

`pull` and `active_low` are at their defaults, which suit the wiring above. Other supplies may need `"active_low": false`, see the [table below](#other-compatible-power-supplies). Then:

1. Upload the file on the [Hardware configuration page](unified_firmware.md#the-hardware-configuration-page). The board reboots, and the page lists both ports as **active**.
2. On the Settings page, under Hardware config, check that **Pause operation when power supply battery is low** is ticked - it is by default - and save.
3. If the [Home Assistant autodiscovery](mqtt.md#home-assistant-discovery) was published before the ports were added, tick **Publish at next boot** in the [MQTT settings](mqtt.md#enabling-mqtt) and save, so that the next boot creates the two binary sensors.

### Checking the wiring

With mains on and the backup battery charged, the main page shows **Power supply: on AC, Battery OK**. Each signal can be tried without waiting for an outage:

- **AC OK**: disconnect the wire from TB2-5. After a second the main page shows **on Battery**, and `SUPPLY_AC_FAULT` is raised. Reconnect it, and the warning clears.
- **Bat. Low**: disconnect the wire from TB2-7, and touch it to GND. **Battery Low** shows, and `SUPPLY_BATTERY_LOW` is raised. With the AC OK wire disconnected at the same time, charging and discharging pause, and resume once it is reconnected.

Pulling the mains plug also works, as long as the backup battery is charged.

## Other compatible power supplies

Any power supply with a backup battery works, if its two alarm outputs are **open collector** (or open drain) outputs, or **potential-free relay contacts**, as long as:

- one output reports mains, and the other one a low backup battery. Where a supply has only one of them, use the matching port alone;
- the outputs are not voltage outputs, such as the 12/24 V signal outputs of some industrial DC UPS modules. Those need an optocoupler, or a voltage divider down to 3.3 V, between them and the GPIO;
- the output voltage suits the board, the BMS and the contactors: the 13.8 V models for a 12 V system.

`active_low` tells which level means what. It is `true` by default, for an output that pulls the input low while it signals - AC present for `powersupply_ac_ok`, battery low for `powersupply_bat_low`. For an output that works the other way round, set it to `false`, or, with a changeover (form C) relay, use its other contact.

| Power supply | Alarm outputs | `powersupply_ac_ok` | `powersupply_bat_low` |
|---|---|---|---|
| Satel [APS-412](https://www.satel.pl/api/product/leaflet/APS-412/en), [APS-612](https://www.satel.pl/api/product/leaflet/APS-612/en), [APS-1412](https://www.satel.pl/api/product/leaflet/APS-1412/en) | Open collector, 50 mA | WS, low while AC is present: defaults. On the APS-412 and APS-612, set the AC failure delay to 3 s (DIP switches 4 and 5 off), as a longer one holds back the pause too. | WB, low while the battery is OK, released below 11.5 V or for a missing or worn battery: `"active_low": false`. Leave battery testing on. |
| Mean Well [DRC-40A](https://www.meanwell.com/upload/pdf/DRC-40/DRC-40-SPEC.PDF) | Open collector, relay contact on the optional model | AC OK, on while AC is OK: defaults | Bat. Low, on below 11 V: defaults |
| Mean Well [PSC-35A](https://www.meanwell.com/Upload/PDF/PSC-35/PSC-35-SPEC.PDF) (PCB or enclosed `-C`) | Open collector, 50 V / 30 mA | AC OK, on while AC is OK: defaults | Battery Low, on below 11 V: defaults |
| Mean Well [DRC-60A](https://www.meanwell.com/Upload/PDF/DRC-60/DRC-60-spec.pdf), [DRC-100A](https://www.meanwell.com/Upload/PDF/DRC-100/DRC-100-SPEC.PDF), [DRC-180A](https://www.meanwell.com/Upload/PDF/DRC-180/DRC-180-SPEC.PDF) | Relay contacts, 30 V / 1 A | AC OK, closed while AC is OK: defaults | Battery Low, closed below 11 V: defaults |
| Mean Well [PSC-60A](https://www.meanwell.com/Upload/PDF/PSC-60/PSC-60-SPEC.PDF), [PSC-100A](https://www.meanwell.com/Upload/PDF/PSC-100/PSC-100-SPEC.PDF), [PSC-160A](https://www.meanwell.com/Upload/PDF/PSC-160/PSC-160-SPEC.PDF) (PCB or enclosed `-C`) | Relay contacts | AC OK, closed while AC is OK: defaults | Battery Low, closed below 11 V: defaults |
| Mean Well [DRS-240-12](https://www.meanwell.com/Upload/PDF/DRS-240/DRS-240-SPEC.PDF) | Form C relays, 30 V / 1 A | AC Fail relay, on while AC is OK: its normally open contact with the defaults | Battery low relay, on while the battery is OK: its normally closed contact with the defaults, or the normally open one with `"active_low": false` |
| Adel System [CBI123A](https://pdf.directindustry.com/pdf/adelsystem/cbi123a/58732-1038353.html), [CBI126A](https://pdf.directindustry.com/pdf/adelsystem/cbi126a/58732-1038354.html), [CBI1210A](https://pdf.directindustry.com/pdf/adelsystem/cbi1210a/58732-1038355.html), [CBI1235A](https://pdf.directindustry.com/pdf/adelsystem/cbi1235a/58732-1038360.html), [CBI2801224A](https://pdf.directindustry.com/pdf/adelsystem/cbi2801224a/58732-1038364.html) (12/24 V model: remove jumper 17 for 12 V, before powering it up). DIN rail DC UPS, its output follows the battery voltage: up to 14.4 V while charging | Changeover relays, 30 V / 1 A, needing at least 1 mA: add the external pull-up from the tip below | Main or Back Up relay: its contact that closes on mains, with the defaults | Fault System / Low Battery relay: its contact that closes on low battery, or on a battery or system fault, with the defaults. **Adjustable threshold** on the CBI1235A and CBI2801224A: register HR40097 over Modbus, in volts per cell, see the [manual](https://heliosps.com/wp-content/uploads/2021/09/CBI-Series-DC-UPS-System-User-Manual.pdf). |
| Altronix [AL400ULXB2](https://www.altronix.com/library/pdf/data_sheets/DS_AL400ULXB2.pdf), [AL600ULXB](https://www.altronix.com/library/pdf/data_sheets/DS_AL600ULXB.pdf), [AL1012ULXB](https://www.altronix.com/library/pdf/data_sheets/DS_AL1012ULXB.pdf), set to 12 V | Form C relays, 28 V / 1 A | AC FAIL relay, on while AC is present: its normally open contact with the defaults. It reports an outage after a short delay: leave the AC Delay jumper in, cutting it stretches that to 6 hours. | BAT FAIL relay, on while the battery is OK: its normally closed contact with the defaults, or the normally open one with `"active_low": false` |
| AutomationDirect [PSFA12](https://cdn.automationdirect.com/static/support/techqa/PSFA%20Data%20Sheet.pdf) (open frame with DC UPS) | Open collector | AC OK, low while running from AC: defaults | Battery Low, low below 11.5 V (13 V model) or with no battery connected: defaults |
| Elmdene [G13801BM](https://norbain.com/mwdownloads/download/link/id/618), [G13802BM](https://norbain.com/mwdownloads/download/link/id/618) (G Range) | Solid state relay contacts, 60 V / 0.1 A | EPS Fault, open after 8 s without mains: defaults | GEN Fault, open below 11.5 V on battery, with no battery or with a blown fuse: `"active_low": false` |
| Pulsar [PSBOC](https://lib.pulsar.pl/karta/en/PSBOC751250.pdf), [HPSBOC](https://lib.pulsar.pl/karta/en/HPSBOC3512C.pdf) or [PSBS](https://lib.pulsar.pl/karta/en/PSBS5012C.pdf) (13.8 V models), or [PSB](https://lib.pulsar.pl/karta/en/PSB-751250.pdf) with the [MPSB12](https://lib.pulsar.pl/karta/en/MPSB12.pdf) module | Open collector (relay as well on some models) | EPS, low while AC is present: defaults. The MPSB12 and the HPSBOC report an outage after about 10 s. | LoB, low while the battery is above 11.5 V: `"active_low": false` |


Each model links to its datasheet. For the Pulsar series, that is the datasheet of one 13.8 V model of the series.

!!! tip "Relay contacts"
    Relay contacts rated for 1 A may not close reliably on the tiny current of the GPIO's internal pull-up, about 0.1 mA. If an input flickers between states, add an external pull-up resistor of 1-2.2 kΩ from the GPIO to 3.3 V, to let a few milliamps through the contact.
