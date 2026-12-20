# Test 06: Play the Questions
# Asks each question, one at a time: "What sound does the doorbell make?"
# Every question says the thing's name. Needs the speaker and the clips in
# questions/. The display and buttons are not used.
#
# PASS: every question is clear and matches the name in the shell, and the
# shell says none are missing.

NAME = "06-play-questions.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time

import things
from speaker import Speaker

PAUSE_MS = 700               # quiet time between questions

problems = 0
speaker = Speaker()
try:
    for number, (name, _) in enumerate(things.THINGS, 1):
        print("{:>2}. {}".format(number, things.label(name)))
        path = things.question_file(name)
        try:
            speaker.play_wav(path)
        except (OSError, ValueError) as error:
            problems += 1
            print("    cannot play {}: {}".format(path, error))
        time.sleep_ms(PAUSE_MS)
finally:
    speaker.deinit()

print()
print("Done. {} questions, {} problem(s).".format(
    len(things.THINGS), problems))
