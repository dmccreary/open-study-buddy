# Test 05: Buttons
# Prints every press and release of the two buttons in the Thonny shell.
# Only the buttons are needed. The onboard LED lights while either button
# is held.
#
#   NEXT       GP14   (other leg to GND)
#   PREVIOUS   GP15   (other leg to GND)
#
# PASS: press and release each button once. The test prints PASS when it
# has seen both, then keeps running. Press Stop (Ctrl-C) to end it.
#
# If the names are backwards, swap the two BUTTON_ numbers in config.py.
# If a button always reads pressed, you are probably using two legs that
# are joined inside the button: use two legs diagonally across from each
# other instead.

NAME = "05-button-test.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time
from machine import Pin

import config

DEBOUNCE_MS = 30             # ignore changes that come faster than this

led = Pin("LED", Pin.OUT)
buttons = config.init_buttons()
labels = ("NEXT", "PREVIOUS")
pins = (config.BUTTON_NEXT_PIN, config.BUTTON_PREVIOUS_PIN)

pressed = [False, False]
last_change = [0, 0]
released_count = [0, 0]
passed = False

print()
print("Press each button. Waiting...")

while True:
    now = time.ticks_ms()
    for i in range(2):
        is_down = buttons[i].value() == 0
        if is_down == pressed[i] or \
                time.ticks_diff(now, last_change[i]) < DEBOUNCE_MS:
            continue
        held_ms = time.ticks_diff(now, last_change[i])
        pressed[i] = is_down
        last_change[i] = now
        if is_down:
            print("{:<9} GP{} pressed".format(labels[i], pins[i]))
        else:
            released_count[i] += 1
            print("{:<9} GP{} released after {} ms".format(
                labels[i], pins[i], held_ms))
    led.value(1 if any(pressed) else 0)

    if not passed and all(released_count):
        passed = True
        print()
        print("PASS: both buttons work. Keep pressing, or press Stop.")
        print()
    time.sleep_ms(2)
