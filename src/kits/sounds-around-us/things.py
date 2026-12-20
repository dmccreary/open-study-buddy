# The things in the game, in the order the Next button shows them.
#
# Each line is (name, what it sounds like). The name is also the file name,
# so "doorbell" uses these three files:
#
#     questions/doorbell.wav    "What sound does the doorbell make?"
#     sounds/doorbell.wav       "Ding, dong!"
#     pictures/doorbell.pic     the picture
#
# Names are lower case. Use an underscore for a space: "fire_engine" is
# shown as FIRE ENGINE.
#
# To add a thing: add a line here, run tools/make-audio.sh, draw it in
# tools/make-pictures.py and run that, then run upload-code.sh.
#
# This file is not called sounds.py because "import sounds" would find the
# sounds/ folder instead.

THINGS = (
    ("doorbell", "Ding, dong!"),
    ("door", "Knock, knock!"),
    ("phone", "Ring, ring!"),
    ("microwave", "Beep, beep, beep!"),
    ("vacuum", "Vroom!"),
    ("toilet", "Flush!"),
    ("clock", "Tick, tock!"),
    ("robin", "Tweet, tweet!"),
    ("car", "Honk, honk!"),
    ("bicycle", "Ring-a-ding!"),
    ("train", "Whoo-whoo!"),
    ("fire_engine", "Wee-oo!"),
)

# The phone recording is one ring. Anything listed here plays its sound
# twice. Python needs the comma after a single name.
PLAY_TWICE = ("phone",)
PAUSE_MS = 100               # extra quiet between the two


def label(name):
    """The name as people write it: "fire_engine" becomes "fire engine"."""
    return name.replace("_", " ")


def question_file(name):
    return "questions/{}.wav".format(name)


def sound_file(name):
    return "sounds/{}.wav".format(name)


def picture_file(name):
    return "pictures/{}.pic".format(name)


def play_sound(speaker, name):
    """Play the thing's sound, twice if it is in PLAY_TWICE."""
    speaker.play_wav(sound_file(name))
    if name in PLAY_TWICE:
        speaker.rest(PAUSE_MS)
        speaker.play_wav(sound_file(name))
