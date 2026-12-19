# Test 07: Play the Animal Sounds
# Plays each animal's sound, one at a time. Needs the speaker and the clips
# in sounds/. The display and buttons are not used. The animals listed in
# PLAY_TWICE in animals.py play their sound two times.
#
# PASS: you could guess each animal with your eyes closed, all the sounds
# are about equally loud, and the shell says none are missing.

NAME = "07-play-animal-sounds.py"
VERSION = "1.1"
print("{} v{}".format(NAME, VERSION))

import time

import animals
from speaker import Speaker

PAUSE_MS = 1000              # quiet time between animals

problems = 0
speaker = Speaker()
try:
    for number, (name, says) in enumerate(animals.ANIMALS, 1):
        print("{:>2}. {:<8} {}".format(number, name, says))
        try:
            animals.play_sound(speaker, name)
        except (OSError, ValueError) as error:
            problems += 1
            print("    cannot play {}: {}".format(
                animals.sound_file(name), error))
        time.sleep_ms(PAUSE_MS)
finally:
    speaker.deinit()

print()
print("Done. {} animals, {} problem(s).".format(
    len(animals.ANIMALS), problems))
