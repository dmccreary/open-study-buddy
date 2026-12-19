# Test 01: Blink the Onboard LED
# Confirms the Pico 2 itself works before any wiring matters. Nothing else
# is imported, so if this fails the problem is the board, the USB cable, or
# the MicroPython firmware -- not anything you wired.
#
# Pin("LED") works on every Pico. If you have a Pico 2 W and the LED stays
# dark, check that you flashed the RPI_PICO2_W firmware, not RPI_PICO2.
#
# PASS: the LED blinks twice a second. Press Stop (Ctrl-C) to end the test.

NAME = "01-blink-onboard-led.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

from machine import Pin
from time import sleep

led = Pin("LED", Pin.OUT)

while True:
    led.toggle()
    sleep(0.25)
