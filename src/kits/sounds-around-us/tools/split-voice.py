#!/usr/bin/env python3
"""Split one long voice recording into the spoken questions.

Record yourself reading all the sentences in order, pausing about two
seconds after each one, with any app (QuickTime Player, Voice Memos). Then:

    python3 tools/split-voice.py ~/Desktop/voice.m4a

That writes questions/<name>.wav (16 kHz mono PCM). Needs ffmpeg.

    python3 tools/split-voice.py voice.m4a car train   # file has just these
    python3 tools/split-voice.py voice.m4a --drop 3    # skip the 3rd piece,
                                                       # such as a false start

Nothing in questions/ changes unless the pieces match the sentences.
"""

import argparse
import array
import math
import os
import subprocess
import sys
import wave

KIT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, KIT)
sys.dont_write_bytecode = True
import things  # noqa: E402

RATE = 48000                 # working rate; the clips are made 16 kHz
FRAME = RATE // 50           # 20 ms
PEAK = 0.8                   # loudest sample of each clip, about -2 dB


def read_audio(path):
    """Any audio file as 48 kHz mono 16-bit samples."""
    data = subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error", "-i", path,
         "-af", "highpass=f=80", "-ac", "1", "-ar", str(RATE),
         "-f", "s16le", "pipe:1"],
        stdout=subprocess.PIPE, check=True).stdout
    return array.array("h", data)


def find_pieces(samples, gap):
    """Return [(first, last)] samples of each stretch of speech. Quiet
    shorter than gap seconds stays inside a piece. Stretches with less than
    0.4 s of sound (clicks, coughs, bumps) are ignored."""
    levels = []
    for i in range(0, len(samples) - FRAME + 1, FRAME):
        frame = samples[i:i + FRAME]
        levels.append(math.sqrt(sum(s * s for s in frame) / FRAME))
    if not levels:
        return []
    ranked = sorted(levels)
    noise = ranked[len(ranked) // 5]
    threshold = max(noise * 4, ranked[len(ranked) * 99 // 100] * 0.05, 60)

    pieces = []                      # [first frame, last frame, loud frames]
    for i, level in enumerate(levels):
        if level <= threshold:
            continue
        if pieces and i - pieces[-1][1] <= gap * 50:
            pieces[-1][1] = i
            pieces[-1][2] += 1
        else:
            pieces.append([i, i, 1])
    return [(max(0, first * FRAME - RATE // 10),            # 0.10 s before
             min(len(samples), (last + 1) * FRAME + RATE // 5))  # 0.20 after
            for first, last, loud in pieces if loud >= 20]


def save_clip(samples, path):
    """Set the level and write 16 kHz mono PCM."""
    small = array.array("h", subprocess.run(
        ["ffmpeg", "-hide_banner", "-loglevel", "error",
         "-f", "s16le", "-ar", str(RATE), "-ac", "1", "-i", "pipe:0",
         "-ar", "16000", "-f", "s16le", "pipe:1"],
        input=samples.tobytes(), stdout=subprocess.PIPE, check=True).stdout)
    gain = PEAK * 32767 / max(1, max(abs(s) for s in small))
    fade = 160                                    # 10 ms, so nothing clicks
    out = array.array("h", (
        int(s * gain * min(1, i / fade, (len(small) - 1 - i) / fade))
        for i, s in enumerate(small)))
    with wave.open(path, "wb") as f:
        f.setnchannels(1)
        f.setsampwidth(2)
        f.setframerate(16000)
        f.writeframes(out.tobytes())


def main():
    known = [name for name, _ in things.THINGS]
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("recording")
    parser.add_argument("names", nargs="*", help="default: all, in order")
    parser.add_argument("--drop", type=int, action="append", default=[],
                        help="number of a piece to skip (repeatable)")
    parser.add_argument("--gap", type=float, default=1.0,
                        help="quiet seconds that separate sentences")
    args = parser.parse_args()
    names = args.names or known
    unknown = [name for name in names if name not in known]
    if unknown:
        sys.exit("Unknown: {}. Choose from: {}".format(
            " ".join(unknown), " ".join(known)))
    if not os.path.isfile(args.recording):
        sys.exit("No such file: " + args.recording)

    audio = read_audio(args.recording)
    pieces = find_pieces(audio, args.gap)
    kept = [p for n, p in enumerate(pieces, 1) if n not in args.drop]
    if len(kept) != len(names):
        print("Found {} pieces of speech but expected {}. Nothing was saved."
              .format(len(kept), len(names)))
        for number, (first, last) in enumerate(pieces, 1):
            print("  piece {:2}: at {:6.1f} s, {:.1f} s long".format(
                number, first / RATE, (last - first) / RATE))
        sys.exit("Skip an extra piece with --drop NUMBER. If two sentences "
                 "ran together, try --gap 0.7.")

    for name, (first, last) in zip(names, kept):
        clip = audio[first:last]
        warning = "  TOO LOUD, consider redoing" if max(
            abs(s) for s in clip) >= 32700 else ""
        save_clip(clip, os.path.join(KIT, things.question_file(name)))
        print("  {:<28} {:.1f} s{}".format(
            things.question_file(name), (last - first) / RATE, warning))
    print("Done.")


if __name__ == "__main__":
    main()
