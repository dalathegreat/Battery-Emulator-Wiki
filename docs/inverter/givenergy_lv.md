---
title: "GivEnergy LV"
---

GivEnergy's low-voltage (48 V) hybrid inverters talk to their battery over RS485. The battery's BMS answers the inverter's Modbus polls. With this protocol, Battery-Emulator takes the BMS's place, so a third-party LV battery can stand in for a GivEnergy one.

GivEnergy went into administration in April 2026. This integration provides a route for existing GivEnergy inverter owners to replace failed batteries, expand storage capacity and extend the useful life of their equipment without relying on the availability of proprietary GivEnergy batteries.

!!! warning "Don't start a battery calibration"
    Don't start a GivEnergy battery calibration from the app, the portal or Home Assistant. During a calibration the inverter ignores the current limits that Battery-Emulator sends. It isn't needed, because the battery's own BMS works out the state of charge. See [Battery calibration](#battery-calibration).

![A GivEnergy Gen 3 hybrid inverter with a Fogstar ECO battery below it. Battery-Emulator is in the grey box on the left](../images/givenergy-lv-03.jpg){ width="500" height="607" }

## Compatible inverters

| Inverter | Firmware | State |
|---|---|---|
| GivEnergy Gen 3 hybrid | D0.316-A0.316 | ✅ running since November 2026 with a Fogstar 32 kWh battery over Growatt LV CAN |
| GivEnergy Gen 3 hybrid, 3.6 kW | D0.316-A0.316 | ✅ running since November 2026 with a Fogstar ECO 16.1 kWh battery over Growatt LV CAN |
| GivEnergy Gen 3 hybrid | D0.319-A0.319 | untested |
| Other GivEnergy LV inverters, Gen 1 and Gen 2 included | | untested |

Please add your inverter and firmware if you try it.

## What you need

- A board with both RS485 and CAN, for example the [Waveshare ESP32-S3-RS485-CAN](../hardware/waveshare_esp32_s3_rs485_can.md).
- A battery that Battery-Emulator reads over CAN, for example one that speaks [Growatt LV](../battery/growatt_lv.md). Battery-Emulator drives only one RS485 port, and the inverter takes it, so the battery can't be an RS485 one.
- GivEnergy's plug-to-lug battery cable, the kind with two lugs and an RJ45 plug at the battery end. If your GivEnergy battery's cable has a plug at both ends, you need to buy a plug-to-lug one. See [Inverter side: RS485](#inverter-side-rs485).
- A USB-C supply for the board, and four signal wires.

That is the whole of the communications hardware. Appropriate DC overcurrent protection, isolation, protective earthing and battery cabling are still required. The cable's lugs go onto the new battery, so the power runs straight from the battery to the inverter as it did before. The [example build](../setup/hardware/givenergy_lv_example_build.md) shows this minimum, and then a DIN-rail box that also carries the battery current through a breaker.

## Which protocol to use

Use the option called "GivEnergy LV battery via RS485" under the "Inverter Protocol" setting.

## Wiring

![The minimum wiring: RS485 from the inverter's battery cable to the board, CAN from the board to the battery](../images/givenergy-lv-01.png)

### Inverter side: RS485

On the Gen 3 hybrid the RS485 shares the inverter's battery plug with the power, so it only comes out through GivEnergy's battery cable.

![The plug at the inverter end of GivEnergy's battery cable. It carries the power and the RS485 together](../images/givenergy-lv-08.jpg){ width="400" height="302" }

That cable comes in two kinds:

- **Plug-to-lug (GIV-PL):** two lugs and an RJ45 plug at the battery end. The RJ45 carries the RS485. This is the cable you need.
- **Plug-to-plug:** the same kind of plug at both ends, for GivEnergy batteries that have a socket. It has no RJ45, and its plug won't fit another maker's battery.

![The two kinds of GivEnergy battery cable. The plug-to-lug cable ends in two lugs and an RJ45 plug, and the plug-to-plug cable has the same plug at both ends](../images/givenergy-lv-10.png)

If yours is plug-to-plug, buy a plug-to-lug cable. Cutting the battery-end plug off would also free the cores, but buying one leaves the original whole, so the GivEnergy battery can go back as it was.

![A plug-to-lug cable laid out, here with a DC isolator fitted in line. The inverter's plug is on the left, and the two lugs and the thin signal lead are on the right](../images/givenergy-lv-07.jpg){ width="600" height="452" }

![The battery end of that cable: two lugs and the signal lead. This cable's RJ45 plug has been cut off, which leaves the signal lead's two cores bare](../images/givenergy-lv-09.jpg){ width="400" height="261" }

Only two of the RJ45's cores are used:

| RJ45 pin | Signal | Board terminal |
|---|---|---|
| 6 | RS485 A+ | A+ |
| 7 | RS485 B− | B− |

Count the pins with the clip away from you and the contacts up, 1 to 8 from left to right. The cable has no ground core for the RS485, and the board doesn't need one.

![The RJ45 plug on the GivEnergy cable, held with the contacts up. Its only two cores go to pins 6 and 7](../images/givenergy-lv-04.jpg){ width="260" height="273" }

The bus runs at 9600 baud, 8N1. At that speed over a few metres the RS485 link doesn't need termination, so leave the board's RS485 120 ohm termination off.

If the inverter reports no battery and the board's RS485 receive LED flashes but its transmit LED doesn't, A and B are swapped. Swap them; nothing is damaged either way.

### Battery side: CAN

This depends on the battery. For a Seplos BMS, as in the Fogstar batteries:

| Battery "inverter" port pin | Signal | Board terminal |
|---|---|---|
| 4 | CAN-H | H |
| 5 | CAN-L | L |

Connect only those two pins. On a Seplos BMS the port's other pins carry RS485 and ground, and a cable that connects them can wake the BMS or stop it shutting down.

Turn the board's CAN termination on, because Battery-Emulator is one end of the CAN bus.

### Termination jumpers on the Waveshare

The H1 (CAN) and H2 (RS485) headers inside the case set the two 120 ohm terminations. Pins 1 and 2 bridged turn it on, and pins 2 and 3 turn it off. The board may arrive with both on.

## Settings

| Setting | Value | Why |
|---|---|---|
| Inverter Protocol | GivEnergy LV battery via RS485 | |
| Battery Protocol | your battery's CAN protocol | e.g. "Growatt LV (GBLI-series) battery via CAN, 500kbit/s" |
| GivEnergy, battery serial | 10 letters or digits, or empty | The serial the inverter and the GivEnergy app will show. Use your old battery's serial if you want its history to carry on in monitoring that names the battery by its serial, such as Home Assistant with GivTCP. Empty gives a default |
| Max charge current, Max discharge current | to suit your cables and battery | Battery-Emulator's default is 30 A for both. The value sent is the lower of this and the battery's own limit, and never more than 90 A |
| Manual charge voltage limits | on, with both values set | See below |
| Accept reboot command from inverter | off, unless you want it | With it on, a battery restart request from the inverter restarts Battery-Emulator 20 seconds later |

**Manual charge voltage limits.** With this on, Battery-Emulator stops charge when the pack reaches the target charge voltage, and stops discharge when it falls to the target discharge voltage. Each stop holds until the pack voltage moves 2 V back. While the pack is at or above the target charge voltage it also raises the "full" alarm bit, which the GivEnergy app shows as a "BMS over-voltage" notice. If the battery's BMS ends the charge below that voltage, the bit never goes out. Set both values before you turn it on. The defaults of 450 V and 300 V are for high-voltage batteries, and with them a 48 V pack always reads as empty. For a 16-cell LFP pack, 56.8 V (3.55 V a cell) and 48.0 V suit.

You don't need "Charge power tapering based on SOC" or "Ramp up charge limits gradually". The battery's BMS shapes the end of the charge with its own current limit, and Battery-Emulator passes that on.

## What Battery-Emulator sends

- It answers as battery 1. Slots 2 to 5 answer as empty, as a single real battery does.
- It reports BMS firmware 3022. Above 3010 the inverter takes its charge and discharge limits from holding registers 26 and 27.
- The charge and discharge limits are the battery's own, after your settings, capped at 90 A.
- When the battery stops charge, it sends a charge limit of zero and no alarm. The inverter stops charging on that alone.
- It raises the "full" alarm bit only for an over-voltage or a fault, because the inverter treats that bit as a BMS over-voltage. An over-voltage here is the pack at your target charge voltage, or a pack or cell over-voltage event.
- It raises the "empty" alarm bit when the battery stops discharge.
- It passes through the cycle count, the rated capacity, and the highest and lowest temperature when the battery reports them.
- It stays silent until the battery has reported a voltage, so for the first seconds after a restart the inverter sees no battery. It then replies about 75 ms after each request, as a real battery does.

## Things worth knowing

- **The discharge limit is enforced as power.** The inverter turns the limit into watts on its own side, so the current at the battery runs about 3% over the limit. Leave that margin when you choose the limit for your cables and terminals.
- **The inverter slows its own charge near the top,** from about 91% state of charge. The battery's BMS then tapers the last part.
- **The inverter's reserve setting still applies.** Set it to suit the new battery.
- **Home Assistant with GivTCP:** restart GivTCP after the capacity that Battery-Emulator reports changes a lot, for example on first fit or after changing the SoC window. GivTCP discards battery data that jumps too far and keeps showing the old values until it is restarted.

## Battery calibration

Don't start a battery calibration from the GivEnergy app, the GivEnergy portal or Home Assistant. It isn't needed, because the state of charge comes from the battery's own BMS.

During a calibration the inverter ignores the battery's current limits. It discharges until the battery reports "empty" and then charges until it reports "full", and nothing on the inverter times it out. Battery-Emulator raises "empty" when the battery stops discharge, which ends the first stage. It raises "full" only for an over-voltage, so the charge stage carries on after the battery has asked for zero, until the pack reaches your target charge voltage. To cancel a calibration, write 0 to the inverter's battery calibration register (holding register 29).

## Known limitations

- The heating interface that GivEnergy BMS firmware 3021 and later offer isn't emulated. The heating status always reads as off.
- With more than one battery on Battery-Emulator, the capacities come from the combined energy and not from a rated capacity.
- The alarm bits a GivEnergy battery sets for over-current and for high and low temperature aren't raised. If the battery stops for one of those, the inverter stops with it, but the GivEnergy app doesn't show the reason.

## More information

- [Example build](../setup/hardware/givenergy_lv_example_build.md): parts, wiring and commissioning, from the minimum to a DIN-rail box.
- [open-giv/bms-analysis](https://github.com/open-giv/bms-analysis): the protocol, register maps and wire captures.
- [abedegno/forgiv](https://github.com/abedegno/forgiv): byte-exact reconstructions of the GivEnergy BMS firmware (3020 and 3022) and the Gen 3 inverter firmware, which this protocol was checked against.
