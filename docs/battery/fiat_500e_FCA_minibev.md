---
title: "FCA MiniBEV (Fiat 500e)"
---

## Compatible batteries in FCA MiniBEV platform

For this platform the following batteries are supported. Note that there was an earlier version of the Fiat 500e that has no resemblance to the newer MiniBEV platform

- Fiat 500e, 2020+, 43,8kWh 96s2p "400km pack" (408-268V)
- Fiat 500e, 2020+, 21,3kWh 108s1p "200km pack" (395-257V)

### Physical Dimensions

Fiat 500e "400km battery"
![image](../images/fiat_500_400km.png)

| Parameter | Value |
|----------|-------|
| 400km Pack Size | (1539mm × 1162mm × 324mm) |
| 400km Weight | 320kg |
| 200km Pack Size | (1211mm × 1157mm × 186mm) |
| 200km Weight | 196kg |

### Special considerations

- Battery has several high voltage & low voltage interlock jumpers that need to be seated. Disconnecting any of these interlocks will de-energize the battery.
- The batteries are equipped with coolant inlet/outlets. These are not required for stationary use. If you do want to use the coolant loop to keep battery warm during winter / cold during summer, use an automotive engine coolant, 50%water/50%ethylene glycol. VDA quick connector Ø16mm , 1,4-1,8L coolant capacity, max 1,4bar pressuire, 20l/min flowrate max
- 10kOhm resistors needed on LV connector to satisfy Coolant temperature sensors vehicle would normally have (See low voltage connector section)
- The battery may be crash-locked if it comes from a crashed vehicle, which prevents contactor closing. This is no real problem, since you can use the "Erase DTC" button under the "More Battery/Cell Info" page to clear the crash lock.

## Software configuration
For this battery type, use the option called "Fiat 500e 2020+ 200/400km" under the "Battery Protocol" section.

## Part numbers 
Part numbers for connectors/cables, along with purchase links to ebay/aliexpress.

| Component | Part Number | Purchase Link |
|-----------|-------------|---------------|
| 20pin LV connector | Kostal 20 pin 09 4320 01 | [eBay](#) / [AliExpress](#) |

## Wiring, Low voltage connector

![image](../images/fiat_500_LV_1.jpg)

![image](../images/fiat_500_LV_2.jpg)


| Parameter | Value |
|----------|-------|
| 12V Consumption — Peak Start | <!-- e.g. 15 A --> |
| 12V Consumption — Continuous | <!-- e.g. 5 A --> |
| CAN type | CAN |
| Contactor Control | CAN-controlled |

## Wiring, High voltage connector

Interlocks required on the following HV connectors circled in red

![image](../images/fiat_500_HV_interlock.jpg)

![image](../images/fiat_500_HV_interlock_2.jpg)

| Parameter | Value |
|----------|-------|
| Interlock Required | Yes |
| Number of Interlocks | 3x HV, 1x LV|

## Troubleshooting tips

Use the More Battery Info page to get more information about battery, and the ability to read/clear DTCs

## Example picture from completed install

<!-- Add a photo of a finished installation for reference -->
