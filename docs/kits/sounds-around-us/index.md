---
title: "Sounds Around Us Kit"
description: "Turn the Animal Sounds hardware into a new toy: a round screen and speaker that ask what sound a doorbell, microwave, car, train and eight other everyday things make, then play the answer."
---

# Sounds Around Us Project Kit

![Four round screens from the game: the start screen with a house, then the doorbell, the robin and the fire engine. Each picture has its name, a row of twelve dots with one white dot, and a small number below it.](img/game-screens.png)

!!! mascot-welcome "Same Toy, New Sounds"
    ![Sage waving welcome](../../img/mascot/welcome.png){ class="mascot-admonition-img" }
    Ding, dong! Beep, beep, beep! A small child hears these sounds every day and is just learning what makes each one. If you built the Animal Sounds kit, you already have all the hardware. Let's listen closely!

The **Sounds Around Us kit** is a toy for a child who is learning the sounds of home and the
neighborhood. A picture appears on a round screen, and the speaker asks, "What sound does the doorbell
make?" The next button press plays the answer.

## The Twelve Sounds

![The twelve pictures: doorbell, door, phone, microwave, vacuum, toilet, clock, robin, car, bicycle, train and fire engine.](img/twelve-things.png){ width="640" }

The list starts inside the house and moves out to the street.

| Number | Picture | Sound |
|---:|---------|-------|
| 1 | Doorbell | A two-note "ding, dong" |
| 2 | Door Knocking | Somebody knocking |
| 3 | Phone | The bell in an old telephone, ringing twice |
| 4 | Microwave | Three beeps |
| 5 | Vacuum | The motor starting up and running |
| 6 | Toilet | One flush |
| 7 | Clock | A wall clock ticking |
| 8 | Robin | An American robin singing |
| 9 | Car | Two short honks and a long one |
| 10 | Bicycle | A bell on the handlebars |
| 11 | Train | A steam whistle |
| 12 | Fire engine | A siren |

All the recordings are free to share. The [Sound Credits](sound-credits.md) page lists where each one
came from.

## How to Play

1. Turn on the switch, then press either button to start.
2. A picture appears, and the toy asks its question.
3. Press either button to hear the sound.
4. Press **NEXT** for the next picture or **PREVIOUS** to go back one.

You don't have to wait for the toy to stop talking. A press during the question skips to the sound, and a
press during the sound changes the picture. The toy ignores presses in the first half second of each clip,
so a child who bangs on the buttons still hears something. To make it finish every clip, set
`PRESS_STOPS_SOUND = False` in `config.py`.

Pause before step 3 and let the child make the sound first. That guess is the best part of the game.

## Build the Hardware

This kit uses the **same parts, pins and wiring** as the Animal Sounds kit. Use these pages to build it:

- [The parts list](../animal-sounds/index.md#the-parts)
- [Wiring and Power](../animal-sounds/wiring.md), with the circuit diagram
- [Make It Safe for a Toddler](../animal-sounds/index.md#make-it-safe-for-a-toddler)

[![Wiring diagram shared with the Animal Sounds kit. The display uses rows 4 to 10, the amplifier uses rows 14 to 18, and the two buttons use rows 19 and 20. On the right side, the batteries connect through a switch and a diode to VSYS, the amplifier's VIN also goes to VSYS, and the display's VCC goes to 3V3.](../animal-sounds/img/wiring.svg)](../animal-sounds/img/wiring.svg)

*The Animal Sounds wiring diagram. Every wire is the same for this kit. Click it to see it larger.*

## Load the Software

1. Quit Thonny, or choose **Run → Disconnect**.
2. In a terminal, go to the `src/kits/sounds-around-us` folder.
3. Upload everything and install the game:

```bash
INSTALL_MAIN=1 ./upload-code.sh
```

Are you changing over a toy that runs Animal Sounds? The same command does it. The new game replaces the
old `main.py`, so the toy starts with Sounds Around Us from now on. To change back, run that command in
the `src/kits/animal-sounds` folder.

The eight numbered programs work like the ones in [Load and Test](../animal-sounds/testing.md), and that
page also helps when something goes wrong. Only two names are different:

| Program | What it plays |
|---------|---------------|
| `06-play-questions.py` | All 12 spoken questions |
| `07-play-sounds.py` | All 12 sounds |

All the programs are in
[`src/kits/sounds-around-us`](https://github.com/dmccreary/open-study-buddy/tree/main/src/kits/sounds-around-us)
on GitHub.

## Make It Your Own

The list lives in `things.py`. The steps in the Animal Sounds
[Make It Your Own](../animal-sounds/customize.md) page work here too, with `things.py` in place of
`animals.py`. Names that need a space use an underscore, so `fire_engine` appears as FIRE ENGINE.

The sounds of *your* home are even better than ours. A child knows their own doorbell. Record it with a
phone, along with your microwave and your front door, and follow the
[Sound Credits](sound-credits.md#how-we-prepared-them) page to convert the clips.

The 12 questions are spoken in the author's own voice. To use yours, record yourself reading all 12 in
order, pausing two seconds after each one. Then run `python3 tools/split-voice.py` with the name of your
recording, and upload the kit again.

## Try This

1. **Guess first.** Change the game so the sound plays before the picture appears. Which lines of `play()`
   have to move?
2. **Two kits in one.** Both sets of files fit on the Pico. Add a start screen where NEXT picks animals and
   PREVIOUS picks things around the house.
3. **Inside or outside?** Ask the child where each sound belongs. What would you add to `things.py` so the
   toy could ask that question?
