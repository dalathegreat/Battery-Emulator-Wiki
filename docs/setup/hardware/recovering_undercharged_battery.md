---
title: "Recovering undercharged battery"
---

## Recovering an undercharged battery

!!! warning "CAUTION"
    Recovering a too low cell can result in fire :fire: Always limit charging power to a single digit value, and pay close attention to temperatures. Charging too fast can result in cell rupture and fire. Recovering a 2.7V cell is generally safe, 2.5V needs caution, below 2.0V is usually not possible and will always result in a permanently damaged battery that is no longer safe for stationary use. You have been warned!

### How
A scary looking option is added to the Settings page

![image](../../images/recovering-undercharged-battery-01.png)

If user presses Start, they have to enter "1" to confirm going into the emergency recovery mode.

![image](../../images/recovering-undercharged-battery-02.png)

User gets notified also via [Events](../software/events.md#recovery_start) that this mode started

![image](../../images/recovering-undercharged-battery-03.png)

In this mode, charging up to 5.0A is allowed. Current can be lowered manually via the max charge A setting. After 30 minutes, the mode is exited.

!!! info "IMPORTANT"
    If one cell is below 2000mV, the function disables instantly. It is not safe to recover such an undercharged cell.

When the mode ends, the [RECOVERY_END](../software/events.md#recovery_end) event tells whether the 30 minutes have passed, or a cell below 2000mV stopped it.

## Notes on SOC
Some inverters won't charge if SOC is 0.xx%. Use [Rescale SOC](../software/webserver_guide.md#rescale-soc) and set **SOC min percentage** to -10%. This makes the SOC appear higher towards the inverter, and hopefully allows it to charge.

![image](../../images/recovering-undercharged-battery-04.png){ width="309" height="191" }

