# Test 04: Sound
# Only the amplifier and speaker are needed -- no display, no buttons, and
# no sound files.
#
#   1. One beep        a steady note
#   2. A scale         eight notes going up
#   3. Three volumes   the same note, quiet to loud
#
# The Pico cannot hear, so YOU check this test with your ears.
#
# PASS: you hear a beep, a rising scale, and three beeps getting louder.
#
# If it is silent:
#   - Check VIN and GND on the amplifier and the two speaker wires.
#   - SD must have no wire. Connecting it to GND turns the amplifier off.
#   - Not sure which signal wire is where? Change FIND_WIRING to True and
#     run this again. It tries three wirings and tells you what to put in
#     config.py for the one you hear.

FIND_WIRING = False

NAME = "04-sound-test.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time
from machine import Pin

import config
from speaker import Speaker

SCALE = (("C4", 262), ("D4", 294), ("E4", 330), ("F4", 349),
         ("G4", 392), ("A4", 440), ("B4", 494), ("C5", 523))

# Every way to use GP10-GP13 that MicroPython's I2S allows (LRC right
# after BCLK) and that keeps DIN and GAIN in a likely place.
WIRINGS = (                    # BCLK, LRC, DIN, GAIN
    (10, 11, 12, 13),
    (11, 12, 13, 10),
    (11, 12, 10, 13),
)


def find_wiring():
    print()
    print("Count the beeps. Only the right wiring makes a clean sound.")
    for number, (bclk, lrc, din, gain) in enumerate(WIRINGS, 1):
        print()
        print("{} beep(s) means config.py needs:".format(number))
        print("    I2S_BCLK_PIN = {}".format(bclk))
        print("    I2S_LRC_PIN = {}".format(lrc))
        print("    I2S_DIN_PIN = {}".format(din))
        print("    I2S_GAIN_PIN = {}".format(gain))
        Pin(gain, Pin.IN)                      # leave GAIN floating
        speaker = Speaker(bclk, lrc, din)
        try:
            for _ in range(number):
                speaker.tone(440, 250)
                speaker.rest(200)
        finally:
            speaker.deinit()
        time.sleep(2)
    print()
    print("No beeps at all? Your wires may be in the order printed on the")
    print("amplifier: LRC GP10, BCLK GP11, DIN GP12, GAIN GP13. MicroPython")
    print("cannot use that order. Swap the LRC and BCLK wires and try again.")


def sound_check():
    speaker = Speaker()
    try:
        print()
        print("1. One beep")
        speaker.tone(440, 800)
        speaker.rest(300)
        speaker.wait()

        print()
        print("2. A scale")
        for label, freq in SCALE:
            print("   {}  {} Hz".format(label, freq))
            speaker.tone(freq, 250)
        speaker.rest(300)
        speaker.wait()

        print()
        print("3. Three volumes")
        for percent in (10, 30, 100):
            level = config.VOLUME * percent // 100
            print("   {}% of VOLUME ({})".format(percent, level))
            speaker.tone(440, 400, level)
            speaker.rest(200)
    finally:
        speaker.deinit()
    print()
    print("Done. Did you hear all three parts?")


if FIND_WIRING:
    find_wiring()
else:
    sound_check()
