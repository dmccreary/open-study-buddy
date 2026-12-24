# Voice Recording Script

Read each sentence in a warm, clear voice, the way you would ask a small child.

1. What sound does the **doorbell** make?

2. What sound does the **door** make?

3. What sound does the **phone** make?

4. What sound does the **microwave** make?

5. What sound does the **vacuum** make?

6. What sound does the **toilet** make?

7. What sound does the **clock** make?

8. What sound does the **robin** make?

9. What sound does the **car** make?

10. What sound does the **bicycle** make?

11. What sound does the **train** make?

12. What sound does the **fire engine** make?

## How to Record

1. Close the door, and silence your phone and Mac notifications.
2. Open **QuickTime Player** and choose **File → New Audio Recording**.
3. Click the red record button, and wait two seconds.
4. Read sentences 1 to 12 in order. Count "one, two" silently after each one. Don't say the numbers aloud.
5. If you flub a line, pause and read it again. The extra piece can be skipped later.
6. Click the stop button, then choose **File → Save**. Name it `voice` and save it to the **Desktop**.

## Split the Recording

Run this in the Terminal:

```bash
python3 -B /Users/dan/Documents/ws/open-study-buddy/src/kits/sounds-around-us/tools/split-voice.py ~/Desktop/voice.m4a
```

If it finds more or fewer than 12 pieces, it saves nothing and lists what it found. To skip a flubbed line,
add `--drop` and its piece number to the end of the command, such as `--drop 3`.

## Listen to Your Recordings

```bash
for f in /Users/dan/Documents/ws/open-study-buddy/src/kits/sounds-around-us/questions/*.wav; do afplay "$f"; done
```
