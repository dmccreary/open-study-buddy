# Test 07: Play the Sounds
# Plays each thing's sound, one at a time. Needs the speaker and the clips
# in sounds/. The display and buttons are not used. Anything listed in
# PLAY_TWICE in things.py plays its sound two times.
#
# PASS: you could guess each thing with your eyes closed, all the sounds
# are about equally loud, and the shell says none are missing.

NAME = "07-play-sounds.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time

import things
from speaker import Speaker

PAUSE_MS = 1000              # quiet time between sounds

problems = 0
speaker = Speaker()
try:
    for number, (name, says) in enumerate(things.THINGS, 1):
        print("{:>2}. {:<12} {}".format(number, things.label(name), says))
        try:
            things.play_sound(speaker, name)
        except (OSError, ValueError) as error:
            problems += 1
            print("    cannot play {}: {}".format(
                things.sound_file(name), error))
        time.sleep_ms(PAUSE_MS)
finally:
    speaker.deinit()

print()
print("Done. {} sounds, {} problem(s).".format(len(things.THINGS), problems))
