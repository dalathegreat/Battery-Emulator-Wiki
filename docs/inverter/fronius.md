---
title: "Fronius"
---

## Types of compatible Fronius inverters

The code works with the following Fronius inverters:

* Fronius Primo GEN24 Plus (all sizes) ✅
* Fronius Symo GEN24 Plus (all sizes) ✅
* Fronius Symo GEN24 Plus SC 12.0 ✅
* Fronius Symo Hybrid 3.0/4.0/5.0-3-S ✅ (ℹ️ Legacy, no longer available)
* Fronius Verto Plus (all sizes) ✅

On the date of 23.04.2025 Fronius deployed a firmware update that momentarily broke compatibility with Battery-Emulator. This was fixed and interoperability was restored.

- ROW 1.35.8-1 (Working ✅ ) worked with BE versions **below** 8.11.0
- ROW 1.36.5-1 (Breaks ❌ ) worked with BE versions **above** 8.12.0
- ROW 1.41.11-1 works with the current BE version (as of 2026-08-12).

It is recommended to always use latest software version of both the Fronius inverter and the Battery-Emulator.

!!! important "Advice"
    Always read manufacturer's release notes before upgrading the firmware. You can save yourself from a serious amount of trouble by not upgrading to a version which may state that radically changes compatibility level with the emulated battery. Downgrading Fronius firmware to old versions is not possible.

![working](../images/fronius_anim.gif)

## Hardware limits :zap:

* Fronius GEN24 **Symo 3-5kW** inverters are capped to max **12.5A** on the battery port.
* Fronius GEN24 **Symo 6-12kW** inverters are capped to max **22A** on the battery port (also the SC model).
* All Fronius GEN24 **Primo** inverters are capped to max **22A** on the battery port.
* All Fronius **Verto** inverters are capped to max **50A** on the battery port.

This means that if you have a high voltage battery (450V), you will see much higher charge/discharge power (22A x 450V = 10kW), compared to a low voltage battery (22A x 250V = 5,5kW)

Keep this amperage limit in mind when choosing a battery for the Fronius!

!!! note "Software limits :floppy_disk:"
    There is a non-Plus variant of GEN24 available, for this you have to purchase a battery license before you can add a battery to the configuration. In **System > Information > License** you should see something like below. Contact your installer incase "Battery Operation" feature is missing!

    ![activefeats](../images/fronius-01.png)

    This can also be seen from the label on the inverter, incase "Plus" is missing:

    ![bild](../images/fronius-02.png)

## Setting up the Fronius inverter with Battery Emulator

You will need a **technician** login to the inverter to make changes to the setup. Contact your solar installer in case you don't have the technician login!

!!! note "NOTE"
    You will also need a Fronius Smartmeter so that the system can measure consumption and generation. 

Setup for battery operation is done via the **Solar.start** app or **Device Configuration > Components > Add Component > Battery**. Select **BYD HVS/HVM**:

![FroniusSetup](../images/fronius-18.png)

After adding the battery, connect the Modbus/RS485 terminals of the Battery-Emulator hardware to the inverter ([Waveshare ESP32‐S3‐RS485‐CAN](../hardware/waveshare_esp32_s3_rs485_can.md) and LEAF battery example):

![FroniusWiring](../images/fronius-06.png)

When the low voltage communication is handled, also connect the high voltage side (Nissan LEAF battery example):

![HighVoltageWiringFronius](../images/fronius-07.png)

!!! warning "WARNING"
    New hardware requirement for Fronius :warning: Battery voltage is reported towards Fronius inverters only after contactors are engaged. **This means that old legacy installs using manual A/B/C switches for turning on battery contactors will no longer function with Fronius inverters.** Only automatically controlled  contactors via GPIO or CAN will work. This is a new stricter safety requirement to get the Fronius inverter to startup faster and with less errors. 

## Which protocol to use

For this inverter type, use the option called **BYD HVS/HVM over Modbus** under the **Inverter Protocol** setting. Also select the Inverter interface as **Modbus**:

![settings](../images/fronius-19.png)

!!! note "NOTE"
    If you intend to use the [Periodic Reset](../setup/hardware/periodic_bms_reset.md) option with your battery, make sure to enable the "Defer reset if SOC less than 15%" option to avoid charging from grid if you reached the reserved level, and if Battery Emulator would want to do that at night.

### Other settings

- **Accept reboot command from inverter**, as the name says, when a non-zero `RebootCommand` is written by the inverter to Modbus register `407` will trigger the reboot of the emulator, pausing charge/discharge and opening the contactors first. Disabled by default, will raise an [INVERTER_REBOOT_DECLINED](../setup/software/events.md#inverter_reboot_declined) event. If you get this event, it's recommended to reboot Battery Emulator as soon as possible. With the [Unified firmware](../setup/software/unified_firmware.md) and an [off grid input](../setup/software/inverter_offgrid.md), a `RebootCommand` that comes while the inverter runs off grid is declined even with this option enabled, and raises the same event: reboot once the grid is back.
- **WatchDog Timeout** is set by the inverter when it powers up, and is 60s by default. This is the time interval the inverter and Battery Emulator check each other for correct operation: when the inverter misses 5 of these in a row, [MODBUS_INVERTER_MISSING](../setup/software/events.md#modbus_inverter_missing) is raised. It's persistently saved to flash. It's displayed purely for informational reasons.

### Battery Emulator's clock {#battery-emulators-clock}

Battery Emulator has no network time, so it sets its clock from the time the inverter sends once an hour. Once synced, the time (UTC) is shown at the bottom of the main page's [status card](../setup/software/webserver_guide.md#system-status), and the [faults it reports](#faults-in-the-inverter-event-log) are dated by it.

The clock keeps running through a restart of Battery Emulator, such as rebooted from the web UI, a crash, an OTA or the inverter's reboot command, if the inverter sent its time in the 2 hours before. It may then be slightly off until the inverter's next time corrects it. After a power cycle the time is lost, and the clock cannot be set until the inverter transmits the time again, which can take up to an hour. The main page shows no time until the sync happens.

### Notes on Scaled SOC + Fronius min/max SOC

In the Fronius settings it is possible to configure "SoC Minimum" and "SoC Maximum" values. If you are using the [Rescale SOC](../setup/software/webserver_guide.md#rescale-soc) functionality in the Battery-Emulator, you will be applying double-rescaling of the usable capacity. It is recommended to always leave in Fronius the "SoC Maximum" to 100%, and adjust the "SOC max percentage" setting in Battery Emulator instead, to be able to take advantage of the "Charge power tapering based on SOC" which avoids power oscillations.

Avoid double-rescaling:

![image](../images/fronius-04.png)

!!! important "IMPORTANT"
    Fronius's **BYD HVS/HVM** implementation limits SOC minimum to 5% to avoid battery undercharge when sitting idle empty. It does a trickle charge/discharge cycle during an *Energy saving mode* procedure. Thus, if you enable **Rescale SOC** in Battery Emulator, keep in mind of this requirement at the low end.


![scaled](../images/fronius-05.png)

Optional setting: If you have multiple AC coupled inverters in your network, and they all reside behind the SmartMeter, you can enable **Battery charging from other sources** and select **from other generators in the home network**.

## Starting and stopping the system

When turning the system on, follow this startup procedure. Work quick, to avoid the inverter getting stuck in battery not detected mode, but pay attention to each step.

### Startup

1. Power on the Battery-Emulator hardware and the EV battery respectively
2. Turn on the Solar DC switch and the Battery DC switch if there is any
3. Set the DC disconnector to the "On" switch position on the Fronius inverter
4. Start the Fronius inverter via AC breaker
5. Wait until contactors close at the EV battery (CAN controlled / GPIO control), and Fronius will start to use it

### Shutdown

Important to note when shutting down is to not open any DC breakers/isolators under load! Doing so can cause DC arcs and prematurely wear them out, and in worst case start a fire.

1. Signal to the inverter that battery is not available, with any of the following options:
   
       - Press PAUSE in the Webserver (best option)
   
       - Press optional Equipment stop if installed
   
       - Press Open contactors in the Webserver
       
3. Once Fronius stops using battery after a few seconds (verify in app to make sure) it can be powered down
4. Turn off the Fronius inverter via AC breaker
5. Turn off the Fronius inverter via the DC switch on the Fronius itself
6. Turn off the Battery DC isolator switch
7. Turn off the Solar DC isolator switch

## Faults in the inverter's event log {#faults-in-the-inverter-event-log}

Battery Emulator reports these [events](../setup/software/events.md) to the inverter, with the codes it has for the BYD HVS/HVM. The inverter's event log shows each with a short text, and Solar.web with a cause and a solution:

| Code | Shown in the inverter as | Cause in Solar.web | Battery Emulator events |
|---|---|---|---|
| `BYD2-0` | The battery control unit (BCU) cannot communicate with one of the battery modules | The battery control unit (BCU) cannot communicate with one of the battery modules | [CAN_BATTERY_MISSING](../setup/software/events.md#can_battery_missing) of the 2nd or 3rd battery (warning) |
| `BYD2-1` | The battery control unit (BCU) cannot communicate with all the battery modules | BCU communication error | [CAN_BATTERY_MISSING](../setup/software/events.md#can_battery_missing) (error) |
| `BYD2-7` | Over current during discharge detected | The discharge current is too high | [DISCHARGE_LIMIT_EXCEEDED](../setup/software/events.md#discharge_limit_exceeded) (info) |
| `BYD2-13` | Cell Under Voltage 3 | Undervoltage of the cells, voltage below 2.0 V | [CELL_UNDER_VOLTAGE](../setup/software/events.md#cell_under_voltage) (warning), [BATTERY_UNDERVOLTAGE](../setup/software/events.md#battery_undervoltage) (warning) |
| `BYD2-18` | Charge Over Current | The charging current is too high | [CHARGE_LIMIT_EXCEEDED](../setup/software/events.md#charge_limit_exceeded) (info) |
| `BYD2-24` | Cell Over Voltage 3 | Cell-Overvoltage | [CELL_OVER_VOLTAGE](../setup/software/events.md#cell_over_voltage) (warning), [CELL_CRITICAL_OVER_VOLTAGE](../setup/software/events.md#cell_critical_over_voltage) (error), [BATTERY_OVERVOLTAGE](../setup/software/events.md#battery_overvoltage) (warning) |
| `BYD2-27` | Charge Over Temperature 3 | The maximum cell temperature is more than 70 degrees centigrade | [BATTERY_OVERHEAT](../setup/software/events.md#battery_overheat) (error), [THERMAL_RUNAWAY](../setup/software/events.md#thermal_runaway) (error) |
| `BYD2-29` | Charge Under Temperature 3 | The minimum cell temperature is lower than -10 degrees centigrade | [BATTERY_FROZEN](../setup/software/events.md#battery_frozen) (info), [BATTERY_COLD](../setup/software/events.md#battery_cold) (info) |
| `BYD2-32` | Battery Imbalance | Voltage differences between the cells | [CELL_DEVIATION_HIGH](../setup/software/events.md#cell_deviation_high) (warning) |
| `BYD2-38` | Cell Failure | The minimum cell voltage is lower than 1.5 V | [CELL_CRITICAL_UNDER_VOLTAGE](../setup/software/events.md#cell_critical_under_voltage) (error) |
| `BYD2-44` | BCU_Main Circuit Failure | The battery can't be discharged | [BATTERY_DISCHG_STOP_REQ](../setup/software/events.md#battery_dischg_stop_req) (error), [BATTERY_CHG_DISCHG_STOP_REQ](../setup/software/events.md#battery_chg_dischg_stop_req) (error) |
| `BYD2-45` | Battery Break | Battery main switch has tripped | [CONTACTOR_OPEN](../setup/software/events.md#contactor_open) (warning), [BYD_CONTACTOR_FORCE_OPEN](../setup/software/events.md#byd_contactor_force_open) (error), [BATTERY_FUSE](../setup/software/events.md#battery_fuse) (warning), [ERROR_OPEN_CONTACTOR](../setup/software/events.md#error_open_contactor) (info), [EQUIPMENT_STOP](../setup/software/events.md#equipment_stop) (error) |
| `BYD2-46` | Communication error between inverter and battery | A restart process has been initiated | [MODBUS_INVERTER_MISSING](../setup/software/events.md#modbus_inverter_missing) (error), and after an unexpected restart its cause: [RESET_UNKNOWN](../setup/software/events.md#reset-reasons), [RESET_PANIC](../setup/software/events.md#reset-reasons), [RESET_INT_WDT](../setup/software/events.md#reset-reasons), [RESET_TASK_WDT](../setup/software/events.md#reset-reasons), [RESET_WDT](../setup/software/events.md#reset-reasons), [RESET_BROWNOUT](../setup/software/events.md#reset-reasons), [RESET_EFUSE](../setup/software/events.md#reset-reasons), [RESET_PWR_GLITCH](../setup/software/events.md#reset-reasons) or [RESET_CPU_LOCKUP](../setup/software/events.md#reset-reasons) (info or warning) |
| `BYD2-47` | Hardware fault at the battery control unit (BCU) | Internal hardware failure at the battery control unit (BCU) | [CONTACTOR_WELDED](../setup/software/events.md#contactor_welded) (warning), [WATER_INGRESS](../setup/software/events.md#water_ingress) (error) |
| `BYD2-48` | Pre-charge Fault - Fault2 | Precharging takes too long | [AUTOMATIC_PRECHARGE_FAILURE](../setup/software/events.md#automatic_precharge_failure) (error), [CONTACTOR_WATCHDOG_FAILED](../setup/software/events.md#contactor_watchdog_failed) (warning) |
| `BYD2-49` | DCBusFault | Faulty wiring of the battery supply line | [INTERNAL_OPEN_FAULT](../setup/software/events.md#internal_open_fault) (error), [HVIL_FAILURE](../setup/software/events.md#hvil_failure) (error), [BATTERY_ISOLATION](../setup/software/events.md#battery_isolation) (warning) |

Errors go to the inverter as a `Fault2`, warnings and info events as a `Fault1`. Where an event also exists for a 2nd or 3rd battery, those are reported with the same code, except CAN_BATTERY_MISSING. No other event is reported.

Each fault is reported once, dated by [Battery Emulator's clock](#battery-emulators-clock), which follows the inverter's. After a power cycle that clock waits for the inverter's next time, which can take up to an hour. Faults that occur before then are held, and show up in the inverter's event log as soon as the time arrives, dated when they occurred. Battery Emulator holds the last 10 faults this way.

## Troubleshooting

### Day to day monitoring

The performance of the system can be tracked with the app "Solar.web". This app gives direct info on current output/input, SOC% level of battery, graphs, and more. No settings can be changed via this app, but it is a great tool for visualizations and quick status checks. You can also see at a glance if an inverter firmware update becomes available for you.

![SolarApp](../images/fronius-08.png)

### Battery not detected

![err2](../images/fronius-09.png)

If you see `No bat­tery de­tec­ted` or `No bat­tery voltage meas­ured but bat­tery is act­ive` in the **Service Messages**:

![err1](../images/fronius-err.png)

Then verify the following:

- Make sure High Voltage is present on inverter battery input. Also make sure the DC isolator switch on the front of the Fronius is turned ON

![image](../images/fronius-10.png)

- Make sure the Precharge/Positive has not been accidentally swapped (Easy mistake on GPIO controlled packs). This will show up as voltage still on inverter pins, but as soon as any load is put on the system the voltage will sag heavily and inverter will report **Battery not detected**.
- If using PWM contactors, make sure they are not dropping voltage momentarily. Try disabling PWM.
- Next step is checking that Modbus connection is active. Check the [Events](../setup/software/events.md) page, if you see this [MODBUS_INVERTER_MISSING](../setup/software/events.md#modbus_inverter_missing) event;

![image](../images/fronius-11.png)

It means that the Modbus connection is down. Verify that:

- Polarity of M0+ and M0- is correct
- Protective earth is attached in both Inverter and Battery side
- Modbus cable shielding drain wire is attached only at one end
- Wires are seated correctly in the Fronius connector. It is very easy to miss that the wires are not pushed in all the way.
- Try a different power supply for the Battery Emulator board. Powering it via USB from a computer can cause noise on the signal output. Powerbank or phone charger might have cleaner voltage output. If you see strange modbus errors, your power supply might be noisy.

Make sure the Battery-Emulator has a good modbus connection to the Inverter.

 - Use shielded twisted pair cable for a stable connection
 - If you see `ModbusServerRTU.cpp [252] serve: RTU received: E5 - packet length error` in the [logs](../setup/software/webserver_guide.md#log) of the board, it is an indication that wiring is not perfect and occasionally get corrupted

### Invalid battery size detected

![image](../images/fronius-13.png)

If you see this error, it might be because the battery you are using is having higher allowed maxvoltage than the Fronius inverter accepts. A good example is using BYD Atto3 battery (Max 460V), with a Fronius Primo single phase inverter, that only can take 450.

A quick solution is to enable the "450V maxvoltage cap" setting. This fakes it so that all batteries appear as 450V max. 

![image](../images/fronius-14.png){ width="675" height="172" }

!!! danger "Note"
    This setting should not be used with Fronius Symo 3-phase inverters. These inverters are designed to work with battery voltages up to 700VDC.

!!! note "Notes on reported capacity"
    Fronius inverters are designed to work with maximum 3x22kWh BYD batteries, and the protocol has a max value of 65535 Wh (unsigned 16bit value) for reporting Wh towards inverter. That means we have to restrict reported Wh number towards the inverter, for example when using a 75kWh Tesla battery, it will show up as max 60kWh in Fronius portal. This is just a REPORTED value, you can still use the full capacity of the battery. For instance, a 400kWh battery will be displayed as 60kWh, but the inverter will still be able to use the full 400kWh.

## Off-Grid/Backup Configuration

The Symo GEN24 3.0, 4.0 and 5.0 are **not** compatible with running full backup mode: [Fronius offers it](https://www.fronius.com/en/solar-energy/installers-partners/service-support/tech-support/how-to-install/content/installation-guide-gen24-plus) on the Symo GEN24 Plus from 6.0kW, and on the Primo GEN24 Plus from 3.0kW. On the smaller Symo inverters, your best bet is to utilize the "PV Point" outlet to get power out of the battery. There's even an official accessory board named "PV Point Comfort", which can provide an automatically backup-switched single phase circuit for emergency situations.

The other GEN24 models can power the house from the battery and PV without a grid, in **Full-Backup** mode. There are two ways to use it, and each has its own setting in Battery Emulator:

- [Off-Grid Backup for temporary outages](#off-grid-backup-for-temporary-outages): the house is connected to the grid, and the GEN24 takes over when the grid fails. The setting for it is **Keep battery available when inverter goes off grid**.
- [Permanent Off-Grid](#permanent-off-grid): the GEN24 is hard wired as off-grid, and never connects to a grid. The setting for it is **Inverter run entirely offgrid**.

For both, Full-Backup mode needs to be configured on the GEN24 as follows:

![image](../images/fronius-16.png)

!!! note "NOTE"
    When running as Full-Backup, the inverter will run by default at 53Hz. As such, no other inverter can be active on the AC circuit. Only the GEN24 can be providing power! If you need additional power, then a true Micro-Grid should be used (AC coupling with Victron etc).

All normal earthing requirements when running in 'off-grid' must still be followed. Consult a qualified electrician for advice.

### Off-Grid Backup for temporary outages

Follow the Full-Backup configuration design as documented by Fronius. It describes both automatic and manual switch-over to backup mode, using a combination of switches and/or relays. Both options can be commercially sourced. The same design is needed when the GEN24 runs off-grid most of the time, but has the facility to connect to a grid (or generator) at some point.

A SmartMeter is mandatory for battery use when connected to a grid (or generator). It goes at the feed-in point, on the grid side of the switch-over: this is how the GEN24 knows that the grid has failed, and that it is back and stable. With a manual switch-over, the switch can also interrupt the meter's data line while in the backup position, so that backup mode does not end by itself when the grid returns.

During an outage the battery is all the house has, so anything that pauses or opens it takes the power away from the house too. **Keep battery available when inverter goes off grid** prevents that for as long as the GEN24 runs off-grid:

- the periodic and the MQTT triggered BMS resets are skipped
- restarts asked for over MQTT, or by the inverter with `RebootCommand`, are declined
- the balancing cycle of a BYD Atto 3 does not open the battery
- a discharge limit sent over MQTT is set aside
- a missing inverter raises a warning, instead of the error that stops the battery from starting

Meanwhile, **Power status** on the main page shows OFF GRID, and the [INVERTER_OFF_GRID](../setup/software/events.md#inverter_off_grid) event is active. When the GEN24 is back on grid, all of this ends by itself. What you start on the web page, such as a BMS reset or a reboot, runs at any time. See [Inverter off grid](../setup/software/inverter_offgrid.md#keep-battery-available-when-inverter-goes-off-grid) for the details.

For this, Battery Emulator has to know when the GEN24 runs off-grid. It needs the [Unified firmware](../setup/software/unified_firmware.md), and a signal from the inverter:

1. With automatic switch-over, `Pin0` (**Activate backup interlock**) is on from the moment the GEN24 separates from the failed grid until it reconnects. Bring it to an input of the Battery Emulator board through an optocoupler, see the [wiring example](../setup/software/inverter_offgrid.md#fronius-gen24-full-backup-example). A manual switch-over has no such signal: [sense the grid instead](../setup/software/inverter_offgrid.md#sensing-the-grid-instead). The setting then ends when the grid returns, even if the house has not been switched back yet.
2. Add the [`inverter_off_grid`](../setup/software/unified_firmware.md#inverter_off_grid) port to the board configuration file, with the pin you wired.
3. Check that **Keep battery available when inverter goes off grid** is ticked under [Hardware config](../setup/software/webserver_guide.md#hardware-config) on the Settings page. It is on by default, and only shown when the port is enabled.

Leave **Inverter run entirely offgrid** off in this case. While on grid, an inverter that goes silent should stop the battery, and during an outage the setting above already takes care of it.

!!! note "Without the Unified firmware"
    Battery Emulator cannot tell that the grid is gone. A [periodic BMS reset](../setup/hardware/periodic_bms_reset.md) that falls due during an outage runs, and leaves the house without power until it is over.

### Permanent Off-Grid

If you intend to never connect the inverter to a grid source (or generator), then you can hard wire the GEN24 in Full-Backup mode. To do this, and to 'cold-start' using the EV battery pack or PV, I/O pins `6` and `7` need to be jumpered to the `V+` on the I/O connector as shown below:

![pins](../images/fronius-15.png)

`Pin0` is not used when hard wiring for full backup.

The SmartMeter **MUST NOT** be detected when running this way. If the GEN24 detects a SmartMeter when running in Full-Backup, then it assumes the grid is connected and will shutdown the inverter and not work reliably. If needed for a future grid or generator power source, the SmartMeter can be wired in as per normal, but the modbus comms (D+) must be disconnected to ensure it does not send data to the GEN24.

In Battery Emulator, tick **Inverter run entirely offgrid** under [Inverter config](../setup/software/webserver_guide.md#inverter-config) on the Settings page, then save and reboot. Without a grid, the GEN24 may have nothing but the battery to start from, so the battery has to be available before the inverter can be heard. Normally that silence counts as a fault: if the GEN24 has not reported within a minute after Battery Emulator boots, or later goes silent for about 5 minutes, [MODBUS_INVERTER_MISSING](../setup/software/events.md#modbus_inverter_missing) is raised as an error. That stops the battery, and with it the inverter that was starting from it. Contactors controlled by Battery Emulator then stay open until it is power cycled. With this setting on, the event is only a warning, and the battery stays available.

This is all the setting does, so also keep in mind:

- **BMS resets still run**, both the [periodic](../setup/hardware/periodic_bms_reset.md#timed-trigger) and the MQTT triggered ones, and the house is without power until the reset is over. If your battery needs them, choose the moment: the periodic reset counts its 24 or 48 hours from boot, so boot Battery Emulator at a time of day that suits you.
- **Do not add an `inverter_off_grid` input.** It would report off-grid all the time, and **Keep battery available when inverter goes off grid** would then skip every periodic BMS reset.

!!! warning "IMPORTANT"
    Fronius officially supports a maximum of 2000h off-grid (full-backup) on the GEN24. More is allowed only as long as it stays within 20% of the time the inverter has spent feeding into the grid, which a permanently off-grid GEN24 never does. The [manual](https://manuals.fronius.com/html/4204260492/en-US.html) does not say that the 2000h start over each year: running day and night, they are used up in 83 days. Exceeding this hour count voids the warranty. There are no reports of any inverters shutting down after 2000hours. 

    To get around this off-grid limitation, you can create a microgrid using a 48V battery that powers a small inverter, and then connect the GEN24 to this microgrid. Then it will be essentially offgrid, without incrementing the 2000h max counter. Example of this running successfully has been done with a Victron a 7.2kwh(LV) , and FroniusGEN24 with a 75Kwh battery(HV). A smart meter is required if running as a true micro-grid.

## Advanced control of energy (Spot price, scheduled charge/discharge etc.)

Once you have your battery connected to the Fronius, it is possible to add additional hardware into the mix for advanced control of how energy should flow in the system. This is useful for those with spot-price electricity, or a nightly tariff. Below are some examples you can utilize to control the Fronius GEN24 directly via Modbus TCP.

- You can setup forced nightly charging via the webinterface of the GEN24 (Requires connecting to the inverter directly, not available via SolarWeb). This is very useful if you have a cheap night tariff, and want to charge the battery during the night and use the energy during the day
- [Arska-node](https://github.com/Netgalleria/arska-node/) reads Nordpool electricity prices (from EntsoE/Elering) and renewal energy forecast (solar from Open Meteo, solar/wind from Finnish FMI) as well as local real-time net power consumption/sales (smart meter HAN P1-port -tested in FI, Shelly 3EM). Based on this and time based data (+ optional ds18b20) the system updates variables ([github/Netgalleria](https://github.com/Netgalleria/arska-node/wiki/Channels#variables)) which are used in channel rules deciding whether the channel should be up/down/charging/discharging. Arska has also basic load management functionality (limits loads if consumption exceeds given limits). So far users have used the system mainly to optimise self-consumption of PV production and for scheduling flexible consumption at the cheapest time and selling any surplus when the price is high. Arska has controlled (through GPIO, Shelly and Tasmota relays) water boilers and (underfloor) heating. According to the developer, version 1.3 controls the Fronius GEN24 charging/discharging parameters (nWRte, OutWRte, StorCtl_Mod) based on given channel rules.
- Info on how to [control Fronius Modbus via Homeassistant (German)](https://www.libe.net/byd-modbus)
- [SBAM: Charge Fronius battery using SolCast weather forecast](https://github.com/atbore-phx/sbam/tree/main)
- [This integration](https://github.com/callifo/fronius_modbus) gives you full control over the charge and discharge of the battery.


