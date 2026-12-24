# Story and Music Box -- the finished toy, with its round display.
#
# Save this file on the Pico as main.py and it starts at power-on.
#
#   CATEGORY   go to the next category and say its name
#   NEXT       play the next track in this category
#
# A press while something is playing replaces it right away.

NAME = "10-main-template.py"
VERSION = "1.1"
print("{} v{}".format(NAME, VERSION))

import time
from machine import Pin

import catalog
import config
import screen
from buttons import Buttons
from dfplayer import DFPlayer

player = DFPlayer()
buttons = Buttons()
display = config.init_display()
led = Pin("LED", Pin.OUT)

category = 0
next_track = [0] * len(catalog.CATEGORIES)     # each one keeps its place

screen.show_category(display, 0, catalog.CATEGORIES[0][0])
player.play(catalog.NAMES_FOLDER, 1)

try:
    while True:
        button = buttons.pressed()
        if button == "category":
            category = (category + 1) % len(catalog.CATEGORIES)
            print(catalog.CATEGORIES[category][0])
            player.play(catalog.NAMES_FOLDER, category + 1)
            screen.show_category(display, category,
                                 catalog.CATEGORIES[category][0])
        elif button == "next":
            tracks = catalog.CATEGORIES[category][1]
            number = next_track[category]
            print("  ", tracks[number])
            player.play(category + 1, number + 1)
            screen.show_track(display, category, tracks[number], number,
                              len(tracks))
            next_track[category] = (number + 1) % len(tracks)
        led.value(1 if player.is_playing() else 0)
        time.sleep_ms(5)
finally:
    player.stop()
    led.value(0)
