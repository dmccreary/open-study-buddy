#!/usr/bin/env python3
"""Build the files for the microSD card from ../catalog.py.

    python3 tools/make-card.py                    # build sdcard/
    python3 tools/make-card.py /Volumes/MYCARD    # build, then copy to a card

Needs ffmpeg. Speech uses the macOS "say" command.

A file that already exists in sdcard/ is never replaced, so put your own
MP3 recordings there under the same numbers. Apple licenses its system
voices for personal, non-commercial use only, so don't publish those clips.
"""

import math
import os
import shutil
import struct
import subprocess
import sys
import tempfile
import wave
from pathlib import Path

KIT = Path(__file__).resolve().parent.parent
CARD = KIT / "sdcard"
SOUNDS = KIT.parent / "sounds-around-us" / "sounds"
sys.dont_write_bytecode = True
sys.path.insert(0, str(KIT))
import catalog  # noqa: E402

RATE = 22050
NOTES = {"C": 262, "D": 294, "E": 330, "F": 349, "G": 392, "A": 440}

# Public domain tunes. A note followed by "-" is held twice as long.
TUNES = {
    "Twinkle Twinkle":
        "C C G G A A G- F F E E D D C- G G F F E E D- G G F F E E D- "
        "C C G G A A G- F F E E D D C-",
    "Mary Had a Little Lamb":
        "E D C D E E E- D D D- E G G- E D C D E E E E D D E D C-",
    "Hot Cross Buns":
        "E D C- E D C- C C C C D D D D E D C-",
}

# Our own very short stories.
STORIES = {
    "The Sleepy Robot":
        "A little robot wanted to stay up all night. It counted the stars. "
        "It counted its own bolts. It tried to count backwards from one "
        "hundred. At ninety two, its eyes blinked. At eighty five, its arms "
        "drooped. At seventy, the little robot was fast asleep.",
    "The Owl Who Listened":
        "A small owl could not find the pond in the dark. So the owl sat "
        "very still and listened. First came the wind in the leaves. Then "
        "a cricket. Then, far away, a frog. The owl flew toward the frog, "
        "and there was the pond, shining under the moon.",
}


def run(*command):
    subprocess.run(command, check=True)


def to_mp3(source, target):
    run("ffmpeg", "-nostdin", "-loglevel", "error", "-i", str(source),
        "-ac", "1", "-ar", str(RATE), "-b:a", "96k", "-map_metadata", "-1",
        "-id3v2_version", "0", str(target))


def tune(notes, path):
    samples = bytearray()
    for note in notes.split():
        length = int(RATE * (0.8 if note.endswith("-") else 0.4))
        step = 2 * math.pi * NOTES[note[0]] / RATE
        for i in range(length):
            fade = min(1.0, i / 300, (length - i) / 2000)
            samples += struct.pack("<h", int(12000 * fade * math.sin(step * i)))
    with wave.open(str(path), "wb") as out:
        out.setnchannels(1)
        out.setsampwidth(2)
        out.setframerate(RATE)
        out.writeframes(bytes(samples))


def speak(text, path):
    run("say", "-v", os.environ.get("VOICE", "Samantha"), "-r", "140",
        "-o", str(path), "--file-format=WAVE", "--data-format=LEI16@22050",
        text)


def make(target, title, text=None):
    """Make one MP3: a tune, a story, a borrowed sound, or spoken text."""
    if target.exists():
        return
    target.parent.mkdir(parents=True, exist_ok=True)
    sound = SOUNDS / (title.lower().replace(" ", "_") + ".wav")
    with tempfile.TemporaryDirectory() as folder:
        wav = Path(folder) / "clip.wav"
        if title in TUNES:
            tune(TUNES[title], wav)
        elif text is None and sound.exists():
            wav = sound
        else:
            speak(text or STORIES.get(title, title), wav)
        to_mp3(wav, target)
    print("  made", target.relative_to(KIT))


def build():
    for folder, (name, titles) in enumerate(catalog.CATEGORIES, 1):
        for number, title in enumerate(titles, 1):
            make(CARD / f"{folder:02}" / f"{number:03}.mp3", title)
        make(CARD / f"{catalog.NAMES_FOLDER:02}" / f"{folder:03}.mp3",
             name, name)
    for number, text in enumerate(catalog.REMINDERS, 1):
        make(CARD / "ADVERT" / f"{number:04}.mp3", "reminder", text)


def copy(volume):
    """Copy sdcard/ onto the card. Nothing already on the card is deleted."""
    if not volume.is_dir():
        sys.exit(f"Error: {volume} is not a folder. Is the card mounted?")
    for source in sorted(CARD.rglob("*.mp3")):
        target = volume / source.relative_to(CARD)
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(source, target)
    if shutil.which("dot_clean"):
        run("dot_clean", "-m", str(volume))     # remove macOS "._" files
    print(f"Copied to {volume}. Eject it before pulling it out.")


if __name__ == "__main__":
    build()
    if len(sys.argv) > 1:
        copy(Path(sys.argv[1]))
