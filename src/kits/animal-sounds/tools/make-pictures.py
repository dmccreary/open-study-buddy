#!/usr/bin/env python3
"""Draw the animal faces and save them as .pic files for the Pico.

    python3 tools/make-pictures.py

Runs on your computer, not on the Pico, and needs Pillow
(pip install pillow). It writes one pictures/<animal>.pic for each animal,
plus tools/preview.png, which shows them all so you can check your
drawing. lib/picture.py explains the .pic format.

Every face is drawn on a 240 x 240 canvas with (120, 120) in the middle.
Keep the drawing within about 110 pixels of the middle.
"""

import struct
import sys
from pathlib import Path

from PIL import Image, ImageDraw

KIT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(KIT))
from animals import ANIMALS  # noqa: E402

SIZE = 240
SCALE = 4                    # draw big, then shrink, for smooth edges

INK = "#2b2b33"
WHITE = "#ffffff"
PINK = "#ff9fb2"


class Pen:
    """Drawing commands that work in 240 x 240 coordinates."""

    def __init__(self, background):
        self.image = Image.new("RGB", (SIZE * SCALE, SIZE * SCALE), background)
        self.draw = ImageDraw.Draw(self.image)

    def oval(self, x, y, rx, ry, color):
        s = SCALE
        self.draw.ellipse(((x - rx) * s, (y - ry) * s,
                           (x + rx) * s, (y + ry) * s), fill=color)

    def pair(self, dx, y, rx, ry, color):
        """The same oval on the left and right sides of the face."""
        self.oval(120 - dx, y, rx, ry, color)
        self.oval(120 + dx, y, rx, ry, color)

    def shape(self, points, color):
        self.draw.polygon([(x * SCALE, y * SCALE) for x, y in points],
                          fill=color)

    def shapes(self, points, color):
        """The same polygon on the left and, mirrored, on the right."""
        self.shape(points, color)
        self.shape([(240 - x, y) for x, y in points], color)

    def line(self, points, color, width):
        s = SCALE
        self.draw.line([(x * s, y * s) for x, y in points], fill=color,
                       width=width * s, joint="curve")
        for x, y in points:
            self.oval(x, y, width / 2, width / 2, color)

    def arc(self, x, y, rx, ry, start, end, color, width):
        s = SCALE
        self.draw.arc(((x - rx) * s, (y - ry) * s, (x + rx) * s, (y + ry) * s),
                      start, end, fill=color, width=width * s)

    def eyes(self, dx, y, r=11):
        self.pair(dx, y, r, r * 1.15, INK)
        for x in (120 - dx, 120 + dx):
            self.oval(x + r * 0.3, y - r * 0.4, r * 0.36, r * 0.36, WHITE)

    def smile(self, y, width=16, height=12, color=INK):
        """Two small curves meeting under the nose."""
        self.arc(120 - width / 2 - 1, y, width / 2 + 2, height, 10, 170,
                 color, 4)
        self.arc(120 + width / 2 + 1, y, width / 2 + 2, height, 10, 170,
                 color, 4)


def cat(p):
    fur, dark = "#f7a64a", "#d97f22"
    p.shapes([(38, 112), (44, 24), (106, 58)], fur)
    p.shapes([(54, 84), (57, 46), (88, 64)], PINK)
    p.oval(120, 128, 88, 78, fur)
    for x in (98, 120, 142):
        p.line([(x, 56), (x, 78)], dark, 8)
    p.eyes(36, 118, 13)
    p.oval(120, 160, 34, 26, "#fff1dc")
    p.shape([(109, 144), (131, 144), (120, 157)], PINK)
    p.smile(160, 18)
    for side in (-1, 1):
        for y0, y1 in ((146, 138), (158, 160), (170, 182)):
            p.line([(120 + side * 48, y0), (120 + side * 102, y1)], INK, 3)


def dog(p):
    fur, dark = "#d9a066", "#8a5a34"
    p.oval(120, 124, 80, 82, fur)
    p.oval(84, 106, 28, 32, "#f3dcc0")
    p.pair(78, 122, 25, 58, dark)
    p.eyes(34, 108, 13)
    p.oval(120, 166, 46, 36, "#f3dcc0")
    p.oval(120, 188, 13, 18, "#f2677c")
    p.oval(120, 146, 18, 13, INK)
    p.oval(114, 141, 5, 3, WHITE)
    p.line([(120, 156), (120, 170)], INK, 4)
    p.smile(168, 28, 12)


def cow(p):
    horn = "#e8d5a8"
    p.shapes([(66, 62), (44, 18), (92, 44)], horn)
    p.pair(90, 84, 28, 16, INK)
    p.pair(88, 85, 17, 9, PINK)
    p.oval(120, 116, 74, 82, WHITE)
    p.oval(83, 92, 29, 36, INK)
    p.oval(154, 54, 22, 15, INK)
    p.oval(86, 100, 17, 19, WHITE)
    p.eyes(34, 100, 12)
    p.oval(120, 172, 64, 42, "#ffb9c6")
    p.pair(26, 164, 8, 11, "#c9667c")
    p.arc(120, 176, 26, 18, 20, 160, "#8c3d50", 5)


def pig(p):
    skin, dark = "#ffa9bd", "#f07f9b"
    p.shapes([(44, 92), (40, 30), (100, 54)], dark)
    p.oval(120, 124, 90, 82, skin)
    p.eyes(42, 104, 12)
    p.pair(62, 142, 14, 10, dark)
    p.oval(120, 140, 36, 27, dark)
    p.pair(13, 140, 7, 11, "#a83f5d")
    p.arc(120, 168, 28, 18, 20, 160, "#a83f5d", 5)


def duck(p):
    yellow, orange = "#ffd93b", "#ff9126"
    for x, y in ((104, 34), (120, 26), (136, 34)):
        p.line([(120, 56), (x, y)], yellow, 11)
    p.oval(120, 124, 82, 82, yellow)
    p.eyes(38, 104, 13)
    p.pair(58, 140, 14, 10, "#ffb35c")
    p.oval(120, 160, 34, 20, "#d96a0f")
    p.oval(120, 146, 52, 18, orange)
    p.pair(10, 140, 3, 4, "#a84e06")


def sheep(p):
    wool, face = WHITE, "#5b4a4f"
    for x, y, r in ((120, 54, 36), (76, 66, 34), (164, 66, 34),
                    (48, 104, 32), (192, 104, 32), (52, 146, 30),
                    (188, 146, 30), (84, 184, 30), (156, 184, 30),
                    (120, 194, 28), (120, 120, 72)):
        p.oval(x, y, r, r, wool)
    p.pair(66, 112, 25, 13, face)
    p.oval(120, 132, 50, 58, face)
    p.oval(120, 78, 40, 22, wool)
    p.pair(20, 120, 14, 16, WHITE)
    p.pair(19, 122, 8, 10, INK)
    p.shape([(111, 152), (129, 152), (120, 162)], PINK)
    p.smile(164, 16, 10, PINK)


def horse(p):
    coat, mane = "#b5733f", "#5e3518"
    p.shapes([(70, 84), (66, 18), (104, 50)], coat)
    p.shapes([(78, 66), (76, 36), (94, 52)], PINK)
    p.oval(120, 98, 62, 64, coat)
    p.shape([(60, 104), (180, 104), (166, 184), (74, 184)], coat)
    p.oval(120, 104, 13, 46, "#fff1dc")
    for x, y, r in ((120, 34, 18), (104, 46, 16), (136, 46, 16),
                    (120, 58, 18)):
        p.oval(x, y, r, r, mane)
    p.eyes(38, 104, 12)
    p.oval(120, 180, 56, 40, "#e3b58a")
    p.pair(24, 170, 8, 11, mane)
    p.arc(120, 184, 28, 18, 20, 160, mane, 5)


def frog(p):
    green, dark = "#6cc644", "#3d8a22"
    p.pair(50, 66, 34, 34, green)
    p.oval(120, 134, 98, 72, green)
    p.pair(50, 64, 23, 23, WHITE)
    p.pair(48, 66, 14, 16, INK)
    p.oval(77, 59, 5, 5, WHITE)
    p.oval(173, 59, 5, 5, WHITE)
    p.pair(72, 142, 13, 9, PINK)
    p.pair(8, 116, 3, 4, dark)
    p.arc(120, 124, 60, 46, 15, 165, dark, 7)


def bee(p):
    yellow = "#ffd02e"
    p.pair(72, 84, 38, 50, "#e9f7ff")
    p.line([(102, 62), (90, 34), (78, 26)], INK, 5)
    p.line([(138, 62), (150, 34), (162, 26)], INK, 5)
    p.oval(78, 26, 8, 8, INK)
    p.oval(162, 26, 8, 8, INK)
    p.shape([(108, 208), (132, 208), (120, 228)], INK)
    p.oval(120, 136, 70, 80, yellow)
    # Stripes: each one is as wide as the body at its own height.
    for top in (160, 188):
        left, right = [], []
        for y in range(top, top + 15):
            half = 70 * (1 - ((y - 136) / 80) ** 2) ** 0.5
            left.append((120 - half, y))
            right.append((120 + half, y))
        p.shape(left + right[::-1], INK)
    p.eyes(28, 106, 13)
    p.pair(46, 130, 11, 8, "#ff9d5c")
    p.arc(120, 122, 20, 18, 20, 160, INK, 5)


def rooster(p):
    red, feathers = "#e2383f", "#fff4e0"
    for x, y, r in ((92, 46, 20), (120, 34, 23), (148, 46, 20)):
        p.oval(x, y, r, r + 6, red)
    p.oval(120, 124, 76, 78, feathers)
    p.eyes(36, 106, 13)
    p.pair(52, 138, 13, 9, "#ffc0a8")
    p.pair(12, 178, 13, 24, red)
    p.shape([(90, 136), (150, 136), (120, 174)], "#ffa51f")
    p.line([(96, 143), (144, 143)], "#d67c00", 4)


def lion(p):
    mane, fur = "#b8601c", "#f7bd54"
    from math import cos, pi, sin
    for i in range(14):
        a = 2 * pi * i / 14
        p.oval(120 + 80 * cos(a), 122 + 80 * sin(a), 26, 26, mane)
    p.oval(120, 122, 84, 84, mane)
    p.pair(52, 72, 19, 19, fur)
    p.pair(52, 73, 10, 10, PINK)
    p.oval(120, 126, 68, 66, fur)
    p.eyes(30, 112, 12)
    p.pair(15, 156, 21, 17, "#fff1dc")
    p.shape([(105, 134), (135, 134), (120, 150)], "#7a3b12")
    p.smile(156, 22, 13)


def owl(p):
    brown, light = "#8e6a4b", "#dcbf9a"
    p.shapes([(44, 92), (46, 24), (104, 60)], brown)
    p.oval(120, 128, 84, 86, brown)
    p.oval(120, 176, 50, 36, light)
    for x, y in ((100, 180), (120, 180), (140, 180), (110, 196), (130, 196)):
        p.arc(x, y, 9, 8, 0, 180, brown, 4)
    p.pair(38, 110, 39, 39, light)
    p.pair(38, 110, 29, 29, WHITE)
    p.eyes(36, 110, 17)
    p.shape([(106, 130), (134, 130), (120, 158)], "#ffa51f")


# The background color behind each animal.
BACKGROUNDS = {
    "cat": "#bfe6f5", "dog": "#c9efc2", "cow": "#9fdc8c", "pig": "#d8f0ff",
    "duck": "#8fd3f4", "sheep": "#a5dd93", "horse": "#ffe9a8",
    "frog": "#c4ecff", "bee": "#a8e0f7", "rooster": "#9ed8f0",
    "lion": "#d3f0c0", "owl": "#b9b5ec",
}


def to_565(rgb):
    r, g, b = rgb
    return (r & 0xF8) << 8 | (g & 0xFC) << 3 | b >> 3


def pick_colors(big, small):
    """Choose 16 colors. Every color used in the drawing is kept exactly,
    so a small beak or tongue never turns muddy. The colors left over go to
    the blended pixels along the edges, which is what makes them smooth."""
    background = big.getpixel((0, 0))
    drawn = [color for _, color in big.getcolors(1 << 24)]
    if len(drawn) > 12:
        sys.exit("Use at most 12 colors in a drawing, not {}.".format(
            len(drawn)))
    drawn.remove(background)
    colors = [background] + drawn
    blended = [c for c in rgb_pixels(small) if c not in colors]
    strip = Image.new("RGB", (len(blended), 1))
    strip.putdata(blended)
    room = 16 - len(colors)
    extra = strip.quantize(room, method=Image.MEDIANCUT).convert("RGB")
    colors += [color for _, color in extra.getcolors()]
    return (colors + [background] * 16)[:16]


def rgb_pixels(image):
    data = image.tobytes()
    return [tuple(data[i:i + 3]) for i in range(0, len(data), 3)]


def save_pic(image, path):
    """Reduce to 16 colors, with the background as color 0, and save."""
    small = image.resize((SIZE, SIZE), Image.LANCZOS)
    colors = pick_colors(image, small)

    nearest = {}
    pixels = []
    for pixel in rgb_pixels(small):
        if pixel not in nearest:
            nearest[pixel] = min(range(16), key=lambda i: sum(
                (a - b) ** 2 for a, b in zip(colors[i], pixel)))
        pixels.append(nearest[pixel])

    data = bytearray(b"PIC4" + struct.pack(">HH", SIZE, SIZE))
    for color in colors:
        data += struct.pack(">H", to_565(color))
    for i in range(0, len(pixels), 2):
        data.append(pixels[i] << 4 | pixels[i + 1])
    path.write_bytes(data)
    return len(data)


def main():
    folder = KIT / "pictures"
    folder.mkdir(exist_ok=True)
    columns = 4
    rows = (len(ANIMALS) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * SIZE, rows * SIZE), "white")
    for i, (name, _) in enumerate(ANIMALS):
        draw = globals().get(name)
        if draw is None or name not in BACKGROUNDS:
            sys.exit("No drawing for '{0}': add a {0}(p) function and a "
                     "BACKGROUNDS color to this file.".format(name))
        pen = Pen(BACKGROUNDS[name])
        draw(pen)
        size = save_pic(pen.image, folder / (name + ".pic"))
        print("  pictures/{:<13} {} bytes".format(name + ".pic", size))
        sheet.paste(pen.image.resize((SIZE, SIZE), Image.LANCZOS),
                    (i % columns * SIZE, i // columns * SIZE))
    sheet.save(KIT / "tools" / "preview.png", optimize=True)


if __name__ == "__main__":
    main()
