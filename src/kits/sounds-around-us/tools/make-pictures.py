#!/usr/bin/env python3
"""Draw the pictures and save them as .pic files for the Pico.

    python3 tools/make-pictures.py

Runs on your computer, not on the Pico, and needs Pillow
(pip install pillow). It writes one pictures/<name>.pic for each thing,
plus tools/preview.png, which shows them all so you can check your
drawing. lib/picture.py explains the .pic format.

Every picture is drawn on a 240 x 240 canvas with (120, 120) in the middle.
Keep the drawing within about 110 pixels of the middle.
"""

import struct
import sys
from math import cos, pi, sin
from pathlib import Path

from PIL import Image, ImageDraw

KIT = Path(__file__).resolve().parent.parent
sys.dont_write_bytecode = True
sys.path.insert(0, str(KIT))
from things import THINGS  # noqa: E402

SIZE = 240
SCALE = 4                    # draw big, then shrink, for smooth edges

INK = "#2b2b33"
WHITE = "#ffffff"
SILVER = "#c3cad4"
GRAY = "#8a93a3"


class Pen:
    """Drawing commands that work in 240 x 240 coordinates."""

    def __init__(self, background):
        self.image = Image.new("RGB", (SIZE * SCALE, SIZE * SCALE), background)
        self.draw = ImageDraw.Draw(self.image)

    def oval(self, x, y, rx, ry, color):
        s = SCALE
        self.draw.ellipse(((x - rx) * s, (y - ry) * s,
                           (x + rx) * s, (y + ry) * s), fill=color)

    def box(self, left, top, right, bottom, color, radius=0):
        """A rectangle, with rounded corners if you give a radius."""
        s = SCALE
        self.draw.rounded_rectangle((left * s, top * s, right * s, bottom * s),
                                    radius * s, fill=color)

    def pair(self, dx, y, rx, ry, color):
        """The same oval on the left and right sides of the picture."""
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


def waves(p, x, y, color):
    """Three sound waves spreading out to the right of (x, y)."""
    for reach in (14, 28, 42):
        p.arc(x, y, reach, reach, -42, 42, color, 6)


def doorbell(p):
    gold, light = "#e0a02c", "#ffd98a"
    p.box(52, 26, 138, 214, "#a86f12", 24)
    p.box(58, 32, 132, 208, gold, 19)
    p.oval(95, 120, 29, 29, "#a86f12")
    p.oval(95, 120, 23, 23, WHITE)
    p.oval(95, 120, 13, 13, light)
    p.oval(95, 50, 5, 5, light)
    p.oval(95, 190, 5, 5, light)
    waves(p, 138, 120, INK)


def door(p):
    frame, wood, dark = "#fff4e0", "#d6453f", "#a82f33"
    p.box(46, 14, 194, 222, frame, 6)
    p.box(58, 26, 182, 222, wood)
    for left in (70, 126):
        p.box(left, 40, left + 44, 102, dark, 5)
        p.box(left, 150, left + 44, 208, dark, 5)
    p.oval(168, 128, 9, 9, "#ffd04a")
    # The knocker: a ring hanging from a round plate.
    p.oval(120, 124, 22, 24, "#ffd04a")
    p.oval(120, 124, 13, 15, wood)
    p.oval(120, 103, 10, 10, "#d99a1c")
    p.box(38, 216, 202, 228, "#9aa3ad", 4)


def phone(p):
    red, dark = "#e2383f", "#ad222d"
    p.shape([(78, 92), (162, 92), (206, 188), (206, 204), (34, 204),
             (34, 188)], red)
    p.box(34, 186, 206, 212, dark, 10)
    p.box(80, 70, 94, 100, dark, 3)
    p.box(146, 70, 160, 100, dark, 3)
    # The handset across the top.
    p.box(38, 38, 202, 66, red, 14)
    p.box(26, 40, 76, 88, red, 16)
    p.box(164, 40, 214, 88, red, 16)
    # The dial: ten finger holes around a white middle.
    p.oval(120, 144, 44, 44, WHITE)
    for i in range(10):
        a = 2 * pi * (i + 0.5) / 12 - pi * 0.95
        p.oval(120 + 32 * cos(a), 144 + 32 * sin(a), 7, 7, INK)
    p.oval(120, 144, 17, 17, "#ffd04a")


def microwave(p):
    p.box(40, 188, 66, 200, INK, 3)
    p.box(174, 188, 200, 200, INK, 3)
    p.box(16, 52, 224, 192, SILVER, 12)
    p.box(26, 62, 164, 182, INK, 8)
    p.box(36, 72, 154, 172, "#ffe08a", 6)
    # A bowl of soup with steam, on the glass plate.
    p.oval(95, 156, 46, 6, GRAY)
    p.shape([(62, 124), (128, 124), (116, 152), (74, 152)], "#3f8fe0")
    p.oval(95, 124, 33, 7, "#f08a3c")
    for x in (80, 95, 110):
        p.line([(x, 110), (x + 5, 101), (x - 1, 93), (x + 4, 84)], WHITE, 4)
    p.box(174, 64, 214, 88, "#1f5b3a", 4)
    p.line([(182, 76), (206, 76)], "#63f08d", 5)
    for y in (102, 120, 138):
        for x in (181, 194, 207):
            p.oval(x, y, 5, 5, WHITE)
    p.box(176, 154, 212, 174, "#3fbf62", 6)


def vacuum(p):
    purple, dark = "#8a5bd6", "#5f38a6"
    # The hose goes up from the tank and down to the floor brush.
    p.line([(94, 112), (92, 66), (122, 38), (160, 46), (178, 84),
            (190, 190)], GRAY, 13)
    p.box(150, 188, 224, 210, INK, 8)
    p.oval(88, 146, 64, 52, purple)
    p.box(24, 146, 152, 186, purple, 12)
    p.box(24, 164, 152, 178, dark)
    p.oval(88, 128, 30, 20, "#d9c6ff")
    p.oval(52, 192, 19, 19, INK)
    p.oval(124, 192, 19, 19, INK)
    p.oval(52, 192, 8, 8, SILVER)
    p.oval(124, 192, 8, 8, SILVER)
    # Crumbs waiting to be picked up.
    for x, y in ((178, 222), (196, 220), (210, 224)):
        p.oval(x, y, 4, 4, "#c98a3c")


def toilet(p):
    shade, water = "#cfdbe8", "#6cc5f5"
    p.box(62, 18, 178, 34, shade, 6)
    p.box(68, 32, 172, 104, WHITE, 8)
    p.box(80, 46, 106, 56, GRAY, 5)
    p.shape([(84, 160), (156, 160), (150, 222), (90, 222)], shade)
    p.box(80, 212, 160, 226, WHITE, 6)
    p.oval(120, 142, 72, 46, shade)
    p.oval(120, 134, 72, 44, WHITE)
    p.oval(120, 134, 52, 29, shade)
    p.oval(120, 137, 46, 24, water)
    p.arc(120, 137, 30, 14, 150, 400, WHITE, 5)
    p.arc(120, 138, 14, 6, 330, 580, WHITE, 4)


def clock(p):
    case, dark = "#2f9e8f", "#1d7367"
    p.oval(120, 120, 104, 104, dark)
    p.oval(120, 120, 98, 98, case)
    p.oval(120, 120, 82, 82, WHITE)
    for i in range(12):
        a = 2 * pi * i / 12
        size = 7 if i % 3 == 0 else 4
        p.oval(120 + 70 * cos(a), 120 + 70 * sin(a), size, size, INK)
    p.line([(120, 120), (86, 100)], INK, 11)          # hour hand: 10
    p.line([(120, 120), (152, 72)], INK, 7)           # minute hand
    p.line([(120, 120), (120, 176)], "#e2383f", 4)    # second hand
    p.oval(120, 120, 9, 9, "#e2383f")


def robin(p):
    back, breast = "#6b5d57", "#e8622c"
    p.shape([(60, 148), (10, 178), (22, 196), (84, 178)], "#4a3f3b")
    p.line([(108, 196), (104, 224)], "#d99a1c", 6)
    p.line([(136, 196), (140, 224)], "#d99a1c", 6)
    for x in (104, 140):
        p.line([(x - 12, 226), (x + 14, 226)], "#d99a1c", 5)
    p.oval(116, 140, 70, 62, back)
    p.oval(140, 146, 50, 54, breast)
    p.oval(128, 190, 26, 12, WHITE)
    p.oval(152, 76, 46, 44, "#4a3f3b")
    p.shape([(192, 62), (226, 66), (190, 78)], "#ffc02e")     # open beak
    p.shape([(190, 80), (218, 92), (184, 92)], "#ffc02e")
    p.oval(164, 68, 14, 15, WHITE)
    p.oval(166, 69, 9, 10, INK)
    p.oval(169, 65, 3, 3, WHITE)
    p.oval(88, 142, 38, 28, "#4a3f3b")                        # wing


def car(p):
    blue, dark, glass = "#2f7de0", "#1d57a8", "#d4f0ff"
    p.shape([(58, 112), (84, 62), (156, 62), (190, 112)], blue)
    p.oval(88, 68, 9, 9, blue)
    p.oval(152, 68, 9, 9, blue)
    p.shape([(74, 110), (92, 74), (116, 74), (116, 110)], glass)
    p.shape([(126, 110), (126, 74), (150, 74), (174, 110)], glass)
    p.box(14, 106, 226, 168, blue, 20)
    p.box(14, 144, 226, 168, dark, 10)
    p.box(130, 122, 148, 128, WHITE, 3)
    p.oval(216, 128, 9, 11, "#ffe26a")
    p.box(14, 120, 24, 138, "#e2383f", 4)
    for x in (66, 174):
        p.oval(x, 168, 29, 29, INK)
        p.oval(x, 168, 14, 14, SILVER)


def bicycle(p):
    red = "#e2383f"
    for x in (62, 178):
        p.oval(x, 160, 48, 48, INK)
        p.oval(x, 160, 40, 40, BACKGROUNDS["bicycle"])
        for i in range(4):
            a = pi * i / 4
            dx, dy = 40 * cos(a), 40 * sin(a)
            p.line([(x - dx, 160 - dy), (x + dx, 160 + dy)], GRAY, 2)
        p.oval(x, 160, 7, 7, INK)
    p.line([(62, 160), (94, 98), (160, 98), (114, 160), (62, 160)], red, 9)
    p.line([(94, 98), (114, 160)], red, 9)
    p.line([(178, 160), (154, 70)], red, 9)
    p.line([(94, 98), (88, 78)], INK, 7)
    p.box(64, 68, 112, 82, INK, 7)                            # seat
    p.line([(154, 70), (148, 54), (182, 48)], INK, 8)         # handlebar
    p.oval(114, 160, 13, 13, "#ffc02e")
    # The bell, big enough to see.
    p.oval(150, 38, 17, 17, "#ffc02e")
    p.box(130, 40, 170, 48, "#c98a12", 4)


def train(p):
    green, dark, red = "#2f9e57", "#1f7540", "#e2383f"
    for x, y, r in ((176, 34, 15), (148, 26, 13), (124, 32, 10)):
        p.oval(x, y, r, r, WHITE)
    p.shape([(164, 56), (206, 56), (196, 72), (174, 72)], INK)
    p.box(174, 68, 196, 102, INK)
    p.box(22, 56, 106, 72, red, 6)
    p.box(32, 70, 96, 170, dark)
    p.box(44, 84, 84, 120, "#ffe9a8", 5)
    p.box(92, 96, 212, 156, green, 16)
    p.oval(128, 96, 15, 12, "#ffc02e")
    p.box(150, 96, 158, 156, "#ffc02e")
    p.box(26, 154, 214, 174, red, 4)
    p.shape([(206, 160), (232, 200), (200, 200)], INK)
    p.oval(212, 120, 8, 13, "#ffc02e")
    p.oval(64, 180, 30, 30, INK)
    p.oval(64, 180, 16, 16, red)
    for x in (124, 172):
        p.oval(x, 188, 22, 22, INK)
        p.oval(x, 188, 11, 11, red)
    p.box(14, 210, 226, 216, GRAY, 3)


def fire_engine(p):
    red, dark, glass = "#e2262e", "#aa1720", "#d4f0ff"
    # The ladder on the roof.
    p.line([(18, 74), (138, 74)], SILVER, 6)
    p.line([(18, 92), (138, 92)], SILVER, 6)
    for x in range(28, 136, 18):
        p.line([(x, 74), (x, 92)], SILVER, 4)
    p.box(164, 52, 194, 72, "#2f7de0", 8)                     # blue light
    for x0, y0, x1, y1 in ((156, 50, 146, 42), (179, 42, 179, 28),
                           (202, 50, 212, 42)):
        p.line([(x0, y0), (x1, y1)], "#ffd23e", 5)
    p.box(12, 98, 150, 176, red, 6)
    p.box(142, 70, 226, 176, red, 12)
    p.box(184, 82, 220, 122, glass, 6)
    p.box(152, 82, 176, 122, glass, 6)
    p.box(12, 140, 226, 152, WHITE)
    p.box(12, 160, 226, 178, dark, 6)
    for left in (26, 66, 106):
        p.box(left, 106, left + 32, 132, dark, 4)
    p.oval(220, 162, 6, 7, "#ffd23e")
    for x in (56, 180):
        p.oval(x, 178, 27, 27, INK)
        p.oval(x, 178, 13, 13, SILVER)


# The background color behind each thing.
BACKGROUNDS = {
    "doorbell": "#c9efc2", "door": "#bfe6f5", "phone": "#ffe9a8",
    "microwave": "#a8e0f7", "vacuum": "#d3f0c0", "toilet": "#b9b5ec",
    "clock": "#ffdca8", "robin": "#b5e3a8", "car": "#ffe9a8",
    "bicycle": "#c4ecff", "train": "#8fd3f4", "fire_engine": "#d8f0ff",
}


def to_565(rgb):
    r, g, b = rgb
    return (r & 0xF8) << 8 | (g & 0xFC) << 3 | b >> 3


def pick_colors(big, small):
    """Choose 16 colors. Every color used in the drawing is kept exactly,
    so a small button or bell never turns muddy. The colors left over go to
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
    rows = (len(THINGS) + columns - 1) // columns
    sheet = Image.new("RGB", (columns * SIZE, rows * SIZE), "white")
    for i, (name, _) in enumerate(THINGS):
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
