---
title: "SMA"
---

## Compatible types

### Sunny Boy Storage

* Sunny Boy Storage 2.5 (SBS2.5-1VL-10) ✅
* Sunny Boy Storage 3.7 (SBS3.7-10) ✅
* Sunny Boy Storage 5.0 (SBS5.0-10) ✅
* Sunny Boy Storage 6.0 (SBS6.0-10) ✅
* Sunny Boy Storage 8.0 (SBS8.0-10) ✅
* Sunny Boy Storage 9.9 (SBS9.9-10) ✅

!!! note "NOTE"
      The inverter contains a 120 Ohm terminating resistor on CAN-L/H pins. The SBS2.5-1VL-10 inverter has a slightly different protocol than the other SBS inverters.

### Sunny Boy Smart Energy

* Sunny Boy Smart Energy 3.8  (SBSE3.8-US-50)  ✅
* Sunny Boy Smart Energy 4.8  (SBSE4.8-US-50)  ✅
* Sunny Boy Smart Energy 5.8  (SBSE5.8-US-50)  ✅
* Sunny Boy Smart Energy 7.7  (SBSE7.7-US-50)  ✅
* Sunny Boy Smart Energy 9.6  (SBSE9.6-US-50)  ✅
* Sunny Boy Smart Energy 11.5 (SBSE11.5-US-50) ✅
* Sunny Boy Smart Energy 3.6 (SBSE3.6-50) ✅
* Sunny Boy Smart Energy 4.0 (SBSE4.0-50) ✅
* Sunny Boy Smart Energy 5.0 (SBSE5.0-50) ✅
* Sunny Boy Smart Energy 6.0 (SBSE6.0-50) ✅

### Sunny Tripower Smart Energy

* Sunny Tripower Smart Energy 5.0 (STP5.0-3SE-40) ✅
* Sunny Tripower Smart Energy 6.0 (STP6.0-3SE-40) ✅
* Sunny Tripower Smart Energy 8.0 (STP8.0-3SE-40) ✅
* Sunny Tripower Smart Energy 10.0 (STP10.0-3SE-40) ✅

### Sunny Tripower Hybrid X 

* Sunny Tripower Hybrid X 12 (STPH12-60) ✅

### Sunny Island

* Sunny Island 4.4M (SI4.4M-13) ❓
* Sunny Island 6.0H (SI6.0H-13) ❓
* Sunny Island 8.0H (SI8.0H-13) ❓
  
!!! info "IMPORTANT"
      The Sunny Island inverters are rated for 48V. Make sure the battery you intend to use matches the voltage requirement!

## Separate CAN required

This inverter does not handle a CAN connected EV battery on the same channel.
If the inverter, which likes to see only BYD CAN frames, sees standard automotive CAN frames, the inverter will enter a fault state.

This can be solved in several ways:

* choose an Emulator board which has more CAN channels like [LilyGO T-2CAN](../hardware/lilygo_t_2can.md), [BECom](../hardware/becom.md), [Stark CMR](../hardware/stark_cmr.md) 
* add an [isolated MCP2518 CANFD channel](../setup/can_related/can_fd_add_on_mcp2518fd.md)
* use a [CAN filter](../setup/can_related/can_filter_hardware.md) between inverter and the rest of the system

## Word of caution, controllable HV ⚠️

Keep in mind that you will also need automated contactor control via GPIO, or a battery that has CAN controllable on/off contactors. If you have a CAN controlled integration that is not able to turn OFF contactors when commanded, you will need to add [external contactors](../setup/software/contactor_control_via_gpio_pins.md).

!!! info "IMPORTANT"
    Grounding is extremely important for all inverters. Make sure the battery case is connected to protective earth, and the shield part of the twisted pair CAN is connected to PE also! Failing to do this may result in CAN errors.

## Connecting the "Enable pin" from Inverter to Battery Emulator

The inverter needs to be able to control the closing of the contactors. This is done via a signal, called the enable line. It controls the "Inverter allows contactor closing" in the Battery Emulator web interface.

The Enable line is connected to a GPIO pin on the Battery-Emulator hardware, GPIO 5 on the LilyGo T-CAN485 for instance. Due to the signal being 12V, we need to step it down to 3.3V that the Battery-Emulator uses on its GPIO pins.

!!! note "NOTE"
      In some cases GPIO5 is already occupied by the battery (for example with a BMW i3 battery or using an MCP2515 CAN addon board). An error will be thrown while compiling the battery emulator. SMA enable pin has to be re-assigned in the Battery Emulator code from GPIO5 to e.g. GPIO33

A small PCB with resistors and JST Connectors is a great way to stop down from 12v to ~3.3V. Parts list:

* 2x 2.2KΩ resistor
* 1x 1KΩ resistor
* 1x 3KΩ resistor
* 2x JST Connector 2 pins (1 for SMA Inverter enable line cables, 1 for Battery emulator cables)

This stepdown can be achieved with a resistor divider

![image](../images/sma-01.png)

The 1k resistor isn't technically needed but just in case there's a short it would limit the current into the GPIO pin.

!!! tip "Stark hardware"
    If you have the Stark CMR, you can wire the 12V enable line directly to SIGNAL IN (GPIO 2) and SMA GND directly to SIGNAL GND. The Stark CMR hardware does not require any resistors, it can take the full input voltage of the enable line.

### Details for Sunny Boy Smart Energy & Sunny Tripower Smart Energy

Pin layout Custom PCB in the example below: 

```
1. 12V Enable line SMA Tripower
2. Ground SMA Tripower
3. Ground of the Battery-Emulator hardware
4. GPIO 05 or 33 (or a different pin that you configure) (Default is GPIO 05)
```

This is how the connection for the SMA Tripower would look like.
![image](../images/sma-07.png){ width="839" }

SMA Hybrid Communication pin layout

```
1. CAN-H
2. 12V enable line 
3. CAN-L
4. Ground
13. Fast-Stop 
14. Fast-Stop
```

## Fast-Stop

### For Sunny Boy Smart Energy & Sunny Tripower Smart Energy

Fast-Stop is not required, but optional. This should turn off the inverter (and open battery contacts?) in a safe way.

Fast-Stop or emergency stop is a normally open connection. Closing the circuit (pin 13 to pin 14) will disable the inverter completely. PV input, battery and battery backup.

You can enable Fast-Stop in the settings of the inverter (Device parameters -> Device -> Inputs/outputs -> Digital input -> Fast shutdown via the digital input)

When activated the following event will be triggered:

```
10513 -NSS quick stop: Stop through Digital inputs is executed
```

When deactivated the following event will be triggered:

```
10513 - NSS quick stop: Start through Digital inputs is executed (maybe it will start-up from itself... )
```

I was too impatient to wait for the inverter to startup (after 2 minutes I disconnected the inverter completely) I'm not sure if the inverter will start up to 'normal' if you wait longer (feel free to edit the wiki) 

A known working solution to restart the inverter is: 

1. Black switch on the side of the SMA Hybrid turned off
2. Turn off 230v SMA hybrid
3. Wait until all LEDS are off
4. Enable your emergency stop to be open again
5. Turn on 230v
6. Turn on black switch
7. Wait for SMA Hybrid
8. It should start within 5 minutes.

## Which protocol to use

Choose the appropriate option as **Inverter Protocol** setting:

- Sunny Boy Storage: **BYD HVS over SMA-SBS CAN**
- Sunny Boy Smart Energy: **BYD HVS over SMA CAN**
- Sunny Tripower Smart Energy: **BYD HVS over SMA CAN**
- Sunny Island: **SMA LV (48V) via CAN**

## Battery Emulator's clock {#battery-emulators-clock}

Over **BYD HVS over SMA CAN**, **BYD HVS over SMA-SBS CAN** and **BYD H over SMA CAN** (not over **SMA LV (48V) via CAN**) the inverter sends its time several times a second, and Battery Emulator sets its [clock](../setup/software/webserver_guide.md#clock) from it unless NTP keeps the clock: it takes the first time it receives, and after that at most one an hour. NTP wins: the inverter's time is only taken when NTP has not set the clock for 2 hours, such as without Internet access or without an NTP server. Once set, the time (UTC) is shown at the bottom of the main page's [status card](../setup/software/webserver_guide.md#system-status).

The clock keeps running through a restart of Battery Emulator, such as rebooted from the web UI, a crash or an OTA, if it was set in the 2 hours before. After a power cycle the time is lost: NTP sets it again a few seconds after the board joins Wi-Fi, and without NTP the inverter's time sets it as soon as the inverter talks to Battery Emulator.

## Inverter setup

The SMA inverter is sensitive when you try to install the battery. Pairing the battery in the installation assistant is sometimes tricky.

### Sunny Boy Storage

For the SMA battery configuration process (pairing) to succeed, the following conditions must be fulfilled:

- The battery emulator state (as seen on the webserver) is OK. This means that the battery must be sending CAN messages.
- The enable line is connected, and able to close the contactors.
- The HV DC lines of the battery are connected to the SMA, such that the SMA measures voltage when the enable line goes high.
- The SMA is connected via CAN to the battery emulator, such that the SMA can send a pairing request, and the battery emulator can respond to this.

Steps:

1. Power on the SMA, and wait for the blue light to stay on continuously.
2. Connect to the SMA web interface. The IP address of webserver is `192.168.12.3` when connecting directly to the SMA WiFi network (access point). This web interface will list the IP address of the SMA on your local network on the bottom of the page. Some inverters were delivered without onboard WIFI/WLAN so you can only access these via your LAN network address. On your local network, you can also reach the webpage via its hostname `smaxxxxxxxxxx.home` (where `xxxxxxxxxx` shall be replaced with the serial number of your device) or look up the IP address with an app like 'Net Analyzer'.
3. Log in to the SMA web interface as installer. To perform the battery configuration process you'll need the installer password (or request the PUK on the SMA website).
4. Start the installation assistant (https://smaxxxxxxxxxx.home/#/formwizard) or via top-right dropdown menu.
5. Proceed with the SMA installation assistant till the 'battery configuration' step, but do not complete the battery config yet.
6. Go to the battery config step in the installation assistant. Wait for the pairing to start. During pairing, make sure the **Inverter allows contactor closing** checkbox on the battery emulator webserver goes ✅ <br>
![image](../images/sma-02.png)
7. Let the pairing run until it completes. The assistant showing 100% may not mean that the pairing is completed. The battery should be recognised by the SMA. It can take up to 30 minutes for the pairing to complete.
8. Once done, **BYD Battery-Box (4-8)** or **Battery-Box Premium HVS** and a serial number are seen in the configuration assistant, like in the image below. The capacity is always 10200 Wh, as that is the capacity of the battery type being emulated. <br>
![image](../images/sma-03.png)
9. Sometimes the battery is recognized as `Other`. If the pairing fails, and the red light of the inverter turns on, it may be necessary to power down the SMA, and power it back on again, to complete the pairing.
10. Once `BYD Battery-Box (4-8)` is seen, complete the battery functional test: charge/discharge the battery using the buttons in the installation assistant.
11. Proceed with the next pages of the installation assistant to finalize the SMA configuration process.

### Sunny Boy Smart Energy & Sunny Tripower Smart Energy

1. Power off the battery emulator.
2. Power off the SMA.
3. Disconnect SMA CAN-bus connection on the battery emulator side.
4. Power on the SMA, and wait for the blue light to stay on continuously.
5. Connect to the SMA web interface. The IP address of webserver is `192.168.12.3` when connecting directly to the SMA WiFi network (access point). This web interface will list the IP address of the SMA on your local network on the bottom of the page. On your local network, you can also reach the webpage via its hostname `smaxxxxxxxxxx.home` (where `xxxxxxxxxx` shall be replaced with the serial number of your device).
6. Log in to the SMA web interface as installer. To perform the battery configuration process you'll need the installer password (or request the PUK on the SMA website).
7. Start the installation assistant (https://smaxxxxxxxxxx.home/#/formwizard).
8. Proceed with the SMA installation assistant till step 6 (do not go to battery config yet).
9. Power on the battery emulator. Wait for the battery emulator to be fully booted. For pairing to succeed, the following conditions must be fulfilled:

    - The battery emulator state (as seen on the webserver) is OK. This means that the battery must be sending CAN messages.
    - The enable line is connected, and able to close the contactors.
    - The HV DC lines of the battery are connected to the SMA, such that the SMA measures voltage when the enable line goes high.
    - The SMA is connected via CAN to the battery emulator, such that the SMA can send a pairing request, and the battery emulator can respond to this.

10. Reconnect the SMA CAN-bus connection on the battery emulator side.
11. Go to step 7 in the installation assistant. Wait for the pairing to start. During pairing, make sure the **Inverter allows contactor closing** checkbox on the battery emulator webserver goes ✅ <br>
![image](../images/sma-02.png)
12. Let the pairing run until it completes. The battery should be recognised by the SMA. It can take up to 30 minutes for the pairing to complete.
13. The battery should be recognised as a **BYD Battery-Box Premium HVS battery**.
14. Battery functional test: charge/discharge the battery using the buttons in the installation assistant.
15. Proceed with the next pages of the installation assistant to finalize the SMA configuration process.

## Events

With the SMA protocols, Battery Emulator raises a few [events](../setup/software/events.md) of its own:

- [SMA_PAIRING](../setup/software/events.md#sma_pairing) at every pairing request of the inverter. This is normal while the battery is set up in the installation assistant.
- [NO_ENABLE_DETECTED](../setup/software/events.md#no_enable_detected) when the [enable line](#connecting-the-enable-pin-from-inverter-to-battery-emulator) has not allowed the contactors to close for 20 minutes.
- [CAN_INVERTER_MISSING](../setup/software/events.md#can_inverter_missing) after 180 seconds without a CAN message from the inverter, 540 seconds with **Allow longer CAN timeout**. With the HVS and BYD H protocols, it is not raised in the first 5 minutes after power-on, while the inverter boots.

## Battery emulator software update

Updating the battery emulator software requires (at least in 1 case) to disconnect the SMA CAN-bus to reboot.

1. Disconnect SMA CAN-bus
2. Update battery emulator
3. Wait for reboot
4. Connect SMA CAN-bus
5. Enjoy

## Communicate with the inverter to charge/discharge

To charge/discharge the battery you need a type of energy meter.
This can be the SMA Energy meter (expensive) or a simulated SMA energy meter.

To simulate the SMA energy meter you can use Home Assistant and an energy meter (like HomeWizard): [SMA-Energy-Meter-emulator](https://github.com/Roeland54/SMA-Energy-Meter-emulator)

### SMA Sunny Boy Storage to battery emulator

This is how the SBS should be connected to the Battery-Emulator hardware.
![image](../images/sma-05.png)

### SMA Sunny Tripower to Liligo and BMW i3

![image](../images/sma-06.png)
