---
title: "Animal Sounds: Make It Your Own"
description: "Record the questions in your own voice, replace an animal sound, draw and add new animals, and adjust the volume of the Animal Sounds toy."
---

# Make It Your Own

A familiar voice asking "What does the cow say?" makes this toy special. Here is how to change the
voice, the sounds, and the animals. Run every command from the `src/kits/animal-sounds` folder.

## Use Your Own Voice

You need a quiet room and about five minutes.

1. On a Mac, open **QuickTime Player** and choose **File → New Audio Recording**. A phone's voice
   recorder works too.
2. Stay about 6 to 8 inches from the microphone. Speak slowly and cheerfully.
3. Say one question, such as "What does the cow say?", and save it as `cow.m4a`.
4. Convert it to the format the toy plays, and trim the silence at the start:

```bash
ffmpeg -i cow.m4a -af "silenceremove=start_periods=1:start_threshold=-45dB" -ac 1 -ar 16000 -c:a pcm_s16le questions/cow.wav
```

Repeat this for each animal, then run `./upload-code.sh` and check them all with
`06-play-animal-names.py`.

!!! mascot-tip "Make Them All Equally Loud"
    ![Sage giving a tip](../../img/mascot/tip.png){ class="mascot-admonition-img" }
    Record all the questions in one sitting, without moving the microphone. Your voice will stay at the same level, and no animal will suddenly shout.

## Replace an Animal Sound

The [Suggested Sounds](../../src/animal-sounds/suggested-sounds.md) page lists recordings you are free
to use. Trim yours to one clear call, then convert it to the smaller format:

```bash
ffmpeg -i moo.mp3 -ac 1 -ar 8000 -c:a adpcm_ima_wav -block_size 256 sounds/cow.wav
```

`./upload-sounds.sh` uploads just the animal sounds.

Is your sound very short, like a single bark? Add the animal to this line in `animals.py`, and the toy
plays it twice:

```python
PLAY_TWICE = ("dog", "pig", "sheep", "frog")
```

## Add an Animal

Each new animal needs about 110 KB, so there is room for roughly a dozen more.

1. **Add it to the list** in `animals.py`. The name must be lower case with no spaces, because it is
   also the file name:

    ```python
    ("elephant", "Toot!"),
    ```

2. **Draw it** in `tools/make-pictures.py`. Write a function with the animal's name, and add a
   background color to `BACKGROUNDS`. The pig is a good one to study:

    ```python
    def pig(p):
        skin, dark = "#ffa9bd", "#f07f9b"
        p.shapes([(44, 92), (40, 30), (100, 54)], dark)      # ears
        p.oval(120, 124, 90, 82, skin)                       # face
        p.eyes(42, 104, 12)
        p.pair(62, 142, 14, 10, dark)                        # cheeks
        p.oval(120, 140, 36, 27, dark)                       # snout
        p.pair(13, 140, 7, 11, "#a83f5d")                    # nostrils
        p.arc(120, 168, 28, 18, 20, 160, "#a83f5d", 5)       # smile
    ```

    The canvas is 240 x 240, so the middle is (120, 120). `shapes()` and `pair()` draw the same thing
    on both sides of the face.

3. **Make the picture files.** This needs the Pillow library (`pip install pillow`):

    ```bash
    python3 tools/make-pictures.py
    ```

    Open `tools/preview.png` to see all your animals.

4. **Add the two sounds**, as described above. On a Mac, `tools/make-audio.sh` can fill in any missing
   clip with a computer voice while you are still testing.

5. **Upload it** with `INSTALL_MAIN=1 ./upload-code.sh`.

The row of dots grows by itself.

!!! mascot-warning "Check the License Before You Share"
    ![Sage warning](../../img/mascot/warning.png){ class="mascot-admonition-img" }
    Apple allows its computer voices only for personal, non-commercial projects. Before you publish or sell your version, replace those clips with your own voice, and use animal sounds whose license allows sharing, such as CC0.

## Other Things to Change

| To change | Edit this | In this file |
|-----------|-----------|--------------|
| Loudness | `VOLUME` (0 to 100) | `config.py` |
| Which button is which | `BUTTON_NEXT_PIN`, `BUTTON_PREVIOUS_PIN` | `config.py` |
| The order of the animals | `ANIMALS` | `animals.py` |
| The pause between two calls | `PAUSE_MS` | `animals.py` |
| The size of the dots | `DOT_RADIUS` | `08-main-template.py` |

Raise the volume a little at a time, and test it with the toy close to your own ear.

## Try This

1. **Shuffle.** Mix up the animals each time the toy turns on. MicroPython has no `shuffle()`, so you
   will need to swap items yourself with `random.randrange()`.
2. **Save the batteries.** Turn off the backlight after two minutes without a press.
3. **A different subject.** Keep the code and change the pictures and clips. What about vehicles,
   musical instruments, or words in another language?

!!! mascot-celebration "You Built a Real Toy"
    ![Sage celebrating](../../img/mascot/celebration.png){ class="mascot-admonition-img" }
    You wired a display, an amplifier, and a battery supply, and you packed pictures and speech into a chip smaller than your fingernail. Now go watch somebody press the button!
