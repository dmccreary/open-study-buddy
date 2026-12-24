# What is on the microSD card. The DFPlayer cannot tell us file names, so
# this list is how the programs know what each number is.
#
# The first category is folder 01 on the card, the second is folder 02, and
# so on. The first title in a category is file 001.mp3.
#
# After you edit this file, make the card again with tools/make-card.py and
# upload the kit again.

CATEGORIES = (
    ("Songs", ("Twinkle Twinkle", "Mary Had a Little Lamb",
               "Hot Cross Buns")),
    ("Stories", ("The Sleepy Robot", "The Owl Who Listened")),
    ("Sounds", ("Doorbell", "Robin", "Train", "Fire Engine")),
)

# Folder 10 says the category names: 001.mp3 is the first category.
NAMES_FOLDER = 10

# Clips in the ADVERT folder can cut into a playing track.
REMINDERS = ("Time to stretch and take a sip of water.",)
