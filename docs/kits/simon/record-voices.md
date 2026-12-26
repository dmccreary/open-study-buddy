---
title: "Simon Kit: Record Your Voice"
description: "Record the six Simon game sentences with QuickTime Player on a Mac, convert them with one script and copy them to the Pico."
---

# Record Your Voice

The box says six things. You can record them yourself, or ask someone the players love.

| Save as | Say this |
|---------|----------|
| `match` | "Match the pattern of colors and sounds." |
| `great-job` | "Great job!" |
| `good-job` | "Good job!" |
| `amazing` | "Amazing!" |
| `you-won` | "Hooray! You WON!" |
| `try-again` | "Try again!" |

## Record with QuickTime Player

1. Open **QuickTime Player** (in the Applications folder).
2. Choose **File → New Audio Recording**.
3. If the Mac asks to use the microphone, click **Allow**.
4. Click the small arrow next to the red button to pick your microphone.
5. Click the red **record** button. Wait one beat, say the sentence with a big smile, then click the
   **stop** button.
6. Press the space bar to listen. If you don't like it, close the window and record again.
7. Choose **File → Save**. Type the name from the table, such as `great-job`. Save it in the
   `recordings` folder inside `src/kits/simon`.
8. Close the window, and repeat from step 2 for the next sentence.

QuickTime adds `.m4a` to the name by itself. Spell each name exactly as the table shows, with a
hyphen and no spaces.

!!! mascot-tip "Sound Excited"
    ![Sage tip](../../img/mascot/tip.png){ class="mascot-admonition-img" }
    A tiny speaker flattens your voice, so say it bigger than feels natural. Record in a quiet room, about a hand's length from the microphone.

## Convert and Upload

In a terminal, in the `src/kits/simon` folder, run:

```bash
tools/convert-recordings.sh
```

The script writes each recording into the `sounds` folder as a WAV file the Pico can play: one
channel, 16 bits, 16,000 samples per second. If `ffmpeg` is installed, it also trims the quiet ends
and makes the six sounds about equally loud. Without it, the Mac's own `afconvert` changes only the
format.

Then copy the sounds to the box and check them:

```bash
./upload-code.sh
```

```bash
mpremote run 05-test-voices.py
```

## Space on the Pico

One second of sound takes 32,000 bytes. Six short sentences take about 250,000 bytes, which fits
easily on a Pico. Keep each sentence under 5 seconds.

If a sound is missing, the game plays a little tune in its place, so you can record them one at a
time.

The repository ignores your recordings and WAV files, so your voice isn't published by accident.
