# Sounds Around Us kit

A toy for a small child who is learning the sounds of home and the
neighborhood. A picture appears on a round screen and the speaker asks "What
sound does the doorbell make?" The next button press plays the answer.

![The twelve pictures](tools/preview.png)

The twelve things are a doorbell, door, phone, microwave, vacuum, toilet,
clock, robin, car, bicycle, train and fire engine.

## Wiring

The hardware is the same as the [Animal Sounds kit](../animal-sounds/README.md#wiring),
pin for pin. Build it from that kit's
[wiring page and diagram](../../../docs/kits/animal-sounds/wiring.md). A toy you
already built can run either kit: just upload the one you want.

Follow that kit's battery and child-safety notes too.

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
| `06-play-questions.py` | Each spoken question |
| `07-play-sounds.py` | Each sound |
| `08-main-template.py` | The game |

If the Pico still has the Animal Sounds files, its pictures and clips have
different names and stay behind. Both sets fit, but you can delete the old ones
in Thonny.

## Pressing a button while it talks

A press during the question skips to the answer, and a press during the answer
changes the picture. Two settings in `config.py` control this:

| Setting | What it does |
|---|---|
| `PRESS_STOPS_SOUND` | Set it to `False` to finish every clip before listening |
| `LISTEN_AFTER_MS` | Ignore presses this early in each clip (500 = half a second) |

## The questions are our own voice

To record your own, read [the script](tools/voice-script.md) into QuickTime
Player, pausing two seconds after each sentence, then split the recording:

```bash
python3 tools/split-voice.py ~/Desktop/voice.m4a
```

This needs ffmpeg. Upload again with `./upload-code.sh`.
`tools/make-audio.sh` makes a computer-voice stand-in for any missing clip and
never replaces a file that exists.

## Changing the sounds

`things.py` lists everything in order. After you edit it, run these on your
computer and then upload again:

```bash
tools/make-audio.sh
python3 tools/make-pictures.py
```

`./upload-sounds.sh` updates just the sounds and `lib/speaker.py`. Anything in
`PLAY_TWICE` in `things.py` plays its sound twice. The phone is listed because
its recording is a single ring.

The sounds are trimmed from CC0 Freesound previews. See the
[sound credits](../../../docs/kits/sounds-around-us/sound-credits.md).
