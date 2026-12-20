# Test 02: Hardware Probe
# Checks everything about this kit that software can check and prints a
# report to the Thonny shell. Run it first on a new board, and again any
# time something stops working.
#
#   1. Board and firmware   which chip and which MicroPython
#   2. Memory               RAM, and room in flash for the clips
#   3. Kit files            are the drivers and settings on the board?
#   4. Thing files          does every thing have its clips and picture?
#   5. Power                the VSYS voltage (plain Pico 2 only)
#   6. Pin plan             do the pins follow the I2S rule, with no repeats?
#   7. Buttons              do both read "not pressed"?
#   8. Display wiring       are the SCL, SDA and BL wires connected?
#
# Nothing here writes to flash or changes a setting, so it is always safe
# to run. A part you have not wired yet shows up as a WARNING, not a crash.
#
# The display and amplifier cannot talk back to the Pico, so tests 03 and
# 04 check them by eye and by ear.

NAME = "02-probe.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import gc
import os
import sys
import time
import machine
from machine import ADC, Pin

warnings = []


def warn(message):
    """Print a problem now, and save it for the summary at the end."""
    warnings.append(message)
    print("  WARNING:", message)


def heading(title):
    print()
    print("=" * 56)
    print(title)
    print("=" * 56)


def exists(path):
    try:
        os.stat(path)
        return True
    except OSError:
        return False


# ---------------------------------------------------------------------
heading("1. Board and firmware")
# ---------------------------------------------------------------------
board = sys.implementation._machine
wireless = "Pico 2 W" in board or "Pico W" in board
print("  board      :", board)
print("  MicroPython:", os.uname().release)
print("  CPU clock  : {} MHz".format(machine.freq() // 1_000_000))
if "RP2350" not in board:
    warn("this kit needs a Pico 2 (RP2350 chip), but this is: " + board)

# ---------------------------------------------------------------------
heading("2. Memory")
# ---------------------------------------------------------------------
gc.collect()
print("  RAM free   : {} KB".format(gc.mem_free() // 1024))
block_size, _, total_blocks, free_blocks = os.statvfs("/")[:4]
print("  flash size : {} KB".format(block_size * total_blocks // 1024))
print("  flash free : {} KB".format(block_size * free_blocks // 1024))

# ---------------------------------------------------------------------
heading("3. Kit files")
# ---------------------------------------------------------------------
# Checked before importing config.py, because a missing driver or font
# would crash that import before this probe could say which one it was.
REQUIRED = ("lib/gc9b72.py", "lib/vga1_8x16.py", "lib/vga1_bold_16x32.py",
            "lib/shapes.py", "lib/speaker.py", "lib/picture.py",
            "config.py", "things.py")
missing = [path for path in REQUIRED if not exists(path)]
for path in REQUIRED:
    print("  {:<8} {}".format("MISSING" if path in missing else "ok", path))
for path in missing:
    warn(path + " is not on the board -- run upload-code.sh")

# ---------------------------------------------------------------------
heading("4. Thing files")
# ---------------------------------------------------------------------
if "things.py" in missing:
    print("  skipped: things.py is missing")
else:
    import things
    for name, _ in things.THINGS:
        lost = [path for path in (things.question_file(name),
                                  things.sound_file(name),
                                  things.picture_file(name))
                if not exists(path)]
        print("  {:<8} {}".format("MISSING" if lost else "ok",
                                 things.label(name)))
        for path in lost:
            warn(path + " is not on the board -- run upload-code.sh")

# ---------------------------------------------------------------------
heading("5. Power")
# ---------------------------------------------------------------------
# On a plain Pico 2, GP29 reads one third of VSYS, and GP24 is 1 while USB
# is plugged in. A Pico 2 W uses both pins for its wireless chip.
if wireless:
    print("  skipped: a Pico 2 W cannot read these pins directly")
else:
    adc = ADC(Pin(29))
    total = 0
    for _ in range(16):
        total += adc.read_u16()
    volts = total / 16 * 3.3 / 65535 * 3
    on_usb = Pin(24, Pin.IN).value() == 1
    print("  VSYS       : {:.2f} V".format(volts))
    print("  USB power  :", "yes" if on_usb else "no")
    if on_usb:
        print("  This is USB power. It does not show the battery level.")
    elif volts < 3.3:
        warn("the batteries are low ({:.2f} V) -- 3 fresh AAs give about "
             "4.5 V".format(volts))

if missing:
    print()
    print("Skipping sections 6-8 until the missing files are uploaded.")
else:
    import config

    # -----------------------------------------------------------------
    heading("6. Pin plan")
    # -----------------------------------------------------------------
    if config.I2S_LRC_PIN == config.I2S_BCLK_PIN + 1:
        print("  ok       amplifier BCLK GP{}, LRC GP{}".format(
            config.I2S_BCLK_PIN, config.I2S_LRC_PIN))
    else:
        warn("LRC must be on the pin right after BCLK, but BCLK is GP{} "
             "and LRC is GP{}".format(config.I2S_BCLK_PIN,
                                      config.I2S_LRC_PIN))

    PLAN = (
        ("display SCL", config.SCK_PIN), ("display SDA", config.MOSI_PIN),
        ("display RST", config.RST_PIN), ("display DC", config.DC_PIN),
        ("display CS", config.CS_PIN), ("display BL", config.BL_PIN),
        ("amp BCLK", config.I2S_BCLK_PIN), ("amp LRC", config.I2S_LRC_PIN),
        ("amp DIN", config.I2S_DIN_PIN), ("amp GAIN", config.I2S_GAIN_PIN),
        ("button NEXT", config.BUTTON_NEXT_PIN),
        ("button PREVIOUS", config.BUTTON_PREVIOUS_PIN),
    )
    used = {}
    for label, pin in PLAN:
        print("  GP{:<3} {}".format(pin, label))
        if pin in used:
            warn("GP{} is used by both {} and {}".format(
                pin, used[pin], label))
        used[pin] = label

    # -----------------------------------------------------------------
    heading("7. Buttons")
    # -----------------------------------------------------------------
    # With nobody touching anything, a 0 means the button is stuck, wired
    # to the wrong pin, or wired to two legs that are always connected.
    time.sleep_ms(5)
    for label, number, pin in zip(
            ("NEXT", "PREVIOUS"),
            (config.BUTTON_NEXT_PIN, config.BUTTON_PREVIOUS_PIN),
            config.init_buttons()):
        if pin.value():
            print("  ok       {:<9} GP{} is not pressed".format(
                label, number))
        else:
            warn("the {} button (GP{}) reads pressed".format(label, number))
    print("  A button with no wire also reads 'not pressed'. Test 05 can")
    print("  tell the difference.")

    # -----------------------------------------------------------------
    heading("8. Display wiring")
    # -----------------------------------------------------------------
    # The display board has its own resistors: SCL and SDA are pulled UP
    # and BL is pulled DOWN. So turn on the Pico's weaker pull each way and
    # see what the pin does. A connected wire holds the pin still; a
    # missing wire lets it follow the Pico.
    def pin_state(number):
        pin = Pin(number, Pin.IN, Pin.PULL_DOWN)
        time.sleep_ms(5)
        when_down = pin.value()
        pin = Pin(number, Pin.IN, Pin.PULL_UP)
        time.sleep_ms(5)
        when_up = pin.value()
        Pin(number, Pin.IN, None)
        if when_down != when_up:
            return "floats"
        return "high" if when_up else "low"

    found = [(label, number, expected, pin_state(number))
             for label, number, expected in (
                 ("SCL", config.SCK_PIN, "high"),
                 ("SDA", config.MOSI_PIN, "high"),
                 ("BL", config.BL_PIN, "low"))]
    if found[0][3] == "floats" and found[1][3] == "floats":
        warn("SCL and SDA both float -- is the display unplugged, or are "
             "its VCC and GND wires loose?")
    else:
        for label, number, expected, state in found:
            if state == expected:
                print("  ok       {:<4} GP{} is connected".format(
                    label, number))
            else:
                warn("{} (GP{}) reads '{}' but should read '{}' -- check "
                     "that wire".format(label, number, state, expected))
    print("  RST, DC and CS cannot be checked this way. If this section is")
    print("  ok but test 03 shows nothing, check those three wires.")

# ---------------------------------------------------------------------
heading("Summary")
# ---------------------------------------------------------------------
if warnings:
    print("{} warning(s):".format(len(warnings)))
    for message in warnings:
        print("  -", message)
else:
    print("Everything software can check looks good.")
