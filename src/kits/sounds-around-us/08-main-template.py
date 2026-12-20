# Sounds Around Us -- the game.
#
# Save this file on the Pico as main.py and it starts by itself whenever
# the power switch is turned on.
#
# HOW IT PLAYS
#   1. The start screen says "Sounds Around Us". Press any button.
#   2. A picture appears and the speaker asks "What sound does the
#      doorbell make?"
#   3. Press any button to hear the answer: "Ding, dong!"
#   4. NEXT goes to the next picture, PREVIOUS goes back one, and that
#      picture's question is asked (step 2 again).
#
# Two-year-olds bang on buttons. Presses made while the toy is talking are
# ignored, so every sentence gets finished, and holding a button down
# counts as one press.

NAME = "08-main-template.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import time

import things
import config
import picture
import shapes
from speaker import Speaker

NEXT = 1
PREVIOUS = -1

PICTURE_Y = 20               # top of the picture
NAME_Y = 252                 # top of the name, under the picture
DOTS_Y = 297                 # middle of the row of dots, under the name
NUMBER_Y = 309               # top of the small number, under the dots
DOT_RADIUS = 5
DOT_ROW_WIDTH = 176          # longest the row of dots may be
INK = config.color565(43, 43, 51)
HOUSE = config.color565(255, 190, 90)
ROOF = config.color565(240, 96, 72)
DEBOUNCE_MS = 30

display = config.init_display()
next_button, previous_button = config.init_buttons()
speaker = Speaker()


def wait_for_press():
    """Wait for a new press. Returns NEXT or PREVIOUS."""
    # First wait until both buttons have been up for DEBOUNCE_MS. That
    # skips the end of the last press, and anything still being held.
    up_since = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), up_since) < DEBOUNCE_MS:
        if next_button.value() == 0 or previous_button.value() == 0:
            up_since = time.ticks_ms()
        time.sleep_ms(2)
    while True:
        if next_button.value() == 0:
            return NEXT
        if previous_button.value() == 0:
            return PREVIOUS
        time.sleep_ms(5)


def show_start_screen():
    display.fill(config.NAVY)
    # A house with a door, and sound waves coming out of both sides.
    for reach in (88, 72):
        shapes.ring(display, config.CENTER_X, 96, reach, config.CYAN, 4)
    display.fill_rect(120, 0, 120, 190, config.NAVY)   # keep the sides
    shapes.triangle(display, 180, 34, 124, 88, 236, 88, ROOF, config.FILL)
    display.fill_rect(138, 88, 84, 62, HOUSE)
    display.fill_rect(168, 112, 24, 38, config.NAVY)
    config.centered_text(display, config.BIG_FONT, "Sounds Around Us", 164,
                         config.YELLOW, config.NAVY)
    config.centered_text(display, config.BIG_FONT, "Press any button", 222,
                         config.WHITE, config.NAVY)
    config.centered_text(display, config.BIG_FONT, "to start", 258,
                         config.WHITE, config.NAVY)


def show_position(current, background):
    """Draw one dot per thing, with the current one white, and its
    number (counting from 1) underneath."""
    count = len(things.THINGS)
    spacing = min(16, DOT_ROW_WIDTH // max(1, count - 1))
    left = config.CENTER_X - spacing * (count - 1) // 2
    for i in range(count):
        x = left + i * spacing
        shapes.circle(display, x, DOTS_Y, DOT_RADIUS, config.BLACK,
                      config.FILL)
        if i == current:
            # The black edge keeps the white dot visible on pale screens.
            shapes.circle(display, x, DOTS_Y, DOT_RADIUS - 1, config.WHITE,
                          config.FILL)
    config.centered_text(display, config.SMALL_FONT, str(current + 1),
                         NUMBER_Y, INK, background)


def show_thing(current):
    """Draw the picture, its name, and where it is in the list."""
    name = things.THINGS[current][0]
    try:
        background = picture.show(display, things.picture_file(name),
                                  PICTURE_Y)
    except OSError:
        print("No picture for", things.label(name))
        background = config.WHITE
        display.fill(background)
    config.centered_text(display, config.BIG_FONT,
                         things.label(name).upper(), NAME_Y, INK, background)
    show_position(current, background)


def ask(name):
    """Ask the question. A missing clip must not stop the game."""
    try:
        speaker.play_wav(things.question_file(name))
    except (OSError, ValueError) as error:
        print("Cannot ask about the {}: {}".format(
            things.label(name), error))


def answer(name):
    """Play the sound (twice if it is in PLAY_TWICE)."""
    try:
        things.play_sound(speaker, name)
    except (OSError, ValueError) as error:
        print("Cannot play the {} sound: {}".format(
            things.label(name), error))


def play():
    show_start_screen()
    wait_for_press()

    current = 0
    while True:
        name, says = things.THINGS[current]
        print("What sound does the {} make?".format(things.label(name)))
        show_thing(current)
        ask(name)

        wait_for_press()                  # either button gives the answer
        print("  ", says)
        answer(name)

        # NEXT is +1 and PREVIOUS is -1. The % wraps around at both ends.
        current = (current + wait_for_press()) % len(things.THINGS)


try:
    play()
finally:
    speaker.deinit()
