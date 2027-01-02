---
title: "Events"
---

Battery Emulator keeps track of everything noteworthy that happens while it runs: a battery or an inverter starting or stopping to talk, a value leaving its safe range, a pause, a reboot, a firmware update. Each of these is an **event**. Events are the way Battery Emulator tells why it limits or stops the battery, so they are the first thing to check when something does not work as expected.

This page explains how to read the events, and lists [every event](#event-reference) the firmware can raise: what triggers it, when it goes away, and what to do about it.

## The Events page

The **Events** button at the bottom of the [main page](webserver_guide.md#main-page) opens the list of the events that have occurred since the board booted. While the system is in FAULT, the **Inspect reason** button next to the system status opens the same page.

![image](../../images/webserver-guide-16.png)

Each row shows one event:

| Column | Content |
|---|---|
| **Event Type** | The name of the event, as listed in the [reference](#event-reference) below |
| **Severity** | INFO, WARNING, ERROR, UPDATE or DEBUG, see [Severities](#severities). The row is coloured green, orange or red accordingly. |
| **Last Event** | When the event was raised the last time, in your browser's local time |
| **Count** | How many times the event has been raised since boot, see [How events come and go](#how-events-come-and-go) |
| **Data** | A number carrying a detail of the event, such as a measured value, a cell number or an error code. Its meaning is given with each event in the reference below. Where nothing is said, it carries no information. |
| **Message** | A short description of the event |

The newest events are on top. The list refreshes itself every 5 seconds when something has changed. A browser tab in the background does not refresh, it catches up as soon as it is shown again.

The list shows every event that has occurred since boot, including those whose condition has passed in the meantime. The colour of the main page and of the [status LED](../../hardware/index.md#status-led) only follows the events that are still active.

### Severities

| Severity | Colour | Meaning |
|---|---|---|
| **INFO** | 🟩 Green | Useful information like when the battery has been charged full, completely discharged, the reason of the last reset etc. Having info events present does not warrant any user action. |
| **WARNING** | 🟨 Orange | Information that users might want to act upon. The system will try to mitigate certain warnings: in case the battery is reaching too high voltage, the system will raise a warning event and prevent further charging (only discharging will be possible). Warning events should be analyzed when spotted. The main page, plus the LED on the board, will also turn yellow while a warning event is active. |
| **ERROR** | 🟥 Red | Information about why the system has stopped operation. In case it is no longer safe to continue using the battery, an error event will be generated and charging/discharging is set to 0 W allowed. Check the error event description for information on how to proceed or what to check. The main page, plus the LED on the board, will also turn red while an error event is active. |
| **UPDATE** | No colour | A firmware update or a restart is in progress. The main page, plus the LED on the board, turns 🟦 blue meanwhile. |
| **DEBUG** | No colour | Information for developers. No event uses it at the moment. |

While an error event is active, the system status is **FAULT**:

- The maximum charge and discharge power sent to the inverter drop to 0 W.
- **Emulator allows contactor closing** turns ✗. Battery integrations that control the contactors over CAN open them, and a [2ⁿᵈ or 3ʳᵈ battery](battery_2x.md) is not allowed to join the DC link.
- With [contactor control via GPIO](contactor_control_via_gpio_pins.md), the contactors are opened once the FAULT has lasted 10 seconds, and they stay open until the next reboot (see [ERROR_OPEN_CONTACTOR](#error_open_contactor)). An [equipment stop](#equipment_stop) keeps them open only while it lasts.
- Inverter protocols that can tell the inverter about a battery fault do so, for example [Fronius](../../inverter/fronius.md#faults-in-the-inverter-event-log).

The only exception is the [undercharged emergency recovery mode](../hardware/recovering_undercharged_battery.md), which keeps the system running despite error events for as long as it lasts.

### How events come and go

An event is **raised** when its condition occurs. Most conditions are checked once per second, and as long as one persists, the event is raised again at every check: **Count** goes up by one every second, and **Last Event** keeps showing the current time. Once the condition passes, the event is **cleared**: it stays in the list, but it no longer counts for the colour of the main page and of the LED. **Count** stops at 255.

Some events are never cleared by the firmware. These stay active until the next reboot, or until you press **Clear all events**:

- One-off records, such as the [reason of the last reset](#reset-reasons) or the [detection of the battery](#can_battery_detected).
- Conditions that need someone to look at the battery before it is used again, such as [CELL_CRITICAL_OVER_VOLTAGE](#cell_critical_over_voltage) or [THERMAL_RUNAWAY](#thermal_runaway).
- Events *latched* on purpose, such as [SD_INIT_FAILED](#sd_init_failed), which stay even when the firmware no longer sees their condition.

The reference below tells for each event when it is cleared.

#### Clear all events

**Clear all events** at the top of the Events page empties the list, after a confirmation. Every event goes back to inactive with a count of zero, so the system leaves FAULT unless an error condition is still present. Conditions that are still present are raised again at their next check, within a second or so, while one-off records such as the detection of the battery are not repeated.

Clearing the events does not undo what has already been done because of them. Contactors opened by [contactor control via GPIO](contactor_control_via_gpio_pins.md) after a FAULT stay open until the next reboot.

### Events of the 2ⁿᵈ and 3ʳᵈ battery

In a [double](battery_2x.md) or [triple](battery_3x.md) battery setup, the events about a single battery pack exist once for each pack, and the 1ˢᵗ battery's event keeps its plain name. Events whose name starts with `BATTERY` or `CAN_BATTERY` take the pack number after that word (`BATTERY_OVERHEAT` → `BATTERY2_OVERHEAT`, `BATTERY3_OVERHEAT`), and the others take a `_BAT2` / `_BAT3` suffix (`CELL_OVER_VOLTAGE` → `CELL_OVER_VOLTAGE_BAT2`, `CELL_OVER_VOLTAGE_BAT3`). The variants are listed with each event below. With more than one battery configured, the message also names the pack, for example *Cell overvoltage. Further charging not possible. Check balancing of cells (Battery 2)*.

The events that describe the whole installation, such as [BATTERY_FULL](#battery_full) or [SOH_LOW](#soh_low), exist only once and name no pack.

### Offgrid installations

With **Inverter run entirely offgrid** enabled in the [Inverter config](webserver_guide.md#inverter-config), [CAN_INVERTER_MISSING](#can_inverter_missing) and [MODBUS_INVERTER_MISSING](#modbus_inverter_missing) are raised as warnings instead of errors, so a missing inverter does not stop the battery. The Events page, MQTT, ESPNow and syslog show the warning level then.

With the [Unified firmware](unified_firmware.md), the same goes while [INVERTER_OFF_GRID](#inverter_off_grid) is active with **Keep battery available when inverter goes off grid** on, see [Inverter off grid](inverter_offgrid.md#keep-battery-available-when-inverter-goes-off-grid).

## Where else events show up

- **Main page and status LED**: the colour of the [battery cards](webserver_guide.md#battery-cards) and of the [status LED](../../hardware/index.md#status-led) follows the highest severity among the active events.
- **Log**: when general logging is enabled in the [Debug options](webserver_guide.md#debug-options), each event writes its message to the log, followed by `(event)`, when it becomes active.
- **Syslog**: those log lines carry the event's severity, and some milestones are raised to *notice*, see [Remote syslog](webserver_guide.md#remote-syslog).
- **MQTT and Home Assistant**: each event is published once when it becomes active, and the **Event**, **Event Level** and **Emulator Status** entities follow them, see [MQTT](mqtt.md#event-discovery).
- **ESPNow**: the 10 most recent events are sent every 10 seconds, see [ESPNow](espnow.md#events-event).
- **I2C display**: the [display](i2c_display.md) lists the active and past events above info level, newest first, with the time elapsed since each.
- **The inverter**: some inverter protocols report events to the inverter. [Fronius](../../inverter/fronius.md#faults-in-the-inverter-event-log) shows them in its own event log and in Solar.web, and [GivEnergy](../../inverter/givenergy_lv.md#what-battery-emulator-sends) raises its over- and under-voltage alarm bits from them.

## Event reference

The events are grouped by what raises them. Each one is shown with its severity, its message as the Events page shows it, when it is raised and cleared, the meaning of **Data**, and where it is specific to some integrations, the [battery](../../battery/index.md) or [inverter](../../inverter/index.md) integrations that raise it.

### Battery communication

#### CAN_BATTERY_DETECTED

🟩 **Info** · per battery: `CAN_BATTERY2_DETECTED`, `CAN_BATTERY3_DETECTED`

!!! quote ""
    Successfully communicating with battery. Battery detected!

Raised once per boot, when the battery has sent its first message the battery integration understands. It stays in the list as a record of when communication started. The voltage and cell checks of the 2ⁿᵈ and 3ʳᵈ battery only start once that pack has been detected. **Data**: 1.

#### CAN_BATTERY_MISSING

🟥 **Error**, 🟨 **Warning** for the 2ⁿᵈ and 3ʳᵈ battery · per battery: `CAN_BATTERY2_MISSING`, `CAN_BATTERY3_MISSING`

!!! quote ""
    Battery not sending messages for the last 60 seconds. Check wiring!

The battery has sent no message the battery integration understands for 60 seconds, counted from boot, so this also comes up when the battery never answered. Losing the 1ˢᵗ battery stops the system, losing the 2ⁿᵈ or 3ʳᵈ is a warning. Cleared as soon as messages arrive again. A [BMS power reset](../hardware/periodic_bms_reset.md) does not raise it, even with an OFF time longer than a minute. The DALY RS485 integration raises it as well, for its RS485 link. **Data**: the CAN interface the battery is configured on: 0 CAN (native), 1 CAN-FD native, 2 MCP2515 add-on, 3 MCP2518 CAN-FD add-on, 4 second MCP2518 CAN-FD add-on.

See [CAN wiring practices and troubleshooting](../can_related/can_wiring_practices_and_troubleshooting.md#can-troubleshooting).

#### CAN_CORRUPTED_WARNING

🟨 **Warning**

!!! quote ""
    High amount of corrupted CAN messages detected. Check CAN wire shielding!

Some battery integrations check the checksum or the rolling counter of the messages they receive, and count those that fail. This warning is raised when more than 50 corrupted messages arrive from any battery within a minute, and cleared after a minute with no more than that. **Data**: the CAN interface of the first battery over the limit, numbered as for [CAN_BATTERY_MISSING](#can_battery_missing).

Integrations counting corrupted messages: [BMW i3](../../battery/bmw_i3.md), [BYD Atto 3](../../battery/byd_vehicle_atto_3_seal_tang_dolphin_song_and_more.md), [Fisker Ocean](../../battery/fisker_ocean.md), [Geely Geometry C](../../battery/geely_geometry_c.md), [Kia 64kWh FD](../../battery/kia_niro_hyundai_kona.md#special-notes-on-37501-ao050-battery), [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md), [Renault Zoe Gen1](../../battery/renault_zoe_gen1.md), [Renault Zoe Gen2](../../battery/renault_zoe_gen2.md), [Rivian R1T](../../battery/rivian_r1t.md), [Stellantis CMP Smart Car](../../battery/stellantis_cmp_smart_car_platform.md), [Stellantis Pro One](../../battery/stellantis_pro_one.md), [VW MEB](../../battery/vw_meb.md) and [MQB Evo](../../battery/vw_mqb.md).

### Inverter communication

#### CAN_INVERTER_DETECTED

🟩 **Info**

!!! quote ""
    Successfully communicating with inverter. Inverter detected!

Raised once per boot, when the inverter has sent its first message the inverter protocol understands. **Data**: 1.

The [Sofar](../../inverter/sofar.md) protocol (**Sofar BMS (extended) via CAN**) raises it right after boot, whether an inverter is connected or not, because it keeps the communication watchdog fed by itself: the Sofar inverter sends only now and then.

#### CAN_INVERTER_MISSING

🟥 **Error**, 🟨 **Warning** with [Inverter run entirely offgrid](#offgrid-installations)

!!! quote ""
    Inverter not sending messages via CAN. Check wiring!

The inverter has sent no message the inverter protocol understands for a while, counted from boot. Cleared as soon as messages arrive again. **Data**: the CAN interface the inverter is configured on, numbered as for [CAN_BATTERY_MISSING](#can_battery_missing).

The time allowed depends on the protocol:

| Inverter protocol | Raised after | With **Allow longer CAN timeout** |
|---|---|---|
| Most protocols | 60 s | 180 s |
| [SMA](../../inverter/sma.md): **BYD H over SMA CAN**, **BYD HVS over SMA CAN**, **BYD HVS over SMA-SBS CAN** | 180 s, and not in the first 5 minutes after power-on, while the inverter boots | 540 s |
| [SMA](../../inverter/sma.md): **SMA LV (48V) via CAN** | 180 s | 540 s |
| [Sofar](../../inverter/sofar.md), **VCU mode: Nissan LEAF battery** | never, these protocols keep the watchdog fed by themselves | never |

**Allow longer CAN timeout** is in the [Inverter config](webserver_guide.md#inverter-config). See also [CAN wiring practices and troubleshooting](../can_related/can_wiring_practices_and_troubleshooting.md#can-troubleshooting).

#### MODBUS_INVERTER_DETECTED

🟩 **Info**

!!! quote ""
    Successfully communicating with inverter over Modbus/RS485. Inverter detected!

Raised once per boot, at the first request of an inverter on RS485: **BYD HVS/HVM over Modbus** ([Fronius](../../inverter/fronius.md)), **BYD HVS/HVM via Kostal RS485** ([Kostal](../../inverter/kostal.md)), **GivEnergy LV battery via RS485** ([GivEnergy](../../inverter/givenergy_lv.md)) and **Pylontech LV over RS485**. **Data**: 1.

#### MODBUS_INVERTER_MISSING

🟥 **Error**, 🟨 **Warning** with [Inverter run entirely offgrid](#offgrid-installations)

!!! quote ""
    Inverter not communicating over Modbus/RS485. Inspect communication wiring!

An inverter on RS485 stopped talking:

- **BYD HVS/HVM over Modbus** ([Fronius](../../inverter/fronius.md#battery-not-detected)): the inverter regularly alternates the value of a heartbeat register (401). The register is checked once per **WatchDog Timeout** (60 seconds unless the inverter declares another), and the event is raised when it has not changed for 5 checks in a row, about 5 minutes. After boot it comes up at the first check, if the inverter has not written the register by then.
- **BYD HVS/HVM via Kostal RS485**, **GivEnergy LV battery via RS485** and **Pylontech LV over RS485**: no valid message for 12 seconds.

Cleared as soon as the inverter talks again. The Kostal and the Pylontech LV protocols are not Modbus, despite the name of the event. See [Lightning strike](../hardware/lightning_strike.md) for checking a damaged RS485 port.

#### NO_ENABLE_DETECTED

🟩 **Info**

!!! quote ""
    Inverter Enable line has not been active for a long time. Check Wiring!

SMA HV inverters (**BYD H over SMA CAN**, **BYD HVS over SMA CAN**, **BYD HVS over SMA-SBS CAN**): the inverter's [enable line](../../inverter/sma.md#connecting-the-enable-pin-from-inverter-to-battery-emulator) has not allowed the contactors to close for 20 minutes. Never cleared.

#### SMA_PAIRING

🟩 **Info**

!!! quote ""
    SMA inverter trying to pair, contactors will close and open according to Enable line

Raised at every pairing request of an [SMA](../../inverter/sma.md#inverter-setup) inverter using **BYD H over SMA CAN**, **BYD HVS over SMA CAN** or **BYD HVS over SMA-SBS CAN**. Normal while the battery is set up in the inverter's installation assistant. Never cleared. **Data**: the number of pairing requests since boot.

#### INVERTER_OPEN_CONTACTOR

🟩 **Info**

!!! quote ""
    Inverter side opened contactors. Normal operation.

[SolaX](../../inverter/solax.md#notes-on-can-controlled-contactors): the inverter asked the battery to open its contactors. Battery Emulator then stops allowing them to close, until the inverter allows it again. Not raised when **Inverter Contactor Workaround** keeps the contactors closed. Never cleared.

#### INVERTER_REBOOT_DECLINED

🟨 **Warning**

!!! quote ""
    Inverter asked the emulator to restart, but the request was declined. Enable 'Accept reboot command from inverter' in the settings if you want to allow it next time.

The inverter asked Battery Emulator to restart, but **Accept reboot command from inverter** is disabled in the [Inverter config](webserver_guide.md#inverter-config): with **BYD HVS/HVM over Modbus** ([Fronius](../../inverter/fronius.md#other-settings)) a non-zero value was written to register 407, with [GivEnergy](../../inverter/givenergy_lv.md) a restart request arrived (once per burst of requests). With the option enabled, Battery Emulator restarts instead, see [RESTARTING](#restarting) - except while [INVERTER_OFF_GRID](#inverter_off_grid) is active with [Keep battery available when inverter goes off grid](inverter_offgrid.md#keep-battery-available-when-inverter-goes-off-grid) on, which declines the request all the same. The [Unified firmware](unified_firmware.md) adds a sentence about that to the message. Stays active until the next reboot or **Clear all events**. **Data**: the value written to register 407 (BYD HVS/HVM over Modbus), or the battery number the request was addressed to (GivEnergy).

#### INVERTER_OFF_GRID

🟩 **Info**

!!! quote ""
    Inverter is running off grid. Battery maintenance skipped until back on grid.

[Unified firmware](unified_firmware.md) only: the [`inverter_off_grid`](unified_firmware.md#inverter_off_grid) input reports that the inverter runs off grid. With [Keep battery available when inverter goes off grid](inverter_offgrid.md#keep-battery-available-when-inverter-goes-off-grid) disabled, the message is only its first sentence, and nothing is held back. **Power status** on the main page shows OFF GRID meanwhile. Cleared when the inverter is back on grid. See [Inverter off grid](inverter_offgrid.md).

### Charger

Only with a [charger](../chargers/index.md) configured. Chargers are not available on the [small flash boards](../../hardware/index.md#small-flash-boards).

#### CAN_CHARGER_DETECTED

🟩 **Info**

!!! quote ""
    Successfully communicating with charger. Charger detected!

Raised once per boot, at the first message of the charger. **Data**: 1.

#### CAN_CHARGER_MISSING

🟩 **Info**

!!! quote ""
    Charger not sending messages via CAN for the last 60 seconds. Check wiring!

The charger has sent nothing for 60 seconds. Cleared when it talks again. **Data**: the CAN interface of the charger, numbered as for [CAN_BATTERY_MISSING](#can_battery_missing).

### CAN interfaces

#### CANMCP2515_INIT_FAILURE

🟨 **Warning**

!!! quote ""
    CAN-MCP addon initialization failed. Check hardware

The MCP2515 CAN controller (an [add-on](../can_related/can_add_on_mcp2515.md), or the one built into the [LilyGo T-2CAN](../../hardware/lilygo_t_2can.md)) did not start at boot. Whatever is configured on that interface does not work until the next reboot. With the [unified firmware](unified_firmware.md) on a T-2CAN, it usually means a board configuration file for the other version of the board. Never cleared.

#### CANMCP2518FD_INIT_FAILURE

🟨 **Warning**

!!! quote ""
    CAN-FD initialization failed. Check hardware or bitrate settings

The MCP2518FD [CAN-FD add-on](../can_related/can_fd_add_on_mcp2518fd.md), the first or the second one, did not start at boot. Whatever is configured on that interface does not work until the next reboot. With the [unified firmware](unified_firmware.md) on a T-2CAN FD, it usually means a board configuration file for the other version of the board. Never cleared.

#### CAN_..._BUFFER_FULL { #can_buffer_full }

🟨 **Warning**

!!! quote ""
    CAN failed to send. Buffer full or no one on the bus to ACK the message!

A message could not be queued for sending: the transmit buffer of the interface is full. Usually nothing on the bus acknowledges the messages, because the other side is off, or because of the wiring, the termination or the bitrate, so they pile up. It is also raised when a CAN-FD message is sent on a classic CAN interface, for example when a CAN-FD battery is configured on one. Cleared at the next check, one second later, unless another message failed meanwhile.

| Event | Interface |
|---|---|
| `CAN_NATIVE_BUFFER_FULL` | The CAN interface built into the board |
| `CANMCP2515_BUFFER_FULL` | MCP2515 add-on |
| `CANFD_BUFFER_FULL` | MCP2518 CAN-FD add-on, or the native CAN-FD of the [Stark CMR](../../hardware/stark_cmr.md) |
| `CANFD_2_BUFFER_FULL` | Second MCP2518 CAN-FD add-on |

While the BMS is powered off and starting up again, a few battery integrations ignore these on their own interface, as there is nothing to acknowledge their messages then: [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md) and MG Gen1 (HS/ZS/MG5/Marvel R) during a BMS reset, [VW MEB](../../battery/vw_meb.md) after boot and after a BMS reset. See [CAN wiring practices and troubleshooting](../can_related/can_wiring_practices_and_troubleshooting.md#can_buffer_full).

#### CAN_..._BUS_ERROR { #can_bus_error }

🟨 **Warning**

!!! quote ""
    Multiple CAN TX/RX errors. Check wiring!

The error counters of the CAN controller crossed their warning threshold, or the controller went bus-off, which resets it. Typical causes are wiring, termination, grounding, a wrong bitrate or noise. Cleared at the next check, one second later, unless new errors occurred meanwhile. The events are named as the [buffer full events](#can_buffer_full): `CAN_NATIVE_BUS_ERROR`, `CANMCP2515_BUS_ERROR`, `CANFD_BUS_ERROR`, `CANFD_2_BUS_ERROR`, with the same exceptions while the BMS is off or starting up.

See [CAN wiring practices and troubleshooting](../can_related/can_wiring_practices_and_troubleshooting.md#can_bus_error). On the [LilyGo T-2CAN](../../hardware/lilygo_t_2can.md), a 12 V supply helps.

### Checks on every battery

Battery Emulator checks every configured battery once per second, against the limits its battery integration declares, or the ones set in the [Battery config](webserver_guide.md#battery-config) for the BMS type integrations. The checks of the 2ⁿᵈ and 3ʳᵈ battery start once that pack has been [detected](#can_battery_detected), except the temperature checks, which start 5 seconds after boot for every battery.

A limit reached on any pack on the DC link stops the whole installation in that direction, as every pack on the link takes its share of the current the inverter pushes or pulls.

#### CELL_OVER_VOLTAGE

🟨 **Warning** · per battery: `CELL_OVER_VOLTAGE_BAT2`, `CELL_OVER_VOLTAGE_BAT3`

!!! quote ""
    Cell overvoltage. Further charging not possible. Check balancing of cells

The highest cell voltage reached the maximum cell voltage of the battery. Charging stops, discharging remains possible. Cleared when the highest cell has dropped 20 mV below the limit, and charging is allowed again then.

#### CELL_CRITICAL_OVER_VOLTAGE

🟥 **Error** · per battery: `CELL_CRITICAL_OVER_VOLTAGE_BAT2`, `CELL_CRITICAL_OVER_VOLTAGE_BAT3`

!!! quote ""
    CELL VOLTAGE CRITICALLY HIGH! Not possible to continue. Inspect battery!

The highest cell voltage is 100 mV or more above the maximum cell voltage of the battery. Never cleared, the system stays in FAULT until the next reboot or **Clear all events**, even if the voltage has come down meanwhile. Inspect the battery first.

#### CELL_UNDER_VOLTAGE

🟨 **Warning** · per battery: `CELL_UNDER_VOLTAGE_BAT2`, `CELL_UNDER_VOLTAGE_BAT3`

!!! quote ""
    Cell undervoltage. Further discharge not possible. Check balancing of cells

The lowest cell voltage reached the minimum cell voltage of the battery. Discharging stops, charging remains possible. Cleared when the lowest cell has risen 20 mV above the limit, and discharging is allowed again then.

#### CELL_CRITICAL_UNDER_VOLTAGE

🟥 **Error** · per battery: `CELL_CRITICAL_UNDER_VOLTAGE_BAT2`, `CELL_CRITICAL_UNDER_VOLTAGE_BAT3`

!!! quote ""
    CELL VOLTAGE CRITICALLY LOW! Not possible to continue. Inspect battery!

The lowest cell voltage is 100 mV or more below the minimum cell voltage of the battery. Never cleared, the system stays in FAULT until the next reboot or **Clear all events**. See [Recovering an undercharged battery](../hardware/recovering_undercharged_battery.md).

#### CELL_DEVIATION_HIGH

🟨 **Warning** · per battery: `CELL_DEVIATION_HIGH_BAT2`, `CELL_DEVIATION_HIGH_BAT3`

!!! quote ""
    Large cell voltage deviation! Check balancing of cells

The difference between the highest and the lowest cell voltage is larger than what the battery integration considers safe, 500 mV unless it declares its own. The same limit turns **Cell delta** red on the main page. This event changes no limit by itself. Cleared when the difference is back within the limit. **Data**: the difference in 20 mV steps, 30 means 600 mV.

#### BATTERY_OVERVOLTAGE

🟨 **Warning** · per battery: `BATTERY2_OVERVOLTAGE`, `BATTERY3_OVERVOLTAGE`

!!! quote ""
    Battery exceeding maximum design voltage. Discharge battery to prevent damage!

The pack voltage is above the maximum design voltage of the battery. Charging stops while it lasts, and the event is cleared when the voltage is back within the limit. **Data**: the pack voltage in 0.1 V, 4052 means 405.2 V.

#### BATTERY_UNDERVOLTAGE

🟨 **Warning** · per battery: `BATTERY2_UNDERVOLTAGE`, `BATTERY3_UNDERVOLTAGE`

!!! quote ""
    Battery under minimum design voltage. Charge battery to prevent damage!

The pack voltage is below the minimum design voltage of the battery. Discharging stops while it lasts, and the event is cleared when the voltage is back within the limit. **Data**: the pack voltage in 0.1 V.

#### BATTERY_OVERHEAT

🟥 **Error** · per battery: `BATTERY2_OVERHEAT`, `BATTERY3_OVERHEAT`

!!! quote ""
    Battery overheated. Shutting down to prevent thermal runaway!

The highest temperature of the battery is above 50.0 °C. Cleared when it is back at 50.0 °C or below. **Data**: the highest temperature in 0.1 °C, 512 means 51.2 °C. See the [installation guidelines](../installation_guidelines.md) for keeping the battery cool.

#### BATTERY_FROZEN

🟩 **Info** · per battery: `BATTERY2_FROZEN`, `BATTERY3_FROZEN`

!!! quote ""
    Battery is too cold to operate optimally. Consider warming it up!

The lowest temperature of the battery is below -25.0 °C. The power limits stay with the battery's own BMS. Cleared when the temperature is back at -25.0 °C or above. **Data**: the lowest temperature in 0.1 °C, -262 means -26.2 °C.

#### BATTERY_TEMP_DEVIATION_HIGH

🟨 **Warning** · per battery: `BATTERY2_TEMP_DEVIATION_HIGH`, `BATTERY3_TEMP_DEVIATION_HIGH`

!!! quote ""
    Battery temperature sensors reporting large difference between hottest and coldest cell!

The highest and the lowest temperature of the battery are more than 15.0 °C apart. Cleared when they are back within that. **Data**: the difference in 0.1 °C.

#### CHARGE_LIMIT_EXCEEDED

🟩 **Info** · per battery: `CHARGE_LIMIT_EXCEEDED_BAT2`, `CHARGE_LIMIT_EXCEEDED_BAT3`

!!! quote ""
    Inverter is charging faster than battery is allowing.

The charge power of the pack has been more than 2 kW above its maximum charge power for 7 seconds in a row. Integrations that average their current hand over the highest value of each second for this check. Not checked while the battery is paused or the system is in FAULT, as the inverter needs some time to follow a limit dropping to 0 W. Cleared when the power is back within that margin, or the battery is idle. Check that the inverter follows the limits Battery Emulator sends, and the [Max charge current](webserver_guide.md#battery-chargedischarge-limit).

#### DISCHARGE_LIMIT_EXCEEDED

🟩 **Info** · per battery: `DISCHARGE_LIMIT_EXCEEDED_BAT2`, `DISCHARGE_LIMIT_EXCEEDED_BAT3`

!!! quote ""
    Inverter is discharging faster than battery is allowing.

As [CHARGE_LIMIT_EXCEEDED](#charge_limit_exceeded), for discharging.

#### SOC_PLAUSIBILITY_ERROR

🟨 **Warning** · per battery: `SOC_PLAUSIBILITY_ERROR_BAT2`, `SOC_PLAUSIBILITY_ERROR_BAT3`

!!! quote ""
    SOC reported by battery not plausible. Restart battery!

Only [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md): the pack voltage is within 10 V of the maximum design voltage, while the SOC reported by the BMS is below 65%. Restart the BMS, for example with a [BMS power reset](../hardware/periodic_bms_reset.md). Never cleared. **Data**: the reported SOC in 0.01%, 6200 means 62.00%.

### Checks on the whole installation

#### BATTERY_FULL

🟩 **Info**

!!! quote ""
    Battery is fully charged

The SOC sent to the inverter or the real SOC reached 100.00%, or the BMS of a pack on the DC link reports its pack full ([Nissan LEAF](../../battery/nissan_leaf_e_nv200.md)). Charging stops while it lasts. Raised once each time the battery becomes full, and cleared when it is no longer.

#### BATTERY_EMPTY

🟩 **Info**

!!! quote ""
    Battery is completely discharged

The SOC sent to the inverter or the real SOC reached 0.00%, or the BMS of a pack on the DC link reports its pack empty ([Nissan LEAF](../../battery/nissan_leaf_e_nv200.md)). Only checked while the system is active, not in FAULT. Discharging stops while it lasts. Raised once each time the battery becomes empty, and cleared when it is no longer.

#### SOH_LOW

🟥 **Error**

!!! quote ""
    State of health critically low. Battery internal resistance too high to continue. Recycle battery.

The state of health sent to the inverter is below 25.00%. With several packs, that is the lowest one any pack reports. How the state of health is determined differs between battery integrations, the message's reference to the internal resistance is only one possible cause. Cleared when it is back at 25.00% or above. **Data**: the state of health in 0.01%, 2410 means 24.10%.

#### SOH_DIFFERENCE

🟨 **Warning**

!!! quote ""
    Large deviation in State of health between packs. Inspect battery.

Double or triple battery: the state of health of two packs differs by more than 25.00 percentage points. A pack reading exactly 99.00% is left out, as that is the value integrations keep when the battery reports no state of health. Cleared when every pair is within the limit. **Data**: the largest difference between two packs, in percentage points.

#### VOLTAGE_DIFFERENCE_BAT2

🟩 **Info**

!!! quote ""
    Too large voltage diff between battery packs. Battery 2 join to DC bus deferred.

The 2ⁿᵈ battery's voltage differs by more than 1.5 V from the 1ˢᵗ battery's for over 3 seconds. After 10 seconds the pack is held out of the DC link: its contactor is not allowed to close, and opens if it was closed, see [How the packs become one virtual battery](battery_2x.md#how-the-packs-become-one-virtual-battery). Cleared when the difference is back within 1.5 V, and the pack may join again. **Data**: the difference in V.

#### VOLTAGE_DIFFERENCE_BAT3

🟩 **Info**

!!! quote ""
    Too large voltage diff between battery packs. Battery 3 join to DC bus deferred.

As [VOLTAGE_DIFFERENCE_BAT2](#voltage_difference_bat2), for the 3ʳᵈ battery.

### Reported by the battery

These events come from what a battery's BMS reports, or from checks only some battery integrations make. The integrations raising each are listed with it.

#### 12V_LOW

🟨 **Warning** · per battery: `12V_LOW_BAT2`, `12V_LOW_BAT3`

!!! quote ""
    12V battery source below required voltage to safely close contactors. Inspect the supply/battery!

The 12 V supply of the battery, as measured by its BMS, is too low. A weak 12 V supply makes contactors drop out and BMSes misbehave: check the power supply, its wiring and the voltage drop on it under load. The threshold depends on the battery integration. Where the table says *never*, the event stays until the next reboot or **Clear all events**.

| Battery integration | Raised when | Data | Cleared |
|---|---|---|---|
| [BMW iX](../../battery/bmw_ix_i4_i7_gen5_platform.md) | below 11.00 V | voltage in 0.01 V | never |
| [CMFA (Dacia Spring)](../../battery/dacia_spring_renault_k_ze.md) | below 11.0 V | voltage in mV | never |
| [Ford Mach-E](../../battery/ford_mach_e.md) | below 11.8 V | 0 | never |
| [Hyundai Ioniq 28kWh, Kia/Hyundai 64/40kWh, Kia 64kWh FD](../../battery/kia_niro_hyundai_kona.md), [Kia/Hyundai E-GMP](../../battery/hyundai_e_gmp_platform_58_2_77_4_kwh.md), [Santa Fe PHEV](../../battery/hyundai_santa_fe_phev.md) | below 11.0 V | voltage in 0.1 V | never |
| [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md) | below 11.0 V | voltage in mV | above 11.2 V |
| [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md), packs reporting no 12 V level | the BMS returns unreadable cell voltages, the typical sign of a sagging 12 V supply | 0 | when readable again |
| [Renault Zoe Gen2](../../battery/renault_zoe_gen2.md) | below 11.0 V | voltage in mV | never |
| [RJXZS BMS](../../battery/bms/rjxzs_bms.md) | the BMS holds a low voltage power outage record | 0 | with the record, see [RJXZS_LOG](#rjxzs_log) |
| [Stellantis e-CMP, ECMPv2 / STLA](../../battery/stellantis_ecmp_citroen_ds_opel_peugeot.md) | below 11.0 V | 11 | above 11.0 V |
| [Tesla Model 3/Y](../../battery/tesla_model_3_y.md), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md) | below 11.7 V, measured while the contactors are open | 0 | above 11.7 V, or when the contactors close |
| [Volvo/Zeekr/Geely SEA](../../battery/volvo_sea_ex30.md) | below 11.8 V | voltage in 0.01 V | above 11.8 V |
| [Volvo SPA (XC40, Polestar 2)](../../battery/volvo_spa_xc40_polestar2.md) | below 11.8 V, below 11.0 V the battery is stopped as well, see [BATTERY_CHG_DISCHG_STOP_REQ](#battery_chg_dischg_stop_req) | voltage in 0.1 V | never |

#### HVIL_FAILURE

🟥 **Error** · per battery: `HVIL_FAILURE_BAT2`, `HVIL_FAILURE_BAT3`

!!! quote ""
    Battery interlock loop broken. Check that high voltage / low voltage connectors are seated. Battery will be disabled!

The high voltage interlock loop (HVIL) is open: this low current loop runs through the HV connectors and the service disconnect, and the battery refuses to close its contactors while it is open. Cleared when the battery reports the loop closed again.

| Battery integration | Raised when | Data |
|---|---|---|
| [BMW i3](../../battery/bmw_i3.md#hvil-part-of-high-voltage-connector-e19601b) | the battery reports its HVIL open | 0 |
| [Geely Geometry C](../../battery/geely_geometry_c.md) | the BMS reports an HVIL fault | the HVIL signal |
| [Jaguar I-PACE](../../battery/jaguar_i_pace.md) | the BMS reports an HVIL error | 0 |
| [Kia/Hyundai Hybrid](../../battery/kia_niro_hybrid.md) | the BMS reports the interlock missing | 0 |
| [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md#software-configuration) | **Interlock required** is enabled, and the BMS reports an HV connector or the service disconnect open | 0 |
| [Renault Zoe Gen2](../../battery/renault_zoe_gen2.md#high-voltage-interlock-hvil) | the BMS does not report the interlock as closed | 0 |
| [Stellantis e-CMP](../../battery/stellantis_ecmp_citroen_ds_opel_peugeot.md) | the BMS reports the interlock open | 0 |
| [Stellantis ECMPv2 / STLA](../../battery/stellantis_ecmp_citroen_ds_opel_peugeot.md) | the BMS gives 5 (interlock line open) or 6 (e-Service plug disconnected) as the contactor opening reason | the reason, 5 or 6 |
| [VW MEB](../../battery/vw_meb.md#important-information), [MQB Evo](../../battery/vw_mqb.md) | 1: the service disconnect (KL30C) input is missing; 2: the pilot line or the HVIL is open, whether the service disconnect is missing or not | 1 or 2 |

#### BATTERY_ISOLATION

🟨 **Warning** · per battery: `BATTERY2_ISOLATION`, `BATTERY3_ISOLATION`

!!! quote ""
    Battery reports isolation error. High voltage might be leaking to ground. Check battery!

The insulation between the high voltage and the chassis is too low, see [Insulation monitoring](../hardware/insulation_monitoring.md). Cleared when the condition passes.

- [Jaguar I-PACE](../../battery/jaguar_i_pace.md): the BMS reports an isolation error.
- [MG 5](../../battery/mg5_marvel_r.md), with the legacy **MG 5 battery** integration: the BMS status reports an isolation fault. **Data**: a raw status byte of the BMS.
- [Tesla Model S/X 2012-2020](../../battery/tesla_model_s_x_2012_2020.md#notes-on-insulation): the isolation resistance the BMS measures is below 100 kΩ. **Data**: the isolation resistance in kΩ.

#### CONTACTOR_OPEN

🟨 **Warning** · per battery: `CONTACTOR_OPEN_BAT2`, `CONTACTOR_OPEN_BAT3`

!!! quote ""
    Battery decided to open contactors. Inspect battery!

- [Kia/Hyundai E-GMP](../../battery/hyundai_e_gmp_platform_58_2_77_4_kwh.md): the pack reports its contactors open, while Battery Emulator allows them closed. Cleared when they close, or when Battery Emulator asks them to open.
- [Stellantis e-CMP](../../battery/stellantis_ecmp_citroen_ds_opel_peugeot.md): the BMS gives 7 (invalid status) as the contactor opening reason. Cleared when it does not.
- [Tesla Model S/X 2012-2020](../../battery/tesla_model_s_x_2012_2020.md): the BMS is in its FAULT state. Cleared when it is back in STANDBY or DRIVE.

#### CONTACTOR_WELDED

🟨 **Warning** · per battery: `CONTACTOR_WELDED_BAT2`, `CONTACTOR_WELDED_BAT3`

!!! quote ""
    Contactors sticking/welded. Inspect battery with caution!

- [BMW i3](../../battery/bmw_i3.md): the battery reports a fault of its disconnecting switch (contactors). Cleared when it does not.
- [Tesla Model 3/Y](../../battery/tesla_model_3_y.md), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md): the BMS reports welded contactors. Latched, stays until the next reboot or **Clear all events**.
- [Tesla Model S/X 2012-2020](../../battery/tesla_model_s_x_2012_2020.md): the BMS is in its WELD state. Cleared when it is back in STANDBY or DRIVE.

#### CONTACTOR_WATCHDOG_ACTIVE

🟩 **Info** · per battery: `CONTACTOR_WATCHDOG_ACTIVE_BAT2`, `CONTACTOR_WATCHDOG_ACTIVE_BAT3`

!!! quote ""
    Contactor watchdog: battery did not report engaged in time, running a recovery pulse (wakeup low/high) to clear the precharge error latch. Data: recovery attempt number.

Only [BMW i3](../../battery/bmw_i3.md): the contactors were commanded to close, but the battery did not report them engaged within 3 seconds. Battery Emulator then pulls the wake-up line low and commands the contactors open for 2 seconds, then wakes the battery and commands the close again, at most 3 times. Never cleared. **Data**: the number of the attempt, 1 to 3.

#### CONTACTOR_WATCHDOG_FAILED

🟨 **Warning** · per battery: `CONTACTOR_WATCHDOG_FAILED_BAT2`, `CONTACTOR_WATCHDOG_FAILED_BAT3`

!!! quote ""
    Contactor watchdog gave up: battery still failed to engage after all recovery attempts. Inspect battery/contactors!

Only [BMW i3](../../battery/bmw_i3.md): the 3 attempts of the [contactor watchdog](#contactor_watchdog_active) did not get the contactors engaged. It tries again the next time the inverter asks for the contactors to close. Never cleared. **Data**: the number of attempts.

#### BATTERY_FUSE

🟨 **Warning** · per battery: `BATTERY2_FUSE`, `BATTERY3_FUSE`

!!! quote ""
    Battery internal fuse blown. Inspect battery

- [CMFA (Dacia Spring)](../../battery/dacia_spring_renault_k_ze.md#note-on-missing-cell-voltages): a cell voltage reads 0 mV, a blown fuse or cell tap. The [Cellmonitor](webserver_guide.md#cellmonitor) shows that cell at 10 mV. Never cleared. **Data**: the number of the cell, counted from 0.
- [Renault Zoe Gen1](../../battery/renault_zoe_gen1.md#safety-fuseswitch): the measurement between the two halves of the pack (cell 48) reads below 100 mV, so the safety fuse or switch between them is open. Cleared when it reads more. **Data**: that measurement in mV.
- [Tesla Model 3/Y](../../battery/tesla_model_3_y.md#replace-the-pyrofuse), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md): the pack voltage reads between 0.5 and 5.0 V, the pyrofuse is most likely blown. Cleared when it reads otherwise.

#### INTERNAL_OPEN_FAULT

🟥 **Error** · per battery: `INTERNAL_OPEN_FAULT_BAT2`, `INTERNAL_OPEN_FAULT_BAT3`

!!! quote ""
    High voltage cable removed while battery running. Opening contactors!

[Tesla Model 3/Y](../../battery/tesla_model_3_y.md#hvil-troubleshooting), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md): the BMS reports an internal open fault of its HVIL, a high voltage connection opened while the pack was live. The pack opens its contactors itself. Cleared when the BMS reports otherwise.

#### THERMAL_RUNAWAY

🟥 **Error** · per battery: `THERMAL_RUNAWAY_BAT2`, `THERMAL_RUNAWAY_BAT3`

!!! quote ""
    THERMAL RUNAWAY! POTENTIAL FIRE OR EXPLOSION IMMINENT!

The BMS of a [Stellantis CMP Smart Car](../../battery/stellantis_cmp_smart_car_platform.md) or a [Rivian R1T](../../battery/rivian_r1t.md) battery reports thermal runaway. Treat it as an emergency: keep everyone away from the battery, and call the fire service if there is smoke, venting or fire. Never cleared.

#### WATER_INGRESS

🟥 **Error** · per battery: `WATER_INGRESS_BAT2`, `WATER_INGRESS_BAT3`

!!! quote ""
    Water leakage inside battery detected. Operation halted. Inspect battery!

The water sensor inside a [Kia/Hyundai 64/40kWh](../../battery/kia_niro_hyundai_kona.md) or a [Kia/Hyundai E-GMP](../../battery/hyundai_e_gmp_platform_58_2_77_4_kwh.md) pack reads a short. Never cleared.

#### BATTERY_CAUTION

🟩 **Info** · per battery: `BATTERY2_CAUTION`, `BATTERY3_CAUTION`

!!! quote ""
    Battery has raised a general caution flag. Might want to inspect it closely.

- [AKASOL](../../battery/akasol_battery.md): the BMS reports an error. Its BMS status shows FAULT then, and the power limits drop to 0 W. Never cleared.
- [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md): the BMS requests the caution lamp. Cleared when the BMS reports normal operation again.
- [RJXZS BMS](#rjxzs_log): the BMS holds a battery string error record. Cleared with the record.

#### BATTERY_CHG_STOP_REQ

🟥 **Error** · per battery: `BATTERY2_CHG_STOP_REQ`, `BATTERY3_CHG_STOP_REQ`

!!! quote ""
    Battery raised caution indicator AND requested charge stop. Inspect battery status!

- [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md): the BMS requests the caution lamp, and a stop of charging. Cleared when the BMS reports normal operation again.
- [RJXZS BMS](#rjxzs_log): the BMS holds a damaged charging relay record. Cleared with the record.

#### BATTERY_DISCHG_STOP_REQ

🟥 **Error** · per battery: `BATTERY2_DISCHG_STOP_REQ`, `BATTERY3_DISCHG_STOP_REQ`

!!! quote ""
    Battery raised caution indicator AND requested discharge stop. Inspect battery status!

- [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md): the BMS requests the caution lamp, and a normal stop. Cleared when the BMS reports normal operation again.
- [RJXZS BMS](#rjxzs_log): the BMS holds a damaged discharge relay record. Cleared with the record.

#### BATTERY_CHG_DISCHG_STOP_REQ

🟥 **Error** · per battery: `BATTERY2_CHG_DISCHG_STOP_REQ`, `BATTERY3_CHG_DISCHG_STOP_REQ`

!!! quote ""
    Battery raised caution indicator AND requested charge/discharge stop. Inspect battery status!

- [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md): the BMS requests the caution lamp, and a stop of both charging and discharging. Cleared when the BMS reports normal operation again.
- [Volvo SPA (XC40, Polestar 2)](../../battery/volvo_spa_xc40_polestar2.md): despite the message, it is Battery Emulator that stops the battery, because the 12 V supply of the BMS dropped below 11.0 V, to keep the contactors from chattering. Never cleared: fix the 12 V supply, then reboot.

#### BATTERY_VALUE_UNAVAILABLE

🟨 **Warning** · per battery: `BATTERY2_VALUE_UNAVAILABLE`, `BATTERY3_VALUE_UNAVAILABLE`

!!! quote ""
    Battery measurement unavailable. Check 12V power supply and battery wiring!

- [BMW iX](../../battery/bmw_ix_i4_i7_gen5_platform.md): the BMS reports the pack voltage as invalid. Cleared when it is valid again.
- [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md): the BMS reports the pack voltage as unavailable. Cleared when it is available again.
- [Tesla Model S/X 2012-2020](../../battery/tesla_model_s_x_2012_2020.md): despite the message, the hardware ID of the pack is unknown to Battery Emulator, so it does not know the capacity of the pack. Report the ID to the developers. **Data**: the hardware ID.

#### STALE_VALUE

🟥 **Error** · per battery: `STALE_VALUE_BAT2`, `STALE_VALUE_BAT3`

!!! quote ""
    Important values detected as stale. System might have locked up!

The lowest and the highest cell voltage have not changed for a long time, which points to a BMS that stopped updating them: 15 minutes on a [BMW iX](../../battery/bmw_ix_i4_i7_gen5_platform.md), 60 minutes on a [BMW PHEV](../../battery/bmw_phev_gen_3_and_4_platform.md), where it is only checked while current flows. Both cell voltages are then reported as 9999 mV, which also raises the [cell over voltage](#cell_critical_over_voltage) events. Never cleared.

#### SOC_UNAVAILABLE

🟨 **Warning** · per battery: `SOC_UNAVAILABLE_BAT2`, `SOC_UNAVAILABLE_BAT3`

!!! quote ""
    SOC not sent by BMS. Check the BMS, some like RJXZS need the SOC calibrated via their app.

- [RJXZS BMS](../../battery/bms/rjxzs_bms.md): the BMS has reported 0% SOC for 60 seconds, calibrate it in the RJXZS app. Cleared when it reports an SOC.
- [Tesla Model 3/Y](../../battery/tesla_model_3_y.md), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md): the BMS has sent no valid SOC for 30 seconds. The last valid SOC is kept for 30 minutes, then 0% is sent, which stops discharging. Cleared when a valid SOC arrives. **Data**: the seconds since the last valid SOC.

#### KWH_PLAUSIBILITY_ERROR

🟩 **Info** · per battery: `KWH_PLAUSIBILITY_ERROR_BAT2`, `KWH_PLAUSIBILITY_ERROR_BAT3`

!!! quote ""
    kWh remaining reported by battery not plausible. Battery needs cycling.

[Volvo SPA (XC40, Polestar 2)](../../battery/volvo_spa_xc40_polestar2.md) and [Volvo PHEV](../../battery/volvo_spa_s60_90_v60_90_xc60_90_hybrid_batteries.md): the BMS marks the energy it reports as invalid. Never cleared.

#### BATTERY_COLD

🟩 **Info** · per battery: `BATTERY2_COLD`, `BATTERY3_COLD`

!!! quote ""
    Battery is cold. Power limits may be reduced until it warms up.

[Nissan LEAF](../../battery/nissan_leaf_e_nv200.md) AZE0 (2013-2017): the BMS reports the pack cold, its coldest temperature went below -16 °C, and it stays so until -10 °C. ZE0 and ZE1 packs do not report this. Cleared when the BMS no longer does.

#### BATTERY_REQUESTS_HEAT

🟩 **Info** · per battery: `BATTERY2_REQUESTS_HEAT`, `BATTERY3_REQUESTS_HEAT`

!!! quote ""
    COLD BATTERY! Battery requesting heating pads to activate!

[Nissan LEAF](../../battery/nissan_leaf_e_nv200.md) AZE0 (2013-2017): the pack is [cold](#battery_cold), and has enough charge to power its heaters. Cleared when the BMS no longer requests the heating.

#### BATTERY_TOO_LOW_TO_HEAT

🟩 **Info** · per battery: `BATTERY2_TOO_LOW_TO_HEAT`, `BATTERY3_TOO_LOW_TO_HEAT`

!!! quote ""
    Battery is cold, but its charge is too low to power the heating pads. Charge the battery to allow heating!

[Nissan LEAF](../../battery/nissan_leaf_e_nv200.md) AZE0 (2013-2017): the pack is [cold](#battery_cold), but its charge is too low to power its heaters. Cleared when the BMS no longer reports it.

#### BALANCING_START

🟩 **Info** · per battery: `BALANCING_START_BAT2`, `BALANCING_START_BAT3`

!!! quote ""
    Balancing has started

The battery started balancing its cells, see the [balancing status](webserver_guide.md#balancing-status) on the Cellmonitor.

- [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md), [VW MEB](../../battery/vw_meb.md), [MQB Evo](../../battery/vw_mqb.md), [RJXZS BMS](../../battery/bms/rjxzs_bms.md): the BMS reports balancing active. Latched: it stays active after balancing has ended, until the next reboot or **Clear all events**.
- [Renault Zoe Gen2](../../battery/renault_zoe_gen2.md): any cell is balancing. Latched as well. **Data**: the number of the cell, counted from 0.
- [BMW i3](../../battery/bmw_i3.md#note-on-balancing): the balancing procedure started with **Start balancing** on the More battery info page has begun.
- [Tesla Model 3/Y and Model S/X](../../battery/tesla_model_3_y.md#periodic-forced-charge-balancing-use-regularly-and-if-soc-100-level-is-not-met): [Manual LFP balancing](webserver_guide.md#manual-lfp-balancing) has started. Always reported for the 1ˢᵗ battery.

#### BALANCING_END

🟩 **Info** · per battery: `BALANCING_END_BAT2`, `BALANCING_END_BAT3`

!!! quote ""
    Balancing has ended

The battery stopped balancing its cells: the [Nissan LEAF](../../battery/nissan_leaf_e_nv200.md), [VW MEB](../../battery/vw_meb.md) and [MQB Evo](../../battery/vw_mqb.md) BMS left the active balancing state, the [BMW i3](../../battery/bmw_i3.md#note-on-balancing) balancing procedure ended, or the [Manual LFP balancing](webserver_guide.md#manual-lfp-balancing) time of a Tesla is over. The [RJXZS BMS](../../battery/bms/rjxzs_bms.md) raises it whenever it reports no balancing, so it is almost always present. Renault Zoe Gen2 does not report the end.

#### BATTERY_SOC_RECALIBRATION

🟩 **Info** · per battery: `BATTERY2_SOC_RECALIBRATION`, `BATTERY3_SOC_RECALIBRATION`

!!! quote ""
    The BMS updated the HV battery State of Charge (SOC) by more than 3% based on SocByOcv.

[Tesla Model 3/Y](../../battery/tesla_model_3_y.md), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md): the BMS corrected its SOC from the open circuit voltage of the cells. Latched, stays until the next reboot or **Clear all events**.

#### BMS_RESET_REQ_SUCCESS

🟩 **Info** · per battery: `BMS_RESET_REQ_SUCCESS_BAT2`, `BMS_RESET_REQ_SUCCESS_BAT3`

!!! quote ""
    BMS reset request completed successfully.

[Tesla Model 3/Y](../../battery/tesla_model_3_y.md#bms-reset-and-soc-reset), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md): the BMS confirmed the reset requested with **BMS Reset** on the More battery info page, or through [MQTT](mqtt.md#tesla-bms-reset-and-soc-reset). Cleared right away, it is a record.

#### BMS_RESET_REQ_FAIL

🟩 **Info** · per battery: `BMS_RESET_REQ_FAIL_BAT2`, `BMS_RESET_REQ_FAIL_BAT3`

!!! quote ""
    BMS reset request failed - check contactors are open.

[Tesla Model 3/Y](../../battery/tesla_model_3_y.md#bms-reset-and-soc-reset), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md): the BMS reset was refused, because the contactors are closed, or the BMS does not allow a reset at the moment. Cleared right away, it is a record.

#### BATTERY_SOC_RESET_SUCCESS

🟩 **Info** · per battery: `BATTERY2_SOC_RESET_SUCCESS`, `BATTERY3_SOC_RESET_SUCCESS`

!!! quote ""
    SOC reset routine was successful.

[Tesla Model 3/Y](../../battery/tesla_model_3_y.md#bms-reset-and-soc-reset), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md): the BMS confirmed the SOC reset requested with **SOC Reset** on the More battery info page, or through [MQTT](mqtt.md#tesla-bms-reset-and-soc-reset). A BMS reset follows. Cleared right away, it is a record.

#### BATTERY_SOC_RESET_FAIL

🟩 **Info** · per battery: `BATTERY2_SOC_RESET_FAIL`, `BATTERY3_SOC_RESET_FAIL`

!!! quote ""
    SOC reset routine failed - check SOC is < 15 or > 90, and contactors are open.

[Tesla Model 3/Y](../../battery/tesla_model_3_y.md#bms-reset-and-soc-reset), [Model S/X 2021+](../../battery/tesla_model_s_x_2021.md): the SOC reset was refused because the real SOC is between 15% and 90% or the contactors are closed, or the BMS rejected it. Cleared right away, it is a record.

#### RJXZS_LOG

🟨 **Warning** · per battery: `RJXZS_LOG_BAT2`, `RJXZS_LOG_BAT3`

!!! quote ""
    Error code active in RJXZS BMS. Clear via their smartphone app!

The [RJXZS BMS](../../battery/bms/rjxzs_bms.md) holds a protection record, which waits there until it is cleared in the RJXZS app. Cleared then. **Data**: the record, as the BMS reports it:

| Data | Protection | Also raised while the record is held |
|---|---|---|
| 1 | overcurrent | |
| 2 | over-discharge | |
| 3 | overcharge | |
| 4 | over temperature | |
| 5 | battery string error | [BATTERY_CAUTION](#battery_caution) |
| 6 | damaged charging relay | [BATTERY_CHG_STOP_REQ](#battery_chg_stop_req) |
| 7 | damaged discharge relay | [BATTERY_DISCHG_STOP_REQ](#battery_dischg_stop_req) |
| 8 | low voltage power outage | [12V_LOW](#12v_low) |
| 9 | voltage difference | |
| 10 | low temperature | |

The records of a measured limit raise no event of their own: the [checks done on every battery](#checks-on-every-battery) act on the voltages, the temperatures and the current the BMS reports.

### BYD Atto 3 contactors and SOC calibration

The [BYD Atto 3/Seal/Dolphin](../../battery/byd_vehicle_atto_3_seal_tang_dolphin_song_and_more.md) integration controls the contactors of the pack over CAN, and calibrates its SOC. These events follow both.

#### BYD_AUTO_SOC_CALIBRATION

🟩 **Info** · per battery: `BYD_AUTO_SOC_CALIBRATION_BAT2`, `BYD_AUTO_SOC_CALIBRATION_BAT3`

!!! quote ""
    Auto SOC recalibration to 100% triggered. Data column shows drift% below 100%.

The conditions of the [artificial SOC auto-calibration](../../battery/byd_vehicle_atto_3_seal_tang_dolphin_song_and_more.md#artificial-soc-auto-calibration) are met, the SOC is recalibrated to 100%. Never cleared. **Data**: how many percent the BMS SOC was below 100%.

#### BYD_CHARGE_TERMINATED

🟩 **Info** · per battery: `BYD_CHARGE_TERMINATED_BAT2`, `BYD_CHARGE_TERMINATED_BAT3`

!!! quote ""
    Battery ended the charge itself and recalibrated SOC. Data column shows cell spread in tens of mV.

The BMS ended the charge as it does in the car, see [Charging and SOC calibration](../../battery/byd_vehicle_atto_3_seal_tang_dolphin_song_and_more.md#charging-and-soc-calibration). Never cleared. **Data**: the spread of the cell voltages in 10 mV.

#### BYD_CONTACTOR_MISMATCH

🟨 **Warning** · per battery: `BYD_CONTACTOR_MISMATCH_BAT2`, `BYD_CONTACTOR_MISMATCH_BAT3`

!!! quote ""
    Battery did not confirm the contactor command in time. Data: 2 = open not confirmed, 3 = close not confirmed, 4 = close retries exhausted, pack left open.

The pack did not report its contactors in the commanded state in time. 2: the open is not confirmed yet, Battery Emulator keeps waiting. 3: the close is not confirmed, the pack is returned to standby, open. 4: after the balancing hold at the end of a charge, the contactors could not be closed again in a few attempts, the pack is left open. Cleared when the pack confirms an open or a close.

#### BYD_CONTACTOR_FORCE_OPEN

🟥 **Error** · per battery: `BYD_CONTACTOR_FORCE_OPEN_BAT2`, `BYD_CONTACTOR_FORCE_OPEN_BAT3`

!!! quote ""
    Contactors force-opened: pack current was not confirmed safe before the timeout. Data: 0 = current stayed high, 1 = no fresh current reading. Check the inverter ramped down.

The contactors had to open, but the current did not drop in time, so they were opened anyway. Never cleared, the system stays in FAULT until the next reboot or **Clear all events**.

#### BYD_CONTACTOR_OPEN_REQ

🟩 **Info** · per battery: `BYD_CONTACTOR_OPEN_REQ_BAT2`, `BYD_CONTACTOR_OPEN_REQ_BAT3`

!!! quote ""
    Contactor open commanded. Power is set to zero and the contactors open once current stops. Data: 1 = from an emergency stop saved across reboot.

The contactors are being opened, because of an equipment stop, a FAULT, or the inverter withdrawing its permission. Data 1: right after boot, the pack was found closed while there was a reason to keep it open, typically an [equipment stop](equipment_stop.md) saved before the reboot. Never cleared.

#### BYD_CONTACTOR_CLOSE_REQ

🟩 **Info** · per battery: `BYD_CONTACTOR_CLOSE_REQ_BAT2`, `BYD_CONTACTOR_CLOSE_REQ_BAT3`

!!! quote ""
    Contactor close commanded. The battery precharges and closes its contactors. Data: 1 = cancelled a pending open.

Never cleared.

#### BYD_CONTACTOR_CLOSE_BLOCKED

🟩 **Info** · per battery: `BYD_CONTACTOR_CLOSE_BLOCKED_BAT2`, `BYD_CONTACTOR_CLOSE_BLOCKED_BAT3`

!!! quote ""
    Contactor close blocked. Data bits: 1 = equipment stop, 2 = inverter denied, 4 = system fault.

A close was requested while something still holds the contactors open. The bits add up, 5 means an equipment stop and a system fault. Cleared when closing is allowed again.

### Operation

#### PAUSE_BEGIN

🟨 **Warning**

!!! quote ""
    The emulator is trying to pause the battery.

Charging and discharging are being paused: by **Pause charge/discharge** on the main page, by [MQTT](mqtt.md#subscriptions) `PAUSE`, by an [equipment stop](#equipment_stop), a [BMS power reset](../hardware/periodic_bms_reset.md), a low backup battery of the [power supply](power_supply_monitoring.md#when-it-pauses), a reboot or a firmware update. Active, so the main page is yellow, while the pause lasts. **Data**: 1.

#### PAUSE_END

🟩 **Info**

!!! quote ""
    The emulator is attempting to resume battery operation from pause.

The pause has been lifted. Cleared right away, it is a record.

#### EQUIPMENT_STOP

🟥 **Error**

!!! quote ""
    User requested stop, via equipment stop circuit, webserver Open Contactor button or MQTT

An [equipment stop](equipment_stop.md) is active: the equipment stop button, **Open Contactors** on the main page, or the [MQTT](mqtt.md#opening-and-closing-contactors-stop-and-pause-vs-resume) `STOP` command, which is the **Open Contactors** button in Home Assistant. It is stored, so it is raised again at boot while the stop is active. Cleared when the stop is released: by the button, by **Close Contactors** on the main page, or by `RESUME`. With [contactor control via GPIO](contactor_control_via_gpio_pins.md), the contactors close again once the stop is released, however long it lasted. Only another error still active at that moment keeps them open until the next reboot, see [ERROR_OPEN_CONTACTOR](#error_open_contactor). **Data**: 1.

#### ERROR_OPEN_CONTACTOR

🟩 **Info**

!!! quote ""
    Too much time spent in error state. Opening contactors, not safe to continue. Check other active ERROR code for reason. Reboot emulator after problem is solved!

With **Data** 1:

!!! quote ""
    Equipment stop: current did not stop within 7 seconds, contactors opened under load. Check that the inverter follows a pause!

Only with [contactor control via GPIO](contactor_control_via_gpio_pins.md). **Data**:

- 0: the system was in FAULT for 10 seconds, or a [GPIO expander was reset](#gpio_expander_reset) with contactors closed on it, so the contactors were opened, and they stay open until the next reboot. The other active error events tell why. An [equipment stop](#equipment_stop) is not counted while it lasts, but an error still active when it is released opens the contactors at once. The event is raised again continuously until the reboot.
- 1: an [equipment stop](#equipment_stop) waited 7 seconds for the current to stop, then opened the contactors under load.

#### AUTOMATIC_PRECHARGE_FAILURE

🟥 **Error**

!!! quote ""
    Automatic precharge FAILURE. Data: 0 = not completed in time, 1 = BMS reported a fault. Reboot emulator to retry!

[External precharge via HIA4V1](../hardware/high_voltage_source.md#software-configuration): the target voltage was not reached within **Precharge, maximum ms before fault** (15 seconds by default), or the BMS of the battery reported a fault meanwhile. No further attempt is made until the next reboot. Never cleared. **Data**: 0 when the precharge did not complete in time, 1 when the BMS reported a fault. See also the [VW MEB](../../battery/vw_meb.md#automatic_precharge_failure) page.

#### PERIODIC_BMS_RESET

🟩 **Info**

!!! quote ""
    BMS reset event completed.

A [BMS power reset](../hardware/periodic_bms_reset.md) has completed, whether started by the timer, by **Perform a BMS Power reset now** or through MQTT. Cleared right away, it is a record.

#### PERIODIC_BMS_RESET_FAILURE

🟨 **Warning**

!!! quote ""
    BMS reset aborted - contactors were still under load.

The [BMS power reset](../hardware/periodic_bms_reset.md#reset-sequence) was abandoned, because current was still flowing 10 seconds after the pause was requested, and cutting the power of a BMS that drives its contactors would open them under load. Without contactor control via GPIO only. The pause the reset requested is lifted, so charging and discharging go on as before. Cleared right away, it is a record.

#### RECOVERY_START

🟨 **Warning**

!!! quote ""
    CAUTION! Emergency low charge recovery started! Make sure battery cells do not overheat!

The [undercharged emergency recovery mode](../hardware/recovering_undercharged_battery.md) has started. Cleared a second later, it is a record.

#### RECOVERY_END

🟨 **Warning**

!!! quote ""
    Emergency charge recovery max time reached. Reboot and inspect if battery is able to continue normally

With **Data** 255:

!!! quote ""
    Emergency charge recovery aborted, a cell is too low to charge safely. Inspect battery!

The [undercharged emergency recovery mode](../hardware/recovering_undercharged_battery.md) has ended. Stays until the next reboot or **Clear all events**. **Data**: 0 when its 30 minutes have passed, 255 when it was aborted because a cell of any battery was below 2.0 V.

#### RESTARTING

🟦 **Update**

!!! quote ""
    The emulator is restarting.

A restart was requested: by **Reboot Emulator**, by [MQTT](mqtt.md#subscriptions) `RESTART`, after a successful firmware update, after a board configuration upload of the [unified firmware](unified_firmware.md), by the [BOOT button](boot_button_functions.md), or by an inverter whose reboot command is accepted, see [INVERTER_REBOOT_DECLINED](#inverter_reboot_declined). Charging and discharging are paused, and the board restarts once the current has stopped, within 5 to 10 seconds. See [Reboot](webserver_guide.md#reboot).

### Firmware update

#### OTA_UPDATE

🟦 **Update**

!!! quote ""
    OTA update started!

A firmware update has started on the [OTA update](ota_update.md) page. Charging and discharging are paused meanwhile. Cleared when the update ends.

#### OTA_UPDATE_TIMEOUT

🟩 **Info**

!!! quote ""
    OTA update timed out!

The firmware update made no progress for 15 seconds, so it was abandoned, and charging and discharging resume. Cleared when a new update starts.

#### OTA_ROLLBACK

🟨 **Warning**

!!! quote ""
    A firmware update did not start up and was rolled back. This board is running the previous firmware; the log line names which version failed.

The firmware installed by the last update did not start up properly, and the board went back to the previous firmware by itself, see [If the new firmware does not work](ota_update.md#if-the-new-firmware-does-not-work). The log line is written only when general logging is enabled in the [Debug options](webserver_guide.md#debug-options). Raised at every boot, until a later update succeeds.

### Board

#### Reset reasons { #reset-reasons }

Exactly one of these events is raised at every boot, telling why the board started. Never cleared, so the warnings among them keep the main page yellow until **Clear all events**. **Data**: the reset reason code of ESP-IDF, except for `RESET_WDT`.

| Event | Severity | Message | Meaning |
|---|---|---|---|
| `RESET_POWERON` | 🟩 Info | The board was reset from a power-on event. Normal operation | The board was powered up |
| `RESET_SW` | 🟩 Info | The board was reset via software, webserver or OTA. Normal operation | The firmware restarted itself, see [RESTARTING](#restarting) |
| `RESET_EXT` | 🟩 Info | The board was reset from an external pin | Reset through the reset pin of the chip |
| `RESET_USB` | 🟩 Info | The board was reset by the USB peripheral | Reset over USB, for example when flashing |
| `RESET_JTAG` | 🟩 Info | The board was reset by JTAG | Reset by a debugger |
| `RESET_SDIO` | 🟩 Info | The board was reset over SDIO | |
| `RESET_DEEPSLEEP` | 🟩 Info | The board was reset after exiting deep sleep mode | |
| `RESET_BROWNOUT` | 🟩 Info | The board was reset due to a momentary low voltage condition. This is expected during certain operations like flashing via USB | The supply voltage of the board dropped too low. Outside of flashing, check the power supply of the board. |
| `RESET_PWR_GLITCH` | 🟩 Info | The board was reset due to a detected power glitch | A glitch on the power supply of the board |
| `RESET_EFUSE` | 🟩 Info | The board was reset due to an efuse error | |
| `RESET_UNKNOWN` | 🟩 Info | The board was reset unexpectedly, and reason can't be determined | |
| `RESET_PANIC` | 🟨 Warning | The board was reset due to an exception or panic. Inform developers! | The firmware crashed |
| `RESET_INT_WDT` | 🟨 Warning | The board was reset due to an interrupt watchdog timeout. Inform developers! | The firmware got stuck |
| `RESET_TASK_WDT` | 🟨 Warning | The board was reset due to a task watchdog timeout. Inform developers! | A task of the firmware got stuck |
| `RESET_WDT` | 🟨 Warning | The board was reset due to other watchdog timeout. Inform developers! | A hardware watchdog expired. **Data**: which one, 16 RTC watchdog (whole chip), 9 RTC watchdog (digital core), 13 RTC watchdog (CPU), 18 super watchdog |
| `RESET_CPU_LOCKUP` | 🟨 Warning | The board was reset due to CPU lockup. Inform developers! | The CPU locked up |

When reporting a crash or a watchdog reset to the developers, include the log of the moments before it, from [USB serial, the SD card or syslog](webserver_guide.md#debug-options).

#### TASK_OVERRUN

🟩 **Info**

!!! quote ""
    Task took too long to complete. CPU load might be too high. Info message, no action required.

The main task of the firmware, which should run every 10 ms, started 15 ms or more after its previous run. Not checked in the first second after boot. A few of these are harmless. If the count keeps climbing, turn off the logging options you do not need, USB serial logging in particular. Never cleared. **Data**: the time between the two runs in ms.

#### LOW_HEAP_MEMORY

🟩 **Info**

!!! quote ""
    Memory almost full. Inform developers.

Less than 62 kB of memory has been free for more than 5 seconds. Cleared when there is more again. **Data**: the free memory in kB.

#### PERSISTENT_SAVE_INFO

🟩 **Info**

!!! quote ""
    Failed to open the stored user settings. Settings may not be read or saved!

The settings storage in flash could not be opened, either to save settings or to read them. Settings changed meanwhile may not be stored. Never cleared.

#### SD_INIT_FAILED

🟨 **Warning**

!!! quote ""
    SD card initialization failed, check hardware. Power must be removed to reset the SD card.

With [logging to SD card](webserver_guide.md#sd-card) enabled, the SD card could not be started at boot: no card, a faulty card, or one that could not be formatted. SD card logging is off until the next boot. Latched.

#### GPIO_CONFLICT

🟥 **Error**

!!! quote ""
    GPIO Pin Conflict: The pin used by '*component*' is already allocated by '*component*'. Please check your configuration and assign different pins.

Two enabled functions need the same pin, so the one starting later is not started. Disable one of them, or pick a [board specific pin option](webserver_guide.md#hardware-config) that separates them, or with the [unified firmware](unified_firmware.md), a board configuration that does. If several conflicts occurred, the message names the last one. Never cleared. **Data**: the pin number.

#### GPIO_NOT_DEFINED

🟥 **Error**

!!! quote ""
    Missing GPIO Assignment: The component '*component*' requires a GPIO pin this board does not assign to it. Check the board's pin options in the settings, or its board configuration.

An enabled function needs a pin that the board, or with the [unified firmware](unified_firmware.md) its board configuration, does not have. Most pins are fixed for each board, and only a few can be chosen among the [board specific pin options](webserver_guide.md#hardware-config), so the fix is usually disabling the function, or using a board that supports it. If several functions are concerned, the message names the last one. Never cleared. **Data**: -1.

#### GPIO_EXPANDER_MISSING

🟥 **Error**

!!! quote ""
    GPIO expander *id* does not respond. Check its power supply, its wiring and its address!

[Unified firmware](unified_firmware.md) only: a [GPIO expander](unified_firmware.md#gpio-expanders) that ports use has not responded for half a second. Check its supply and its I2C wires, that its RESET input is high, and whether the `address` in the board configuration is the one its A0, A1 and A2 pins are wired for. Until it responds, its inputs read as they last did, and its outputs cannot be switched: contactors on it stay as they are. Cleared when it responds again, but contactors that were opened by then because of the FAULT stay open until the next reboot, see [ERROR_OPEN_CONTACTOR](#error_open_contactor). **Data**: which of the enabled expanders it is, counted from 0 in the order of the file.

#### GPIO_EXPANDER_RESET

🟥 **Error**

!!! quote ""
    GPIO expander *id* was reset, which switched off its outputs. Contactors that it opened this way stay open until a reboot. Check its power supply!

[Unified firmware](unified_firmware.md) only: a [GPIO expander](unified_firmware.md#gpio-expanders) lost its setup, which happens when its supply dips. The firmware notices within a tenth of a second and sets it up again, so its outputs were only off for a moment, and the event is cleared right away as a record. Contactors are the exception: closing them again would skip the precharge. So if one on the expander was closed, all contactors are opened and stay open until the next reboot, and so does the event. **Data**: which of the enabled expanders it is, counted from 0 in the order of the file.

### Power supply

Only with the [Unified firmware](unified_firmware.md), from the alarm inputs of a [power supply with UPS function](power_supply_monitoring.md) that runs the board, the BMS and the contactors. Both are raised once when the supply reports the condition, not again every second, so **Count** tells how many times it occurred since boot.

#### SUPPLY_AC_FAULT

🟨 **Warning**

!!! quote ""
    Power supply reports AC mains failure. The emulator is running from the supply's backup battery.

The power supply has reported a mains failure on the [`powersupply_ac_ok`](unified_firmware.md#powersupply_ac_ok) port for a second: the board, the BMS and the contactors are running from its backup battery. Cleared by itself when mains is back.

#### SUPPLY_BATTERY_LOW

🟨 **Warning**

!!! quote ""
    Power supply reports its backup battery low. Without AC mains the emulator will soon lose power!

The power supply has reported its backup battery low on the [`powersupply_bat_low`](unified_firmware.md#powersupply_bat_low) port for a second. Without mains, the board, the BMS and the contactors are about to lose their power: with **Pause operation when power supply battery is low** on, charging and discharging are paused, see [When it pauses](power_supply_monitoring.md#when-it-pauses). With mains present, check the backup battery: some supplies report a missing or worn battery this way too. Cleared by itself when the supply no longer reports it. Reported to a [Fronius](../../inverter/fronius.md#faults-in-the-inverter-event-log) inverter as `BYD2-47`.

### Network

#### WIFI_CONNECT

🟩 **Info**

!!! quote ""
    Wi-Fi connected.

The board has connected to the home Wi-Fi network. Cleared right away, it is a record.

#### WIFI_DISCONNECT

🟩 **Info**

!!! quote ""
    Wi-Fi disconnected.

The board has lost the connection to the home Wi-Fi network. Only raised once it has been connected since boot. Cleared when it is connected again.

#### WIFI_AP_PASSWORD_DEFAULT

🟩 **Info**

!!! quote ""
    The AP will be disabled 5 minutes after it started, once no device is connected to it. Change default password to keep AP constantly on!

The [access point](webserver_guide.md#b-through-the-access-point) started with the factory default password. It is switched off 5 minutes after it started, as soon as no device is connected to it, see [WIFI_AP_PROVISION_TIMEOUT](#wifi_ap_provision_timeout). Cleared then.

#### WIFI_AP_PROVISION_TIMEOUT

🟩 **Info**

!!! quote ""
    Wi-Fi AP disabled due to cybersecurity concern. Change default password to keep AP constantly on! Reboot/Hold BOOT button 5-15 seconds to re-enable AP temporarily.

The access point running with the factory default password was switched off at the end of its 5 minutes. A reboot or the [BOOT button](boot_button_functions.md#start-wi-fi-access-point) starts it again for another 5 minutes. Never cleared.

#### MQTT_CONNECT

🟩 **Info**

!!! quote ""
    MQTT connected.

The board has connected to the [MQTT](mqtt.md) broker. Not cleared on a disconnection.

#### MQTT_DISCONNECT

🟩 **Info**

!!! quote ""
    MQTT disconnected.

The board has lost the connection to the [MQTT](mqtt.md) broker. Cleared when it is connected again.

### Not raised by the current firmware

These events exist in the firmware, but nothing raises them in normal operation:

| Event | Severity | Message | Why it exists |
|---|---|---|---|
| `UNKNOWN_EVENT_SET` | 🟥 Error | An unknown event was set! Review your code! | Raised only if the firmware tries to raise an event that does not exist |
| `DUMMY_INFO`, `DUMMY_DEBUG`, `DUMMY_WARNING`, `DUMMY_ERROR` | one of each | The dummy ... event was set! | Used by the automated tests of the firmware |
