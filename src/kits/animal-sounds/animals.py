# The animals in the game, in the order the Next button shows them.
#
# Each line is (name, what it says). The name is also the file name, so
# "cow" uses these three files:
#
#     questions/cow.wav    "What does the cow say?"
#     sounds/cow.wav       "Moo!"
#     pictures/cow.pic     the picture
#
# To add an animal: add a line here, run tools/make-audio.sh, draw it in
# tools/make-pictures.py and run that, then run upload-code.sh. Names are
# lower case with no spaces.

ANIMALS = (
    ("cat", "Meow!"),
    ("dog", "Woof, woof!"),
    ("cow", "Moo!"),
    ("pig", "Oink, oink!"),
    ("duck", "Quack, quack!"),
    ("sheep", "Baa, baa!"),
    ("horse", "Neigh!"),
    ("frog", "Ribbit, ribbit!"),
    ("bee", "Buzz, buzz!"),
    ("rooster", "Cock-a-doodle-doo!"),
    ("lion", "Roar!"),
    ("owl", "Hoo, hoo!"),
)

# Some recordings are very short: the dog is a single bark. The animals
# listed here play their sound twice.
PLAY_TWICE = ("dog", "pig", "sheep", "frog")
PAUSE_MS = 100               # extra quiet between the two


def question_file(name):
    return "questions/{}.wav".format(name)


def sound_file(name):
    return "sounds/{}.wav".format(name)


def picture_file(name):
    return "pictures/{}.pic".format(name)


def play_sound(speaker, name):
    """Play the animal's sound, twice if it is in PLAY_TWICE."""
    speaker.play_wav(sound_file(name))
    if name in PLAY_TWICE:
        speaker.rest(PAUSE_MS)
        speaker.play_wav(sound_file(name))
