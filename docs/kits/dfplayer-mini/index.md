---
title: "DFPlayer Mini Kit: Story and Music Box"
description: "Use a Raspberry Pi Pico 2 a DFPlayer Mini microSD player board and a round display to build a box that plays songs, stories and sounds."
---

# Story and Music Box Kit

![Top of the DFPlayer Mini board, showing its microSD card slot and two rows of eight pins.](dfplayer-mini-top.jpg){ width="360" }

!!! mascot-welcome "A Whole Library of Sound"
    ![Sage waving welcome](../../img/mascot/welcome.png){ class="mascot-admonition-img" }
    Songs, stories and train whistles can all fit on a card smaller than your fingernail. You will build a box that plays them at the press of a button. Let's listen closely!

The **Story and Music Box** uses a DFPlayer Mini, a small board that reads MP3 files from a microSD
card and drives a speaker by itself. The Pico says which file to play and draws on a round 360 x 360
screen.

![Seven screens from the box: a music note for Songs, a book for Stories, a bell for Sounds, two titles, a robin and a fire engine. Dots show the place in each list.](img/screens.png)

*The screens, drawn by the kit's code on a computer.*

!!! note "New kit"
    Sound, both buttons, volume and the display have been tested on real hardware. The playlist,
    folder and reminder labs (07 to 09) and battery power have not.

## What the Board Can Do

| Feature | Detail |
|---------|--------|
| Audio | MP3 files, 8 to 48 kHz |
| Card | microSD, up to 32 GB, FAT16 or FAT32 |
| Speaker | Built-in amplifier for one speaker up to 3 W |
| Control | Play, pause, stop, loop and 31 volume levels (0 to 30) |
| Interrupt | A short clip can cut into a track, which then carries on |
| Feedback | A BUSY pin and serial messages |
| Power | 3.2 to 5 V |

It can't record, play sounds that the Pico makes, or send the card's files to the Pico.

![Underside of the board. The large chip at the top is the YX5200 decoder, and the eight-pin chip at the bottom is the amplifier.](dfplayer-mini-bottom.jpg){ width="360" }

## The Parts

| Part | Purpose |
|------|---------|
| **Raspberry Pi Pico 2** | Reads the buttons and sends commands |
| **DFPlayer Mini** | Plays the MP3 files |
| **microSD card**, 2 to 32 GB | Holds the sounds |
| **Speaker**, 8 ohm, up to 3 W | Makes the sound |
| **2.1" round display**, 360 x 360, GC9B72 | Shows the category, title and pictures |
| **Two push buttons** | NEXT and CATEGORY |
| **1 kΩ resistor** | Reduces noise on the serial wire |
| **470 µF capacitor** (optional) | Steadies the power when the volume is high |
| **3 x AA battery box and switch** | Portable power |
| **Breadboard and jumper wires** | Connect everything |

A plain Pico 2 is plenty, because the DFPlayer does the audio work. You don't need WiFi.

![Four microSD cards of 32, 16, 4 and 2 gigabytes. All are small enough in capacity for the DFPlayer.](microsd-examples.jpg){ width="200" }

## Prepare the Card

1. Format the card as **FAT32** (or FAT16), not exFAT.
2. On a Mac with [ffmpeg](https://ffmpeg.org/) installed, go to `src/kits/dfplayer-mini` and run this,
   using your card's name:

```bash
python3 tools/make-card.py /Volumes/YOURCARD
```

3. Eject the card, and put it in the DFPlayer while the power is off.

The card gets numbered folders. The board knows files only by number, so `catalog.py` keeps the list of
names.

| Folder | Holds |
|--------|-------|
| `01` | Songs |
| `02` | Stories |
| `03` | Sounds |
| `10` | The spoken category names |
| `ADVERT` | Reminders that interrupt a track |

The starter clips use simple tones, the sounds from the
[Sounds Around Us kit](../sounds-around-us/index.md), and a computer voice. Apple licenses that voice
for personal, non-commercial use only. Put your own MP3 recordings in the `sdcard` folder under the same
numbers, then run the tool again.

To put your own voice on the box, see [Record Your Own Sounds](recording.md) and the
[Story Scripts](story-scripts.md).

## Wire It

Follow the [hookup diagram and schematic](wiring.md).

## Load and Run

Quit Thonny, then upload from `src/kits/dfplayer-mini`:

```bash
./upload-code.sh
```

Run the programs in order.

| Program | What you should see or hear |
|---------|-----------------------------|
| `01-blink-onboard-led.py` | The Pico's light blinks |
| `02-probe.py` | The player answers and counts the files |
| `03-display-test.py` | Colors, then every screen |
| `04-play-one-track.py` | The first song, then `PASS` |
| `05-button-test.py` | Each button prints its name |
| `06-volume.py` | The buttons change the volume |
| `07-playlist.py` | All the songs in order |
| `08-folders.py` | Each category's name and first track |
| `09-reminder.py` | A story with a reminder in the middle |
| `10-main-template.py` | The finished toy |

To start the toy at power-on:

```bash
INSTALL_MAIN=1 ./upload-code.sh
```

!!! mascot-tip "Set the Volume Limit First"
    ![Sage giving a tip](../../img/mascot/tip.png){ class="mascot-admonition-img" }
    The DFPlayer powers on at its loudest. Hold the speaker at arm's length, then set `MAX_VOLUME` in `config.py` to a level that stays gentle.

Before a small child plays with it, close everything inside a case. See
[Make It Safe for a Toddler](../animal-sounds/index.md#make-it-safe-for-a-toddler).

## If Something Is Wrong

| What happens | What to check |
|--------------|---------------|
| The screen stays dark or shows noise | The display wires, using test 03 |
| No answer in test 02 | Power, the card, and that GP0 goes to RX and GP1 to TX |
| It answers but is silent | The speaker wires and the folder names |
| `BUSY did not change` | The BUSY wire, and `BUSY_PLAYING` in `config.py` |
| Clicks or restarts when loud | Add the capacitor, or lower the volume |
