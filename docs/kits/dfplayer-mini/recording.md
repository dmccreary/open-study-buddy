---
title: "Story and Music Box: Record Your Own Sounds"
description: "Record stories in your own voice, convert them to MP3, name them for the DFPlayer Mini, and keep them a good length for a two-year-old."
---

# Record Your Own Sounds

A voice a child knows is the best thing you can put in this box. This page shows how to record it and get
it onto the card. The [Story Scripts](story-scripts.md) page has ten short stories to read.

## How the Card Is Organized

```text
KIDSMUSIC/
├── 01/            songs
│   ├── 001.mp3
│   └── 002.mp3
├── 02/            stories
│   ├── 001.mp3
│   └── 002.mp3
├── 03/            sounds
│   └── 001.mp3
├── 10/            spoken category names
│   ├── 001.mp3    "Songs"
│   ├── 002.mp3    "Stories"
│   └── 003.mp3    "Sounds"
└── ADVERT/        reminders that interrupt a story
    └── 0001.mp3
```

The rules for names:

- Folders are two digits, and files in them are three digits: `02/007.mp3`.
- Files in `ADVERT` are four digits: `0001.mp3`.
- Number files from `001` with no gaps.
- The folders go at the top level of the card.

The player can't report file names, so `catalog.py` lists the titles. The first title in a category is
`001.mp3`, the second is `002.mp3`, and so on.

## Limits

| What | Limit |
|------|-------|
| Card size | 32 GB |
| Card format | FAT16 or FAT32 |
| Files in one numbered folder | 255 |
| Numbered folders | `01` to `99` |
| Size of one file | The DFPlayer documents give none. FAT32 stops at 4 GB. |
| Title on the screen | Two lines of 16 letters |

File size won't get in your way. At 96 kbps, one minute is about 0.7 MB, so a 16 GB card holds about
370 hours.

## How Long Should a Story Be?

These are rules of thumb for children about two years old, not research findings. Watch your own
listeners and adjust.

| Kind of clip | Good length | Words, read slowly |
|--------------|-------------|--------------------|
| Story | 30 to 90 seconds | 40 to 150 |
| Longer bedtime story | Up to 3 minutes | Up to 300 |
| Song | 30 seconds to 2 minutes | |
| Sound | 2 to 6 seconds | |
| Category name or reminder | 1 to 4 seconds | 1 to 10 |

- Repeat one phrase so the child can join in.
- Use names, animals, sounds and daily routines they know.
- Ask a question, then wait about two seconds for an answer.
- Put the fun part early. A button press replaces the story at once.

## Record

Record **one story per file**.

- **On a phone:** use the voice recorder app (Voice Memos on an iPhone), then send the file to your
  computer.
- **On a Mac:** in QuickTime Player, choose **File → New Audio Recording**.

For a clear recording:

1. Pick a quiet room with soft things in it, such as curtains or a couch.
2. Switch off fans, music and phone alerts.
3. Hold the microphone about 20 cm away, a little to one side of your mouth.
4. Wait one second, then read slowly and warmly.
5. Make a short test and play it back before you record them all.

!!! mascot-tip "Don't Start Over"
    ![Sage giving a tip](../../img/mascot/tip.png){ class="mascot-admonition-img" }
    If you stumble, pause and say the sentence again. Small listeners love a real voice, and a giggle is worth keeping.

## Convert to MP3

You need [ffmpeg](https://ffmpeg.org/) on your computer. Go to `src/kits/dfplayer-mini`. This command
turns a recording into story number 1. It trims the silence at both ends and evens out the loudness:

```bash
mkdir -p sdcard/02 && ffmpeg -y -i ~/Desktop/duck.m4a -af "silenceremove=start_periods=1:start_threshold=-45dB,areverse,silenceremove=start_periods=1:start_threshold=-45dB,areverse,loudnorm=I=-16:TP=-2" -ac 1 -ar 44100 -b:a 96k -map_metadata -1 -id3v2_version 0 sdcard/02/001.mp3
```

Change the two names for each recording: your file after `-i`, and the numbered file at the end. The
`-y` replaces a file that already has that number.

!!! warning "Keep your original recordings"
    Git ignores the `sdcard` folder, so these MP3 files are not backed up with the project. Keep the
    recordings somewhere safe.

## Add the Titles

Open `catalog.py` and list the titles in file-number order:

```python
    ("Stories", ("Where Is the Duck?", "Goodnight Sounds",
                 "Stomp, Clap, Hug")),
```

Record every title you list. `make-card.py` fills a missing file with a computer voice.

## Copy to the Card and Upload

1. Put the card in your computer and run this, using your card's name:

```bash
python3 tools/make-card.py /Volumes/KIDSMUSIC
```

2. Eject the card, and put it in the DFPlayer with the power off.
3. Turn the battery switch off, plug in USB, and upload the new `catalog.py`:

```bash
./upload-code.sh
```

4. Run `02-probe.py`. The number found in each folder should match the number expected.

The copy replaces files with the same number and deletes nothing. If you remove a story, delete its file
from both `sdcard` and the card, then renumber the rest so there are no gaps.
