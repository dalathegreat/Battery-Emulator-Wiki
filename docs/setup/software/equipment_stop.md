---
title: "Equipment Stop"
---

## What is Equipment Stop?

![img](../../images/equipment-stop-01.png)

**Equipment Stop** is a critical safety feature that immediately pauses all operations and sets maximum charge and discharge values to zero. Once current reaches zero, the battery contactors are opened immediately — interrupting all high-voltage connections. If current does not reach zero, the contactors are opened unconditionally after 7 seconds regardless.

!!! warning "CAUTION"
    Equipment stop should not be confused with Emergency stop. Equipment performs a graceful stop (which can fail), while an emergency stop button cuts power to the system. If you need more safety than an equipment stop button can offer, consider wiring an emergency stop button instead.

The **Equipment Stop** feature was developed to enhance the overall safety and control of the equipment. It provides users with a reliable method to **halt operations** when needed, ensuring that the system can be effectively managed during both routine use and unexpected situations.

This feature is essential for maintaining operational integrity, as it opens the battery contactors controlled by the emulator, interrupting high-voltage connections and mitigating potential hazards. Additionally, it signals a pause in power usage by setting both the maximum and minimum charge values to zero, thereby preventing any unintended operation of the equipment.

While the stop is active, the [EQUIPMENT_STOP](events.md#equipment_stop) error event is raised, which keeps the system in FAULT. With [contactor control via GPIO](contactor_control_via_gpio_pins.md), the contactors close again once the stop is released, however long it lasted, unless another error is still active then. The stop can also be activated with the **Open Contactors** button on the [main page](webserver_guide.md#buttons), or through [MQTT](mqtt.md#opening-and-closing-contactors-stop-and-pause-vs-resume).

Overall, the development of the **Equipment Stop** functionality reflects our commitment to providing users with a comprehensive safety mechanism that promotes responsible equipment management and ensures the reliability of the system.

## Hardware setup

Equipment stop should be added via a **Normally Closed (NC) latching switch**. This is how most equipment/emergency stop buttons work. The software also supports using a **Normally Closed (NC) momentary switch** or a **Normally Open (NO) momentary push button**, but these are generally not recommended as they have to store the switch state in the memory, which is less safe. 

Example: [IP67 1NO1NC Stop Switch](https://vi.aliexpress.com/item/1005008119829541.html)

Check out the pinout table for each board, to see which pin is defined for Equipment Stop (E-STOP) usage.

### External Pull Resistors for Equipment Stop Button

Wiring:

![img](../../images/equipment-stop-02.png)
![img](../../images/stop_button.jpeg)

We need to use external pull resistors to ensure stable and reliable readings from the equipment stop button. Specifically, we use a 2kΩ resistor between the switch and VCC (3.3V) and a 10kΩ resistor between the GPIO pin and GND. This configuration creates a pull-down circuit, which stabilizes the signal and prevents floating values when the button is not pressed.

- The **2kΩ resistor** ensures that when the button is in its **normal (released) state** (NC circuit closed), the GPIO pin is pulled to a reliable high signal (3.3V) without excessive current flow.
- The **10kΩ pull-down resistor** ensures that when the button is **pressed** (NC circuit open), the GPIO pin is pulled to ground, preventing it from floating and avoiding false triggers.

!!! warning "Important"
    Users must add these external resistors to their setup to ensure proper functionality of the button. Without these resistors, the GPIO pin may experience unstable readings or false triggers.

### Normally Open (NO) push button

A normally open push button uses the same wiring and resistors: put the NO contact where the NC switch would be. The GPIO pin then idles low through the 10kΩ pull-down and goes high while the button is pressed. Select **Momentary (NO)** as the Switch Behavior (see [Software setup](#software-setup)).

!!! warning "No wire-break detection"
    With an NC switch a broken wire triggers the equipment stop. With an NO button a broken wire goes unnoticed and the button simply stops working. Prefer an NC switch where you can.

On the [Unified firmware](unified_firmware.md#e_stop), set the `e_stop` port's `pull` to `down` (or `none` with the external 10kΩ pull-down). With `up` the pin idles high and an NO button cannot be read.

!!! tip "Stark CMR"
    If you're using Stark CMR v2 you do not need resistors as it has an isolated signal input which can be used with 3.3VDC, 5VDC or 12VDC. 5VDC is preferred. 
    Connect 5VDC to one side of the NC E-stop and the other side of the E-stop to SIG IN. Then connect SIG GND to GND.

Get a [Resistor kit](https://vi.aliexpress.com/item/1005006699173023.html) if you don't have them at hand.

## Software setup

### Enable equipment stop

To enable the Equipment Stop Button functionality, in the Webserver, Settings page and scroll down to the Hardware configuration.

![image](../../images/equipment-stop-03.png)

Set the Switch Behavior to latching, momentary or momentary (NO), depending on the type of button you are using.

**Latching**: A normally closed (NC) latching switch. When the switch is pressed, it activates the equipment stop and keeps the stop active as long as the physical switch remains in the pressed position. The stop will only deactivate when the switch is manually returned to its normal (closed) state.

**Momentary**: A normally closed (NC) push switch. A short press activates the equipment stop. To deactivate, **press and hold the button for 15 seconds**. This mode keeps the stop state persistent between reboots.

**Momentary (NO)**: A normally open (NO) push button, wired as described in [Normally Open (NO) push button](#normally-open-no-push-button). It works exactly like Momentary: a short press activates the equipment stop, **press and hold for 15 seconds** to deactivate, and the stop state is kept between reboots. The new setting takes effect after a reboot.

The software implements an internal software debounce module for handling button inputs more reliably, preventing false triggers caused by mechanical noise. 


