---
title: "Inverter off grid"
---

# Inverter off grid

An inverter with a full backup function, such as the **Fronius GEN24 Plus** set up for Full Backup, keeps the house running from PV and the battery during a grid outage. Off grid, the battery is what carries the backed up loads, so the BMS reset that pauses it for a minute or more takes the power away from the house too. Inverters like this switch an output while they run off grid - usually 12 or 24 V, for the relays of the backup switchover. Brought to a GPIO input of the board through an optocoupler, it lets Battery-Emulator:

- raise an event while the inverter runs off grid
- skip the periodic and the MQTT triggered BMS resets until the grid is back
- raise only a warning, not the error that stops the battery from starting, when the inverter goes missing during the outage

!!! note "Unified firmware only"
    The input is a port of the board configuration file, [`inverter_off_grid`](unified_firmware.md#inverter_off_grid), so this works with the [Unified firmware](unified_firmware.md) only.

## How it works

### The input

The optocoupler's output goes to a GPIO input of the board, described in the configuration file by an [`inverter_off_grid`](unified_firmware.md#inverter_off_grid) port. By default the input counts as off grid while it reads high, which is how the optocoupler is wired [below](#optocoupler). `active_low` turns that around, for an input that reads low while the inverter is off grid.

A new level counts once it has held for a second, so contact bounce and the relay coil switching beside the optocoupler are ignored. At boot the input is taken as it reads, so a board starting during an outage knows it at once.

### Event

| Event | Level | Raised | Cleared |
|---|---|---|---|
| `INVERTER_OFF_GRID` | Info | when the inverter reports running off grid | by itself, when the inverter is back on grid |

It shows on the [Events page](webserver_guide.md#events), and goes out over [MQTT](mqtt.md#event-discovery) like every other event. An info event does not change the system status, so the [status LED](../../hardware/index.md#status-led) does not change either. In the log, and on the [remote syslog](webserver_guide.md#remote-syslog) at Notice severity, the event's message marks the start of the outage, and the line `Inverter back on grid` its end.

With **Skip reset when inverter goes off grid** on, the message also says that until the inverter is back on grid, the BMS resets from the schedule or MQTT are skipped and a missing inverter is not treated as an error, as [described below](#skip-reset-when-inverter-goes-off-grid).

### Skip reset when inverter goes off grid

**Skip reset when inverter goes off grid**, under [Hardware config](webserver_guide.md#hardware-config) on the Settings page, right below the options of the [Periodic BMS Power reset](../hardware/periodic_bms_reset.md#timed-trigger), is on by default. It is only shown when the board configuration enables an `inverter_off_grid` port.

While `INVERTER_OFF_GRID` is active and the setting is on:

- **The periodic BMS reset is skipped** whenever it falls due, and its period starts again from that moment: with **Every 24h**, the next try comes 24 hours later. Unlike **Skip reset for one period if balancing**, there is no limit - an outage of several days skips every reset that falls due during it - and it does not use up the one period the balancing option may skip. It also ends a reset held back by **Defer reset if SOC less than 15%**: the next try is a new one. The log shows `BMS reset: Periodic reset skipped for one period, inverter is off grid.`
- **The `BMSRESET` MQTT command is ignored**, and with it the *BMS Power reset* button in Home Assistant. The log shows `MQTT: BMS reset skipped, inverter is off grid`.
- **Perform a BMS Power reset now** on the Settings page still runs the reset: whoever presses it does so on purpose. So does the reset the Settings page offers after a change of the Nissan LEAF's balancing strategy.
- **A missing inverter raises a warning instead of an error.** When the emulator hears nothing from the inverter, `CAN_INVERTER_MISSING` or `MODBUS_INVERTER_MISSING` is normally raised as an error, which stops the battery from starting. During the outage it is raised as a warning instead, and the battery carries on. An error raised before the inverter went off grid counts as a warning from that moment on. This is what [Inverter run entirely offgrid](webserver_guide.md#inverter-config) does all the time; here it applies for the outage, whether that option is ticked or not.

When the inverter is back on grid, the event clears and all of this ends: the periodic reset runs again a full period after the last one skipped, the MQTT command works again, and a missing inverter is an error again - unless **Inverter run entirely offgrid** is ticked, in which case it stays a warning, as that setting asks.

With the setting off, the inverter going off grid only raises the event: the BMS resets run as before, and a missing inverter is an error, unless **Inverter run entirely offgrid** is ticked.

The setting takes effect on saving, without a reboot, so it can be switched on or off in the middle of an outage.

!!! note "A reset already running"
    The setting keeps resets from starting. A reset that is already running when the grid fails runs to its end, so the battery stays paused for the rest of the **Periodic BMS Power reset OFF time**, and a few seconds more.

### An outage with a Fronius GEN24

With the wiring [below](#fronius-gen24-full-backup):

1. The grid fails. The GEN24 stops feeding in, its grid contactors drop out, and it switches on **Activate backup interlock**, which locks them out. A second later `INVERTER_OFF_GRID` is raised.
2. The GEN24 starts backup power mode, and supplies the house from PV and the battery.
3. A periodic BMS reset falling due now is skipped, and so is a `BMSRESET` command.
4. The grid returns. Once the GEN24 finds it stable, it ends backup power mode, switches **Activate backup interlock** off, and reconnects the house to the grid. A second later the event clears, and the log says `Inverter back on grid`.
5. The next periodic BMS reset comes a full period after the last one skipped.

## Wiring

### Optocoupler

The inverter's output is 12 or 24 V, and a GPIO input takes 3.3 V at most. An optocoupler shifts the level, and keeps the inverter's I/O wiring apart from the board: the inverter's ground and the board's ground stay unconnected.

A **PC817** (Sharp), or one of its equivalents, the **EL817** (Everlight) or the **LTV-817** (Lite-On), does the job with a few parts around it, on a piece of stripboard or a DIN rail PCB carrier:

| Part | Value | Purpose |
|---|---|---|
| U1 | PC817, EL817 or LTV-817 | The optocoupler. Pin 1 anode, 2 cathode, 3 emitter, 4 collector. |
| R1 | 3.3 kΩ, ½ W | Sets the LED current: about 3.3 mA from 12 V, and 6.9 mA from 24 V. Suits both, and 24 V +20% as well. |
| D1 | 1N4148 | Across the LED, the other way round. Keeps reverse voltage off the LED: a wiring mistake, or the kick of the relay coil it sits beside. |
| R2 | 10 kΩ | Pull-down on the GPIO, optional: without it the chip's own pull-down holds the input low, but more weakly. |

The phototransistor sits between 3.3 V and the GPIO, so the input reads high while the LED is lit - what the port expects by default. Fit the optocoupler next to the Battery-Emulator board, and run the inverter's 12/24 V signal to it on a twisted pair: the higher voltage stands a long cable run better than the 3.3 V one would.

!!! warning "3.3 V inputs"
    The GPIO inputs take 3.3 V at most. Never wire the inverter's output to the GPIO directly, or through a resistor alone.

Ready made optocoupler modules work too, as long as their input is rated for the voltage of the inverter's output. Many of them pull their output low while the input is lit, through an open collector: wire it between the GPIO and GND, and set `"pull": "up"` and `"active_low": true` on the port. A module with a pull-up resistor of its own may also take `"pull": "none"` - but its pull-up then has to go to the board's 3.3 V, never to a higher voltage.

### Fronius GEN24 Full Backup

In a Full Backup installation with automatic switchover, the GEN24 drives the backup interlock relay **K3** from its I/O terminal. **Activate backup interlock** sets the pin, `IO 0` by default, in the inverter's Backup Power settings, as shown on the [Fronius page](../../inverter/fronius.md#off-gridbackup-configuration). The inverter switches it on when it separates from the failed grid - K3 then keeps the grid contactors from closing again - holds it through backup power mode, and switches it off once the grid is back and stable, before it reconnects. That is the off grid spell, so the optocoupler's input goes beside K3's coil:

![Wiring the off grid signal of a Fronius GEN24 to a Battery-Emulator board](../../images/inverter-offgrid-01.svg)

1. **IO 0** of the GEN24's I/O terminal, where the wire to K3's coil leaves, through R1 to pin 1 of the optocoupler. With a Fronius Backup Controller, its `IO0` terminal carries the same signal.
2. **GND** of the same terminal to pin 2.
3. **3V3** of the board to pin 4.
4. Pin 3 to the GPIO of the `inverter_off_grid` port, and R2 from there to **GND** of the board.

`IO 0` switches the supply of the I/O terminal, 12 V from the inverter itself, or the voltage of an external supply fed into `V+`. An output may give 1 A, so the few milliamps of the optocoupler come on top of K3 without a problem. If **Activate backup interlock** is set to another pin, use that one.

!!! warning "Backup installation"
    K3, the contactors and the wiring of the I/O terminal are part of the backup installation, done by an electrician following the Fronius documentation. The optocoupler only taps the low voltage signal of `IO 0`: it adds nothing to the 230 V side.

### Configuration

Add the port to the board configuration file, with the IO number you wired - IO38 is only an example:

```json
{
  "type": "inverter_off_grid",
  "name": "GEN24 backup interlock",
  "enabled": true,
  "pull": "down",
  "active_low": false,
  "gpio": {
    "pin": 38
  }
}
```

`pull` and `active_low` are at their defaults, which suit the optocoupler as wired above. Then:

1. Upload the file on the [Hardware configuration page](unified_firmware.md#the-hardware-configuration-page). The board reboots, and the page lists the port as **active**.
2. On the Settings page, under Hardware config, check that **Skip reset when inverter goes off grid** is ticked - it is by default - and save.

### Checking the wiring

Before connecting it to the inverter, put 12 V from any supply on the optocoupler's input: + to R1, - to pin 2. After a second `INVERTER_OFF_GRID` shows on the Events page. Take the supply away, and a second later the event clears and the log says `Inverter back on grid`.

At the inverter, the optocoupler's input wire can be moved from `IO 0` to `V+` for the same test, and back.

!!! danger "Move that wire alone"
    `V+` on K3's coil would lock out the grid contactors. Where the optocoupler's wire shares a terminal or a ferrule with K3's, test with a separate supply instead.

Switching off the grid at the main breaker tests the whole chain with a real switchover, where the installation is meant to be tested that way.

## Other inverters

Any inverter works that has an output that is on only while it runs off grid:

- **A 12 or 24 V output**, as on the GEN24: through the optocoupler above. On a 24 V output R1 runs warmer, which its ½ W rating covers.
- **A potential-free relay contact**, closed while off grid: no optocoupler needed. Wire the contact between the GPIO and GND, and set `"pull": "up"` and `"active_low": true`. Relay contacts rated for 1 A or more may not close reliably on the tiny current of the internal pull-up, about 0.1 mA: if the input flickers, add a 1-2.2 kΩ resistor from the GPIO to 3.3 V.
- **An output that is on while the inverter is on grid**, and off while off grid: flip `active_low` from what the wiring would otherwise need.
