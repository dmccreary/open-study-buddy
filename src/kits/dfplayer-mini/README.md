# DFPlayer Mini kit: Story and Music Box

A Raspberry Pi Pico 2 tells a DFPlayer Mini which MP3 file to play from a
microSD card. Two buttons pick a category and a track, and a round 360x360
display shows what is playing.

Sound, both buttons, volume and the display have been tested on hardware.
Programs 07 to 09 and battery power have not. See the
[kit page](../../../docs/kits/dfplayer-mini/index.md) for wiring, parts and
photos.

## Setup

1. Format a microSD card (32 GB or less) as FAT32.
2. Make the sounds and copy them: `python3 tools/make-card.py /Volumes/YOURCARD`
3. Put the card in the DFPlayer with the power off.
4. Turn the battery switch **off** before you plug in USB (there is no diode).
   Quit Thonny, then run `./upload-code.sh`.
5. Run the programs in order.
6. To start the toy at power-on, run `INSTALL_MAIN=1 ./upload-code.sh`.

| Program | What it does |
|---|---|
| `01-blink-onboard-led.py` | Checks the Pico |
| `02-probe.py` | Checks files, the serial wires and the card's folders |
| `03-display-test.py` | Colors and every screen |
| `04-play-one-track.py` | First sound, and checks the BUSY pin |
| `05-button-test.py` | Both buttons |
| `06-volume.py` | Volume up and down, with a safe maximum |
| `07-playlist.py` | All the songs in order |
| `08-folders.py` | Folders as categories |
| `09-reminder.py` | A reminder that interrupts a story |
| `10-main-template.py` | The finished toy |

`catalog.py` lists what is on the card. `lib/dfplayer.py` is the player's driver and
`lib/screen.py` draws the screens. The pictures come from the Sounds Around
Us kit.
