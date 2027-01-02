---
title: "Unified firmware"
---

# Unified firmware

The Unified firmware is one firmware binary for every board with the same chip: there is one for the ESP32-S3 and one for the original ESP32. Instead of a separate build per board, with the board's wiring compiled in, it reads the wiring from a small **board configuration file** stored on the board itself. The file describes the board's hardware abstraction layer (HAL): which IO drives which contactor, where the CAN and RS485 transceivers are, whether there is a status LED, a display, an SD card, and so on.

Because the description lives in a file rather than in the firmware:

- the same binary runs on every [compatible board](#compatible-boards) with its chip, and on any other board with that chip once someone writes a file for it;
- the wiring can be changed at runtime from the web interface, without recompiling or reflashing: upload a new file and the board reboots with it;
- alternative wirings of the same board - a display instead of the status LED, a second CAN FD add-on - are described in the file and switched on and off there, instead of being separate firmware options;
- firmware updates keep the configuration, since it is stored apart from the firmware.

## Compatible boards

These boards have ready-made configuration files in the main repository, under [`web_data/board-config`](https://github.com/dalathegreat/Battery-Emulator/tree/main/web_data/board-config).

### ESP32-S3 boards

These run the `UnifiedESP32-S3_16M` image:

| Board | Pin layout | Configuration file |
|---|---|---|
| [BECom](../../hardware/becom.md) | Default | [`becom.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/becom.json) |
| [LilyGo T-2CAN](../../hardware/lilygo_t_2can.md) (MCP2515) | Default (WUP1 / WUP2) | [`lilygo-t2can-mcp2515.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2515.json) |
| [LilyGo T-2CAN](../../hardware/lilygo_t_2can.md) (MCP2515) | Default (I2C Display) | [`lilygo-t2can-mcp2515_i2c-display.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2515_i2c-display.json) |
| [LilyGo T-2CAN](../../hardware/lilygo_t_2can.md) (MCP2515) | Default (E-Stop / BMS Power) | [`lilygo-t2can-mcp2515_estop-bms-power.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2515_estop-bms-power.json) |
| [LilyGo T-2CAN FD](../../hardware/lilygo_t_2can.md) (MCP2518FD) | Default (WUP1 / WUP2) | [`lilygo-t2can-mcp2518fd.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2518fd.json) |
| [LilyGo T-2CAN FD](../../hardware/lilygo_t_2can.md) (MCP2518FD) | Default (I2C Display) | [`lilygo-t2can-mcp2518fd_i2c-display.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2518fd_i2c-display.json) |
| [LilyGo T-2CAN FD](../../hardware/lilygo_t_2can.md) (MCP2518FD) | Default (E-Stop / BMS Power) | [`lilygo-t2can-mcp2518fd_estop-bms-power.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/lilygo-t2can-mcp2518fd_estop-bms-power.json) |
| [Waveshare ESP32-S3-RS485-CAN](../../hardware/waveshare_esp32_s3_rs485_can.md) | Default (Status LED) | [`waveshare-esp32s3-rs485-can.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/waveshare-esp32s3-rs485-can.json) |
| [Waveshare ESP32-S3-RS485-CAN](../../hardware/waveshare_esp32_s3_rs485_can.md) | Default (I2C Display) | [`waveshare-esp32s3-rs485-can_i2c-display.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/waveshare-esp32s3-rs485-can_i2c-display.json) |
| [Waveshare ESP32-S3-RS485-CAN](../../hardware/waveshare_esp32_s3_rs485_can.md) | Triple battery with two MCP2518FD CAN FD add-ons | [`waveshare-esp32s3-rs485-can_triple.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/waveshare-esp32s3-rs485-can_triple.json) |
| [Waveshare ESP32-S3-CAN-2CH](../../hardware/waveshare_esp32_s3_can_2ch.md) | Default (factory interfaces) | [`waveshare-esp32s3-can-2ch.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/waveshare-esp32s3-can-2ch.json) |

### ESP32 boards

These run the `UnifiedESP32_8M` image:

| Board | Pin layout | Configuration file |
|---|---|---|
| [Stark CMR](../../hardware/stark_cmr.md) v2 | Default (BMS Power pin 23) | [`stark-cmr.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/stark-cmr.json) |
| [Stark CMR](../../hardware/stark_cmr.md) v2 | Default (BMS Power pin 25) | [`stark-cmr_bms-power-25.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/stark-cmr_bms-power-25.json) |
| [DFRobot Edge101](../../hardware/dfrobot_edge101.md) | Default | [`dfrobot-edge101.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/dfrobot-edge101.json) |
| [3LB](../../hardware/3lb.md) v0.1 | Default | [`3lb.json`](https://github.com/dalathegreat/Battery-Emulator/blob/main/web_data/board-config/3lb.json) |

The image needs 8 MB of flash or more, which leaves out the boards with 4 MB: the Stark CMR v1, the [LilyGo T-CAN485](../../hardware/lilygo_t_can485.md) and the [ESP32 DevKit V1](../../hardware/esp32_devkit_v1.md). The [3LB](../../hardware/3lb.md)'s file is for board v0.1. On board v0.2 the CAN, CAN FD, RS485 and relay pins are different, so it needs a file of its own.

### Pin layouts and other boards

A board can have more than one file, one for each way it is wired - its pin layout. The installer and the [Hardware configuration page](#the-hardware-configuration-page) show each file by the board's name followed by the pin layout, such as *Waveshare ESP32-S3-RS485-CAN - Triple battery*. The *Default* layouts match the board's board-specific firmware, one for each choice of its IO option setting where it has one, named after that choice; see [Migrating from dedicated firmware](#migrating-from-dedicated-firmware).

!!! note "T-2CAN and T-2CAN FD"
    The T-2CAN and T-2CAN FD files describe different hardware: pick from the ones that match the CAN controller fitted to your board. With the wrong one the CAN driver fails to start, and the [Events page](events.md) reports a [CAN-MCP add-on](events.md#canmcp2515_init_failure) or [CAN-FD](events.md#canmcp2518fd_init_failure) initialization failure. Upload the other one to the board in such a case.

For any other ESP32-S3 board with 16 MB of flash, or ESP32 board with 8 MB or more, start from the file closest to it and change the pins - the [configuration file](#the-configuration-file) section below describes every option - then [flash it with the firmware](software_installation.md#flashing-over-usb-with-the-web-installer) as a custom file, or upload it to a running board.

## Installing

For each chip, the firmware comes as a complete image for flashing over USB, and one for updating a board that already runs Battery-Emulator:

| Board | Flashing over USB | Updating over the air |
|---|---|---|
| ESP32-S3, 16 MB of flash | `BE_<version>_UnifiedESP32-S3_16M.factory.bin` | `BE_<version>_UnifiedESP32-S3_16M.ota.bin` |
| ESP32, 8 MB of flash or more | `BE_<version>_UnifiedESP32_8M.factory.bin` | `BE_<version>_UnifiedESP32_8M.ota.bin` |

`_16M` and `_8M` are the flash sizes the images are built for.

### Migrating from dedicated firmware

A [compatible board](#compatible-boards) already running the dedicated Battery-Emulator firmware for it needs no USB flashing: you can install the `.ota.bin` for its chip right on top of it, through an [OTA update](ota_update.md). The board will reboot into the Unified firmware - the first start takes a few seconds longer while it prepares the storage for the configuration file - and, with no configuration file yet, comes up in [minimal mode](#minimal-mode): the main page says it is running on *Unconfigured hardware*, and the battery and inverter communication and the contactor outputs stay off until it gets one. All its settings are kept meanwhile so **plan for a short outage** as you need to do a second reboot.

To resume normal operation, the board needs the file from the [Compatible boards](#compatible-boards) table above whose pin layout starts with *Default*. It describes the board the way the dedicated firmware does - the same pins, CAN controllers and interfaces - so the board works as before, with the settings it already had. Where your board has more than one such file, look for:

- **On a LilyGo T-2CAN, its version**: the *T-2CAN* files for the classic board with its MCP2515, the *T-2CAN FD* files for the one with the MCP2518FD.
- **Where the dedicated firmware has an IO option setting, the choice it is set to**, on its Settings page. [Look it up before updating](#compatible-boards), as the Unified firmware no longer shows it:

| Board | Setting in the dedicated firmware | Choice | Pin layout |
|---|---|---|---|
| LilyGo T-2CAN, T-2CAN FD | *Configurable port* | WUP1 / WUP2 | *Default (WUP1 / WUP2)* |
| LilyGo T-2CAN, T-2CAN FD | *Configurable port* | I2C Display (SSD1306) | *Default (I2C Display)* |
| LilyGo T-2CAN, T-2CAN FD | *Configurable port* | E-Stop / BMS Power | *Default (E-Stop / BMS Power)* |
| Waveshare ESP32-S3-RS485-CAN | *GPIO 1/2 function* | Status LED (GPIO2) | *Default (Status LED)* |
| Waveshare ESP32-S3-RS485-CAN | *GPIO 1/2 function* | I2C Display SSD1306 (GPIO1=SDA, GPIO2=SCL) | *Default (I2C Display)* |
| Stark CMR v2 | *BMS Power pin* | Pin 23 (BMS POWER) | *Default (BMS Power pin 23)* |
| Stark CMR v2 | *BMS Power pin* | Pin 25 (PRECHARGE) | *Default (BMS Power pin 25)* |

Steps to do:

1. **Download the config file** you chose.
2. **Update over the air** with the Unified image, and wait for the board to come back in minimal mode.
3. **Upload the file**: press **Hardware configuration** on the main page, choose the file under **Upload a configuration** and press **Upload and reboot**.

The board reboots, the main page names it instead of *Unconfigured hardware*, and it resumes working with its settings. If the [Events page](events.md) then reports a [CAN-MCP add-on](events.md#canmcp2515_init_failure) or [CAN-FD](events.md#canmcp2518fd_init_failure) initialization failure on a T-2CAN, the file is for the other version: upload that one instead.

!!! warning "Safety first"
    It’s recommended to pause battery and open your safety DC switch between the battery and the inverter, while you do the steps above. While in minimal mode Battery Emulator can’t communicate with either battery or inverter, as it has no ports set up. On a Stark CMR this also switches off the BMS Power output, which the dedicated firmware keeps on.

Where the dedicated firmware let two functions share a pin, as long as only one of them was used, the file enables one and keeps the other as a disabled port:

| Board | Enabled | Disabled, on the same pins |
|---|---|---|
| LilyGo T-2CAN, T-2CAN FD | Whatever the layout puts on IO1: battery wake-up, the display or the equipment stop | Current sensor input |
| LilyGo T-2CAN, T-2CAN FD: *Default (I2C Display)* and *Default (E-Stop / BMS Power)* | Battery wake-up, moved to the bottom header | HIA4V1 precharge control |
| LilyGo T-2CAN, T-2CAN FD | Second and third battery contactors | CHAdeMO |
| BECom, Waveshare ESP32-S3-RS485-CAN | Primary battery contactors | HIA4V1 precharge control |
| Waveshare ESP32-S3-RS485-CAN | Second battery contactors, SMA inverter contactor enable | Battery wake-up |
| Waveshare ESP32-S3-RS485-CAN: *Default (I2C Display)* | The display | Current sensor input |
| Stark CMR | Equipment stop | SMA inverter contactor enable |
| Stark CMR | Second battery contactors, and the output on IO25: precharge or BMS power | HIA4V1 precharge control |
| Stark CMR | Positive contactor, and the output on IO25: precharge or BMS power | Battery wake-up |
| Stark CMR | Second battery contactors | Precharge DAC of the Chargebyte CCS battery |

If you used the other one, enable and disable the matching ports before uploading the file: the notes in the file say which ports share pins. Two things differ on purpose:

- The BECom's BMS power output is driven inverted, as its hardware needs; the dedicated firmware does not invert it.
- The T-2CAN's GRB LED modes have no counterpart: set the status LED's `color_order` to `grb` instead, and choose the LED mode again.

A board that already runs the Unified firmware is updated over the air the same way, and keeps its configuration file as well.

## The configuration file

A configuration file is a JSON document. Each shipped file names the JSON schema it follows in its `$schema` key, so editors such as VS Code offer completion and point out typos while you edit.

```json
{
  "$schema": "https://raw.githubusercontent.com/dalathegreat/Battery-Emulator/main/web_data/board-config/board-config-schema-1.json",
  "config_version": 1,
  "board": {
    "name": "My ESP32-S3 board",
    "pin_layout": "Breadboard test",
    "mcu": "esp32s3",
    "flash_mb": 16
  },
  "ports": [
    {
      "type": "statusled",
      "name": "Status LED",
      "enabled": true,
      "gpio": {
        "pin": 38
      }
    }
  ]
}
```

| Key | Required | Description |
|---|---|---|
| `$schema` | no | Where editors find the schema. Ignored by the firmware. |
| `config_version` | yes | Always `1`, the version of the format the file is written in. |
| `board` | yes | Describes the board, see below. |
| `strict` | no | `true` turns every validation warning into an error. Default `false`, because several shipping boards drive strapping pins and would otherwise refuse to start. |
| `ports` | yes | Everything the board has, see [Ports](#ports). At least one entry. |

The `board` object:

| Key | Required | Description |
|---|---|---|
| `name` | yes | Shown in the web interface and in the boot log. Up to 48 characters. |
| `pin_layout` | no | Which wiring of the board the file describes, for example `Triple battery`. Files matching a board-specific firmware read `Default`, followed by the name of its IO option in brackets where it has one, as in `Default (WUP1 / WUP2)`. Shown after the name, as in *Waveshare ESP32-S3-RS485-CAN - Triple battery*, so that files for the same board can be told apart. Up to 64 characters. |
| `mcu` | yes | The chip the file is written for: `esp32s3` or `esp32`. A file for another chip is refused. |
| `flash_mb` | no | The board's flash size in MB: 4, 8, 16 or 32, as shown on the [Hardware configuration page](#the-hardware-configuration-page). The web installer offers the file only with the Unified images for its chip that fit into that much flash, such as `UnifiedESP32_8M` for 8 and 16, and a file without it with every size. A board with less flash refuses the file, one with more takes it. |
| `revision` | no | Free text hardware revision or variant, for example `v2` or `MCP2518FD`. Up to 32 characters. |
| `notes` | no | Free text, shown on the Hardware configuration page. Up to 240 characters. |

### Ports

`ports` is a list, because the same type of port may appear several times to describe alternative wirings of the same board (see [Enabled and disabled ports](#enabled-and-disabled-ports)). Every port has these keys:

| Key | Required | Description |
|---|---|---|
| `type` | yes | What the port is; one of the types in the [port reference](#port-reference). |
| `name` | no | Free text shown in the web interface. Defaults to the type. |
| `enabled` | yes | Whether the board uses this port. |
| `notes` | no | Free text, up to 240 characters. JSON has no comments, so this is where remarks go. |
| `gpio` | depends on type | The pins, as `"role": IO number`. The ESP32-S3 has IO0-21 and IO26-48, the ESP32 IO0-19, 21-23, 25-27 and 32-39, of which IO34-39 can only be inputs. |

Plus the options of each type, listed in the [port reference](#port-reference).

## Port reference

Every port type, with its pins - written as `gpio.<role>` below - and its options. `pull` and `active_low` are explained under [Inputs and outputs](#inputs-and-outputs), and the bus ids under [Buses](#buses).

Each type ends with an example to paste into the `ports` list, with every key and the options at their defaults. A few options default to detecting or choosing something rather than to a value - the SPI controller, the CAN controllers' frequency and the display address - so their examples leave them out, with a note on how to add them. The display and DAC examples sit on the bus of the [`i2c`](#i2c) example, `i2c_1`, and the CAN controller examples on that of the [`spi`](#spi) example, `spi_1`. The SD card cannot share a bus with CAN controllers, so its example brings an `spi` port of its own, `spi_2`.

!!! note "Pin numbers"
    The pin numbers in the examples are only examples, for an ESP32-S3 - some do not exist on the ESP32 - and examples of different types may use the same pins. Adjust them to the wiring of your board, and delete the optional pins it does not have. The configuration files of the [compatible boards](#compatible-boards) show the pins each of those boards uses.

### `statusled`

Addressable RGB [status LED](../../hardware/index.md#status-led) (WS2812 and compatible).

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | LED data pin. |
| `led_count` | 1-8 | 1 | Number of LEDs chained on the pin. The first one is the status LED. |
| `max_brightness` | 1-255 | 40 | Brightness ceiling. |
| `color_order` | `rgb`, `grb` | `rgb` | `grb` swaps red and green, for LEDs such as the WS2812D-F5 fitted to some LilyGo T-2CAN boards, which otherwise show red when all is well. |

```json
{
  "type": "statusled",
  "name": "Status LED",
  "enabled": true,
  "led_count": 1,
  "max_brightness": 40,
  "color_order": "rgb",
  "gpio": {
    "pin": 38
  }
}
```

### `e_stop`

[Equipment stop](equipment_stop.md) button input. Whether the switch is latching or momentary stays a setting in the web interface.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | Button input. |
| `pull` | `up`, `down`, `none` | `none` | See [Inputs and outputs](#inputs-and-outputs). The board-specific builds rely on an external pull-down resistor. |
| `active_low` | `true`, `false` | `true` | Which level means stop: low for `true`, high for `false`. |

Both options follow from how the normally closed switch is wired:

| Switch between the pin and | `pull` | `active_low` |
|---|---|---|
| 3.3 V, as on the [Equipment stop](equipment_stop.md#external-pull-resistors-for-equipment-stop-button) page | `none` with the external resistors, `down` without them | `true` |
| GND | `none` with an external pull-up resistor, `up` without one | `false` |

Wired and set this way, a latching switch also stops the system when its wire breaks.

!!! warning "Try the button after changing these options"
    With any other combination the button may do nothing, or work in reverse, so that pressing it resumes operation instead of stopping it.

```json
{
  "type": "e_stop",
  "name": "Equipment stop",
  "enabled": true,
  "pull": "none",
  "active_low": true,
  "gpio": {
    "pin": 40
  }
}
```

### `contactor_control`

[Contactor control](contactor_control_via_gpio_pins.md) outputs for the (primary) battery.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.positive` | IO | required | Positive contactor. |
| `gpio.negative` | IO | required | Negative contactor. |
| `gpio.precharge` | IO | required | Precharge contactor. |
| `active_low` | `true`, `false`, or a list of `positive`, `negative`, `precharge` | `false` | See [Inputs and outputs](#inputs-and-outputs). |

```json
{
  "type": "contactor_control",
  "name": "Primary battery contactors",
  "enabled": true,
  "active_low": false,
  "gpio": {
    "positive": 15,
    "negative": 16,
    "precharge": 17
  }
}
```

### `contactor_second_battery`

Contactor output for the [second battery](battery_2x.md).

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | Contactor output. |
| `active_low` | `true`, `false` | `false` | See [Inputs and outputs](#inputs-and-outputs). |

```json
{
  "type": "contactor_second_battery",
  "name": "Second battery contactors",
  "enabled": true,
  "active_low": false,
  "gpio": {
    "pin": 18
  }
}
```

### `contactor_third_battery`

Contactor output for the [third battery](battery_3x.md).

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | Contactor output. |
| `active_low` | `true`, `false` | `false` | See [Inputs and outputs](#inputs-and-outputs). |

```json
{
  "type": "contactor_third_battery",
  "name": "Third battery contactors",
  "enabled": true,
  "active_low": false,
  "gpio": {
    "pin": 21
  }
}
```

### `bms_power`

Switches the 12 V supply of the battery's BMS/IGN, for the [periodic BMS reset](../hardware/periodic_bms_reset.md).

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | BMS power output. |
| `active_low` | `true`, `false` | `false` | `true` when driving the pin high removes power from the BMS. See the note below. |
| `always_on` | `true`, `false` | `false` | Switch BMS power on at boot even when neither BMS power reset is enabled in the web UI, for boards where the BMS has no power while the pin is undriven. An enabled reset still cuts it. Useful when you'd still feed the BMS power through this, but don't want to allow [periodic BMS reset](../hardware/periodic_bms_reset.md). |
| `reset_hold` | `true`, `false` | `false` | Holds the pin at its level across a firmware restart or OTA update, so the BMS supply does not drop while the board reboots. Needs one of IO0-21 on the ESP32-S3, and one of IO0, 2, 4, 12-15, 25-27, 32 or 33 on the ESP32. |

```json
{
  "type": "bms_power",
  "name": "BMS power",
  "enabled": true,
  "active_low": false,
  "reset_hold": false,
  "gpio": {
    "pin": 14
  }
}
```

!!! note "Which way round `active_low` goes"
    It goes by the BMS supply, not by the input of the relay in between. An active-low relay module needs `true` when it feeds the BMS through its NO contact, and `false` through its NC contact.

    The pin is only driven while **Periodic BMS Power reset** or **Allow remote BMS Power reset** is enabled, or with `always_on`. Otherwise the wiring alone decides whether the BMS has power. If the BMS has power like that, and loses it once one of these is enabled, `active_low` is the wrong way round.

### `nativecan`

The chip's own CAN controller, with an external transceiver.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.tx` | IO | required | To the transceiver's TX input. |
| `gpio.rx` | IO | required | From the transceiver's RX output. |
| `gpio.se` | IO | optional | Transceiver silent/standby control, driven low for normal operation. |
| `active_low` | `true`, `false`, or `["se"]` | `false` | Drives `se` high instead, see [Inputs and outputs](#inputs-and-outputs). |

```json
{
  "type": "nativecan",
  "name": "CAN",
  "enabled": true,
  "active_low": false,
  "gpio": {
    "tx": 4,
    "rx": 5,
    "se": 6
  }
}
```

### `spi`

An SPI bus, shared by the [`mcp2515`](#mcp2515), [`mcp2518fd`](#mcp2518fd) and [`sdcard`](#sdcard) ports that name it. See [Buses](#buses) for what may share one.

| Key | Values | Default | Description |
|---|---|---|---|
| `id` | text | required | The name devices give in `bus`. |
| `gpio.sck` | IO | required | Clock. |
| `gpio.mosi` | IO | required | Data from the board's chip to the devices (SDI on the MCP2518FD). |
| `gpio.miso` | IO | required | Data from the devices to the board's chip (SDO on the MCP2518FD). |
| `spi_bus` | `fspi`, `hspi` on the ESP32-S3; `hspi`, `vspi` on the ESP32 | whichever is free | Which of the two SPI controllers runs the bus. |

```json
{
  "type": "spi",
  "id": "spi_1",
  "name": "SPI (CAN add-ons)",
  "enabled": true,
  "gpio": {
    "sck": 12,
    "mosi": 11,
    "miso": 13
  }
}
```

`spi_bus` is left out, so the bus gets whichever SPI controller is free. To choose one, add for example `"spi_bus": "hspi"`.

### `mcp2515`

MCP2515 CAN controller (or a compatible one, such as the XL2515) on an SPI bus.

| Key | Values | Default | Description |
|---|---|---|---|
| `bus` | bus id | required | The `spi` port it sits on. |
| `gpio.cs` | IO | required | Chip select. |
| `gpio.int` | IO | required | Interrupt. |
| `gpio.rst` | IO | optional | Reset. |
| `freq_hz` | 8000000, 16000000, 20000000 | detected | The controller's crystal frequency, in Hz. |

```json
{
  "type": "mcp2515",
  "name": "CAN add-on",
  "enabled": true,
  "bus": "spi_1",
  "gpio": {
    "cs": 10,
    "int": 9,
    "rst": 8
  }
}
```

`freq_hz` is left out, so the crystal frequency is detected. To set it, add for example `"freq_hz": 16000000`.

### `mcp2518fd`

MCP2517FD or MCP2518FD CAN FD controller on an SPI bus. Up to two, as interface 1 and 2.

| Key | Values | Default | Description |
|---|---|---|---|
| `interface` | 1, 2 | 1 | Which of the firmware's two CAN FD interfaces it is. See the note below. |
| `bus` | bus id | required | The `spi` port it sits on, which both interfaces and an MCP2515 may share. |
| `gpio.cs` | IO | required | Chip select. |
| `gpio.int` | IO | required | Interrupt. |
| `freq_hz` | 4000000, 20000000, 40000000 | detected | The controller's crystal or oscillator frequency, in Hz. |
| `clkodiv` | 0-3 | 3 | Divider of the controller's clock output pin: 0 = 1, 1 = 2, 2 = 4, 3 = 10. |

```json
{
  "type": "mcp2518fd",
  "name": "CAN FD add-on",
  "enabled": true,
  "interface": 1,
  "bus": "spi_1",
  "clkodiv": 3,
  "gpio": {
    "cs": 41,
    "int": 42
  }
}
```

`freq_hz` is left out, so the frequency is detected. To set it, add for example `"freq_hz": 40000000`.

!!! note "The interface key"

    The firmware has two CAN FD interfaces for these controllers, each with a driver of its own. The interface settings of the batteries, the inverter, the charger and the shunt list them by the names of their ports, but store which interface was picked, not the port. `interface` says which of the two a controller is: which SPI lines a chip is wired to, and both controllers may sit on one bus - the BECom's do, told apart by their chip selects. A board with a single controller can leave it out, as interface 1. The MCP2515 has a single driver, and so a single interface, which is why `mcp2515` has no such key.

### `rs485`

RS485 transceiver, for Modbus and RS485 batteries and inverters.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.tx` | IO | required | To the transceiver's driver input. |
| `gpio.rx` | IO | required | From the transceiver's receiver output. |
| `gpio.de_re` | IO | optional | Direction pin of half-duplex transceivers with DE and /RE tied together. |
| `gpio.en` | IO | optional | Transceiver enable, where separate from the direction pin. Driven high. |
| `gpio.se` | IO | optional | Transceiver slope/standby control. Driven high. |
| `gpio.pin_5v_en` | IO | optional | Enables a 5 V supply the transceiver depends on. Driven high. |
| `de_active_high` | `true`, `false` | `true` | Whether driving `de_re` high transmits. |
| `active_low` | `true`, `false`, or a list of `en`, `se`, `pin_5v_en` | `false` | Drives those pins low instead, see [Inputs and outputs](#inputs-and-outputs). `de_re` keeps `de_active_high`. |

```json
{
  "type": "rs485",
  "name": "RS485",
  "enabled": true,
  "de_active_high": true,
  "active_low": false,
  "gpio": {
    "tx": 47,
    "rx": 48,
    "de_re": 39,
    "en": 6,
    "se": 8,
    "pin_5v_en": 21
  }
}
```

### `longpress_reset`

The button for the [long-press functions](boot_button_functions.md), usually the BOOT button on IO0. Without this port, the firmware uses IO0 - unless another enabled port uses IO0.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | Button input; the button pulls it low. |
| `pull` | `up`, `down`, `none` | `up` | See [Inputs and outputs](#inputs-and-outputs). |

```json
{
  "type": "longpress_reset",
  "name": "Start AP/Wipe Net/Reset button",
  "enabled": true,
  "pull": "up",
  "gpio": {
    "pin": 0
  }
}
```

### `battery_wakeup`

Wake-up outputs for the batteries whose BMS has to be woken by a signal.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.wup1` | IO | required | First wake-up output. |
| `gpio.wup2` | IO | optional | Second wake-up output. |

```json
{
  "type": "battery_wakeup",
  "name": "Battery wake-up",
  "enabled": true,
  "gpio": {
    "wup1": 1,
    "wup2": 2
  }
}
```

### `current_sensor_adc`

Analog input for a current sensor, such as the [QNHCK2-16](../hardware/shunt_qnhck2_16.md) clamp. The QNHCK2-16 is only offered in the web interface when this port is enabled.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO1-10 on the ESP32-S3, IO32-39 on the ESP32 | required | Sensor output. |

```json
{
  "type": "current_sensor_adc",
  "name": "Current sensor input",
  "enabled": true,
  "gpio": {
    "pin": 7
  }
}
```

### `precharge_control`

Automatic precharge with a HIA4V1 module, plus an inverter disconnect contactor. It usually uses the same pins as [`contactor_control`](#contactor_control), so only one of the two can be enabled.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.hia4v1` | IO | required | HIA4V1 precharge module control. |
| `gpio.inverter_disconnect` | IO | required | Inverter disconnect contactor. |

```json
{
  "type": "precharge_control",
  "name": "HIA4V1 precharge control",
  "enabled": true,
  "gpio": {
    "hia4v1": 17,
    "inverter_disconnect": 15
  }
}
```

### `sma_enable`

The contactor enable signal from an [SMA](../../inverter/sma.md) inverter.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | Enable input from the inverter. |
| `gpio.led` | IO | optional | LED showing the enable state. |
| `pull` | `up`, `down`, `none` | `none` | See [Inputs and outputs](#inputs-and-outputs). |
| `active_low` | `true`, `false` | `false` | `true` when the inverter allows the contactors to close by pulling the input low, for example through an inverting optocoupler. |

```json
{
  "type": "sma_enable",
  "name": "SMA inverter contactor enable",
  "enabled": true,
  "pull": "none",
  "active_low": false,
  "gpio": {
    "pin": 40,
    "led": 39
  }
}
```

### `inverter_off_grid`

The off grid signal of an inverter with a full backup function, such as the 12 V the Fronius GEN24 puts on `IO 0` to lock out its grid contactors, through an optocoupler. Raises the `INVERTER_OFF_GRID` event, and lets **Keep battery available when inverter goes off grid** on the Settings page hold back what would take the battery away from the house while the inverter is off grid - BMS resets and restarts not started on the web page, the BYD Atto 3 balancing cycle, an MQTT discharge limit - and raise a missing inverter as a warning instead of an error. The setting is only shown with this port. See [Inverter off grid](inverter_offgrid.md).

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | From the output side of the optocoupler. |
| `pull` | `up`, `down`, `none` | `down` | See [Inputs and outputs](#inputs-and-outputs). Holds the input low while the optocoupler, between 3.3 V and the input, is off. `up` for an optocoupler or relay contact that pulls the input to GND. |
| `active_low` | `true`, `false` | `false` | `false` when the input reads high while the inverter is off grid, as with the optocoupler wired between 3.3 V and the input. `true` when it reads low instead, as with one pulling the input to GND. |
| `return_delay` | 0-300 | `0` | Seconds the input has to read on grid before the inverter counts as back on grid, when longer than the usual second. For a signal that comes back before the inverter reconnects, such as the grid's own voltage: see [Sensing the grid instead](inverter_offgrid.md#sensing-the-grid-instead). Going off grid is not delayed. |

```json
{
  "type": "inverter_off_grid",
  "name": "Inverter off grid",
  "enabled": true,
  "pull": "down",
  "active_low": false,
  "gpio": {
    "pin": 38
  }
}
```

### `i2c`

An I2C bus, shared by the [`display_ssd1306`](#display_ssd1306) and [`precharge_dac`](#precharge_dac) ports that name it. See [Buses](#buses).

| Key | Values | Default | Description |
|---|---|---|---|
| `id` | text | required | The name devices give in `bus`. |
| `gpio.sda` | IO | required | Data line. |
| `gpio.scl` | IO | required | Clock line. |
| `freq_hz` | 1000-800000 | 400000 | Bus clock in Hz, for every device on the bus. Lower it for long wires, or for a bus that relies on the chip's internal pull-up resistors, which are weak (about 45 kΩ). Above 400 kHz a warning is shown: the display and the DAC are not specified for more. |

```json
{
  "type": "i2c",
  "id": "i2c_1",
  "name": "I2C (IO1/2)",
  "enabled": true,
  "freq_hz": 400000,
  "gpio": {
    "sda": 1,
    "scl": 2
  }
}
```

### `display_ssd1306`

SSD1306 or SSD1309 OLED display, 128×64, on an I2C bus. See [SSD1306 Display](i2c_display.md) for the screens and how to connect one.

| Key | Values | Default | Description |
|---|---|---|---|
| `bus` | bus id | required | The `i2c` port it sits on. |
| `address` | 0x08-0x77 | looks at 0x3C, then 0x3D | I2C address, as a number or as a string such as `"0x3C"`, since JSON has no hexadecimal numbers. |
| `rotate_180` | `true`, `false` | `false` | Turns the picture upside down, for a display mounted that way. |

```json
{
  "type": "display_ssd1306",
  "name": "SSD1306-compatible I2C display",
  "enabled": true,
  "bus": "i2c_1",
  "rotate_180": false
}
```

`address` is left out, so the display is looked for at 0x3C, then at 0x3D. To set it, add for example `"address": "0x3D"`.

### `precharge_dac`

The MCP4725 digital-to-analog converter that sets the vehicle-side precharge voltage for the [Chargebyte CCS](../../battery/wip/ccs_bidirectional_charging.md) battery. Without this port, that battery runs with the precharge voltage uncontrolled.

| Key | Values | Default | Description |
|---|---|---|---|
| `bus` | bus id | required | The `i2c` port it sits on, which it may share with the display. |
| `address` | 0x08-0x77 | 0x61 | I2C address, as a number or a string such as `"0x60"`, set by the DAC's A0 pin. |

```json
{
  "type": "precharge_dac",
  "name": "Precharge DAC (Chargebyte CCS)",
  "enabled": true,
  "bus": "i2c_1",
  "address": "0x61"
}
```

### `chademo`

Connector signals for the [CHAdeMO](../../battery/wip/chademo_vehicle.md) battery.

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin2` | IO | required | CHAdeMO pin 2. |
| `gpio.pin4` | IO | required | CHAdeMO pin 4. |
| `gpio.pin7` | IO | required | CHAdeMO pin 7. |
| `gpio.pin10` | IO | required | CHAdeMO pin 10. |
| `gpio.lock` | IO | required | Connector lock. |
| `gpio.ct` | IO1-10 on the ESP32-S3, IO32-39 on the ESP32 | optional | Current transformer, an analog input. |

```json
{
  "type": "chademo",
  "name": "CHAdeMO connector",
  "enabled": true,
  "gpio": {
    "pin2": 16,
    "pin4": 4,
    "pin7": 47,
    "pin10": 15,
    "lock": 40,
    "ct": 5
  }
}
```

### `sdcard`

SD card on an SPI bus, for the SD card logging options. The bus may carry no CAN controllers.

| Key | Values | Default | Description |
|---|---|---|---|
| `bus` | bus id | required | The `spi` port it sits on. |
| `gpio.cs` | IO | required | Chip select. |

```json
{
  "type": "spi",
  "id": "spi_2",
  "name": "SPI (SD card)",
  "enabled": true,
  "gpio": {
    "sck": 39,
    "mosi": 40,
    "miso": 47
  }
},
{
  "type": "sdcard",
  "name": "SD card",
  "enabled": true,
  "bus": "spi_2",
  "gpio": {
    "cs": 48
  }
}
```

The first entry is the card's own bus, `spi_2`: the card cannot share `spi_1` with the CAN controllers.

### `powersupply_ac_ok`

The "AC OK" alarm output of a power supply with UPS function. Raises a warning when mains fails, and shows on the main page. With [`powersupply_bat_low`](#powersupply_bat_low) as well, charging and discharging only pause on a low backup battery while mains is missing. See [Power supply monitoring](power_supply_monitoring.md#when-it-pauses).

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | From the supply's AC OK output. |
| `pull` | `up`, `down`, `none` | `up` | See [Inputs and outputs](#inputs-and-outputs). The supply's open collector or relay contact pulls the input low. |
| `active_low` | `true`, `false` | `true` | `true` when the supply signals AC OK by pulling the input low, as the Mean Well DRC series does. `false` for a supply that pulls it low on a mains failure instead. |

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
}
```

### `powersupply_bat_low`

The "Bat. Low" alarm output of a power supply with UPS function. Raises a warning when the backup battery runs low, shows on the main page, and lets charging and discharging pause before the backup battery gives out: the Settings page offers **Pause operation when power supply battery is low** only with this port. Without [`powersupply_ac_ok`](#powersupply_ac_ok), the pause follows the backup battery alone, with or without mains. See [Power supply monitoring](power_supply_monitoring.md#when-it-pauses).

| Key | Values | Default | Description |
|---|---|---|---|
| `gpio.pin` | IO | required | From the supply's Bat. Low output. |
| `pull` | `up`, `down`, `none` | `up` | See [Inputs and outputs](#inputs-and-outputs). The supply's open collector or relay contact pulls the input low. |
| `active_low` | `true`, `false` | `true` | `true` when the supply signals a low battery by pulling the input low, as the Mean Well DRC series does. `false` for a supply that holds it low while the battery is OK instead. |

```json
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

## Working with ports

### Enabled and disabled ports

A disabled port is still checked, but its pins are not claimed, so it may use the same pins as an enabled port. This is how one file describes several wirings: the T-2CAN files, for example, carry both an I2C port for a display and a battery wake-up port on IO1 and IO2, and you enable the one you have wired. At most one port of each type may be enabled - except `mcp2518fd`, which may be enabled once per `interface`, and the bus ports, which need a different `id` each. No enabled port of a type simply means the board does not have that feature.

`enabled` describes what the board has, not what your installation uses. Whether a second battery is connected, which kind of switch is wired to the equipment stop, and which inverter protocol runs all stay settings in the web interface.

### Port names

For the ports that carry a communication interface - `nativecan`, `mcp2515`, `mcp2518fd` and `rs485` - the `name` is also what the battery, inverter, shunt and charger interface selectors on the Settings page show. A file naming its ports `CAN`, `CAN FD 1`, `CAN FD 2` and `RS485` offers exactly those four interfaces, and an interface with no port behind it never appears.

### Inputs and outputs

Two options appear on several ports:

- **`pull`** on an input: which of the chip's own pull resistors to switch on, `up`, `down` or `none` - for a board that fits its own resistor. The default is what Battery-Emulator always did on that input. The ESP32 has no pull resistors on IO34-39: an input there needs a resistor on the board, and `none`.
- **`active_low`** on an input: which level is the signal the port is for, low for `true` and high for `false`. On [`sma_enable`](#sma_enable) that signal is the permission to close the contactors, on [`e_stop`](#e_stop) it is the stop.
- **`active_low`** on an output: the board's hardware inverts the output - a transistor stage, an optocoupler, a relay module with active-low inputs - so the firmware drives it the other way round. `true` flips all the outputs of the port, a list such as `["en"]` only the pins it names. Contactors running the PWM economizer get the signal inverted in hardware, so the duty cycle still means the same. This describes the board, and is separate from the NC contactor setting in the web interface, which describes the contactors. On the inputs that have it - [`sma_enable`](#sma_enable), [`powersupply_ac_ok`](#powersupply_ac_ok) and [`powersupply_bat_low`](#powersupply_bat_low) - it says that the equipment signals by pulling the input low, see each of them.

### Buses

SPI and I2C devices sit on a **bus port**. An [`spi`](#spi) port gives a bus its clock and data pins, an [`i2c`](#i2c) port its SDA and SCL pins, and each has an `id`. A device port names the bus it sits on by that id in `bus`, and lists only its own pins:

```json
{
  "type": "spi",
  "id": "spi_can",
  "name": "SPI (CAN FD)",
  "enabled": true,
  "gpio": {
    "sck": 12,
    "mosi": 11,
    "miso": 13
  }
},
{
  "type": "mcp2518fd",
  "name": "CAN FD Battery 1",
  "enabled": true,
  "interface": 1,
  "bus": "spi_can",
  "gpio": {
    "cs": 14,
    "int": 10
  }
},
{
  "type": "mcp2518fd",
  "name": "CAN FD Battery 2",
  "enabled": true,
  "interface": 2,
  "bus": "spi_can",
  "gpio": {
    "cs": 21,
    "int": 9
  }
}
```

- An `id` is made of letters, digits, `_` and `-`, up to 32 characters. It must be unique among the enabled ports, but disabled alternatives may share one, so the devices follow whichever wiring of the bus is enabled.
- Enable a bus port together with the devices on it.
- There are two SPI and two I2C controllers for them, so at most two enabled `spi` ports and two enabled `i2c` ports.
- The firmware claims a bus's pins once for all the devices on it, and sets every SPI chip select high at boot, so no device takes another one's traffic for its own.
- **What may share an SPI bus** depends on the drivers. The CAN controllers' driver takes its bus over completely, so a bus with an `mcp2515` or `mcp2518fd` on it carries CAN controllers only: one MCP2515 and both MCP2518FD interfaces at most. The SD card needs a bus without CAN controllers.
- Devices can only share a bus they are wired to: a chip with its own clock and data traces, like the T-2CAN's onboard CAN controller next to its add-on header, needs a bus port of its own.

## Validation

The firmware checks the file when it is uploaded and at every boot. Its findings are shown on the [Hardware configuration page](#the-hardware-configuration-page) and in the boot log, with the port and the pin concerned:

- an **error** rejects that port: it reads as invalid and nothing of it is applied. The rest of the file still loads, so one wrong port does not put the board into minimal mode;
- a **warning** is shown, and the port is used anyway. `"strict": true` turns warnings into errors.

A port that leaves out a pin its type requires - one marked required in the [port reference](#port-reference) - is rejected with an error such as `wup1 is required`.

Problems with the file as a whole - broken JSON, a wrong `config_version` or `mcu`, or a `flash_mb` above what the board has - put the board into [minimal mode](#minimal-mode) when they turn up at boot.

An upload with an error, in a port or in the file as a whole, is refused: nothing is written and the active file stays in place.

### ESP32-S3 pin rules

Some rules depend on whether the firmware drives a pin or reads a pin that something else drives, because the chip samples its strapping pins at reset, before the firmware runs. Receive lines - `rx`, `miso` - count as driven by something else.

| Pins | Rule | Finding |
|---|---|---|
| 22-25 | Do not exist on the ESP32-S3 | error |
| 26-32 | Used by the flash memory | error |
| 19, 20 | The USB port's data lines. USB is [switched off](#using-the-usb-pins-io19-and-io20) while an active port uses either | warning |
| 20 as an output | [Held high by USB](#using-the-usb-pins-io19-and-io20) from reset until the firmware starts | warning |
| A pin used by two enabled ports | Conflict | error |
| 0 as an input, other than `longpress_reset` | Held low at reset, it starts the bootloader, so the board would not boot | error |
| 0 as an output | A status LED here is fine. A file without `longpress_reset` then has no long-press button | none |
| `reset_hold` on a pin above IO21 | Cannot hold its level, so the hold is dropped and the port used | warning |
| `chademo.ct`, `current_sensor_adc.pin` outside IO1-10 | Only the first ADC works while Wi-Fi is on | error |
| 45, 46 as an output | Strapping pins: flash voltage and boot mode | warning |
| 45, 46 as an input driven by external equipment | A level held at reset changes how the chip boots | warning |
| 3 as an input driven by external equipment | Strapping pin for the JTAG source | warning |
| 43, 44 | Serial port 0: the bootloader prints on it after a reset | warning |
| 33-37 | Usable only because the Unified firmware leaves PSRAM unused | none |

Strapping pin misuse warns rather than refuses, because shipping hardware does it: the BECom drives its precharge contactor from IO45, which works because of how its module is set up, but the firmware cannot check that. IO0 is the exception, because a board that cannot leave the bootloader cannot be recovered through the web interface.

#### Using the USB pins, IO19 and IO20

IO19 (D-) and IO20 (D+) are the ESP32-S3's USB port. They can be used like other pins, but [not together with USB](https://docs.espressif.com/projects/esp-idf/en/stable/esp32s3/api-reference/peripherals/gpio.html): when an active port uses either of them, the firmware switches the USB port off at boot, both lines at once. As long as such a configuration is loaded:

- the board does not show up on a computer, and [logging via USB serial](webserver_guide.md#usb-serial) **does nothing**. The web interface, OTA updates and the other logging options work as before;
- to flash over USB, first disconnect what is wired to the two pins, then hold the BOOT button while you reset the board or plug it in.

USB is back after you upload a configuration that leaves both pins free.

!!! warning "Before you wire anything to them"
    - **Keep the USB connector empty** if your board's connector goes to these pins, and power the board another way: a computer drives both lines, and many chargers connect them to each other.
    - **Do not put a contactor or precharge output on IO20**, unless the output is [`active_low`](#inputs-and-outputs). USB holds IO20 high from reset until the firmware starts, so the contactor would close at every reset. IO19 is not held high.

### ESP32 pin rules

What is said above about strapping pins, and about pins the firmware drives or reads, goes for the ESP32 too.

| Pins | Rule | Finding |
|---|---|---|
| 20, 24, 28-31 | Do not exist on the ESP32 | error |
| 6-11 | Used by the flash memory | error |
| 34-39 as an output, or a bus line other than `miso`, `int` and `rx` | Inputs only | error |
| 34-39 with `pull` at `up` or `down`, also when that is the default | These have no [pull resistors](#inputs-and-outputs). Fit one on the board and set `pull` to `none` | error |
| A pin used by two enabled ports | Conflict | error |
| 0 as an input, other than `longpress_reset` | Held low at reset, it starts the bootloader, so the board would not boot | error |
| `reset_hold` on a pin other than IO0, 2, 4, 12-15, 25-27, 32 or 33 | Cannot hold its level, so the hold is dropped and the port used | warning |
| `chademo.ct`, `current_sensor_adc.pin` outside IO32-39 | Only the first ADC works while Wi-Fi is on | error |
| 12 | Strapping pin for the flash voltage: held high at reset, even by a pull-up resistor on a connected module, it keeps a board with the usual 3.3 V flash from booting | warning |
| 2 as an input driven by external equipment | Strapping pin: held high at reset, the board boots, but cannot be flashed over USB | warning |
| 0, 1, 3, 5, 14, 15 as an output that switches a contactor, the BMS supply, a wake-up line or a CHAdeMO signal | [Pulled up until the firmware starts](#outputs-that-are-high-at-reset) | warning |
| 1, 3 | Serial port 0, which is the USB port on most boards: the bootloader prints on it after a reset, and [logging via USB serial](webserver_guide.md#usb-serial) stops when the port is set up | warning |
| 16, 17 | Wired to the PSRAM on ESP32-WROVER series modules, where they [cannot be used for anything else](https://docs.espressif.com/projects/esp-faq/en/latest/hardware-related/hardware-design.html). On the Stark CMR v2 only IO16 is | warning |

The firmware cannot check which module a board has, so the warning about IO16 and IO17 also shows on boards where they are free. With the configuration files for the Stark CMR, the DFRobot Edge101 and the 3LB you can ignore it.

#### Outputs that are high at reset

The ESP32 pulls IO0, 1, 3, 5, 14 and 15 up from reset until the firmware starts and sets them up. Whatever a high level switches on can be on meanwhile, at every reset, contactors included, unless a stronger pull-down resistor on the board keeps the line low. Where you can choose, put contactors on other pins, or on an [`active_low`](#inputs-and-outputs) output.

## Example

A configuration for an ESP32-S3 DevKitC with a CAN transceiver on the native CAN controller for the inverter, an MCP2518FD breakout for the battery, and three relays for the contactors. The equipment stop is described but not wired yet.

```json
{
  "$schema": "https://raw.githubusercontent.com/dalathegreat/Battery-Emulator/main/web_data/board-config/board-config-schema-1.json",
  "config_version": 1,
  "board": {
    "name": "ESP32-S3 DevKitC with CAN add-ons",
    "pin_layout": "Default",
    "mcu": "esp32s3",
    "revision": "v1",
    "notes": "SN65HVD230 on IO4/5 for the inverter, MCP2518FD breakout for the battery."
  },
  "ports": [
    {
      "type": "statusled",
      "name": "Status LED",
      "enabled": true,
      "gpio": {
        "pin": 38
      }
    },
    {
      "type": "longpress_reset",
      "name": "BOOT button",
      "enabled": true,
      "gpio": {
        "pin": 0
      }
    },
    {
      "type": "nativecan",
      "name": "CAN (inverter)",
      "enabled": true,
      "gpio": {
        "tx": 4,
        "rx": 5
      }
    },
    {
      "type": "spi",
      "id": "spi_can",
      "name": "SPI (CAN FD breakout)",
      "enabled": true,
      "gpio": {
        "sck": 12,
        "mosi": 11,
        "miso": 13
      }
    },
    {
      "type": "mcp2518fd",
      "name": "CAN FD (battery)",
      "enabled": true,
      "interface": 1,
      "bus": "spi_can",
      "gpio": {
        "cs": 10,
        "int": 9
      }
    },
    {
      "type": "contactor_control",
      "name": "Contactors",
      "enabled": true,
      "active_low": true,
      "notes": "Relay module with active-low inputs.",
      "gpio": {
        "positive": 15,
        "negative": 16,
        "precharge": 17
      }
    },
    {
      "type": "bms_power",
      "name": "BMS power",
      "enabled": true,
      "gpio": {
        "pin": 18
      }
    },
    {
      "type": "e_stop",
      "name": "Equipment stop",
      "enabled": false,
      "pull": "down",
      "gpio": {
        "pin": 7
      }
    }
  ]
}
```

The [files in the main repository](https://github.com/dalathegreat/Battery-Emulator/tree/main/web_data/board-config) are complete examples for real boards, including alternative wirings, and the README there has more background on the format.

## Minimal mode

Without a configuration file, the board starts in **minimal mode**: Wi-Fi, the web interface and the BOOT button on IO0 work, nothing else is touched. On a board with its button on another pin, like the DFRobot Edge101, the button only works once the configuration is loaded. The main page offers only the **Hardware configuration**, **Change Settings**, OTA update and reboot buttons, and the Settings page only the network and web interface sections. Settings stored earlier are kept, and come back into use once a configuration is loaded.

The board also falls back to minimal mode when a stored file does not load at boot - for example after a firmware update that checks the file more strictly, or when the web installer wrote a file for a board with more flash, as it does not know how much the board has. The file is then kept as `/board.invalid.json`, so it can be downloaded and fixed rather than guessed at.

## The Hardware configuration page

Open it with the **Hardware configuration** button on the [Settings page](webserver_guide.md#settings) - or on the main page in minimal mode - or at `/hardware` on the board's address. 

<img width="800" height="1556" alt="hw_page" src="https://github.com/user-attachments/assets/b1e8fa87-c3ae-4159-9eef-99ed2ac42c36" />

It shows:

- **The board's name**, followed by its pin layout when the file gives one - for example *Waveshare ESP32-S3-RS485-CAN - Triple battery* - with the revision and notes from the file below it.
- **Every port type the firmware supports**, under **Ports**. First the ports the file describes, in file order, with the pins each one claims and its status. The pins are shown as `sck: IO12`, or as just `IO5` for a port whose only pin is `pin`. A [bus](#buses) port shows its id after its pins, as `id: spi_1`, and a port on a bus the id of that bus, as `bus id: spi_1`, whether it is enabled or not. The statuses are:
    - **active** - enabled and applied;
    - **not enabled** - described in the file but switched off, so its pins stay free for other ports;
    - **invalid** - enabled but rejected, so nothing of it was applied. The reason is listed under the table.

    For the CAN and RS485 ports it also says which component - battery, inverter, shunt or charger - currently uses them. Then come the port types the file does not mention, by type alone, as **not configured** - in minimal mode, all of them. The help button next to **Ports** links to the [Port reference](#port-reference).

- **Validation**: first the chip the firmware runs on, with its revision, the size of its flash and its MAC address, for example *ESP32-D0WD (revision v1.0), Flash size: 8MB, MAC: 4c:11:ae:e5:e5:34*. The flash size is what the board really has, which can be more than the firmware image is built for. Then every problem found in the file, each marked *Error* or *Warning*, naming the port and the pin. With none, the title reads **Validation passed**, and without a configuration file only the chip is shown. See [Validation](#validation).
- **Upload a configuration**: choose a file, up to 16 KB, and press **Upload and reboot**. The file is checked before anything is written. A file with an error - see [Validation](#validation) - is refused with the reasons shown, and the board keeps running the configuration it had. Otherwise the file replaces the active one, which is kept as `/board.json.bak`, and the board reboots with it. The help button next to the title links to [Compatible boards](#compatible-boards), where ready-made files can be downloaded.
- **Backup**: a download link for every configuration file on the board. `/board.json` on the board's address also serves the active file directly.

The quickest way to adapt the configuration is to download the active file from the Backup card, edit it, and upload it back.

## What changes in the web interface

The Unified firmware works like the board-specific builds, with these differences:

- **Interface selectors** on the Settings page only list the interfaces the configuration file describes, named by the file: a port named `CAN_2` shows up as, for example, `CAN_2 (Add-on CAN via GPIO MCP2515)`.
- **Status LED colours**: the order of red and green is set in the file (see [`statusled`](#statusled)), and the LED modes are the same on every board.
- **Factory reset** also erases the board configuration, since it is not stored with the other settings. The board then restarts in minimal mode.
- **No IO option selectors.** The board-specific builds offer settings that move functions between pins, such as a display instead of the status LED. In the Unified firmware each choice of such a setting is a configuration file of its own, named after it, and other alternatives are ports in the file that you enable to match your wiring.
- **Only the settings the board can use.** The Settings page leaves out a setting for hardware the file does not describe, with the fields beneath it. A value saved for it earlier is kept, but ignored until the port is back:

    | Setting | Needs |
    |---|---|
    | Equipment stop button | [`e_stop`](#e_stop) |
    | Contactor control via GPIO, with its precharge time and Normally Closed logic | [`contactor_control`](#contactor_control) |
    | 2ⁿᵈ battery contactor control via GPIO | [`contactor_second_battery`](#contactor_second_battery) |
    | 3ʳᵈ battery contactor control via GPIO | [`contactor_third_battery`](#contactor_third_battery) |
    | PWM contactor control | One of the three contactor ports, with its setting on |
    | Periodic BMS Power reset, Allow remote BMS Power reset, and the BMS reset rows below the settings | [`bms_power`](#bms_power) |
    | Keep battery available when inverter goes off grid | [`inverter_off_grid`](#inverter_off_grid) |
    | External precharge via HIA4V1 | [`precharge_control`](#precharge_control) |
    | Status LED pattern | [`statusled`](#statusled) |
    | General and CAN message logging to SD card | [`sdcard`](#sdcard) |
    | QNHCK2-16 current measurement | [`current_sensor_adc`](#current_sensor_adc) |
    | Custom Clamp current measurement | The `ct` pin of [`chademo`](#chademo) |
    | Double battery, with the *BMW i3* | The `wup2` pin of [`battery_wakeup`](#battery_wakeup) |
    | Pause operation when power supply battery is low | [`powersupply_bat_low`](#powersupply_bat_low) |

- **A note for a battery or inverter that needs a port.** The battery and inverter lists offer every integration, but some cannot run without a port. While one of them is selected, a note under the list names the ports the file does not enable, with a link to the Hardware configuration page. The choice can still be saved, but the integration cannot run until the file enables those ports:

    | Integration | Needs |
    |---|---|
    | *BMW i3*, *Stellantis CMP Smart Car Battery* | [`battery_wakeup`](#battery_wakeup) |
    | *Chademo V2X mode* | [`chademo`](#chademo) and [`contactor_control`](#contactor_control) |
    | *Chargebyte CCS V2X* | [`contactor_control`](#contactor_control) and [`bms_power`](#bms_power) |
    | *BYD H over SMA CAN*, *BYD HVS over SMA CAN*, *BYD HVS over SMA-SBS CAN* | [`sma_enable`](#sma_enable) |
