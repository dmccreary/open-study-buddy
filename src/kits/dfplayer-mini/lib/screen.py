# screen.py -- what the round display shows.
#
# show_category() draws the screen for a new category. show_track() draws
# one song, story or sound. A sound with a file in pictures/ shows that
# picture; everything else shows its category's symbol.

import config
import picture
import shapes

SONGS, STORIES, SOUNDS = 0, 1, 2
BACKGROUNDS = (config.color565(92, 40, 130), config.color565(16, 32, 88),
               config.color565(20, 100, 90))
INK = config.color565(43, 43, 51)
PAGE = config.color565(255, 244, 214)

LINE_LETTERS = 16            # big letters that fit on one line
DOTS_Y = 306


def wrap(text, width=LINE_LETTERS):
    """Split text into lines of at most `width` letters, between words."""
    lines = [""]
    for word in text.split():
        joined = (lines[-1] + " " + word).strip()
        if len(joined) <= width or not lines[-1]:
            lines[-1] = joined
        else:
            lines.append(word)
    return lines


def _note(display, color):
    """Two music notes joined by a beam."""
    for x in (132, 210):
        shapes.ellipse(display, x, 176, 26, 20, color, config.FILL)
        display.fill_rect(x + 16, 72, 10, 104, color)
    display.fill_rect(148, 72, 88, 22, color)


def _book(display, color):
    """An open book."""
    display.fill_rect(90, 82, 180, 116, color)
    display.fill_rect(98, 90, 78, 96, PAGE)
    display.fill_rect(184, 90, 78, 96, PAGE)
    for y in range(106, 176, 16):
        display.fill_rect(110, y, 54, 5, INK)
        display.fill_rect(196, y, 54, 5, INK)


def _bell(display, color):
    """A bell."""
    shapes.circle(display, 180, 118, 48, color, config.FILL,
                  shapes.TOP_HALF)
    display.fill_rect(132, 118, 97, 54, color)
    display.fill_rect(114, 172, 133, 16, color)
    shapes.circle(display, 180, 198, 14, color, config.FILL)
    shapes.circle(display, 180, 68, 10, color, config.FILL)


SYMBOLS = (_note, _book, _bell)


def _symbol(display, category):
    """Fill the screen with the category's color and draw its symbol.
    Returns the background color."""
    background = BACKGROUNDS[category % len(BACKGROUNDS)]
    display.fill(background)
    SYMBOLS[category % len(SYMBOLS)](display, config.YELLOW)
    return background


def show_category(display, category, name):
    background = _symbol(display, category)
    config.centered_text(display, config.BIG_FONT, name.upper(), 232,
                         config.WHITE, background)
    config.centered_text(display, config.SMALL_FONT, "press NEXT to play",
                         282, config.WHITE, background)


def _dots(display, current, count):
    left = config.CENTER_X - 8 * (count - 1)
    for i in range(count):
        x = left + 16 * i
        shapes.circle(display, x, DOTS_Y, 6, config.BLACK, config.FILL)
        if i == current:
            shapes.circle(display, x, DOTS_Y, 4, config.WHITE, config.FILL)


def show_track(display, category, title, number, count):
    """Draw track `number` (counting from 0) of `count`."""
    path = "pictures/" + title.lower().replace(" ", "_") + ".pic"
    try:
        background = picture.show(display, path, 20)
        config.centered_text(display, config.BIG_FONT, title.upper(), 258,
                             INK, background)
    except OSError:                      # no picture for this one
        background = _symbol(display, category)
        for row, line in enumerate(wrap(title)[:2]):
            config.centered_text(display, config.BIG_FONT, line,
                                 222 + 34 * row, config.WHITE, background)
    _dots(display, number, count)
