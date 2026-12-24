# Lab 06: Volume
# A song plays over and over. NEXT turns it up and CATEGORY turns it down.
# Watch the shell: the volume stops at MAX_VOLUME. Press Stop to end.

NAME = "06-volume.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time

import config
from buttons import Buttons
from dfplayer import DFPlayer

player = DFPlayer()
buttons = Buttons()
level = config.VOLUME

try:
    while True:
        if not player.is_playing():
            player.play(1, 1)
        name = buttons.pressed()
        if name:
            level = player.volume(level + (1 if name == "next" else -1))
            print("volume", level)
        time.sleep_ms(5)
finally:
    player.stop()
