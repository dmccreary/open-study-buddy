# picture.py -- show a .pic file (made by tools/make-pictures.py).
#
# A full-color 240x240 picture is 115,200 bytes, so twelve would fill nearly
# half of the Pico 2's flash. A .pic file stores 16 colors and then one
# 4-bit color number per pixel, which is 4 times smaller.
#
#   bytes 0-3     "PIC4"
#   bytes 4-7     width and height, 2 bytes each
#   bytes 8-39    16 colors, 2 bytes each, ready to send to the display;
#                 color 0 is the background
#   the rest      two pixels per byte, left pixel in the high half

import struct
import micropython

import config

ROWS = 16                    # rows to read, convert, and send at a time


@micropython.viper
def _expand(source: ptr8, out: ptr16, colors: ptr16, count: int):
    """Turn color numbers into colors. Viper compiles this to machine
    code; plain Python would take over a second per picture."""
    i = 0
    while i < count:
        pair = source[i]
        out[i + i] = colors[pair >> 4]
        out[i + i + 1] = colors[pair & 15]
        i += 1


def show(display, path, y):
    """Fill the screen with the picture's background color, then draw the
    picture centered left-to-right with its top at row y.

    Returns the background color, for drawing text that matches."""
    with open(path, "rb") as f:
        if f.read(4) != b"PIC4":
            raise ValueError(path + " is not a .pic file")
        width, height = struct.unpack(">HH", f.read(4))
        colors = f.read(32)
        background = struct.unpack(">H", colors[0:2])[0]
        display.fill(background)

        x = (config.WIDTH - width) // 2
        packed = bytearray(width // 2 * ROWS)
        pixels = bytearray(width * 2 * ROWS)
        for top in range(0, height, ROWS):
            rows = min(ROWS, height - top)
            f.readinto(packed)
            _expand(packed, pixels, colors, width // 2 * rows)
            display.blit_buffer(memoryview(pixels)[:width * 2 * rows],
                                x, y + top, width, rows)
    return background
