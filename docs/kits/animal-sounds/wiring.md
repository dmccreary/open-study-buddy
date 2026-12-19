---
title: "Animal Sounds: Wiring and Power"
description: "Connect the display, amplifier, two buttons, and 3 AA batteries to a Raspberry Pi Pico 2, with the two wires that must cross and the power rules that protect the batteries."
---

# Wiring and Power

Unplug the USB cable and switch off the batteries before you move any wire. The breadboard row
numbers below assume that the Pico's pin 1 is in row 1.

[![Wiring diagram. The display uses rows 4 to 10, the amplifier uses rows 14 to 18, and the two buttons use rows 19 and 20. On the right side, the batteries connect through a switch and a diode to VSYS, the amplifier's VIN also goes to VSYS, and the display's VCC goes to 3V3.](img/wiring.svg)](img/wiring.svg)

*Click the diagram to see it larger.*

## The Display

| Display pin | Pico pin | Row |
|-------------|----------|-----|
| SCL | GP2 | 4 |
| SDA | GP3 | 5 |
| RST | GP4 | 6 |
| DC | GP5 | 7 |
| GND | GND | 8 |
| CS | GP6 | 9 |
| BL | GP7 | 10 |
| VCC | 3V3 (pin 36) | 5, right side |
| SDO, TE | no wire | |

These are the same pins the Study Buddy base kit uses, so its
[display harness](../study-buddy-base/wiring-harness.md#harness-1-the-display) plugs straight in.

## The Amplifier

| Amplifier pin | Pico pin | Row |
|---------------|----------|-----|
| BCLK | GP10 | 14 |
| LRC | GP11 | 15 |
| DIN | GP12 | 16 |
| GAIN | GP13 | 17 |
| GND | GND | 18 |
| VIN | VSYS (pin 39) | 2, right side |
| SD | no wire | |

!!! mascot-warning "Cross the First Two Wires"
    ![Sage warning](../../img/mascot/warning.png){ class="mascot-admonition-img" }
    The amplifier board prints its pins as LRC, BCLK, DIN, GAIN, but MicroPython needs LRC on the pin right **after** BCLK. If you plug the wires straight across, the speaker stays silent. Swap the first two, so BCLK goes to GP10 and LRC goes to GP11.

This kit's amplifier is one Pico pin further along than the base kit's, so don't reuse the base kit's
amplifier harness without moving its wires.

Leave SD empty. Connecting it to GND turns the amplifier off. The speaker's two wires go to the
amplifier's screw terminal, and either wire can go on either side.

## The Buttons

| Button | Pico pin | Row | Other leg |
|--------|----------|-----|-----------|
| NEXT | GP14 | 19 | GND |
| PREVIOUS | GP15 | 20 | GND |

No resistors are needed, because the program turns on the Pico's built-in pull-up resistors. If your
button has four legs, use two that are **diagonally** across from each other. The legs come in pairs
that are always joined, and a diagonal pair is never one of them.

## The Batteries

Three AA batteries in a row give about 4.5 V. Connect them like this:

1. Battery **+** to the switch.
2. Switch to the plain end of the diode.
3. The **striped** end of the diode to VSYS (pin 39).
4. Battery **-** to GND (pin 38).

| Pico pin | Has power when |
|----------|----------------|
| VBUS (pin 40) | Only while USB is plugged in |
| VSYS (pin 39) | On batteries or on USB |
| 3V3 (pin 36) | On batteries or on USB |

That table explains two choices. The amplifier's VIN goes to **VSYS**, because on VBUS the toy would
work at your desk and go silent on batteries. The display's VCC goes to **3V3**, which the Pico makes
from VSYS.

!!! mascot-thinking "A Diode Is a One-Way Door"
    ![Sage thinking](../../img/mascot/thinking.png){ class="mascot-admonition-img" }
    USB puts almost 5 V on VSYS, and the batteries are at 4.5 V or less. Without a diode, current would flow backward into the batteries, and ordinary AA cells are not made to be charged. The diode lets battery power out and lets nothing back in.

No diode yet? Then always turn the battery switch **off** before you plug in USB.

## Check Before You Power On

1. BCLK is in row 14, and LRC is in row 15.
2. The amplifier's VIN is on VSYS, not VBUS.
3. The display's VCC is on 3V3.
4. The amplifier's SD pin has no wire.
5. The diode's stripe points toward VSYS.

Next, [load the software and test each part](testing.md).
