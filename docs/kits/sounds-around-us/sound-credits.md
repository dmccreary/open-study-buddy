---
title: "Sounds Around Us: Sound Credits"
description: "Sources, licenses, trim points and file sizes for the 12 home and neighborhood recordings in the Sounds Around Us kit, all CC0 from Freesound."
---

# Sound Credits

All 12 recording pages list [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/), so you can
trim, convert and share the recordings without giving credit. We list the sources anyway, to thank the
people who made them and to let you check each one.

Select a contributor's name to hear the recording on Freesound. You need a free Freesound account to
use the download links.

## The Recordings

**Original** gives the full recording's length and size. **Part used** shows which seconds we kept.
**Pico bytes** is the size of the finished clip.

| Sound | Freesound contributor | License | Download | Original | Part used | Pico bytes |
|---|---|---|---|---|---|---:|
| Doorbell | [guitarguy1985](https://freesound.org/people/guitarguy1985/sounds/69384/) | CC0 | [WAV](https://freesound.org/people/guitarguy1985/sounds/69384/download/69384__guitarguy1985__doorbell1.wav) | 0:05.001 · 861.6 KB | 0.50 to 3.10 s | 10,846 |
| Door Knocking | [SubwaySandwitch420](https://freesound.org/people/SubwaySandwitch420/sounds/540770/) | CC0 | [MP3](https://freesound.org/people/SubwaySandwitch420/sounds/540770/download/540770__subwaysandwitch420__door-knock.mp3) | 0:01.816 · 28.6 KB | 0.54 to 1.49 s | 4,190 |
| Phone | [MPTSound](https://freesound.org/people/MPTSound/sounds/552484/) | CC0 | [WAV](https://freesound.org/people/MPTSound/sounds/552484/download/552484__mptsound__old-style-phone-ringer.wav) | 0:05.168 · 890.5 KB | 2.56 to 4.31 s | 7,262 |
| Microwave | [TRP](https://freesound.org/people/TRP/sounds/572534/) | CC0 | [FLAC](https://freesound.org/people/TRP/sounds/572534/download/572534__trp__microwave-oven-beeps.flac) | 0:02.131 · 179.5 KB | 0.06 to 2.06 s | 12,894 |
| Vacuum | [AO-SoundPawz](https://freesound.org/people/AO-SoundPawz/sounds/542149/) | CC0 | [M4A](https://freesound.org/people/AO-SoundPawz/sounds/542149/download/542149__ao-soundpawz__vacuum-cleaner.m4a) | 0:10.634 · 87.9 KB | 1.42 to 4.62 s | 13,150 |
| Toilet | [lorenzgillner](https://freesound.org/people/lorenzgillner/sounds/274448/) | CC0 | [WAV](https://freesound.org/people/lorenzgillner/sounds/274448/download/274448__lorenzgillner__toilet-flushing.wav) | 0:04.004 · 690.0 KB | 0.06 to 2.81 s | 11,358 |
| Clock | [OwlStorm](https://freesound.org/people/OwlStorm/sounds/212181/) | CC0 | [WAV](https://freesound.org/people/OwlStorm/sounds/212181/download/212181__owlstorm__loopable-ticking-clock.wav) | 0:03.986 · 686.8 KB | 0.20 to 3.55 s | 13,918 |
| Robin | [SoundsLikeYukon](https://freesound.org/people/SoundsLikeYukon/sounds/859866/) | CC0 | [WAV](https://freesound.org/people/SoundsLikeYukon/sounds/859866/download/859866__soundslikeyukon__american-robin-in-whitehorse-yukon.wav) | 1:01.336 · 41.3 MB | 17.95 to 20.20 s | 9,310 |
| Car | [DeVern](https://freesound.org/people/DeVern/sounds/349922/) | CC0 | [WAV](https://freesound.org/people/DeVern/sounds/349922/download/349922__devern__car-horn-honk.wav) | 0:03.200 · 1.1 MB | 1.45 to 3.10 s | 7,006 |
| Bicycle | [Yin_Yang_Jake007](https://freesound.org/people/Yin_Yang_Jake007/sounds/415298/) | CC0 | [MP3](https://freesound.org/people/Yin_Yang_Jake007/sounds/415298/download/415298__yin_yang_jake007__bike-bell.mp3) | 0:03.554 · 69.9 KB | 0.53 to 3.08 s | 10,590 |
| Train | [Bidone](https://freesound.org/people/Bidone/sounds/71778/) | CC0 | [MP3](https://freesound.org/people/Bidone/sounds/71778/download/71778__bidone__steam-whistle.mp3) | 0:03.201 · 108.3 KB | 0.45 to 3.15 s | 11,102 |
| Fire engine | [contramundum](https://freesound.org/people/contramundum/sounds/315758/) | CC0 | [WAV](https://freesound.org/people/contramundum/sounds/315758/download/315758__contramundum__fire-truck-siren.wav) | 0:21.000 · 3.5 MB | 0.10 to 4.70 s | 18,782 |

Together the 12 sounds use **130,408 bytes**.

## How We Prepared Them

We started from Freesound's high-quality MP3 previews and did four things to each one:

1. **Trimmed** it to one clear example, with a short fade at each end.
2. **Filtered** out the low rumble, which a tiny speaker can't play anyway.
3. **Matched the loudness** to the Animal Sounds kit, so no sound jumps out.
4. **Converted** it to 8 kHz mono IMA ADPCM, the small format the toy plays.

The microwave got two extra steps: we stretched each beep to about twice its length,
and lowered its pitch by five semitones.

To replace a sound, trim your own recording the same way. This example keeps 1.5 seconds, starting half
a second in:

```bash
ffmpeg -ss 0.5 -i my-doorbell.wav -t 1.5 -ac 1 -ar 8000 -c:a adpcm_ima_wav -block_size 256 sounds/doorbell.wav
```

Then run `./upload-sounds.sh` and listen with `07-play-sounds.py`.
