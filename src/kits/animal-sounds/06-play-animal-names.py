# Test 06: Play the Animal Names
# Asks each animal's question, one animal at a time: "What does the cow
# say?" Every question says the animal's name. Needs the speaker and the
# clips in questions/. The display and buttons are not used.
#
# PASS: every question is clear and matches the name in the shell, and the
# shell says none are missing.

NAME = "06-play-animal-names.py"
VERSION = "1.1"
print("{} v{}".format(NAME, VERSION))

import time

import animals
from speaker import Speaker

PAUSE_MS = 700               # quiet time between animals

problems = 0
speaker = Speaker()
try:
    for number, (name, _) in enumerate(animals.ANIMALS, 1):
        print("{:>2}. {}".format(number, name))
        path = animals.question_file(name)
        try:
            speaker.play_wav(path)
        except (OSError, ValueError) as error:
            problems += 1
            print("    cannot play {}: {}".format(path, error))
        time.sleep_ms(PAUSE_MS)
finally:
    speaker.deinit()

print()
print("Done. {} animals, {} problem(s).".format(
    len(animals.ANIMALS), problems))
