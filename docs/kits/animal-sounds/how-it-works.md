---
title: "Animal Sounds: How the Game Works"
description: "A short tour of the Animal Sounds code: a game with two states, buttons that survive a toddler, and the math that fits 12 pictures and 24 sound clips into a Pico 2."
---

# How the Game Works

The whole game is about 150 lines in `08-main-template.py`. This page explains the four ideas that
make it work.

## Two Steps for Each Animal

After the start screen, the game is always doing one of two things: **asking** or **answering**.

![A flow diagram. The start screen leads to Ask when any button is pressed. Ask leads to Answer when any button is pressed. Answer leads back to Ask when NEXT or PREVIOUS picks another animal.](img/game-flow.svg)

The main loop reads almost like that diagram:

```python
current = 0
while True:
    name, says = animals.ANIMALS[current]
    show_animal(current)
    ask(name)

    wait_for_press()                  # either button gives the answer
    answer(name)

    # NEXT is +1 and PREVIOUS is -1. The % wraps around at both ends.
    current = (current + wait_for_press()) % len(animals.ANIMALS)
```

`wait_for_press()` returns `1` for NEXT and `-1` for PREVIOUS, so the last line can just add the
result. The `%` operator handles both ends of the list. From the owl, `(11 + 1) % 12` is `0`, the cat.
From the cat, `(0 - 1) % 12` is `11`, the owl.

## Buttons That Survive a Toddler

A two-year-old holds buttons down, presses both at once, and bangs on them while the toy is talking.
Here is the function that copes with it:

```python
def wait_for_press():
    up_since = time.ticks_ms()
    while time.ticks_diff(time.ticks_ms(), up_since) < DEBOUNCE_MS:
        if next_button.value() == 0 or previous_button.value() == 0:
            up_since = time.ticks_ms()
        time.sleep_ms(2)
    while True:
        if next_button.value() == 0:
            return NEXT
        if previous_button.value() == 0:
            return PREVIOUS
        time.sleep_ms(5)
```

The first loop waits until **both** buttons have been up for 30 milliseconds. The second loop waits
for a new press. Together they solve three problems:

- **A held button** counts once, because the first loop won't finish until it is released.
- **Contact bounce** is ignored, because the bouncing keeps restarting the 30 millisecond wait.
- **Presses during a sound** are ignored, because the program isn't checking the buttons while it
  plays. Every sentence gets finished.

!!! mascot-thinking "Design for the Person Who Will Use It"
    ![Sage thinking](../../img/mascot/thinking.png){ class="mascot-admonition-img" }
    An adult might want a press to skip ahead. For a toddler who is learning words, hearing the whole sentence matters more. Notice that the better choice came from thinking about the child, not about the code.

## Fitting the Pictures

Each pixel on this display needs 2 bytes. A full-color picture of 240 x 240 pixels would take:

240 x 240 x 2 = **115,200 bytes**

Twelve of those would fill almost half of the Pico's 3,072 KB of file space. But a cartoon uses only a
few colors, so a `.pic` file stores a list of **16 colors** and then a color *number* for each pixel.
Counting from 0 to 15 takes just 4 bits, which is half a byte:

240 x 240 / 2 + 40 bytes for the size and color list = **28,840 bytes**

That is one quarter of the size. The program `lib/picture.py` turns the numbers back into colors, 16
rows at a time, and draws a whole animal in about 0.2 seconds.

## Fitting the Sounds

Uncompressed sound takes a lot of room. The questions use 16,000 samples a second with 2 bytes each,
which is 32,000 bytes for every second of speech.

The animal sounds use two tricks to shrink:

| | Questions | Animal sounds |
|---|---|---|
| Samples per second | 16,000 | 8,000 |
| Bits per sample | 16 | 4 |
| Bytes per second | 32,000 | about 4,000 |
| Format name | PCM | IMA ADPCM |

**ADPCM** stores how much each sample *changed* from the one before. Sound usually moves in small
steps, so 4 bits are enough to describe the change. The result is about 8 times smaller. The driver
in `lib/speaker.py` rebuilds the full samples as it plays.

Here is how the space is used on the finished toy:

| What | Space on the Pico |
|------|-------------------|
| 12 questions | about 820 KB |
| 12 pictures | about 380 KB |
| 12 animal sounds | about 100 KB |
| Programs and drivers | under 250 KB |
| **Still free** | **about 1,500 KB** |

Neither sound format is loaded all at once. The driver reads a small piece, sends it to the
amplifier, and reads the next piece, so a long clip needs no more memory than a short one.

## Check Your Understanding

1. What animal appears if you press PREVIOUS on the very first animal?
2. Why can a `.pic` file be one quarter of the size of a full-color picture?
3. A question is 2 seconds long. About how many bytes does it use?

??? question "Answers"
    1. The owl. `(0 - 1) % 12` is `11`, the last animal in the list.
    2. It stores a 4-bit color number for each pixel instead of a 16-bit color.
    3. About 64,000 bytes: 2 seconds x 32,000 bytes a second.

Next, [make it your own](customize.md).
