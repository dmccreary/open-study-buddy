# Test 02: The Probe
# Checks the files, then asks the DFPlayer questions. It makes no sound.
#
# PASS: every file is "ok", the player answers, and each folder reports the
# number of files that catalog.py lists.

NAME = "02-probe.py"
VERSION = "1.0"
print("{} v{}".format(NAME, VERSION))

import os

REQUIRED = ("config.py", "catalog.py", "lib/dfplayer.py", "lib/buttons.py",
            "lib/screen.py", "lib/picture.py", "lib/shapes.py",
            "lib/gc9b72.py", "lib/vga1_8x16.py", "lib/vga1_bold_16x32.py")
missing = []
for path in REQUIRED:
    try:
        os.stat(path)
        print("  ok      ", path)
    except OSError:
        missing.append(path)
        print("  MISSING ", path)
if missing:
    raise SystemExit("Run upload-code.sh, then try again.")

import catalog
import config
from dfplayer import DFPlayer, ASK_VOLUME, ASK_FOLDER_COUNT

player = DFPlayer()
print("BUSY reads", player.busy.value(), "while idle")

volume = player.ask(ASK_VOLUME)
if volume is None:
    print("NO ANSWER from the DFPlayer. Check VCC and GND, that GP0 goes to")
    print("RX and GP1 to TX, and that a FAT32 card is in the slot.")
else:
    print("The player answers. Volume is", volume)
    folders = [(i + 1, len(titles), title)
               for i, (title, titles) in enumerate(catalog.CATEGORIES)]
    folders.append((catalog.NAMES_FOLDER, len(catalog.CATEGORIES), "names"))
    for folder, expected, title in folders:
        count = player.ask(ASK_FOLDER_COUNT, folder)
        print("  folder {:02}  {:<8} expected {}, found {}".format(
            folder, title, expected, count))
