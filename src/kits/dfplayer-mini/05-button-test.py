# Test 05: Buttons
# Prints each press. The DFPlayer is not needed.
#
# PASS: each button prints its own name once per press. Press Stop to end.

NAME = "05-button-test.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time

from buttons import Buttons

buttons = Buttons()
print("Press each button. Waiting...")
while True:
    name = buttons.pressed()
    if name:
        print(name)
    time.sleep_ms(2)
