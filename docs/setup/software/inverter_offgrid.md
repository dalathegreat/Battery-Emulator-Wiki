---
title: "Inverter off grid"
---

# Inverter off grid

An inverter with a full backup function, such as the **Fronius GEN24 Plus** set up for Full Backup, keeps the house running from PV and the battery during a grid outage. Off grid, the battery is what carries the backed up loads, so anything that pauses or opens it - a BMS reset, a restart, a balancing cycle - takes the power away from the house too. Inverters like this switch an output while they run off grid - usually 12 or 24 V, for the relays of the backup switchover. Brought to a GPIO input of the board through an optocoupler, it lets Battery-Emulator:

- raise an event while the inverter runs off grid
- hold back what would take the battery away from the house until the grid is back: the periodic and the MQTT triggered BMS resets, restarts asked for over MQTT or by the inverter, and the balancing cycle of a BYD Atto 3
- set aside a discharge limit sent over MQTT
- raise only a warning, not the error that stops the battery from starting, when the inverter goes missing during the outage

An inverter without such an output can be followed through the grid's own voltage instead, see [Sensing the grid instead](#sensing-the-grid-instead).

!!! note "Unified firmware only"
    The input is a port of the board configuration file, [`inverter_off_grid`](unified_firmware.md#inverter_off_grid), so this works with the [Unified firmware](unified_firmware.md) only.

## How it works

### The input

The optocoupler's output goes to a GPIO input of the board, described in the configuration file by an [`inverter_off_grid`](unified_firmware.md#inverter_off_grid) port. By default the input counts as off grid while it reads high, which is how the optocoupler is wired [below](#optocoupler). `active_low` turns that around, for an input that reads low while the inverter is off grid.

A new level counts once it has held for a second, so contact bounce and the relay coil switching beside the optocoupler are ignored. The port's `return_delay` makes the return to on grid wait longer, for a signal that comes back before the inverter does, see [Sensing the grid instead](#sensing-the-grid-instead). At boot the input is taken as it reads, without waiting, so a board starting during an outage knows it at once.

### Event

| Event | Level | Raised | Cleared |
|---|---|---|---|
| [`INVERTER_OFF_GRID`](events.md#inverter_off_grid) | Info | when the inverter reports running off grid | by itself, when the inverter is back on grid |

While it is active, **Power status** on the [main page](webserver_guide.md#system-status) shows OFF GRID after the usual state, whether the setting below is on or not. 

<img width="800" height="222" alt="image" src="https://github.com/user-attachments/assets/4c4a9922-c662-4d75-a1e0-dc396fe3d1cb" />

The event shows on the [Events page](events.md), and goes out over [MQTT](mqtt.md#event-discovery) like every other event. An info event does not change the system status, so the [status LED](../../hardware/index.md#status-led) does not change either. In the log, and on the [remote syslog](webserver_guide.md#remote-syslog) at Notice severity, the event's message marks the start of the outage, and the line `Inverter back on grid` its end.

With **Keep battery available when inverter goes off grid** on, the message also says that battery maintenance is skipped until the inverter is back on grid: what that covers is [described below](#keep-battery-available-when-inverter-goes-off-grid).

![image](../../images/inverter-offgrid-03.png) 

### Keep battery available when inverter goes off grid

**Keep battery available when inverter goes off grid**, under [Hardware config](webserver_guide.md#hardware-config) on the Settings page, right below the options of the [Periodic BMS Power reset](../hardware/periodic_bms_reset.md#timed-trigger), is on by default. It is only shown when the board configuration enables an `inverter_off_grid` port.

While `INVERTER_OFF_GRID` is active and the setting is on:

- **The periodic BMS reset is skipped** whenever it falls due, and its period starts again from that moment: with **Every 24h**, the next try comes 24 hours later. Unlike **Skip reset for one period if balancing**, there is no limit - an outage of several days skips every reset that falls due during it - and it does not use up the one period the balancing option may skip. It also ends a reset held back by **Defer reset if SOC less than 15%**: the next try is a new one. The log shows `BMS reset: Periodic reset skipped for one period, inverter is off grid.`
- **The `BMSRESET` MQTT command is ignored**, and with it the *BMS Power reset* button in Home Assistant. The log shows `MQTT: BMS reset skipped, inverter is off grid`.
- **The `RESTART` MQTT command is ignored**, and with it the *Reboot Emulator* button in Home Assistant: a restart sets the battery's limits to zero for up to ten seconds before the reboot. The log shows `MQTT: restart skipped, inverter is off grid`.
- **A restart the inverter asks for is declined**, even with **Accept reboot command from inverter** ticked. [`INVERTER_REBOOT_DECLINED`](events.md#inverter_reboot_declined) is raised, as when that option is off, so you can restart Battery-Emulator yourself once the grid is back. The log shows `Restart asked for by the inverter declined, inverter is off grid`, or with a GivEnergy inverter `GivEnergy: restart asked for by the inverter declined, inverter is off grid`. A GivEnergy restart that was accepted before the outage, and is still waiting out its 20 seconds when the inverter goes off grid, is called off the same way.
- **The [balancing cycle of a BYD Atto 3](../../battery/byd_vehicle_atto_3_seal_tang_dolphin_song_and_more.md#cell-balancing) does not open the battery.** A full charge during the outage skips it, and the next full charge after the outage gets it. A cycle that is holding the battery open when the inverter goes off grid closes it again at once. The log shows `BYD balancing: cycle skipped, inverter is off grid`, or `BYD balancing: closing the pack early, inverter is off grid`.
- **A discharge limit sent with the [`SET_LIMITS`](mqtt.md#set_limits) MQTT command is set aside**, and the manual **Max discharge current** from the Settings page applies instead. An automation that holds the battery back for later would otherwise go on holding it back while it is all the house has. The charge limit of the same command still applies. On the main page, the discharge current shows the limit in force: *(Manual)* or *(BMS)*, not *(Remote)*.
- **What is started on the web page still runs**: **Perform a BMS Power reset now** on the Settings page, the reset the Settings page offers after a change of the Nissan LEAF's balancing strategy, a reboot, and a firmware update. Whoever starts them does so on purpose.
- **A missing inverter raises a warning instead of an error.** When the emulator hears nothing from the inverter, `CAN_INVERTER_MISSING` or `MODBUS_INVERTER_MISSING` is normally raised as an error, which stops the battery from starting. During the outage it is raised as a warning instead, and the battery carries on. An error raised before the inverter went off grid counts as a warning from that moment on. This is what [Inverter run entirely offgrid](webserver_guide.md#inverter-config) does all the time; here it applies for the outage, whether that option is ticked or not.

When the inverter is back on grid, the event clears and all of this ends: the periodic reset runs again a full period after the last one skipped, the MQTT commands and the inverter's restart requests work again, the next full charge of a BYD Atto 3 gets its balancing cycle, a remote discharge limit applies again for as long as it is sent, and a missing inverter is an error again - unless **Inverter run entirely offgrid** is ticked, in which case it stays a warning, as that setting asks.

With the setting off, the inverter going off grid only raises the event: everything above runs as it does on grid, and a missing inverter is an error, unless **Inverter run entirely offgrid** is ticked.

The setting takes effect on saving, without a reboot, so it can be switched on or off in the middle of an outage.

!!! note "A reset already running"
    The setting keeps resets and restarts from starting. A reset that is already running when the grid fails runs to its end, so the battery stays paused for the rest of the **Periodic BMS Power reset OFF time**, and a few seconds more. So does a restart already under way.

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

## Fronius GEN24 Full Backup example

### An outage with a GEN24

1. The grid fails. The GEN24 stops feeding in, its grid contactors drop out, and it switches on **Activate backup interlock**, which locks them out. A second later `INVERTER_OFF_GRID` is raised.
2. The GEN24 starts backup power mode, and supplies the house from PV and the battery.
3. A periodic BMS reset falling due now is skipped, and so are the `BMSRESET` and `RESTART` commands. A `SET_LIMITS` discharge limit is set aside.
4. The grid returns. Once the GEN24 finds it stable, it ends backup power mode, switches **Activate backup interlock** off, and reconnects the house to the grid. A second later the event clears, and the log says `Inverter back on grid`.
5. The next periodic BMS reset comes a full period after the last one skipped.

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
2. On the Settings page, under Hardware config, check that **Keep battery available when inverter goes off grid** is ticked - it is by default - and save.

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

### Sensing the grid instead

An inverter without such an output can still be followed through the grid itself: while there is voltage on the grid side of the inverter, it runs on grid, and when the grid is gone, an inverter with a backup function runs the house off grid. A small transformer turns the grid's voltage into 12 V for the [optocoupler](#optocoupler) of the Fronius example:

![Sensing the grid for the off grid input, through a small transformer and an optocoupler](../../images/inverter-offgrid-02.svg)

Take the voltage from the grid side, ahead of the inverter's backup switchover, on a breaker of its own: a backed up circuit stays live through the outage, so it can't tell. 

The transformer can be a DIN rail bell transformer, from its 12 V AC output, or a small 12 V DIN rail power supply, such as a Mean Well HDR-15-12. On an AC output, D2 (1N4007) and C1 (47 µF, 35 V) in front of R1 keep the LED lit through the whole mains cycle; on a DC supply they can stay or go.

!!! note "Three-phase"
    On a three-phase supply, the transformer only catches an outage that takes the phase it's connected to, but not the failure of another phase alone, which may still trigger the off-grid mechanism of the inverter.

The LED is lit while the grid is there, so the input reads high on grid - the other way round from the Fronius example. And the grid comes back before the inverter does: once the grid is steady, the inverter waits a while before it reconnects - grid codes ask for a minute or more - and until then the battery still carries the house. `return_delay` covers that wait: the input has to read on grid for that many seconds, `0` to `300`, before the inverter counts as back on grid. Set it to the time your inverter waits, from its grid code settings or its manual. Longer is the safe side: it only holds back the resets a little longer once the inverter is back.

```json
{
  "type": "inverter_off_grid",
  "name": "Grid sensing",
  "enabled": true,
  "pull": "down",
  "active_low": true,
  "return_delay": 120,
  "gpio": {
    "pin": 38
  }
}
```

A broken wire or a dead supply reads as off grid, so it shows up as the `INVERTER_OFF_GRID` event rather than going unnoticed.

!!! warning "It follows the grid, not the inverter"
    The event is also raised when the grid fails on an inverter without a backup function, and an inverter that leaves the grid for a reason of its own goes unnoticed. Where the inverter has an off grid output of its own, prefer it.
