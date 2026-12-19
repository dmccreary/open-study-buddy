# Animal Sounds kit

A toy for a two-year-old who is learning animal sounds. An animal appears on a
round screen and the speaker asks "What does the cow say?" The next button press
plays the answer.

![The twelve animal faces](tools/preview.png)

## Wiring

| Part | Connects to |
|---|---|
| Display SCL, SDA, RST, DC, CS, BL | GP2, GP3, GP4, GP5, GP6, GP7 |
| Display VCC, GND | 3V3, GND |
| Amplifier BCLK, LRC, DIN, GAIN | GP10, GP11, GP12, GP13 |
| Amplifier VIN, GND | VSYS, GND |
| Amplifier SD | no wire |
| NEXT button | GP14 and GND |
| PREVIOUS button | GP15 and GND |
| 3 AA batteries (4.5 V) | + through the on/off switch to VSYS, - to GND |

**Cross the first two amplifier wires.** The amplifier board prints its pins as
LRC, BCLK, DIN, GAIN, but MicroPython needs LRC on the pin right after BCLK. So
BCLK goes to GP10 and LRC goes to GP11. DIN and GAIN go straight across to GP12
and GP13. If there is no sound, `04-sound-test.py` can find your wiring by ear.

**Power the amplifier from VSYS, not VBUS.** VBUS only has power while USB is
plugged in, so the toy would be silent on batteries.

**Turn the battery switch off before you plug in USB.** Otherwise USB power can
push current backward into the batteries. A Schottky diode (such as a 1N5817)
between the switch and VSYS, with its stripe toward VSYS, prevents this.

**For a small child:** use a battery box that closes with a screw, and make sure
no small part can come loose. Set `VOLUME` in `config.py` with the toy in hand.

## Setup

1. Install the MicroPython `RPI_PICO2` firmware (`RPI_PICO2_W` for a Pico 2 W).
2. Quit Thonny, then run `./upload-code.sh`.
3. Run the tests in order.
4. To start the game at power-on, run `INSTALL_MAIN=1 ./upload-code.sh`, or open
   `08-main-template.py` in Thonny and save it on the Pico as `main.py`.

| Program | What it checks |
|---|---|
| `01-blink-onboard-led.py` | The Pico 2 works |
| `02-probe.py` | Files, memory, battery voltage, pins, buttons, display wires |
| `03-display-test.py` | Colors, text, and all the pictures |
| `04-sound-test.py` | The amplifier and speaker |
| `05-button-test.py` | Both buttons, printed in the shell |
| `06-play-animal-names.py` | Each animal's spoken question, which says its name |
| `07-play-animal-sounds.py` | Each animal's sound |
| `08-main-template.py` | The game |

## Changing the animals

`animals.py` lists the animals in order. After you edit it, run these on your
computer and then upload again:

```bash
tools/make-audio.sh
python3 tools/make-pictures.py
```

`make-audio.sh` uses the macOS `say` command to make a stand-in for any missing
clip. It never replaces a file that exists, so your recordings are safe.

## Updating just the animal calls

Disconnect Thonny using **Run → Disconnect**, then run
`./upload-sounds.sh` from this folder to update the calls and
`lib/speaker.py` on an existing kit. Run `07-play-animal-sounds.py`
to listen. The 12 calls use 67,432 bytes of 8 kHz mono IMA ADPCM WAV.
The driver also plays the 16 kHz mono PCM questions.

Very short calls play twice. `PLAY_TWICE` in `animals.py` lists those animals
(dog, pig, sheep and frog).

See [recordings, credits and conversion instructions](../../../docs/src/animal-sounds/suggested-sounds.md).
The calls are trimmed from CC0 Freesound previews. The questions are our own
voice recordings.
