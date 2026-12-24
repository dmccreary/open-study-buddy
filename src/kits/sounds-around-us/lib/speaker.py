# speaker.py -- play WAV files and simple tones on the MAX98357A amplifier.
#
# play_wav() streams a recording from flash 1024 samples at a time, so a
# long clip needs no more RAM than a short one.
#
# play_wav() and rest() can stop early. Pass a function as "stop" and it is
# called about every 16 ms. As soon as it returns anything true, the sound
# is cut off and that answer is returned.

import micropython
import math
import struct
import time
from array import array
from machine import I2S, Pin

import config

BUFFER_BYTES = 8192          # the I2S driver holds 256 ms of sound
PIECE = 256                  # samples queued between calls to stop()


# Microsoft IMA WAV stores a fresh predictor and step index in each block.
_STEPS = (
    7, 8, 9, 10, 11, 12, 13, 14, 16, 17, 19, 21, 23, 25, 28, 31,
    34, 37, 41, 45, 50, 55, 60, 66, 73, 80, 88, 97, 107, 118, 130,
    143, 157, 173, 190, 209, 230, 253, 279, 307, 337, 371, 408, 449,
    494, 544, 598, 658, 724, 796, 876, 963, 1060, 1166, 1282, 1411,
    1552, 1707, 1878, 2066, 2272, 2499, 2749, 3024, 3327, 3660,
    4026, 4428, 4871, 5358, 5894, 6484, 7132, 7845, 8630, 9493,
    10442, 11487, 12635, 13899, 15289, 16818, 18500, 20350, 22385,
    24623, 27086, 29794, 32767)
_INDEX = (-1, -1, -1, -1, 2, 4, 6, 8)


@micropython.native
def _decode_ima(data, out, volume):
    # Interpolate between samples to keep I2S running at 16 kHz for speech.
    sample = data[0] | (data[1] << 8)
    if sample >= 32768:
        sample -= 65536
    index = data[2]
    if index > 88:
        raise ValueError("Invalid IMA step index")
    steps = _STEPS
    changes = _INDEX
    previous = sample * volume // 100
    out[0] = previous
    pos = 1
    for i in range(4, len(data)):
        byte = data[i]
        for shift in (0, 4):
            code = (byte >> shift) & 15
            magnitude = code & 7
            # IMA rounds each contribution separately.
            step = steps[index]
            delta = step >> 3
            if magnitude & 4:
                delta += step
            if magnitude & 2:
                delta += step >> 1
            if magnitude & 1:
                delta += step >> 2
            if code & 8:
                sample = max(-32768, sample - delta)
            else:
                sample = min(32767, sample + delta)
            index = min(88, max(0, index + changes[magnitude]))
            value = sample * volume // 100
            out[pos] = (previous + value) >> 1
            out[pos + 1] = value
            previous = value
            pos += 2
    out[pos] = previous


class Speaker:
    def __init__(self, bclk=None, lrc=None, din=None):
        """Open the amplifier. With no pins given, uses config.py's."""
        self.rate = config.SAMPLE_RATE
        if bclk is None:
            bclk, lrc, din = (config.I2S_BCLK_PIN, config.I2S_LRC_PIN,
                              config.I2S_DIN_PIN)
            config.set_gain()
        self._pins = (bclk, lrc, din)
        self._open()

    def _open(self):
        bclk, lrc, din = self._pins
        self._ends_at = time.ticks_ms()
        self.audio = I2S(config.I2S_ID, sck=Pin(bclk), ws=Pin(lrc),
                         sd=Pin(din), mode=I2S.TX, bits=16,
                         format=I2S.MONO, rate=self.rate, ibuf=BUFFER_BYTES)

    def cut_off(self):
        """Go silent now, throwing away the sound still in the buffer."""
        self.audio.deinit()
        self._open()

    def _write(self, samples):
        """Queue 16-bit samples. Returns once they are in the buffer."""
        now = time.ticks_ms()
        if time.ticks_diff(self._ends_at, now) < 0:
            self._ends_at = now
        self._ends_at = time.ticks_add(
            self._ends_at, len(samples) * 1000 // self.rate)
        self.audio.write(samples)

    def _write_until(self, samples, stop):
        """Queue samples in small pieces, calling stop() before each one.
        Returns stop()'s answer if it cut the sound off, or None."""
        if stop is None:
            self._write(samples)
            return None
        view = memoryview(samples)
        for start in range(0, len(samples), PIECE):
            answer = stop()
            if answer:
                self.cut_off()
                return answer
            self._write(view[start:start + PIECE])
        return None

    def wait(self, stop=None):
        """Stand still until everything queued has been heard. Returns
        stop()'s answer if it cut the sound off, or None."""
        left = time.ticks_diff(self._ends_at, time.ticks_ms())
        if left <= 0:
            return None
        if stop is None:
            time.sleep_ms(left + 30)
            return None
        ends_at = time.ticks_add(self._ends_at, 30)
        while time.ticks_diff(ends_at, time.ticks_ms()) > 0:
            answer = stop()
            if answer:
                self.cut_off()
                return answer
            time.sleep_ms(5)
        return None

    def rest(self, ms, stop=None):
        """Play silence."""
        return self._write_until(
            array("h", bytes(self.rate * ms // 1000 * 2)), stop)

    def tone(self, freq, ms, volume=None):
        """Play one sine-wave note."""
        volume = config.VOLUME if volume is None else volume
        count = self.rate * ms // 1000
        fade = self.rate // 100              # 10 ms fades, so no clicks
        peak = 32767 * volume / 100
        step = 2 * math.pi * freq / self.rate
        samples = array("h", bytes(count * 2))
        for i in range(count):
            level = min(1.0, i / fade, (count - i) / fade)
            samples[i] = int(peak * level * math.sin(step * i))
        self._write(samples)

    def play_wav(self, path, volume=None, stop=None):
        """Stream mono PCM at the output rate or 8 kHz IMA ADPCM. Returns
        stop()'s answer if it cut the sound off, or None."""
        volume = config.VOLUME if volume is None else volume
        with open(path, "rb") as f:
            size, block_size = self._find_sound(f, path)
            if block_size:
                data = bytearray(block_size)
                # Two output samples per decoded sample, including predictor.
                out = array("h", bytes(4 * (1 + 2 * (block_size - 4))))
                while size:
                    if f.readinto(data) != block_size:
                        raise ValueError("Short IMA block in " + path)
                    _decode_ima(data, out, volume)
                    answer = self._write_until(out, stop)
                    if answer:
                        return answer
                    size -= block_size
            else:
                block = array("h", bytes(2048))
                view = memoryview(block)
                while size:
                    count = min(size, len(block) * 2)
                    chunk = view[:count // 2]
                    if f.readinto(chunk) != count:
                        raise ValueError("Short PCM data in " + path)
                    for i in range(len(chunk)):
                        block[i] = block[i] * volume // 100
                    answer = self._write_until(chunk, stop)
                    if answer:
                        return answer
                    size -= count
        return self.wait(stop)

    def _find_sound(self, f, path):
        """Return data bytes and IMA block size (zero for PCM)."""
        head = f.read(12)
        if head[:4] != b"RIFF" or head[8:12] != b"WAVE":
            raise ValueError(path + " is not a WAV file")
        block_size = None
        while True:
            chunk = f.read(8)
            if len(chunk) != 8:
                raise ValueError("Missing WAV data in " + path)
            size = struct.unpack("<I", chunk[4:])[0]
            if chunk[:4] == b"data":
                if block_size is None or not size or size % (block_size or 2):
                    raise ValueError("Invalid WAV data in " + path)
                return size, block_size
            end = f.tell() + size + (size & 1)
            if chunk[:4] == b"fmt ":
                fmt = f.read(min(size, 20))
                if len(fmt) < 16:
                    raise ValueError("Short WAV format in " + path)
                tag, channels, rate, _, align, bits = struct.unpack("<HHIIHH", fmt[:16])
                if (tag, channels, rate, align, bits) == (1, 1, self.rate, 2, 16):
                    block_size = 0
                elif ((tag, channels, rate, bits) == (17, 1, 8000, 4)
                      and self.rate == 16000 and 8 <= align <= 1024
                      and len(fmt) == 20 and struct.unpack("<H", fmt[18:])[0] == 2 * align - 7):
                    block_size = align
                else:
                    raise ValueError("Unsupported WAV format in " + path)
            f.seek(end)

    def deinit(self):
        """Let the last sound finish, then free the I2S hardware."""
        self.wait()
        self.audio.deinit()
