# Suggested sounds for the Animal Sounds kit

Choose a recording in the order the kit's **Next** button shows the animals.
Select a contributor's name to preview the sound on Freesound. Sign in to
Freesound to download the original file using the format link.

All 12 recording pages list [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
You can trim, convert and redistribute the recordings without attribution.
The links preserve the credits and let you check each source.

## Recordings and flash budget

The kit uses trimmed, volume-adjusted excerpts from Freesound's high-quality
MP3 previews. The download links point to the original recordings. **Original**
gives Freesound's duration and size. **Clip** includes the final block's padding.
**Pico bytes** gives the exact file size of each 8 kHz mono IMA ADPCM WAV.

| Animal | Freesound contributor | License | Download | Original | Clip | Pico bytes |
|---|---|---|---|---|---:|---:|
| Cat | [patchytherat](https://freesound.org/people/patchytherat/sounds/534268/) | CC0 | [WAV](https://freesound.org/people/patchytherat/sounds/534268/download/534268__patchytherat__meow-2.wav) | 0:03.827 · 717.6 KB | 1.073 s | 4,446 |
| Dog | [kwahmah_02](https://freesound.org/people/kwahmah_02/sounds/277058/) | CC0 | [WAV](https://freesound.org/people/kwahmah_02/sounds/277058/download/277058__kwahmah_02__single-dog-bark.wav) | 0:00.389 · 73.0 KB | 0.442 s | 1,886 |
| Cow | [Félix Blume](https://freesound.org/people/felix.blume/sounds/391026/) | CC0 | [WAV](https://freesound.org/people/felix.blume/sounds/391026/download/391026__felixblume__cow-and-calf.wav) | 1:02.072 · 17.0 MB | 1.704 s | 7,006 |
| Pig | [gibarroule](https://freesound.org/people/gibarroule/sounds/365135/) | CC0 | [WAV](https://freesound.org/people/gibarroule/sounds/365135/download/365135__gibarroule__big-pig-loud-oink.wav) | 0:36.923 · 27.2 MB | 0.694 s | 2,910 |
| Duck | [gibarroule](https://freesound.org/people/gibarroule/sounds/365133/) | CC0 | [WAV](https://freesound.org/people/gibarroule/sounds/365133/download/365133__gibarroule__duck-quack.wav) | 0:06.416 · 2.4 MB | 1.136 s | 4,702 |
| Sheep | [Yuval](https://freesound.org/people/Yuval/sounds/210511/) | CC0 | [WAV](https://freesound.org/people/Yuval/sounds/210511/download/210511__yuval__sheep-bleat-outdoors.wav) | 0:30.180 · 8.3 MB | 1.389 s | 5,726 |
| Horse | [Craig Smith](https://freesound.org/people/craigsmith/sounds/437110/) | CC0 | [WAV](https://freesound.org/people/craigsmith/sounds/437110/download/437110__craigsmith__g38-15-perfect-horse-whinny.wav) | 0:16.989 · 3.7 MB | 2.020 s | 8,286 |
| Frog | [egomassive (from Craig Smith)](https://freesound.org/people/egomassive/sounds/536759/) | CC0 | [OGG](https://freesound.org/people/egomassive/sounds/536759/download/536759__egomassive__frog.ogg) | 0:00.573 · 7.8 KB | 0.631 s | 2,654 |
| Bee | [Félix Blume · Maria-Felix](https://freesound.org/people/felix.blume/sounds/568704/) | CC0 | [WAV](https://freesound.org/people/felix.blume/sounds/568704/download/568704__felixblume__bee-recorded-individually-maria-felix.wav) | 1:11.296 · 19.6 MB | 1.136 s | 4,702 |
| Rooster | [jsbarrett](https://freesound.org/people/jsbarrett/sounds/200339/) | CC0 | [AIFF](https://freesound.org/people/jsbarrett/sounds/200339/download/200339__jsbarrett__rooster-crow.aiff) | 0:04.757 · 614.7 KB | 2.272 s | 9,310 |
| Lion | [Bidone](https://freesound.org/people/Bidone/sounds/69572/) | CC0 | [MP3](https://freesound.org/people/Bidone/sounds/69572/download/69572__bidone__lion-roaring.mp3) | 0:36.089 · 1.1 MB | 2.083 s | 8,542 |
| Owl | [Patrick Corrà](https://freesound.org/people/Patrick_Corra/sounds/745208/) | CC0 | [OGG](https://freesound.org/people/Patrick_Corra/sounds/745208/download/745208__patrick_corra__tawny-owl-hooting.ogg) | 0:37.860 · 509.0 KB | 1.768 s | 7,262 |

Together the 12 calls use **67,432 bytes** of flash before filesystem
overhead. The spoken questions are separate 16 kHz PCM files.

## Updating the Pico

For an existing Animal Sounds kit, disconnect Thonny and run
`./upload-sounds.sh` from `src/kits/animal-sounds/`. This installs both
the calls and the matching `lib/speaker.py`. Use `./upload-code.sh` for a
first installation. Run `07-play-animal-sounds.py` to listen to the calls.

## Preparing a replacement

Trim the recording to one clear call. For example, save the cow download
as `cow-original.wav` and replace `0.0` with the start time in seconds
of the moo you choose.

```bash
ffmpeg -ss 0.0 -i cow-original.wav -t 1.5 -ac 1 -ar 8000 -c:a adpcm_ima_wav -block_size 256 cow.wav
```

Preview the result before copying it to `sounds/cow.wav`. Each 256-byte
block holds 505 samples, about 63 milliseconds of audio. The driver decodes
one block at a time and interpolates samples for the 16 kHz speaker output.
