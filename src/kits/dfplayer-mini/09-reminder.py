# Lab 09: Interrupt With a Reminder
# Starts a story, and a few seconds in, cuts in with ADVERT/0001.mp3. The
# story then carries on where it left off.

NAME = "09-reminder.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time

from dfplayer import DFPlayer

AFTER_SECONDS = 5

player = DFPlayer()
try:
    if player.play(2, 1):
        time.sleep(AFTER_SECONDS)
        if player.is_playing():          # an advert needs a playing track
            print("reminder")
            player.advertise(1)
            time.sleep(1)
        player.wait_until_done()
    else:
        print("The story did not start.")
finally:
    player.stop()
