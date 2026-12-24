# A small MicroPython driver for the DFPlayer Mini.
#
# Every message, in both directions, is 10 bytes:
#
#   7E FF 06 command feedback high low checksum_high checksum_low EF

import time
from machine import Pin, UART

import config

PLAY_FOLDER = 0x0F
ADVERTISE = 0x13
STOP = 0x16
PAUSE = 0x0E
RESUME = 0x0D
SET_VOLUME = 0x06
ASK_VOLUME = 0x43
ASK_FOLDER_COUNT = 0x4E
FINISHED = 0x3D              # a file on the microSD card ended
ERROR = 0x40

START_MS = 600               # longest wait for BUSY to show a clip started


def frame(command, value=0):
    """Build the 10 bytes for one command."""
    body = bytes((0xFF, 0x06, command, 0x00, value >> 8, value & 0xFF))
    check = -sum(body) & 0xFFFF
    return b"\x7e" + body + bytes((check >> 8, check & 0xFF, 0xEF))


class DFPlayer:
    def __init__(self):
        self.uart = UART(config.UART_ID, baudrate=9600,
                         tx=Pin(config.TX_PIN), rx=Pin(config.RX_PIN))
        self.busy = Pin(config.BUSY_PIN, Pin.IN, Pin.PULL_UP)
        self.received = b""
        wait = config.BOOT_MS - time.ticks_ms()
        if wait > 0:
            time.sleep_ms(wait)
        self.volume(config.VOLUME)

    def send(self, command, value=0):
        self.uart.write(frame(command, value))
        time.sleep_ms(30)        # give the player time before the next one

    def read(self):
        """Return the next message as (command, value), or None."""
        if self.uart.any():
            self.received += self.uart.read()
        while True:
            start = self.received.find(b"\x7e")
            if start < 0:
                self.received = b""
                return None
            self.received = self.received[start:]
            if len(self.received) < 10:
                return None
            message = self.received[:10]
            total = sum(message[1:7]) + (message[7] << 8 | message[8])
            if message[9] == 0xEF and total & 0xFFFF == 0:
                self.received = self.received[10:]
                return message[3], message[5] << 8 | message[6]
            self.received = self.received[1:]    # damaged: look further on

    def ask(self, command, value=0, timeout_ms=500):
        """Send a question and return the answer, or None."""
        while self.read():
            pass                                 # drop old messages
        self.send(command, value)
        start = time.ticks_ms()
        while time.ticks_diff(time.ticks_ms(), start) < timeout_ms:
            message = self.read()
            if message and message[0] == command:
                return message[1]
            if message and message[0] == ERROR:
                return None
            time.sleep_ms(5)
        return None

    def volume(self, level):
        """Set the volume, never above config.MAX_VOLUME."""
        level = max(0, min(level, config.MAX_VOLUME))
        self.send(SET_VOLUME, level)
        return level

    def play(self, folder, track):
        """Play folder 01-99, file 001-255, and wait for it to start.
        Returns False if BUSY never showed that it did."""
        self.send(PLAY_FOLDER, folder << 8 | track)
        start = time.ticks_ms()
        while time.ticks_diff(time.ticks_ms(), start) < START_MS:
            if self.is_playing():
                return True
            time.sleep_ms(5)
        return False

    def is_playing(self):
        return self.busy.value() == config.BUSY_PLAYING

    def wait_until_done(self):
        # BUSY must stay quiet for a moment: it blips around an advert.
        quiet = 0
        while quiet < 10:
            quiet = 0 if self.is_playing() else quiet + 1
            time.sleep_ms(20)

    def advertise(self, number):
        """Cut into the playing track with ADVERT/000n.mp3."""
        self.send(ADVERTISE, number)

    def stop(self):
        self.send(STOP)

    def pause(self):
        self.send(PAUSE)

    def resume(self):
        self.send(RESUME)
