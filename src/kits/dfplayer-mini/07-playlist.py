# Lab 07: A Playlist
# Plays every song in order. BUSY tells us when to start the next one.

NAME = "07-playlist.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import catalog
from dfplayer import DFPlayer

player = DFPlayer()
title, tracks = catalog.CATEGORIES[0]

try:
    for number, track in enumerate(tracks, 1):
        print(number, track)
        if player.play(1, number):
            player.wait_until_done()
        else:
            print("  did not start")
finally:
    player.stop()
