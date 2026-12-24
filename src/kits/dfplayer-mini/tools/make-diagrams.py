#!/usr/bin/env python3
"""Draw the hookup diagram and schematic for the DFPlayer Mini kit.

    python3 tools/make-diagrams.py

Writes hookup.svg and schematic.svg to docs/kits/dfplayer-mini/img/.
"""

from pathlib import Path

OUT = Path(__file__).resolve().parents[4] / "docs/kits/dfplayer-mini/img"

RED, BLACK, BLUE, GREEN = "#D32F2F", "#222222", "#1565C0", "#2E7D32"
ORANGE, PURPLE, BROWN = "#E65100", "#6A1B9A", "#6D4C41"


class Svg:
    def __init__(self, width, height, title, description, left=0):
        self.parts = [
            f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{left} 0 '
            f'{width - left} {height}" width="{width - left}" '
            f'height="{height}" role="img" '
            'font-family="Helvetica, Arial, sans-serif">',
            f"<title>{title}</title><desc>{description}</desc>",
            f'<rect x="{left}" width="{width - left}" height="{height}" '
            'fill="#fff"/>',
        ]

    def text(self, x, y, words, size=13, anchor="start", color=BLACK,
             bold=False):
        weight = "bold" if bold else "normal"
        self.parts.append(
            f'<text x="{x}" y="{y}" font-size="{size}" fill="{color}" '
            f'text-anchor="{anchor}" font-weight="{weight}">{words}</text>')

    def wire(self, points, color=BLACK, width=3.5):
        path = " ".join(f"{x},{y}" for x, y in points)
        self.parts.append(
            f'<polyline points="{path}" fill="none" stroke="{color}" '
            f'stroke-width="{width}" stroke-linejoin="round" '
            'stroke-linecap="round"/>')

    def rect(self, x, y, w, h, fill="#fff", stroke=BLACK, rx=0, width=2):
        self.parts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" '
            f'fill="{fill}" stroke="{stroke}" stroke-width="{width}"/>')

    def circle(self, x, y, r, fill=BLACK, stroke="none", width=2):
        self.parts.append(
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{fill}" '
            f'stroke="{stroke}" stroke-width="{width}"/>')

    def save(self, name):
        OUT.mkdir(parents=True, exist_ok=True)
        (OUT / name).write_text("\n".join(self.parts) + "\n</svg>\n")
        print("wrote", OUT / name)


def hookup():
    s = Svg(1100, 900, "DFPlayer Mini kit hookup diagram",
            "Pico 2 GP0 goes through a 1 kilohm resistor to DFPlayer RX, "
            "GP1 to TX, GP8 to BUSY, VSYS to VCC and GND to GND. The speaker "
            "joins SPK1 and SPK2. The round display uses GP2 to GP7, 3V3 and "
            "GND. Buttons join GP14 and GP15 to GND. Three "
            "AA batteries feed VSYS through a switch.", left=-420)
    s.text(340, 34, "Story and Music Box: Hookup Diagram", 22, "middle",
           bold=True)

    # Pico 2, USB at the top.
    def pico_y(pin):
        return 180 + 27 * (pin - 1 if pin <= 20 else 40 - pin)

    s.rect(330, 150, 170, 576, "#1F7A4D", "#14532D", 10)
    s.rect(390, 134, 50, 28, "#BDBDBD", "#555", 3)
    s.text(415, 550, "Pico 2", 22, "middle", "#fff", True)
    for pin, label in ((1, "GP0"), (2, "GP1"), (11, "GP8"), (18, "GND"),
                       (19, "GP14"), (20, "GP15"), (39, "VSYS"),
                       (38, "GND"), (4, "GP2"), (5, "GP3"), (6, "GP4"),
                       (7, "GP5"), (8, "GND"), (9, "GP6"), (10, "GP7"),
                       (36, "3V3")):
        left = pin <= 20
        x = 330 if left else 500
        y = pico_y(pin)
        s.circle(x, y, 6, "#FFD54F", "#8D6E00")
        s.text(x + 12 if left else x - 12, y + 5,
               f"{label} ({pin})", 13, "start" if left else "end", "#fff")

    # DFPlayer Mini, card slot toward you, notch at the top.
    s.rect(720, 180, 180, 360, "#1b1b1b", "#000", 6)
    s.circle(810, 180, 16, "#fff")
    s.rect(774, 215, 72, 285, "#B0BEC5", "#607D8B", 4)
    s.text(810, 533, "DFPlayer Mini", 15, "middle", "#fff", True)
    s.text(810, 362, "microSD", 14, "middle", "#263238", True)
    left = ("VCC", "RX", "TX", "DAC_R", "DAC_L", "SPK2", "GND", "SPK1")
    right = ("BUSY", "USB-", "USB+", "ADKEY2", "ADKEY1", "IO2", "GND", "IO1")
    for x, names in ((720, left), (900, right)):
        for i, name in enumerate(names):
            y = 230 + 40 * i
            used = name in ("VCC", "RX", "TX", "SPK1", "SPK2", "BUSY") or (
                name == "GND" and x == 720)
            s.circle(x, y, 7, "#FFD54F" if used else "#777", "#5D4037")
            s.text(x + 11 if x == 720 else x - 11, y + 4, name, 10,
                   "start" if x == 720 else "end",
                   "#fff" if used else "#999", used)

    # Round display, with its header on the right.
    s.rect(-390, 225, 260, 285, "#0D47A1", "#082A63", 10)
    s.circle(-283, 367, 100, "#111", "#B0BEC5", 6)
    s.text(-283, 362, "360 &#215; 360", 17, "middle", "#fff", True)
    s.text(-283, 386, "GC9B72", 14, "middle", "#fff")
    s.text(-260, 537, "2.1 inch round display", 14, "middle", bold=True)
    for name, pin, color in (("SCL", 4, "#F9A825"), ("SDA", 5, "#00838F"),
                             ("RST", 6, PURPLE), ("DC", 7, BROWN),
                             ("GND", 8, BLACK), ("CS", 9, "#C2185B"),
                             ("BL", 10, "#546E7A")):
        y = pico_y(pin)
        s.wire([(-130, y), (330, y)], color)
        s.circle(-130, y, 6, "#FFD54F", "#5D4037")
        s.text(-142, y + 4, name, 12, "end", "#fff", True)
    s.wire([(-130, 477), (-100, 477), (-100, 46), (515, 46),
            (515, pico_y(36)), (500, pico_y(36))], RED)
    s.circle(-130, 477, 6, "#FFD54F", "#5D4037")
    s.text(-142, 481, "VCC", 12, "end", "#fff", True)

    # Power.
    s.wire([(500, pico_y(39)), (560, pico_y(39)), (560, 230), (720, 230)],
           RED)
    s.wire([(500, pico_y(38)), (540, pico_y(38)), (540, 470), (720, 470)])

    # Serial and BUSY, routed over the top of the Pico.
    s.wire([(330, 180), (305, 180), (305, 108), (660, 108), (660, 270),
            (720, 270)], BLUE)
    s.wire([(330, 207), (285, 207), (285, 88), (680, 88), (680, 310),
            (720, 310)], GREEN)
    s.wire([(330, pico_y(11)), (260, pico_y(11)), (260, 66), (940, 66),
            (940, 230), (900, 230)], ORANGE)
    s.rect(555, 98, 60, 20, "#E8D3A2", BROWN, 4)
    for x, band in ((566, "#795548"), (576, "#000"), (586, "#D32F2F"),
                    (602, "#C9A227")):
        s.rect(x, 98, 5, 20, band, "none", width=0)
    s.text(585, 136, "R1  1 k&#937;", 12, "middle", bold=True)

    # Capacitor across VCC and GND.
    s.wire([(610, 230), (610, 352)], RED, 2.5)
    s.wire([(610, 366), (610, 470)], BLACK, 2.5)
    s.wire([(592, 352), (628, 352)], BLACK, 4)
    s.wire([(592, 366), (628, 366)], BLACK, 4)
    s.text(588, 349, "+", 15, "end", RED, True)
    s.text(602, 392, "C1", 12, "end", bold=True)
    s.text(602, 408, "470 &#181;F", 12, "end")

    # Speaker.
    s.wire([(720, 510), (705, 510), (705, 612), (770, 612)], PURPLE)
    s.wire([(720, 430), (690, 430), (690, 648), (770, 648)], BROWN)
    s.rect(770, 596, 34, 68, "#90A4AE")
    s.parts.append('<polygon points="804,596 860,566 860,694 804,664" '
                   f'fill="#CFD8DC" stroke="{BLACK}" stroke-width="2"/>')
    s.text(875, 625, "Speaker", 14, bold=True)
    s.text(875, 644, "8 &#937;, up to 3 W", 12)

    # Buttons.
    s.wire([(330, pico_y(19)), (200, pico_y(19)), (200, 600), (150, 600)],
           BLUE)
    s.wire([(330, pico_y(20)), (220, pico_y(20)), (220, 720), (150, 720)],
           GREEN)
    s.wire([(330, pico_y(18)), (240, pico_y(18)), (240, 548), (60, 548),
            (60, 720), (90, 720)])
    s.wire([(60, 600), (90, 600)])
    for y, name, color in ((600, "NEXT", "#1E88E5"),
                           (720, "CATEGORY", "#43A047")):
        s.rect(90, y - 30, 60, 60, "#ECEFF1", rx=8)
        s.circle(120, y, 20, color, BLACK)
        s.text(120, y + 48, name, 13, "middle", bold=True)

    # Batteries and switch.
    s.wire([(940, 760), (862, 760)], RED)
    s.wire([(818, 760), (560, 760), (560, pico_y(39))], RED)
    s.wire([(940, 820), (540, 820), (540, 470)])
    s.rect(940, 735, 130, 112, "#FFF3E0", rx=6)
    s.text(1005, 790, "3 &#215; AA", 17, "middle", bold=True)
    s.text(1005, 812, "4.5 V", 13, "middle")
    s.text(952, 765, "+", 18, color=RED, bold=True)
    s.text(952, 826, "&#8722;", 18, bold=True)
    s.circle(862, 760, 5)
    s.circle(818, 760, 5)
    s.wire([(862, 760), (822, 738)], BLACK, 4)
    s.text(840, 790, "Switch", 13, "middle", bold=True)

    for x, y in ((560, pico_y(39)), (540, 470), (610, 230), (610, 470),
                 (60, 600)):
        s.circle(x, y, 6)

    s.text(-390, 868, "Dots join wires. Wires that cross without a dot do not "
           "touch. Numbers in brackets are Pico pin numbers.", 13)
    s.text(-390, 888, "Never connect SPK1 or SPK2 to GND. Switch everything "
           "off before you move a wire. Battery switch OFF before USB.", 13, color=RED, bold=True)
    s.save("hookup.svg")


def schematic():
    s = Svg(1100, 1200, "DFPlayer Mini kit schematic",
            "U1 Raspberry Pi Pico 2, U2 DFPlayer Mini, R1 1 kilohm, C1 470 "
            "microfarad, BT1 three AA cells, SW1 NEXT, "
            "SW2 CATEGORY, SW3 power, LS1 speaker and U3 round display.")
    s.text(550, 34, "Story and Music Box: Schematic", 22, "middle", bold=True)

    def ground(x, y):
        s.wire([(x, y), (x, y + 12)], width=2)
        for i, half in enumerate((15, 10, 5)):
            yy = y + 12 + 6 * i
            s.wire([(x - half, yy), (x + half, yy)], width=2)

    def vsys(x, y):
        s.wire([(x, y), (x, y - 16)], width=2)
        s.wire([(x - 14, y - 16), (x + 14, y - 16)], width=2.5)
        s.text(x, y - 23, "VSYS", 13, "middle", RED, True)

    def w(*points):
        s.wire(points, width=2)

    # Power source: BT1 and SW3.
    s.text(60, 90, "Power", 15, bold=True)
    w((90, 150), (90, 120), (160, 120))
    w((196, 120), (370, 120))
    vsys(370, 120)
    for y, half in ((150, 20), (162, 10), (174, 20), (186, 10)):
        w((90 - half, y), (90 + half, y))
    w((90, 186), (90, 210))
    ground(90, 210)
    s.text(55, 154, "+", 16, "middle", bold=True)
    s.text(122, 165, "BT1", 13, bold=True)
    s.text(122, 182, "3 &#215; AA", 12)
    for x in (160, 196):
        s.circle(x, 120, 4, "#fff", BLACK)
    w((163, 117), (193, 103))
    s.text(178, 145, "SW3", 13, "middle", bold=True)

    # U1, the Pico.
    s.rect(330, 250, 180, 850, "#FFFDE7")
    s.text(420, 278, "U1", 15, "middle", bold=True)
    s.text(420, 298, "Raspberry Pi Pico 2", 13, "middle")
    # U2, the DFPlayer.
    s.rect(720, 250, 180, 430, "#FFFDE7")
    s.text(810, 278, "U2", 15, "middle", bold=True)
    s.text(810, 298, "DFPlayer Mini", 13, "middle")

    def pin(x, y, name, number, side):
        """A pin stub from a chip edge at x. side is -1 left or 1 right."""
        w((x, y), (x + 30 * side, y))
        s.text(x - 8 * side, y + 5, name, 13,
               "start" if side < 0 else "end")
        s.text(x + 15 * side, y - 5, str(number), 10, "middle", "#666")

    for y, name, number in ((340, "GP0 TX", 1), (380, "GP1 RX", 2),
                            (420, "GP8", 11)):
        pin(510, y, name, number, 1)
    pin(330, 340, "VSYS", 39, -1)
    pin(330, 440, "GP14", 19, -1)
    pin(330, 540, "GP15", 20, -1)
    pin(330, 640, "GND", "18, 38", -1)

    # U3, the display.
    s.rect(720, 720, 180, 380, "#FFFDE7")
    s.text(810, 748, "U3", 15, "middle", bold=True)
    s.text(810, 768, "GC9B72 display", 13, "middle")
    for i, (gpio, number, name) in enumerate((
            ("GP2", 4, "SCL"), ("GP3", 5, "SDA"), ("GP4", 6, "RST"),
            ("GP5", 7, "DC"), ("GP6", 9, "CS"), ("GP7", 10, "BL"),
            ("3V3", 36, "VCC"))):
        y = 800 + 40 * i
        pin(510, y, gpio, number, 1)
        w((540, y), (690, y))
        w((690, y), (720, y))
        s.text(728, y + 5, name)
    pin(510, 1080, "GND", 8, 1)
    w((540, 1080), (720, 1080))
    s.text(728, 1085, "GND")
    w((620, 1080), (620, 1090))
    s.circle(620, 1080, 4.5)
    ground(620, 1090)

    w((300, 340), (300, 320))
    vsys(300, 320)
    w((300, 640), (300, 650))
    ground(300, 650)

    for y, name, number in ((340, "RX", 2), (380, "TX", 3),
                            (420, "BUSY", 16), (480, "VCC", 1),
                            (640, "GND", "7, 10")):
        pin(720, y, name, number, -1)
    pin(900, 340, "SPK1", 8, 1)
    pin(900, 420, "SPK2", 6, 1)

    # Serial and BUSY.
    w((540, 340), (580, 340))
    s.rect(580, 330, 60, 20)
    w((640, 340), (690, 340))
    s.text(610, 322, "R1  1 k&#937;", 13, "middle", bold=True)
    w((540, 380), (690, 380))
    w((540, 420), (690, 420))

    # DFPlayer power and C1.
    w((690, 480), (620, 480))
    vsys(620, 480)
    w((620, 480), (620, 540))
    w((602, 540), (638, 540))
    w((602, 554), (638, 554))
    w((620, 554), (620, 640))
    w((620, 640), (690, 640))
    w((620, 640), (620, 650))
    ground(620, 650)
    s.circle(620, 480, 4.5)
    s.circle(620, 640, 4.5)
    s.text(598, 536, "+", 15, "end", bold=True)
    s.text(646, 544, "C1", 13, bold=True)
    s.text(646, 560, "470 &#181;F", 12)

    # Speaker.
    w((930, 340), (970, 340), (970, 362), (990, 362))
    w((930, 420), (970, 420), (970, 398), (990, 398))
    s.rect(990, 352, 20, 56)
    s.parts.append('<polygon points="1010,352 1042,328 1042,432 1010,408" '
                   f'fill="#fff" stroke="{BLACK}" stroke-width="2"/>')
    s.text(1016, 456, "LS1", 13, "middle", bold=True)
    s.text(1016, 473, "8 &#937;, &#8804; 3 W", 12, "middle")

    # Buttons.
    for y, ref, name in ((440, "SW1", "NEXT"), (540, "SW2", "CATEGORY")):
        w((300, y), (230, y))
        w((194, y), (130, y), (130, y + 30))
        ground(130, y + 30)
        for x in (194, 230):
            s.circle(x, y, 4, "#fff", BLACK)
        w((192, y - 14), (232, y - 14))
        w((212, y - 14), (212, y - 28))
        s.text(212, y + 24, f"{ref} {name}", 13, "middle", bold=True)

    s.text(40, 1150, "Turn SW3 OFF before you plug in USB.", 13, color=RED,
           bold=True)
    s.text(40, 1175, "Pins of U2 that are not drawn (4, 5, 9, 11 to 15) are "
           "left unconnected.", 13)
    s.save("schematic.svg")


if __name__ == "__main__":
    hookup()
    schematic()
