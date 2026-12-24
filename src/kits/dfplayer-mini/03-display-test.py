# Test 03: Display
# Only the display is needed.
#
# PASS: the colors match the names in the shell, and every screen looks
# right with nothing cut off at the round edge.
#
# If the screen stays dark, check BL (GP7), VCC, and GND. If it lights up
# but shows noise, check SCL (GP2), SDA (GP3), RST (GP4), DC (GP5), and
# CS (GP6).

NAME = "03-display-test.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time

import catalog
import config
import screen

display = config.init_display()

for label, color in (("red", config.RED), ("green", config.GREEN),
                     ("blue", config.BLUE)):
    print(label)
    display.fill(color)
    time.sleep(1)

for category, (name, titles) in enumerate(catalog.CATEGORIES):
    print(name)
    screen.show_category(display, category, name)
    time.sleep(2)
    for number, title in enumerate(titles):
        print("  ", title)
        screen.show_track(display, category, title, number, len(titles))
        time.sleep(1)

print("Done. Did every screen look right?")
