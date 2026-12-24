---
title: "Story and Music Box: Story Scripts"
description: "Ten very short original stories for two-year-olds, ready to read aloud and record, with category names and a reminder."
---

# Story Scripts

Each story has about 40 words, which is around half a minute with the pauses. Record one story per file, as described in
[Record Your Own Sounds](recording.md). Say a child's name wherever you see **[Name]**, and pause at each
*(wait)* without saying it.

## 1. Where Is the Duck?

Where is the duck? *(wait)*

Is the duck under the bed? No!

Is the duck in the shoe? No!

Is the duck in the fridge? Brrr! No!

Listen. Quack, quack! *(wait)*

The duck is in the bath! Hello, duck. Splash, splash, splash!

## 2. Goodnight Sounds

Goodnight, dog. Woof, woof. Shhh.

Goodnight, cow. Mooooo. Shhh.

Goodnight, car. Beep, beep. Shhh.

Goodnight, clock. Tick, tock. Shhh.

Goodnight, moon. You don't make a sound. Shhh.

Goodnight, [Name]. Mmm-wah!

## 3. Stomp, Clap, Hug

The bear goes stomp, stomp, stomp. Can you stomp? *(wait)*

The seal goes clap, clap, clap. Can you clap? *(wait)*

The bunny goes hop, hop, hop. Can you hop? *(wait)*

And I go... hug, hug, HUG! A big hug for [Name].

## 4. The Little Red Ball

[Name] has a little red ball.

Roll, roll, roll. The ball rolls under the chair. Where did it go? *(wait)*

There it is!

Bounce, bounce, bounce. The ball bounces to the door.

Roll, roll, roll. The ball rolls back to [Name].

Hello, little red ball!

## 5. Who Says Moo?

Who says moo? *(wait)* The cow says moo!

Who says baa? *(wait)* The sheep says baa!

Who says oink? *(wait)* The pig says oink!

Who says meow? *(wait)* The cat says meow!

Who says "I love you"? *(wait)*

I do! I love you, [Name].

## 6. Splash in the Puddle

Rain, rain. Drip, drop, drip.

On go the boots. One boot. Two boots!

Out goes [Name]. What is that? A puddle!

Ready? One, two, three... SPLASH!

Wet knees. Wet nose. Silly [Name]!

Time to go in. Rub, rub, rub. All dry.

## 7. Teddy Is Hungry

Teddy is hungry. His tummy says grrr.

Would Teddy like a shoe? No, no, no!

Would Teddy like a hat? No, no, no!

Would Teddy like a banana? *(wait)*

Yes! Peel, peel, peel. Munch, munch, munch.

All gone! Thank you, says Teddy.

## 8. The Big Truck

Here comes the big truck. Vroom, vroom!

The truck goes up the hill. Up, up, up.

The truck goes down the hill. Down, down, down. Wheee!

The truck stops. Screech!

The horn says beep, beep! Can you say beep, beep? *(wait)*

Bye-bye, big truck. Vroooom.

## 9. Peekaboo, Sun

The sun is hiding. Where is the sun? *(wait)*

Is it behind the tree? Peek! No.

Is it behind the house? Peek! No.

Is it behind the big white cloud?

Peekaboo! There is the sun! Good morning, sun.

Good morning, [Name]!

## 10. Bath, Book, Bed

The day is done. What comes next?

Bath. Splish, splash. Wash your toes.

Jammies. One arm, two arms. In you go!

Teeth. Brush, brush, brush.

Book. Turn the page. Turn the page.

Bed. Snuggle, snuggle. Close your eyes.

Night-night, [Name]. I love you.

## Category Names and Reminder

Record each line as its own file.

| Say | Save as |
|-----|---------|
| "Songs!" | `10/001.mp3` |
| "Story time!" | `10/002.mp3` |
| "Sounds!" | `10/003.mp3` |
| "Time for a little sip of water." | `ADVERT/0001.mp3` |

## Titles for catalog.py

If you record all ten stories in this order, this is the Stories line:

```python
    ("Stories", ("Where Is the Duck?", "Goodnight Sounds",
                 "Stomp, Clap, Hug", "The Little Red Ball",
                 "Who Says Moo?", "Splash in the Puddle",
                 "Teddy Is Hungry", "The Big Truck", "Peekaboo, Sun",
                 "Bath, Book, Bed")),
```
