# Lab 08: Folders Are Categories
# Says each category's name, then plays its first track.

NAME = "08-folders.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import catalog
from dfplayer import DFPlayer

player = DFPlayer()

try:
    for folder, (title, tracks) in enumerate(catalog.CATEGORIES, 1):
        print("folder {:02}: {} ({})".format(folder, title, tracks[0]))
        for clip in ((catalog.NAMES_FOLDER, folder), (folder, 1)):
            if player.play(*clip):
                player.wait_until_done()
finally:
    player.stop()
