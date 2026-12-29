---
title: "FoxESS"
---

!!! danger "CAN overvoltage"
    FoxESS inverters can have high voltage potential on the CAN chip. They can be 110V when measuring between CAN and PE. It can burn up your Battery-Emulator CAN chips if there is a path to protective earth. This becomes a problem if the board you are using has GND on the same plane as PE. Then the 110V diff might leak over and damage the chips. A way to avoid this is to use a PSU to power the Battery-Emulator board that is not connected to PE. For instance a 2-prong phone charger would effectively be isolated from PE. 
    
    Note: This does not impact the lilygo T-2CAN, it is galvanically isolated, Foxess cannot fry the T-2CAN!

![image](../images/foxess-h1-h3-ac1-kh-01.png)

Another way to tackle this is with the use of a CAN isolator between the inverter and the rest of the system. Examples found in the [lightning strike wiki](../setup/hardware/lightning_strike.md#suggested-hardware)

![image](../images/foxess-h1-h3-ac1-kh-02.png)

!!! info "Isolated CAN"
    This inverter does not handle a CAN connected EV battery on the same channel. If the inverter which likes to see only extended CAN frames sees standard automotive CAN frames, the inverter will enter a fault state.

This can be solved in a few ways:

* choose an Emulator board which has more CAN channels like [LilyGO T-2CAN](../hardware/lilygo_t_2can.md), [BECom](../hardware/becom.md), [Stark CMR](../hardware/stark_cmr.md) 
* add an [isolated MCP2518 CANFD channel](../setup/can_related/can_fd_add_on_mcp2518fd.md)
* use a [CAN filter](../setup/can_related/can_filter_hardware.md) between inverter and the rest of the system

## Compatible FoxESS inverters
There are three different protocols available that are compatible with various FoxESS inverters.

1. **FoxESS HV2600/ECS4100 over CAN**
2. **SolaX Triple Power LFP over CAN**
3. **FoxESS EP over CAN**

Follow the notes below to see which protocol should be used with your invertetr

* FoxESS H1
   * Use **FoxESS HV2600/ECS4100 over CAN** primarily.
   * Can also use **SolaX Triple Power LFP over CAN** protocol, but some values will be wrong.
   * The **FoxESS EP over CAN** protocol is also expected to be compatible. H1 manager firmware was used during development to help decode the EP protocol, but H1 compatibility has not yet been confirmed on real hardware.
* FoxESS H3
   * Uses **FoxESS HV2600/ECS4100 over CAN** protocol
* FoxESS AC1
   * Uses **SolaX Triple Power LFP over CAN** protocol
* FoxESS KH
   * Works with both **SolaX Triple Power LFP over CAN** and **FoxESS HV2600/ECS4100 over CAN** protocols
   * Also works with the new **FoxESS EP over CAN** option (Confirmed with KH9)
* FoxESS KP
   * Uses **FoxESS HV2600/ECS4100 over CAN** protocol
     
## FoxESS EP-Series battery protocol

The **FoxESS EP over CAN** protocol emulates the FoxESS EP-Series battery CAN protocol and provides the additional battery information supported by compatible FoxESS inverters.

On a confirmed KH9 installation it enables the FoxESS Battery Details page to show:

- SOH
- Nominal Energy
- Remaining Energy
- Daily Charged / Discharged
- Total Charged / Discharged
- Battery Cycles
![FoxESS Battery Details using the EP-Series protocol](../images/Screenshot_2026-08-31-19-11-08-28.jpg)
 
## Communication wiring

The FoxESS inverter works via CAN. Connect the Inverter side CAN-H & CAN-L to the Battery-Emulator.

!!! info "IMPORTANT"
    Different versions of the Foxess have different pinouts. Check user manual to see which pins are CAN-H / CAN-L.

![image](../images/foxess-h1-h3-ac1-kh-03.png)

## Which protocol to use

Select the appropriate inverter protocol for your FoxESS inverter using the compatibility list above.

![image](../images/foxess-h1-h3-ac1-kh-07.png)

The default values allow for a 400V EV battery to be used. If you are using a low voltage battery, you can lower the "FoxESS module count", it works in steps of 1-8 , each step being 50V. So if you are using a 150V battery, set the module count to 3

![image](../images/foxess-h1-h3-ac1-kh-08.png)

By default the battery will appear as a HV2600 battery. If you want to change this, the following enumerations have been successfully tested:

Fox ESS Battery Type Enum Lookup
Reverse-engineered Fox ESS battery type enum list.

Test conditions
Values were tested by changing the battery type enum and observing:
Battery name shown in Fox Cloud
Battery icon

CAN communication status
Battery telemetry availability (SOC, voltage, charge/discharge)

Test settings:
Battery subtype: 131 used for all entries. 

Module count: default value used

![11750](../images/foxess-h1-h3-ac1-kh-09.jpg)

Notes

Last confirmed valid battery profile found: 134 (0x86) S28-H2.0
Values above 134 tested as empty/no battery profiles.

## Note on smartmeter

Note in the CHINT DDSU666 (single phase) meters with the fox. _I bought a generic meter off a UK electrical wholesaler initially as the FoxESS instructions didn’t say it had to be a Fox branded version. It read accurately on the meter, but gave rogue readings to the inverter so was inoperable. I just installed a FoxESS branded meter and it works perfectly out the box (settings 8n1, Ch01, 9600)_

![image](../images/foxess-h1-h3-ac1-kh-10.png)

![image](../images/foxess-h1-h3-ac1-kh-11.png)

## Troubleshooting

|  Problem |  Possible fix |
| :--------: | :---------: |
| Inverter stuck in "Waiting..." | Check that high voltage is present on inverter terminals, and that polarity is right way |
| Event [CAN_INVERTER_MISSING](../setup/software/events.md#can_inverter_missing) active | Check that the **Inverter interface** is set properly in the Settings. It also might be a good idea to restart the inverter itself. It sometimes does not recover the startup routine if you have disconnected wires on the fly |
| Inverter switched off ("Switch off" on screen) / Inverter not using battery | ‘long press to activate’ on the inverter screen. Countdown will begin and inverter will start once it finishes |
| Inverter keeps losing internet/wifi connection | If you have early firmware running on an H1-G2 inverter (e.g. after a factory reset), some users have reported issues with flaky connections when using the official WiFi adaptor (also known as the datalogger). The symptom (as well as it dropping off the network) is the status light on the datalogger going from a slow blink (connected) back to rapid flashing (connecting). The solution is to use Fox ESS cloud platform to update your inverter and datalogger to newer firmware, however this cannot be achieved while Battery Emulator is connected. First disconnect the BMS port, then use the cloud platform as an installer to push firmware updates to the inverter. There are not currently any known issues running the latest Fox ESS firmware. Once you have updated you can reconnect the BMS port to Battery Emulator and your WiFi should be stable |
| Unable to force charge after inverter firmware update | Remote control has been disabled as part of an update. On the inverter, go in to Settings -> Feature -> Remote Control and select **Enable** |
| Inverter reports "Bat Volt Fault" | Can happen when voltage sags under load. Common cause is miswired high voltage lines/precharge, pulling power thru precharge resistor instead of contactors. Especially likely wiring mistake to make on Renault setups. |
| Inverter trips RCD/GFCI when charging/discharging battery | Check that mA rating of RCD corresponds with inverter recommendations. Foxess manual recommends 100/300mA for most of their inverters, which is significantly higher than the 30/40mA found in most homes. Note that when raising RCD mA tripping point, the human life protection aspect goes away. If you want RCDs for human safety then just put the consumer circuits behind their own RCD after the inverter (with a lower trip rating). **Contact an electrician if unsure!** |

## Installation examples
![alt](../images/foxess-h1-h3-ac1-kh-04.jpg)
FOX H1-6.0-E and renault zoe 26 kwh
Feel free to add your own images here!

# Video Guide
To aid installation Battery Man has produced a video series using the H3 Pro inverter which documents an install with Tesla LFP batteries and both the LilyGo and Stark CMR. There is a full playlist touching on different aspects.

![thumb for YT opt 7 FINAL](../images/foxess-h1-h3-ac1-kh-05.jpg)
Installing inverter - [youtube](https://youtu.be/9YnuPMdJaoI?si=odCptB7YAE56yFHq)
![THUMB HACK V3](../images/foxess-h1-h3-ac1-kh-06.jpg)
Work to add inverter integration - [youtube](https://youtu.be/BYqYpsv5svQ?si=oxXq-E-KLXL0grea)
[youtube](https://youtu.be/PYyTD87KQpo?si=jaSvQWiqEct-WYPS)
