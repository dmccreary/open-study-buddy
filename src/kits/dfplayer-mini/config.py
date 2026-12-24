# Hardware configuration for the DFPlayer Mini kit (Story and Music Box):
# a Raspberry Pi Pico 2, a DFPlayer Mini with a microSD card and a speaker,
# a 2.1" 360x360 round GC9B72 smartwatch display, and two push buttons.
#
# Every program in this folder imports this file instead of repeating pin
# numbers, so if you move a wire you change one line here.
#
#   DFPlayer pin   Pico pin
#   ------------   --------
#   VCC            VSYS (pin 39)
#   GND            GND  (pin 38)
#   RX             GP0  (pin 1), through a 1 kilohm resistor
#   TX             GP1  (pin 2)
#   BUSY           GP8  (pin 11)
#   SPK1, SPK2     the two speaker wires. NEVER connect either one to GND.

from machine import Pin, SPI
import gc9b72
from gc9b72 import color565

# Fonts live in lib/. The display driver has no built-in font.
import vga1_8x16 as SMALL_FONT       # 8 x 16 pixels per letter
import vga1_bold_16x32 as BIG_FONT   # 16 x 32 pixels per letter

UART_ID = 0
TX_PIN = 0                   # Pico sends here (to the DFPlayer's RX)
RX_PIN = 1                   # Pico listens here (to the DFPlayer's TX)
BUSY_PIN = 8

# The level on BUSY while a clip is playing. 04-play-one-track.py checks it.
BUSY_PLAYING = 0

# Buttons connect their pin to GND, so "pressed" reads as 0.
BUTTON_NEXT_PIN = 14
BUTTON_CATEGORY_PIN = 15
DEBOUNCE_MS = 30

# Volume runs from 0 to 30, and the DFPlayer powers on at 30, which is very
# loud. Set MAX_VOLUME with the toy at arm's length: no program goes above it.
MAX_VOLUME = 26
VOLUME = 22

# The DFPlayer needs this long after power-on to read the card.
BOOT_MS = 3000

# ---------------------------------------------------------------- display
#
#   Display pin   Pico pin
#   -----------   --------
#   SCL / CLK     GP2
#   SDA / MOSI    GP3
#   RST           GP4
#   DC            GP5
#   GND           GND (pin 8)
#   CS            GP6
#   BL            GP7
#   VCC           3V3 (pin 36)
SPI_ID = 0
SCK_PIN = 2
MOSI_PIN = 3
RST_PIN = 4
DC_PIN = 5
CS_PIN = 6
BL_PIN = 7

# If you see speckles on long wires, step down to 12_000_000.
BAUDRATE = 24_000_000

WIDTH = 360
HEIGHT = 360
CENTER_X = WIDTH // 2
CENTER_Y = HEIGHT // 2
SAFE_RADIUS = 168            # the bezel hides anything farther out

BLACK = 0x0000
WHITE = 0xFFFF
RED = 0xF800
GREEN = 0x07E0
BLUE = 0x001F
YELLOW = 0xFFE0
CYAN = 0x07FF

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


def centered_text(display, font, text, y, color=WHITE, background=BLACK):
    """Draw text centered left-to-right on the screen at row y."""
    x = (WIDTH - len(text) * font.WIDTH) // 2
    display.text(font, text, x, y, color, background)
