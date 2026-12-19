---
title: "Animal Sounds Kit"
description: "Build a talking toy for a toddler: a Raspberry Pi Pico 2 with a round color display, a speaker and two big buttons that asks what each of 12 animals says, then plays the answer."
---

# Animal Sounds Project Kit

![](./img/animal-sounds-boxed.jpg)

<iframe width="560" height="315" src="https://www.youtube.com/embed/8XPgnLhMRB8?si=b9qL-kmCACcx1Bml" title="YouTube video player" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share" referrerpolicy="strict-origin-when-cross-origin" allowfullscreen></iframe>

!!! mascot-welcome "Build a Toy Somebody Will Love"
    ![Sage waving welcome](../../img/mascot/welcome.png){ class="mascot-admonition-img" }
    Most projects end up on your own desk. This one ends up in the hands of a two-year-old who will laugh every time the cow says "moo." You will build it, test it, and put your own voice inside it. Let's listen closely!

The **Animal Sounds kit** is a toy for a child who is just learning animal sounds. A cute animal
appears on a round screen, and the speaker asks, "What does the cow say?" The next button press
plays the answer.

![Four round screens from the game: the start screen with a paw print, then the cat, the dog and the lion. Each animal has its name, a row of twelve dots with one white dot, and a small number below it.](img/game-screens.png)

![](./img/animal-sounds-unboxed.jpg)

## How to Play

1. Turn on the switch. The screen says "Animal Sounds. Press any button to start."
2. Press either button. An animal appears, and the toy asks its question.
3. Press either button again to hear the animal.
4. Press **NEXT** for the next animal or **PREVIOUS** to go back one.

The row of dots shows where you are in the list. The white dot is the current animal, and the small
number below counts from 1 to 12. After the owl, NEXT goes around to the cat again.

## The Twelve Animals

![The twelve animal faces: cat, dog, cow, pig, duck, sheep, horse, frog, bee, rooster, lion and owl.](img/animal-faces.png){ width="640" }

The list is cat, dog, cow, pig, duck, sheep, horse, frog, bee, rooster, lion, and owl. You can
[add your own](customize.md#add-an-animal).

## The Parts

| Part | What it does |
|------|--------------|
| **Raspberry Pi Pico 2** | Runs the game. Its 4 MB flash chip has room for all the pictures and sounds. |
| **2.1 inch round display** (GC9B72, 360 x 360 pixels) | Shows the animals |
| **MAX98357A amplifier and a speaker** | Play the questions and the animal sounds |
| **Two large momentary push buttons** | NEXT and PREVIOUS, big enough for small fingers |
| **3 x AA battery box** | Powers the toy with about 4.5 V |
| **On/off switch** | Disconnects the batteries |
| **Schottky diode** (1N5817 or similar) | Keeps USB power from flowing back into the batteries |
| **Breadboard and Dupont wires** | Connect everything |

The display, amplifier, speaker, and wires are the same ones the Study Buddy base kit uses. The
[Purchasing Guide](../../learning-graph/teachers-guide/index.md) shows what they look like and how to
find them. This kit does not use WiFi, so a plain Pico 2 is enough. A Pico 2 W works too.

## Build It

| Step | Page | What you do |
|------|------|-------------|
| 1 | [Wiring and Power](wiring.md) | Connect the parts and the batteries |
| 2 | [Load and Test](testing.md) | Upload the files, then test one part at a time |
| 3 | [How the Game Works](how-it-works.md) | See how the buttons, pictures, and sounds work |
| 4 | [Make It Your Own](customize.md) | Use your own voice and add animals |

The [Suggested Sounds](../../src/animal-sounds/suggested-sounds.md) page credits the 12 animal
recordings. All the programs are in
[`src/kits/animal-sounds`](https://github.com/dmccreary/open-study-buddy/tree/main/src/kits/animal-sounds)
on GitHub.

## Make It Safe for a Toddler

A bare breadboard is fine on a workbench, but it is **not** safe to give to a small child. Wires,
diodes, and batteries are choking hazards. Before a child plays with it, put everything in a closed
case and check each item:

- The battery door closes with a **screw**, so a child can't open it.
- Nothing small can be pulled, chewed, or shaken loose, including the button caps.
- The edges are smooth, and no wires can be reached.
- The volume is gentle with the speaker close to your ear. Set `VOLUME` in `config.py`.
- An adult stays nearby while the child plays.

When you plan the case, leave an opening for the sound.  I did this in the photo above by
mounting the speaker under the clear Plexiglass top and drilling holes above the speaker.
I used eight one-inch Phillips-head screws that can be easily unscrewed to access the AA
battery pack and the USB port for reprogramming.

## Adding a Quiz

We can also add a quiz function so that the child can see an animal and press a button repeatedly to select the correct animal.

