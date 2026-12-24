# Hardware configuration for the Sounds Around Us kit: a Raspberry Pi Pico 2
# wired to a 2.1" 360x360 round GC9B72 smartwatch display, a MAX98357A I2S
# amplifier with a speaker, and two big push buttons, running on 3 AA
# batteries.
#
# Every program in this folder imports this file instead of repeating pin
# numbers, so if you move a wire you change one line here.

from machine import Pin, SPI
import gc9b72
from gc9b72 import color565

# Fonts live in lib/. The display driver has no built-in font.
import vga1_8x16 as SMALL_FONT       # 8 x 16 pixels per letter
import vga1_bold_16x32 as BIG_FONT   # 16 x 32 pixels per letter

# ---------------------------------------------------------------- display
#
#   Display pin   Pico pin
#   -----------   --------
#   SCL / CLK     GP2
#   SDA / MOSI    GP3
#   RST           GP4
#   DC            GP5
#   GND           GND (the pin between GP5 and GP6)
#   CS            GP6
#   BL            GP7
#   VCC           3V3
SPI_ID = 0
SCK_PIN = 2
MOSI_PIN = 3
RST_PIN = 4
DC_PIN = 5
CS_PIN = 6
BL_PIN = 7

# 24 MHz is the fastest SPI clock MicroPython really delivers on the Pico.
# If you see speckles on long wires, step down to 12_000_000.
BAUDRATE = 24_000_000

WIDTH = 360
HEIGHT = 360
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2
SAFE_RADIUS = 168            # the bezel hides anything farther out

# -------------------------------------------------------------- amplifier
#
#   Amp pin   Pico pin   What it does
#   -------   --------   ------------
#   BCLK      GP10       "bit clock": one tick for every bit of audio
#   LRC       GP11       "left/right clock"
#   DIN       GP12       "data in": the audio itself
#   GAIN      GP13       how loud the amp makes it (see GAIN_DB)
#   SD        no wire    connecting it to GND turns the amp OFF
#   VIN       VSYS       NOT VBUS: VBUS is dead when running on batteries
#   GND       GND
#
# CROSS TWO WIRES. The amp board prints its pins in the order LRC, BCLK,
# DIN, GAIN, but MicroPython's I2S needs LRC on the pin right AFTER BCLK.
# So the first two wires trade places: BCLK goes to GP10 and LRC to GP11.
# DIN and GAIN go straight across.
#
# No sound? 04-sound-test.py can find your wiring by ear.
I2S_BCLK_PIN = 10
I2S_LRC_PIN = 11
I2S_DIN_PIN = 12
I2S_GAIN_PIN = 13
I2S_ID = 0

# The GAIN pin sets the amplifier's own loudness: 9 dB when it floats
# (nothing driving it) or 12 dB when it is held at GND.
GAIN_DB = 9

# Software loudness, 0 (silent) to 100. A toddler holds this toy close to
# their ears, so set it with the toy at arm's length and keep it gentle.
VOLUME = 40

# I2S and PCM speech rate. The driver doubles the 8 kHz rate of the sounds.
SAMPLE_RATE = 16000

# ---------------------------------------------------------------- buttons
#
# Each button connects its pin to GND. PULL_UP holds the pin at 1 until a
# press pulls it to 0, so "pressed" reads as 0.
BUTTON_NEXT_PIN = 14
BUTTON_PREVIOUS_PIN = 15

# May a press cut off the question or the sound that is playing? False
# makes the toy finish every clip before it listens to the buttons.
PRESS_STOPS_SOUND = True

# Toddlers bang on buttons. Presses in the first part of each clip are
# ignored, so that a fast series of presses does not silence everything.
LISTEN_AFTER_MS = 500

# ----------------------------------------------------------------- colors
BLACK = 0x0000
WHITE = 0xFFFF
RED = 0xF800
GREEN = 0x07E0
BLUE = 0x001F
YELLOW = 0xFFE0
CYAN = 0x07FF
MAGENTA = 0xF81F
NAVY = color565(16, 32, 88)

# Fill flags for shapes.ellipse() and shapes.poly().
NO_FILL = 0
FILL = 1


def init_display():
    """Start the display and turn on its backlight. Returns the display."""
    spi = SPI(SPI_ID, baudrate=BAUDRATE,
              sck=Pin(SCK_PIN), mosi=Pin(MOSI_PIN))
    return gc9b72.GC9B72(
        spi,
        dc=Pin(DC_PIN, Pin.OUT),
        cs=Pin(CS_PIN, Pin.OUT),
        reset=Pin(RST_PIN, Pin.OUT),
        backlight=Pin(BL_PIN, Pin.OUT),
        rotation=0)


def init_buttons():
    """Set up the two buttons. Returns (next, previous)."""
    return (Pin(BUTTON_NEXT_PIN, Pin.IN, Pin.PULL_UP),
            Pin(BUTTON_PREVIOUS_PIN, Pin.IN, Pin.PULL_UP))


def set_gain(db=GAIN_DB):
    """Set the amplifier's GAIN pin for 9 or 12 dB."""
    if db == 9:
        Pin(I2S_GAIN_PIN, Pin.IN)                # floating
    elif db == 12:
        Pin(I2S_GAIN_PIN, Pin.OUT, value=0)      # held at GND
    else:
        raise ValueError("GAIN_DB must be 9 or 12, not {}".format(db))


def centered_text(display, font, text, y, color=WHITE, background=BLACK):
    """Draw text centered left-to-right on the screen at row y."""
    x = (WIDTH - len(text) * font.WIDTH) // 2
    display.text(font, text, x, y, color, background)
