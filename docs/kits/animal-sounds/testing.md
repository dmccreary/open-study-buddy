---
title: "Animal Sounds: Load and Test"
description: "Upload the Animal Sounds programs, pictures, and sounds to a Pico 2, then run seven short tests that check one part at a time before you start the game."
---

# Load and Test

Seven short programs test the kit one part at a time, so if something fails, you know where to look.
The eighth program is the game.

## Load the Files

1. Install MicroPython on the Pico. Use the `RPI_PICO2` version, or `RPI_PICO2_W` for a Pico 2 W.
2. Quit Thonny, or choose **Run → Disconnect**. Only one program can use the Pico's USB port at a time.
3. In a terminal, go to the `src/kits/animal-sounds` folder and run:

```bash
./upload-code.sh
```

The script uses `mpremote` to copy the drivers, programs, pictures, and sounds. It takes a minute or
two.

## Run the Tests in Order

Open each program in Thonny and press Run, or use a terminal:

```bash
mpremote run 02-probe.py
```

| Program | Parts needed | PASS looks like this |
|---------|--------------|----------------------|
| `01-blink-onboard-led.py` | Pico | The green LED blinks twice a second |
| `02-probe.py` | Pico, then everything | "Everything software can check looks good." |
| `03-display-test.py` | Display | Four solid colors, a ring with text, then all 12 animals |
| `04-sound-test.py` | Amplifier, speaker | A beep, a rising scale, and three beeps that get louder |
| `05-button-test.py` | Buttons | The shell names each button you press, then prints PASS |
| `06-play-animal-names.py` | Amplifier, speaker | All 12 questions, each matching the name in the shell |
| `07-play-animal-sounds.py` | Amplifier, speaker | All 12 animal sounds |
| `08-main-template.py` | Everything | The game |

Tests 01 and 05 run until you press **Stop**. The others end by themselves, except the game.

### What the Probe Can and Can't See

`02-probe.py` checks the memory, the files, the pin numbers, the buttons, and three of the display
wires. On a plain Pico 2, it also measures the voltage on VSYS. It never changes anything, so run it
whenever something stops working.

The display and the amplifier can't talk back to the Pico. That is why you check tests 03 and 04 with
your own eyes and ears.

## Find the Amplifier Wiring by Ear

If test 04 is silent, the signal wires may be in the wrong order. Change one line near the top of
`04-sound-test.py` and run it again:

```python
FIND_WIRING = True
```

The program tries three wirings, with one, two, and then three beeps. Count the beeps you hear. The
shell shows the `config.py` settings for each number.

## If Something Goes Wrong

| What you see | Likely cause | Fix |
|--------------|--------------|-----|
| "Port in use" or "could not talk to the Pico" | Thonny is still connected | Quit Thonny and try again |
| The screen stays dark | BL, VCC, or GND is loose | Check GP7, 3V3, and GND |
| The screen lights up but shows noise or nothing | A signal wire is wrong | Check GP2 to GP6 |
| No sound at all | BCLK and LRC are not crossed, or SD has a wire | Check the [amplifier wiring](wiring.md#the-amplifier) |
| Sound on USB, but silent on batteries | The amplifier's VIN is on VBUS | Move it to VSYS |
| NEXT goes backward | The buttons are swapped | Swap the two `BUTTON_` numbers in `config.py` |
| A button always reads pressed | You used two legs that are joined | Use two diagonal legs |
| "Cannot play" in the shell | A sound file is missing | Run `./upload-code.sh` again |

## Start the Game at Power-On

MicroPython runs a file named `main.py` whenever the Pico gets power. This command uploads everything
and installs the game under that name:

```bash
INSTALL_MAIN=1 ./upload-code.sh
```

Now unplug USB and turn on the battery switch. The start screen should appear by itself.

!!! mascot-tip "Getting the Prompt Back"
    ![Sage giving a tip](../../img/mascot/tip.png){ class="mascot-admonition-img" }
    Once `main.py` is installed, the game is already running when you open Thonny. Press **Stop** to interrupt it, and you can run tests again. To go back to the game, turn the toy off and on.

The Pico now has two copies of the game. After you edit `08-main-template.py`, run the same command
again to update both.

Next, see [how the game works](how-it-works.md).
