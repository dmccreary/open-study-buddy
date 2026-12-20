# Test 03: Display
# Only the display is needed -- no speaker and no buttons.
#
#   1. Colors     the whole screen turns red, green, blue, then white
#   2. Text       a cyan ring with words inside it
#   3. Pictures   each thing, one second each
#
# PASS: the colors match the names in the shell, the whole ring can be
# seen, and every picture looks right.
#
# If the screen stays dark, check BL (GP7), VCC, and GND. If it lights up
# but shows noise, check SCL (GP2), SDA (GP3), RST (GP4), DC (GP5), and
# CS (GP6).

NAME = "03-display-test.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time

import things
import config
import picture
import shapes

display = config.init_display()

print()
print("1. Colors")
for label, color in (("red", config.RED), ("green", config.GREEN),
                     ("blue", config.BLUE), ("white", config.WHITE)):
    print("  ", label)
    display.fill(color)
    time.sleep(1)

print()
print("2. Text inside a ring")
display.fill(config.BLACK)
shapes.ring(display, config.CENTER_X, config.CENTER_Y, config.SAFE_RADIUS,
            config.CYAN, 3)
config.centered_text(display, config.BIG_FONT, "Sounds Around Us", 150,
                     config.YELLOW)
config.centered_text(display, config.SMALL_FONT, "display test", 194)
time.sleep(3)

print()
print("3. Pictures")
for name, _ in things.THINGS:
    start = time.ticks_ms()
    try:
        picture.show(display, things.picture_file(name), 34)
        print("   {:<12} drawn in {} ms".format(
            name, time.ticks_diff(time.ticks_ms(), start)))
    except OSError:
        print("   {:<12} MISSING -- run upload-code.sh".format(name))
    time.sleep(1)

print()
print("Done. Did the colors, the ring, and every picture look right?")
