# Animal Sounds -- the game.
#
# Save this file on the Pico as main.py and it starts by itself whenever
# the power switch is turned on.
#
# HOW IT PLAYS
#   1. The start screen says "Animal Sounds". Press any button.
#   2. An animal appears and the speaker asks "What does the cow say?"
#   3. Press any button to hear the answer: "Moo!"
#   4. NEXT goes to the next animal, PREVIOUS goes back one, and that
#      animal's question is asked (step 2 again).
#
# Two-year-olds bang on buttons. Presses made while the toy is talking are
# ignored, so every sentence gets finished, and holding a button down
# counts as one press.

NAME = "08-main-template.py"
VERSION = "1.2"
print("{} v{}".format(NAME, VERSION))

import time

import animals
import config
import picture
import shapes
from speaker import Speaker

NEXT = 1
PREVIOUS = -1

PICTURE_Y = 20               # top of the animal picture
NAME_Y = 252                 # top of the animal's name, under the picture
DOTS_Y = 297                 # middle of the row of dots, under the name
NUMBER_Y = 309               # top of the small number, under the dots
DOT_RADIUS = 5
DOT_ROW_WIDTH = 176          # longest the row of dots may be
INK = config.color565(43, 43, 51)
PAW = config.color565(255, 190, 90)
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
    # A paw print: one big pad and four toes.
    for x, y, rx, ry in ((180, 110, 34, 27), (134, 82, 13, 18),
                         (164, 58, 14, 20), (196, 58, 14, 20),
                         (226, 82, 13, 18)):
        shapes.ellipse(display, x, y, rx, ry, PAW, config.FILL)
    config.centered_text(display, config.BIG_FONT, "Animal Sounds", 164,
                         config.YELLOW, config.NAVY)
    config.centered_text(display, config.BIG_FONT, "Press any button", 222,
                         config.WHITE, config.NAVY)
    config.centered_text(display, config.BIG_FONT, "to start", 258,
                         config.WHITE, config.NAVY)


def show_position(current, background):
    """Draw one dot per animal, with the current one white, and the
    animal's number (counting from 1) underneath."""
    count = len(animals.ANIMALS)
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


def show_animal(current):
    """Draw the animal's picture, its name, and where it is in the list."""
    name = animals.ANIMALS[current][0]
    try:
        background = picture.show(display, animals.picture_file(name),
                                  PICTURE_Y)
    except OSError:
        print("No picture for", name)
        background = config.WHITE
        display.fill(background)
    config.centered_text(display, config.BIG_FONT, name.upper(), NAME_Y,
                         INK, background)
    show_position(current, background)


def ask(name):
    """Ask the question. A missing clip must not stop the game."""
    try:
        speaker.play_wav(animals.question_file(name))
    except (OSError, ValueError) as error:
        print("Cannot ask about the {}: {}".format(name, error))


def answer(name):
    """Play the animal's sound (twice for the short ones)."""
    try:
        animals.play_sound(speaker, name)
    except (OSError, ValueError) as error:
        print("Cannot play the {} sound: {}".format(name, error))


def play():
    show_start_screen()
    wait_for_press()

    current = 0
    while True:
        name, says = animals.ANIMALS[current]
        print("What does the {} say?".format(name))
        show_animal(current)
        ask(name)

        wait_for_press()                  # either button gives the answer
        print("  ", says)
        answer(name)

        # NEXT is +1 and PREVIOUS is -1. The % wraps around at both ends.
        current = (current + wait_for_press()) % len(animals.ANIMALS)


try:
    play()
finally:
    speaker.deinit()
