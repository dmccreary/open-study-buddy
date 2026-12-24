---
title: "Story and Music Box: Wiring"
description: "Hookup diagram, schematic and pin tables for connecting a DFPlayer Mini to a Raspberry Pi Pico 2."
---

# Wiring

Unplug the USB cable and switch off the batteries before you move any wire.

## Hookup Diagram

[![Hookup diagram. GP0 goes through a 1 kilohm resistor to RX, GP1 to TX, GP8 to BUSY, VSYS to VCC, and GND to GND. The round display uses GP2 to GP7, 3V3 and GND. The speaker joins SPK1 and SPK2. The buttons join GP14 and GP15 to GND. The batteries feed VSYS through a switch.](img/hookup.svg)](img/hookup.svg)

*Click the diagram to see it larger.*

## Schematic

[![Schematic of the same circuit, with the Pico as U1, the DFPlayer as U2, display U3, resistor R1, capacitor C1, battery BT1, switches SW1 to SW3 and speaker LS1.](img/schematic.svg)](img/schematic.svg)

## The DFPlayer

Hold the board with the card slot facing you and the notch at the top. VCC is the top pin on the left,
and BUSY is the top pin on the right.

| DFPlayer pin | Pico pin | Note |
|--------------|----------|------|
| VCC | VSYS (pin 39) | |
| GND | GND (pin 38) | |
| RX | GP0 (pin 1) | Through the 1 kΩ resistor |
| TX | GP1 (pin 2) | |
| BUSY | GP8 (pin 11) | |
| SPK1 and SPK2 | No Pico pin | The two speaker wires |

!!! mascot-warning "Keep the Speaker off Ground"
    ![Sage warning](../../img/mascot/warning.png){ class="mascot-admonition-img" }
    The amplifier drives both speaker wires, so neither one is a ground. Connecting SPK1 or SPK2 to GND can damage the board. Run both wires straight to the speaker.

## The Display

These are the same pins the Study Buddy base kit uses, so its
[display harness](../study-buddy-base/wiring-harness.md#harness-1-the-display) plugs straight in.

| Display pin | Pico pin |
|-------------|----------|
| SCL | GP2 (pin 4) |
| SDA | GP3 (pin 5) |
| RST | GP4 (pin 6) |
| DC | GP5 (pin 7) |
| GND | GND (pin 8) |
| CS | GP6 (pin 9) |
| BL | GP7 (pin 10) |
| VCC | 3V3 (pin 36) |

## Buttons and Power

| Part | From | To |
|------|------|----|
| NEXT button | GP14 (pin 19) | GND (pin 18) |
| CATEGORY button | GP15 (pin 20) | GND (pin 18) |
| Battery + | Switch | VSYS (pin 39) |
| Battery − | | GND (pin 38) |
| Capacitor | VCC (+ leg) | GND (striped leg) |

!!! warning "Battery switch off before USB"
    This kit has no diode between the batteries and VSYS. If the switch is on while USB is plugged in,
    USB pushes current into the AA cells, which can make them leak or get hot.
