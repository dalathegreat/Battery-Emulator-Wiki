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

That is the whole of the communications hardware. Appropriate DC overcurrent protection, isolation, protective earthing and battery cabling are still required. The cable's lugs go onto the new battery, so the power runs straight from the battery to the inverter as it did before. The [example build](#example-build) shows this minimum, and then a DIN-rail box that also carries the battery current through a breaker.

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
| Accept reboot command from inverter | off, unless you want it | With it on, a battery restart request from the inverter restarts Battery-Emulator 20 seconds later. With it off, the request raises the [INVERTER_REBOOT_DECLINED](../setup/software/events.md#inverter_reboot_declined) warning. With the [Unified firmware](../setup/software/unified_firmware.md) and an [off grid input](../setup/software/inverter_offgrid.md), a request that comes while the inverter runs off grid is declined the same way, even with it on |

**Manual charge voltage limits.** With this on, Battery-Emulator stops charge when the pack reaches the target charge voltage, and stops discharge when it falls to the target discharge voltage. Each stop holds until the pack voltage moves 2 V back. While the pack is at or above the target charge voltage it also raises the "full" alarm bit, which the GivEnergy app shows as a "BMS over-voltage" notice. If the battery's BMS ends the charge below that voltage, the bit never goes out. Set both values before you turn it on. The defaults of 450 V and 300 V are for high-voltage batteries, and with them a 48 V pack always reads as empty. For a 16-cell LFP pack, 56.8 V (3.55 V a cell) and 48.0 V suit.

You don't need "Charge power tapering based on SOC" or "Ramp up charge limits gradually". The battery's BMS shapes the end of the charge with its own current limit, and Battery-Emulator passes that on.

## What Battery-Emulator sends

- It answers as battery 1. Slots 2 to 5 answer as empty, as a single real battery does.
- It reports BMS firmware 3022. Above 3010 the inverter takes its charge and discharge limits from holding registers 26 and 27.
- The charge and discharge limits are the battery's own, after your settings, capped at 90 A.
- When the battery stops charge, it sends a charge limit of zero and no alarm. The inverter stops charging on that alone.
- It raises the "full" alarm bit only for an over-voltage or a fault, because the inverter treats that bit as a BMS over-voltage. An over-voltage here is the pack at your target charge voltage, or a [pack](../setup/software/events.md#battery_overvoltage) or [cell](../setup/software/events.md#cell_over_voltage) over-voltage event.
- It raises the "empty" alarm bit when the battery stops discharge.
- It passes through the cycle count, the rated capacity, and the highest and lowest temperature when the battery reports them.
- It stays silent until the battery has reported a voltage, so for the first seconds after a restart the inverter sees no battery. It then replies about 75 ms after each request, as a real battery does.

## Things worth knowing

- **The discharge limit is enforced as power.** The inverter turns the limit into watts on its own side, so the current at the battery runs about 3% over the limit. Leave that margin when you choose the limit for your cables and terminals.
- **The inverter slows its own charge near the top,** from about 91% state of charge. The battery's BMS then tapers the last part.
- **The inverter's reserve setting still applies.** Set it to suit the new battery.
- **The inverter is watched.** Battery-Emulator reports the inverter [detected](../setup/software/events.md#modbus_inverter_detected) at its first request, and [missing](../setup/software/events.md#modbus_inverter_missing) after 12 seconds without one.
- **Home Assistant with GivTCP:** restart GivTCP after the capacity that Battery-Emulator reports changes a lot, for example on first fit or after changing the SoC window. GivTCP discards battery data that jumps too far and keeps showing the old values until it is restarted.

## Battery calibration

Don't start a battery calibration from the GivEnergy app, the GivEnergy portal or Home Assistant. It isn't needed, because the state of charge comes from the battery's own BMS.

During a calibration the inverter ignores the battery's current limits. It discharges until the battery reports "empty" and then charges until it reports "full", and nothing on the inverter times it out. Battery-Emulator raises "empty" when the battery stops discharge, which ends the first stage. It raises "full" only for an over-voltage, so the charge stage carries on after the battery has asked for zero, until the pack reaches your target charge voltage. To cancel a calibration, write 0 to the inverter's battery calibration register (holding register 29).

## Known limitations

- The heating interface that GivEnergy BMS firmware 3021 and later offer isn't emulated. The heating status always reads as off.
- With more than one battery on Battery-Emulator, the capacities come from the combined energy and not from a rated capacity.
- The alarm bits a GivEnergy battery sets for over-current and for high and low temperature aren't raised. If the battery stops for one of those, the inverter stops with it, but the GivEnergy app doesn't show the reason.

## Example build

This is how I replaced a GivEnergy battery with a Fogstar ECO 16.1 kWh (Seplos BMS 3.0) on a GivEnergy Gen 3 hybrid inverter. It has two parts: the least you need, and the DIN-rail box I actually built, which is more than most people need.

This section is about the hardware. The protocol, settings and pin-outs are above, and the battery's side is on the [Growatt LV](../battery/growatt_lv.md) page.

### The minimum

!!! warning "Communications only"
    The minimum configuration describes the communications hardware only. Appropriate DC overcurrent protection, isolation, protective earthing and battery cabling are still required.

The diagram under [Wiring](#wiring) shows the minimum.

| Part | Notes |
|---|---|
| [Waveshare ESP32-S3-RS485-CAN](../hardware/waveshare_esp32_s3_rs485_can.md) | Comes in a DIN-rail case. Has RS485, CAN and screw terminals |
| USB-C supply and cable | Powers the board. A phone charger does |
| GivEnergy plug-to-lug battery cable (GIV-PL) | The one with two lugs and an RJ45 plug at the battery end. If your GivEnergy battery's cable has a plug at both ends, see [the GivEnergy cable](#the-givenergy-cable) |
| An RJ45 patch lead | With one plug cut off, it goes from the battery's inverter port to the board. The lead that came with the battery will do |

The board is about £25 from Amazon UK or about £19 from AliExpress, and it may be all you need to buy. A plug-to-lug cable, if you don't have one, is about £66. The [parts list](#parts) below has links for both.

1. Flash Battery-Emulator onto the board over USB and join it to your Wi-Fi.
2. Set the termination jumpers inside the board's case: CAN on, RS485 off.
3. Cut one plug off the patch lead. Wire the pin 4 and pin 5 cores at the cut end to the board's H and L, and put the plug that is left into the battery's inverter port. On a standard patch lead pin 4 is blue and pin 5 is white-blue, but check with a meter. Insulate the other six cores and leave them unconnected.
4. Cut the RJ45 plug off the signal lead at the battery end of the GivEnergy cable. Wire the core that was on pin 6 to the board's A+ and the core that was on pin 7 to B−. Note which core is on which pin before you cut.
5. Set the battery's BMS to its Growatt CAN protocol.
6. Choose the two protocols and the other settings under [Settings](#settings).
7. Check that Battery-Emulator shows the pack's voltage, state of charge and cells before you connect the inverter.

The cable's two lugs go onto the new battery, so the power runs straight from the battery to the inverter as it did before.

Powering from USB has one consequence: if that supply goes off, the inverter loses the battery until it comes back. Powering the board from the battery itself avoids that, which is one reason for the box below.

### The over-engineered build

I wanted three things the minimum doesn't give: a DC breaker between the battery and the inverter, the board powered from the battery so it comes up and goes down with it, and everything in one sealed box.

![The finished box on the wall, with the lid closed](../images/givenergy-lv-05.jpg){ width="500" height="450" }

![The DIN box: layout and cables](../images/givenergy-lv-02.png)

![Inside the box, part-wired. From the left: the DC breaker, the two power terminals, the fuse holder, the DC-DC converter and the Waveshare](../images/givenergy-lv-06.jpg){ width="700" height="513" }

![Inside the finished box on the wall, with the system running. Both halves of the GivEnergy cable come in at the bottom](../images/givenergy-lv-11.jpg){ width="700" height="525" }

#### Parts

Every part is given by its maker's number, so the list still works if a shop link goes dead.

| Part | Maker's number | What it does | Where |
|---|---|---|---|
| ESP32 board | Waveshare ESP32-S3-RS485-CAN | Runs Battery-Emulator | [Amazon UK](https://www.amazon.co.uk/dp/B0FMYL5SZX), [AliExpress](https://www.aliexpress.com/item/1005009787046655.html), [Waveshare](https://www.waveshare.com/esp32-s3-rs485-can.htm) |
| DC breaker, 2-pole, 100 A, non-polarised | Heschen HSB6C-DC D100 | Isolates the inverter from the battery. The current flows both ways, so it must not be a polarised one. Buy one with "Non-Polarized" printed on its face (see [Things that caught me out](#things-that-caught-me-out)) | [Amazon UK](https://www.amazon.co.uk/dp/B0BFKWVRBF) |
| Terminal blocks, 16 mm², 3-conductor, 2 off | WAGO 2216-1301 (grey) and 2216-1304 (blue) | Join the battery cable to the breaker, and tap off the supply for the board | Amazon UK, [RS](https://uk.rs-online.com/web/p/din-rail-terminal-blocks/2407758) (pack of 20), [WAGO](https://www.wago.com/gb/rail-mount-terminal-blocks/3-conductor-through-terminal-block/p/2216-1301) |
| End plates for the terminal blocks, 2 off | WAGO, orange, 1 mm | Insulate the open side of each block | Amazon UK, with the blocks |
| Fuse holder and 2 A fuse | TE DL25/18.SF.CC.1, with a Multicomp Pro MP015690 Class CC fuse | Protects the thin feed to the DC-DC converter | Farnell: [holder, 4576376](https://uk.farnell.com/te-connectivity/1snf100031r0000/cc-modular-fuse-holder-30a/dp/4576376) and [fuse, 4692165](https://uk.farnell.com/multicomp-pro/mp015690/fuse-fast-acting-2a-300vdc/dp/4692165) |
| DC-DC converter, 48 V to 12 V | Mean Well DDR-15L-12 | Powers the board from the battery | [Farnell, 3002988](https://uk.farnell.com/mean-well/ddr-15l-12/dc-dc-converter-12v-1-25a/dp/3002988), [Rapid](https://www.rapidonline.com/mean-well-ddr-15l-12-converter-rail-mount-12v-dc-1-25a-15w-1-output-05-0283) |
| Enclosure | 8-module IP65 DIN box, about 200 × 155 × 93 mm | | [Amazon UK](https://www.amazon.co.uk/dp/B0BGS7GZ2B) |
| Conduit adaptors, 2 off | 25 mm corrugated conduit, M25 thread | The GivEnergy cable's conduit is 25 mm outside, 20 mm inside | |
| Cable, 16 mm² tri-rated, 1 m red and 1 m black | Superlec TRI16RD and TRI16BK | The two links from the terminal blocks to the breaker | [Superlec](https://www.superlecdirect.com/cables/tri-rated-cables/) |
| Ferrules, 16 mm² | 12 mm pin for the breaker, 18 mm pin (E16-18) for the WAGOs | | |
| Battery cable | GivEnergy GIV-PL, plug-to-lug | A new one, cut in two; see below | [City Plumbing](https://www.cityplumbing.co.uk/p/givenergy-plug-to-lug-cable-for-2-6kwh-and-5-2kwh-batteries/p/128322) |

In autumn 2026 the parts for the box cost me about £125 from the UK suppliers above, and the GivEnergy cable was another £66. With generic DIN-rail parts from AliExpress the box comes to about £80. In December 2026 the prices there were:

| Part | AliExpress | What I paid |
|---|---|---|
| 2-pole 100 A DC breaker | about £11 | £20 |
| DIN-rail isolated DC-DC converter, 18 to 75 V in, 12 V out | about £8 | £19 |
| DIN-rail fuse holder for 10 × 38 mm fuses | about £3 | £7 |
| 16 mm² DIN-rail terminal blocks | about £4 for five | £5 each |
| 8-module IP65 box | about £10 | £12 |
| The Waveshare board | about £19 | £25 |

The TE fuse holder is a Class CC one, so it takes only Class CC fuses.

The 144 mm of rail in an 8-module box takes all of it, with 138 mm used:

| Breaker | WAGO + | plate | WAGO − | plate | Fuse | DC-DC | Waveshare |
|---|---|---|---|---|---|---|---|
| 54 mm | 12 mm | 1 mm | 12 mm | 1 mm | 17.5 mm | 17.5 mm | 23.3 mm |

- All the 16 mm² work is at one end, so the heavy cables never cross the signal side.
- The supply for the board is tapped on the battery side of the breaker, so the board stays up with the breaker open.
- The fuse holder sits next to the terminal blocks, so the unfused thin wire is a few centimetres long.

A UKK80A or UKK125A distribution block in place of each WAGO would be cheaper: a UKK80A is about £2.50 on AliExpress, and it needs no end plate. I didn't have the room. A UKK80A is about 30 mm wide, against 13 mm for a WAGO and its plate, so the pair would take the rail to about 172 mm. A 12-module box would take them. On a UKK80A the input and two of the outputs take 16 mm², and the other four outputs take 2.5 to 6 mm², so the supply for the board would be in 2.5 mm².

#### The GivEnergy cable

The build needs GivEnergy's plug-to-lug battery cable (GIV-PL). It is one run of two 16 mm² cores and a signal cable inside corrugated conduit. At the inverter it has a single plug that carries the power and the RS485 together. At the battery it has two M8 lugs and an RJ45 plug. So the inverter's RS485 only comes out through this cable.

Not every GivEnergy battery is on one. Some are on a plug-to-plug cable, which has the same kind of plug at both ends and no RJ45. If yours is, buy a plug-to-lug cable. [Inverter side: RS485](#inverter-side-rs485) has more on the two kinds.

My GivEnergy battery was already on a plug-to-lug cable. I bought a second one to cut and left the first whole, so the old battery could go back as it was if the build came to a dead end. I cut the new cable in two and brought both halves into the box:

- **The plug half** goes to the inverter. Its 16 mm² cores land on the breaker. Its signal cable is one screened twisted pair, white-brown on pin 6 (A+) and brown on pin 7 (B−). Check yours with a meter from the plug's pins before you trust the colours.
- **The lug half** goes to the battery. Its 16 mm² cores land on the terminal blocks, and its lugs fit the Fogstar's M8 posts. Its signal cable isn't used: CAN goes to the battery on a separate lead.

Before cutting, measure both runs with the battery and the box in their final places, and check pins 6 and 7 from end to end with a meter. Cut where the measurement says, which may not be the middle.

#### Wiring the box

**Power, 16 mm².** Battery + and − to the single clamp of each WAGO. A link from each WAGO to the breaker's battery side. The breaker's inverter side to the plug half. Ferrule every end, and pull-test each one. The breaker's terminals take 3.5 Nm. Go round again after ten minutes, since the strands settle.

**Supply for the board, 1.5 mm².** From the + WAGO's spare clamp to the fuse holder, from the fuse holder to the converter's +Vin, and from the − WAGO's spare clamp to −Vin. Then the converter's +Vo and −Vo to the board's VCC and GND.

**Comms.** Cutting the cable leaves the signal pair in the plug half with bare ends. Strip them and wire them straight to the board's A+ and B−. For CAN I used the RJ45 lead that came with the Fogstar and cut one plug off. The plug that is left goes into the battery's inverter port, and the pin 4 and pin 5 cores at the cut end go to H and L.

Keep the power and the signal wiring apart, and tie the signal pairs to something other than a 16 mm² core.

#### Things that caught me out

- **The DC-DC converter's output face is mirrored from its input face.** On the DDR-15L, the output is +Vo on the left and the input is −Vin on the left. I had the 12 V pair reversed at first. The board stayed dark and was unharmed. Meter the pair before it goes into the board.
- **The conduit is 25 mm, not 20 mm.** It measures 20 mm inside.
- **The inverter's RS485 is on pins 6 and 7,** and in the plug half it is a single screened pair, not a Cat5.
- **The board has two power terminals, VCC and GND.** There is no ground terminal for the RS485 or CAN side.
- **Heschen sells two breakers under this model number.** Their own site lists a DC 500 V one as polarised, and it has no polarity marks on it. The other is rated 600 V and has "Non-Polarized" printed on its face. Both say Icu 10 kA, so the breaking capacity doesn't tell them apart. Mine is a 500 V one that was sold to me as non-polarised. I found no magnet in it with a steel paperclip, which points to non-polarised but doesn't prove it. Buy the one that says so on its face.

#### First power-up

With the inverter's plug out and the breaker open:

1. Check polarity with a meter from each lug to its terminal block and to the breaker, and check there is no continuity between + and −.
2. Fit the lugs to the battery with the battery off.
3. Fit the 2 A fuse and switch the battery on. Check for pack voltage across the terminal blocks and at the converter's input, and 12 V at the board, + on VCC.
4. Plug the CAN lead into the battery's inverter port. Battery-Emulator should show the pack's voltage, state of charge and all the cells.
5. Check the inverter side of the open breaker is dead.

#### Switching on and off

**On:**

1. Battery off.
2. Plug in at the inverter.
3. Close the breaker.
4. Switch the battery on. Its BMS pre-charges the inverter's capacitors and then connects. The board comes up at the same moment and answers the inverter within a few seconds.

Closing the breaker onto a live battery would skip the pre-charge and draw a large inrush into the inverter's capacitors, which is why the battery goes on last.

**Off:** stop charge and discharge in the app, switch the battery off, then open the breaker.

Never open the fuse holder under load. It isn't a switch, and the breaker doesn't isolate it, because the tap is on the battery side. Switch the battery off first.

#### Settings I use

| Setting | Value |
|---|---|
| Max charge current, Max discharge current | 70 A. The WAGO 2216 is rated 76 A, and the inverter runs about 3% over the discharge limit |
| Manual charge voltage limits | 56.8 V and 48.0 V |
| SoC window | 0 to 100% |
| Inverter reserve | 9% |

## More information

- [open-giv/bms-analysis](https://github.com/open-giv/bms-analysis): the protocol, register maps and wire captures.
- [abedegno/forgiv](https://github.com/abedegno/forgiv): byte-exact reconstructions of the GivEnergy BMS firmware (3020 and 3022) and the Gen 3 inverter firmware, which this protocol was checked against.
