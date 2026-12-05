---
title: "Example build: GivEnergy LV inverter with a Seplos-BMS battery"
---

This is how I replaced a GivEnergy battery with a Fogstar ECO 16.1 kWh (Seplos BMS 3.0) on a GivEnergy Gen 3 hybrid inverter. It has two parts: the least you need, and the DIN-rail box I actually built, which is more than most people need.

The protocol, settings and pin-outs are on the [GivEnergy LV](../../inverter/givenergy_lv.md) and [Growatt LV](../../battery/growatt_lv.md) pages. This page is about the hardware.

## The minimum

!!! warning "Communications only"
    The minimum configuration describes the communications hardware only. Appropriate DC overcurrent protection, isolation, protective earthing and battery cabling are still required.

![The minimum wiring](../../images/givenergy-lv-01.png)

| Part | Notes |
|---|---|
| [Waveshare ESP32-S3-RS485-CAN](../../hardware/waveshare_esp32_s3_rs485_can.md) | Comes in a DIN-rail case. Has RS485, CAN and screw terminals |
| USB-C supply and cable | Powers the board. A phone charger does |
| GivEnergy plug-to-lug battery cable (GIV-PL) | The one with two lugs and an RJ45 plug at the battery end. If your GivEnergy battery's cable has a plug at both ends, see [the GivEnergy cable](#the-givenergy-cable) |
| An RJ45 patch lead | With one plug cut off, it goes from the battery's inverter port to the board. The lead that came with the battery will do |

The board is about £25 from Amazon UK or about £19 from AliExpress, and it may be all you need to buy. A plug-to-lug cable, if you don't have one, is about £66. The [parts list](#parts) below has links for both.

1. Flash Battery-Emulator onto the board over USB and join it to your Wi-Fi.
2. Set the termination jumpers inside the board's case: CAN on, RS485 off.
3. Cut one plug off the patch lead. Wire the pin 4 and pin 5 cores at the cut end to the board's H and L, and put the plug that is left into the battery's inverter port. On a standard patch lead pin 4 is blue and pin 5 is white-blue, but check with a meter. Insulate the other six cores and leave them unconnected.
4. Cut the RJ45 plug off the signal lead at the battery end of the GivEnergy cable. Wire the core that was on pin 6 to the board's A+ and the core that was on pin 7 to B−. Note which core is on which pin before you cut.
5. Set the battery's BMS to its Growatt CAN protocol.
6. Choose the two protocols and the other settings on the [GivEnergy LV](../../inverter/givenergy_lv.md#settings) page.
7. Check that Battery-Emulator shows the pack's voltage, state of charge and cells before you connect the inverter.

The cable's two lugs go onto the new battery, so the power runs straight from the battery to the inverter as it did before.

Powering from USB has one consequence: if that supply goes off, the inverter loses the battery until it comes back. Powering the board from the battery itself avoids that, which is one reason for the box below.

## The over-engineered build

I wanted three things the minimum doesn't give: a DC breaker between the battery and the inverter, the board powered from the battery so it comes up and goes down with it, and everything in one sealed box.

![The finished box on the wall, with the lid closed](../../images/givenergy-lv-05.jpg){ width="500" height="450" }

![The DIN box: layout and cables](../../images/givenergy-lv-02.png)

![Inside the box, part-wired. From the left: the DC breaker, the two power terminals, the fuse holder, the DC-DC converter and the Waveshare](../../images/givenergy-lv-06.jpg){ width="700" height="513" }

![Inside the finished box on the wall, with the system running. Both halves of the GivEnergy cable come in at the bottom](../../images/givenergy-lv-11.jpg){ width="700" height="525" }

### Parts

Every part is given by its maker's number, so the list still works if a shop link goes dead.

| Part | Maker's number | What it does | Where |
|---|---|---|---|
| ESP32 board | Waveshare ESP32-S3-RS485-CAN | Runs Battery-Emulator | [Amazon UK](https://www.amazon.co.uk/dp/B0FMYL5SZX), [AliExpress](https://www.aliexpress.com/item/1005009787046655.html), [Waveshare](https://www.waveshare.com/esp32-s3-rs485-can.htm) |
| DC breaker, 2-pole, 100 A, non-polarised | Heschen HSB6C-DC D100, the 10 kA one | Isolates the inverter from the battery. The current flows both ways, so it must not be a polarised one. Heschen's own site lists a polarised 4.5 kA breaker under the same model number, so check the listing says non-polarised | [Amazon UK](https://www.amazon.co.uk/dp/B0BFKWVRBF) |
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

### The GivEnergy cable

The build needs GivEnergy's plug-to-lug battery cable (GIV-PL). It is one run of two 16 mm² cores and a signal cable inside corrugated conduit. At the inverter it has a single plug that carries the power and the RS485 together. At the battery it has two M8 lugs and an RJ45 plug. So the inverter's RS485 only comes out through this cable.

Not every GivEnergy battery is on one. Some are on a plug-to-plug cable, which has the same kind of plug at both ends and no RJ45. If yours is, buy a plug-to-lug cable. The [GivEnergy LV](../../inverter/givenergy_lv.md#inverter-side-rs485) page has more on the two kinds.

My GivEnergy battery was already on a plug-to-lug cable. I bought a second one to cut and left the first whole, so the old battery could go back as it was if the build came to a dead end. I cut the new cable in two and brought both halves into the box:

- **The plug half** goes to the inverter. Its 16 mm² cores land on the breaker. Its signal cable is one screened twisted pair, white-brown on pin 6 (A+) and brown on pin 7 (B−). Check yours with a meter from the plug's pins before you trust the colours.
- **The lug half** goes to the battery. Its 16 mm² cores land on the terminal blocks, and its lugs fit the Fogstar's M8 posts. Its signal cable isn't used: CAN goes to the battery on a separate lead.

Before cutting, measure both runs with the battery and the box in their final places, and check pins 6 and 7 from end to end with a meter. Cut where the measurement says, which may not be the middle.

### Wiring

**Power, 16 mm².** Battery + and − to the single clamp of each WAGO. A link from each WAGO to the breaker's battery side. The breaker's inverter side to the plug half. Ferrule every end, and pull-test each one. The breaker's terminals take 3.5 Nm. Go round again after ten minutes, since the strands settle.

**Supply for the board, 1.5 mm².** From the + WAGO's spare clamp to the fuse holder, from the fuse holder to the converter's +Vin, and from the − WAGO's spare clamp to −Vin. Then the converter's +Vo and −Vo to the board's VCC and GND.

**Comms.** Cutting the cable leaves the signal pair in the plug half with bare ends. Strip them and wire them straight to the board's A+ and B−. For CAN I used the RJ45 lead that came with the Fogstar and cut one plug off. The plug that is left goes into the battery's inverter port, and the pin 4 and pin 5 cores at the cut end go to H and L.

Keep the power and the signal wiring apart, and tie the signal pairs to something other than a 16 mm² core.

### Things that caught me out

- **The DC-DC converter's output face is mirrored from its input face.** On the DDR-15L, the output is +Vo on the left and the input is −Vin on the left. I had the 12 V pair reversed at first. The board stayed dark and was unharmed. Meter the pair before it goes into the board.
- **The conduit is 25 mm, not 20 mm.** It measures 20 mm inside.
- **The inverter's RS485 is on pins 6 and 7,** and in the plug half it is a single screened pair, not a Cat5.
- **The board has two power terminals, VCC and GND.** There is no ground terminal for the RS485 or CAN side.

### First power-up

With the inverter's plug out and the breaker open:

1. Check polarity with a meter from each lug to its terminal block and to the breaker, and check there is no continuity between + and −.
2. Fit the lugs to the battery with the battery off.
3. Fit the 2 A fuse and switch the battery on. Check for pack voltage across the terminal blocks and at the converter's input, and 12 V at the board, + on VCC.
4. Plug the CAN lead into the battery's inverter port. Battery-Emulator should show the pack's voltage, state of charge and all the cells.
5. Check the inverter side of the open breaker is dead.

### Switching on and off

**On:**

1. Battery off.
2. Plug in at the inverter.
3. Close the breaker.
4. Switch the battery on. Its BMS pre-charges the inverter's capacitors and then connects. The board comes up at the same moment and answers the inverter within a few seconds.

Closing the breaker onto a live battery would skip the pre-charge and draw a large inrush into the inverter's capacitors, which is why the battery goes on last.

**Off:** stop charge and discharge in the app, switch the battery off, then open the breaker.

Never open the fuse holder under load. It isn't a switch, and the breaker doesn't isolate it, because the tap is on the battery side. Switch the battery off first.

### Settings I use

| Setting | Value |
|---|---|
| Max charge current, Max discharge current | 70 A. The WAGO 2216 is rated 76 A, and the inverter runs about 3% over the discharge limit |
| Manual charge voltage limits | 56.8 V and 48.0 V |
| SoC window | 0 to 100% |
| Inverter reserve | 9% |
