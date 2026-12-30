---
title: "LilyGo T‐2CAN"
---

**MCU / flash:** ESP32-S3 (Xtensa LX7 dual-core, 240 MHz), 16 MB flash, 8 MB PSRAM. 

!!! tip "Unified firmware"
    This board can run the [Unified firmware](../setup/software/unified_firmware.md), the single binary for all ESP32-S3 boards, which takes the board's wiring from a configuration file. Configuration files for this board, one for each choice of the board-specific firmware's *Configurable port* setting: [`lilygo-t2can-mcp2515.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2515.json), [`lilygo-t2can-mcp2515_i2c-display.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2515_i2c-display.json) and [`lilygo-t2can-mcp2515_estop-bms-power.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2515_estop-bms-power.json) for the T-2CAN; [`lilygo-t2can-mcp2518fd.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2518fd.json), [`lilygo-t2can-mcp2518fd_i2c-display.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2518fd_i2c-display.json) and [`lilygo-t2can-mcp2518fd_estop-bms-power.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2518fd_estop-bms-power.json) for the T-2CAN FD.

The LilyGo T-2CAN is a dual CAN board, excellent for integrations that require separate CAN controllers. It is very easy to use this board on multi-CAN systems compared to the LilyGo T‐CAN485. The CAN interfaces are both galvanically isolated, making it safe to use with inverters such as Solax.

**There are two versions of the T-2CAN:**

- **T-2CAN** (classic): Supports 2x CAN
- **T-2CAN FD**: Supports 1x CAN and 1x CAN FD.

Since they are the same price, the T-2CAN FD is generally recommended.

!!! note "NOTE"
    This board is not natively compatible with Modbus/RS485 or CAN FD (in the case of the non-FD 2CAN), although both can be [added on](#add-ons).

![image](../images/lilygo-t-2can-02.png)

## Purchase link

The hardware can be bought via sites like AliExpress, or the official [LilyGo store](https://lilygo.cc/products/t-2can)

## Hardware info

The pin assignments below are the defaults of this board's dedicated firmware. With the [Unified firmware](../setup/software/unified_firmware.md) they can be changed, and more features added.

| GPIO | Function |
|---|---|
| 0 | BOOT button — [long-press options available](../setup/software/boot_button_functions.md) |
| 1 | Battery wake-up 1 (Configurable port = WUP1 / WUP2, default) — or [I2C display](../setup/software/i2c_display.md) SDA (I2C Display SSD1306) — or [Equipment stop](../setup/software/equipment_stop.md) input ([E-stop](../setup/software/equipment_stop.md) / [BMS Power](../setup/hardware/periodic_bms_reset.md)) — or [QNHCK2-16](../setup/hardware/shunt_qnhck2_16.md) current sensor |
| 2 | Battery wake-up 2 (WUP1 / WUP2, default) — or [I2C display](../setup/software/i2c_display.md) SCL (I2C Display SSD1306) — or [BMS Power](../setup/hardware/periodic_bms_reset.md) output ([E-stop](../setup/software/equipment_stop.md) / [BMS Power](../setup/hardware/periodic_bms_reset.md)); held across a reset/OTA reboot |
| 3 | [BMS Power](../setup/hardware/periodic_bms_reset.md) output (Configurable port = WUP1 / WUP2 or I2C Display); held across a reset/OTA reboot. On the T-2CAN FD, [DIP switch 2](#contactors) has to be on |
| 4 | [Third battery](../setup/software/battery_3x.md) contactors output — or CHAdeMO pin 4 |
| 5 | [Second battery](../setup/software/battery_2x.md) contactors output — or CHAdeMO current transducer input (ADC1_CH4) |
| 6 | Native CAN RX (CAN B) |
| 7 | Native CAN TX (CAN B) |
| 8 | On-board controller INT — [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) |
| 9 | On-board MCP2515 RST (non-FD board only); also driven by the FD/non-FD detection probe at boot |
| 10 | On-board controller CS — [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) |
| 11 | On-board controller MOSI/SDI — [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) |
| 12 | On-board controller SCK — [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) |
| 13 | On-board controller MISO/SDO — [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) |
| 14 | Inverter disconnect [contactor output](../setup/software/contactor_control_via_gpio_pins.md) — or battery wake-up 2 (Configurable port = I2C Display or [E-stop](../setup/software/equipment_stop.md) / [BMS Power](../setup/hardware/periodic_bms_reset.md)) |
| 15 | CHAdeMO pin 10 |
| 16 | CHAdeMO pin 2 |
| 17 | Negative [contactor output](../setup/software/contactor_control_via_gpio_pins.md) |
| 18 | [HIA4V1 precharge control](../setup/hardware/high_voltage_source.md#option-c-hia4v1) — or battery wake-up 1 (Configurable port = I2C Display or [E-stop](../setup/software/equipment_stop.md) / [BMS Power](../setup/hardware/periodic_bms_reset.md)) |
| 21 | Precharge [contactor output](../setup/software/contactor_control_via_gpio_pins.md) |
| 35 | [Status LED](index.md#status-led) (addressable) |
| 36 | [Equipment stop](../setup/software/equipment_stop.md) input (Configurable port = WUP1 / WUP2 or I2C Display) |
| 37 | [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) SDO — header add-on on an FD board, first FD interface on a non-FD board |
| 38 | [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) SCK — header add-on on an FD board, first FD interface on a non-FD board |
| 39 | [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) INT — header add-on on an FD board, first FD interface on a non-FD board |
| 40 | CHAdeMO lock |
| 41 | [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) CS — header add-on on an FD board, first FD interface on a non-FD board |
| 42 | [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) SDI — header add-on on an FD board, first FD interface on a non-FD board |
| 43 | RS485 TX (also the bootloader UART, so boot chatter goes out on the bus) |
| 44 | RS485 RX (also the bootloader UART) |
| 46 | SMA inverter contactor enable input |
| 47 | CHAdeMO pin 7 |
| 48 | Positive [contactor output](../setup/software/contactor_control_via_gpio_pins.md) |

!!! note "NOTE"
    The dedicated firmware binary auto-detects at boot whether the board carries an MCP2515 or an [MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md), which decides how GPIO8–13 and GPIO37–42 are used.
    The [Unified firmware](../setup/software/unified_firmware.md) needs a separate board-config file, depending on which board you have. If you use the wrong file, an error message will be shown, in such a case try the other one.

The hardware has more details on LilyGo's Github page
[github/Xinyuan-LilyGO](https://github.com/Xinyuan-LilyGO/T-2Can)

!!! note "NOTE"
    This has an included Antenna that needs to be mounted for good Wifi performance. Failure to install this will lead to connectivity issues.

    ![image](../images/lilygo-t-2can-03.png)

## Installing the software

Follow the [quickstart guide](https://github.com/dalathegreat/Battery-Emulator?tab=readme-ov-file#how-to-install-the-software-) to install the Battery-Emulator software onto the board for the initial setup.

## Over the air (OTA) software updates

When updating this board [OTA](../setup/software/ota_update.md), be sure to select the software marked for this board. The files will be marked like this, signaling that this is **T-2CAN** hardware.

## Interfaces

The board comes with 2 CAN channels. One is labelled CAN-A , and the other one is CAN-B.

![image](../images/lilygo-t-2can-04.png)

The interfaces correspond to the following options in the Battery-Emulator software

CAN-A -> **CAN MCP 2518 Add-on**
   - CANLA (CAN-LOW)
   - CANHA (CAN-HIGH)

CAN-B -> **Native CAN**
   - CANLB (CAN-LOW)
   - CANHB (CAN-HIGH)

**DGND** (protection ground)- It's the return node for the protection parts on the CANH/CANL lines at the transceiver: TVS diode arrays, varistors, and small (~100 pF) filter caps. It ties to the board's main GND through a ~120 Ω resistor (RZ1/RZ2). That's a loose but real connection, not an isolated one. Its job is to give surges and noise spikes on the bus somewhere to go before they reach the transceiver. **You normally connect nothing external to it.**

**SGND** (shield ground)- It's the terminal for the cable's shield (braid or drain wire). It connects to DGND only through a 1 nF / 2 kV capacitor (CY3/CY6) in parallel with a 1 MΩ resistor (RY1/RY2). The capacitor lets fast transients and RF noise on the shield bleed to the board. The 1 MΩ resistor lets static charge leak off slowly. Neither passes meaningful steady current. The result is that the shield is grounded for noise and ESD purposes, but there's no DC ground loop between the board and whatever is at the other end of the cable (a battery pack, chassis, or inverter).

Accidentally connecting a shield on DGND ties it almost directly to board ground. If the shield is also touching something else at the far end, you've built a ground loop. Switching noise from an inverter can then flow through the shield instead of being drained by it. **So use the SGND for the shielding on the T-2CAN side only and let the other side float.**

Example configuration, Nissan LEAF battery connected to CAN-B , and a Deye inverter connected to CAN-A

![image](../images/lilygo-t-2can-05.png)

## Add-ons

The T-2CAN has two SH-1.0mm connectors with two GPIOs each, and unpopulated solder pads for power and 21 more GPIOs. This allows you to add some modules without soldering, and even more by making connections to the solder pads underneath.

!!! note "NOTE"
    The onboard 3.3V regulator (RT9080) is only rated for 600mA output, which does not leave much spare for add-ons (the ESP32S3 requires 500mA minimum). The 5V rail has much more capacity (3A), so if you need significant amounts of current at 3.3V you will need an additional regulator or external power.

### Modbus/RS485 (solderless)

You can connect a 4-pin auto-direction 3.3V-supply TTL-RS485 module to the T-2CAN via the first SH-1.0mm connector. LilyGo sell a [pre-made SH-1.0mm to Dupont cable](https://lilygo.cc/products/dupont-cable). The modules are readily available on Aliexpress:

![](../images/lilygo-t-2can-06.png){ width="270" } 
![](../images/lilygo-t-2can-07.png){ width="270" }
![](../images/lilygo-t-2can-08.png){ width="270" }

The connections should be made like this (the colors match the LilyGo cable):

![image](../images/lilygo-t-2can-09.png)

These modules are inconsistent with their TX/RX labelling. Usually the TX pin on the module is an input, which should be connected to TX on the T-2CAN (which is an output). However on some, the TX pin on the module is an output, so should instead go to RX on the T-2CAN (and vice versa for the other pin). Choosing modules with onboard LEDs helps with debugging.
<br>If you do run into no-communication issues while everything else seems correct, switching around RX and TX will not damage anything, give it a try!

RS485 needs a 120 ohm termination resistor at each end of the bus, for best performance. This may need manually enabling on your RS485 module. For example, the blue modules have empty 'R13' pads which need a solder blob bridging them to enable the 120 ohm termination:

![](../images/lilygo-t-2can-10.png){ width="300" }

The TX/RX pins are also used by the bootloader when the ESP32 starts up, which sends a brief chunk of debugging information onto the bus at 115200. This will hopefully be ignored by attached RS485 devices - if there are problems, it may be possible to burn an efuse on the ESP32S3 to disable this.

### Configurable port

The second 'QWIIC' connector (the one with GND/3V3/IO01/IO02 on the image above) can be configured for several different functions, via the settings page:

![image](../images/lilygo-t-2can-11.jpeg)

### Expansion header

The underside of the board has pads for a 26-pin 2.54mm-pitch pin header.
![image](../images/lilygo-t-2can-18.png)

Note that the configurable port setting overrides these pin assignments - for example, if you choose WUP1/WUP2 for the configurable port, these pins will be on the top QWIIC connector, and not the underside expansion header.

You can either solder directly to the pads, or attach a 2x13P header and use Duponts.

![image](../images/lilygo-t-2can-13.png) ![image](../images/lilygo-t-2can-14.png) ![image](../images/lilygo-t-2can-15.png)

#### MCP2518 CAN FD module

An [MCP2518 CAN FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) module can be connected to the green 'FD' pins on the diagram above. This can be attached with a 2x5 Dupont connector to the top section of the pin headers (you can make up your own cable with a 2x6 Dupont at the other end for the module). This provides a third non-isolated interface capable of CAN FD (required by some batteries), in addition to the existing two isolated ones.

On the T-2CAN FD, this means you can have two CAN FD ports and one CAN (non-FD) port.

The connection labels on the pinout above should match those on the MCP2518FD module. For example, `SDI` on the pinout should connect to `SDI` on the MCP2518FD module. Most modules require both 3.3V and 5V (for the MCP2518FD chip and the transciever respectively), although some only need 5V if they have an onboard regulator. In theory a 3.3V-only module is possible (with a 3.3V transceiver) although one like this has not yet been seen.

#### LED

You can attach a WS2812B LED to the board, connecting to `IO35`, `5V` and `GND`. It may be easiest to solder this directly to the board using thin jumper wires. It is preferable to use the 5V rather than 3.3V supply as it has more spare capacity.

#### Contactors

The contactor outputs provide a 3.3V logic signal, which is insufficient to drive a contactor directly. You can drive relays via a transistor or optoisolator buffer, or use solid state relays (SSRs) which turn on fully at 3V (the voltage may sag below 3.3V).

!!! note "NOTE"
    On the T-2CAN FD, `IO3` (`BMS POWER`) reaches the expansion header only through DIP switch **2**. Turn it on and leave switch **1** off, like in this picture:<br>
    ![image](../images/lilygo-t-2can-19.png)

!!! note "NOTE"
    In the past, `BMS POWER` was `IO45` for the 2CAN FD. It has now moved back to `IO3` - if your setup uses `IO45`, you will need to move the connection when upgrading to newer software versions.

### 3D-printable parts

You can print your own cases and mounts for this board, check out the [3D‐printable parts page](../setup/hardware/list_of_3d_printable_parts.md).

### Troubleshooting 🔧

If you see `CAN_NATIVE_BUS_ERROR` / `CANMCP2515_BUS_ERROR` [events](../setup/software/events.md#can_bus_error) and have problems with CAN interfaces, supply the board with 12V instead of 5V. This stabilizes the CAN hardware significantly

### See also

- [BOOT button](../setup/software/boot_button_functions.md) for special features to enable AP, wipe wifi settings or factory reset the device
- [CAN add-on MCP2518FD](../setup/can_related/can_fd_add_on_mcp2518fd.md) for an additional CAN interface
