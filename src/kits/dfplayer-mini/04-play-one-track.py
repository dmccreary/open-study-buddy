# Test 04: Play One Track
# Plays folder 01, file 001, and watches the BUSY pin.
#
# PASS: you hear the first song, and the program prints "PASS".

NAME = "04-play-one-track.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time

import config
from dfplayer import DFPlayer

player = DFPlayer()
idle = player.busy.value()
started = player.play(1, 1)
during = player.busy.value()
print("BUSY before: {}  during: {}".format(idle, during))

if started:
    player.wait_until_done()
    print("PASS: the clip started and ended.")
elif during == idle:
    print("BUSY did not change. If you HEAR the song, check the BUSY wire.")
    print("If not, check the card, the speaker, and test 02.")
    print("If BUSY reads 1 only while playing, set BUSY_PLAYING = 1.")
time.sleep_ms(100)
