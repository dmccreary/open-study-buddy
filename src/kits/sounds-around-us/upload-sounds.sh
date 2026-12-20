#!/usr/bin/env bash
# Refresh the sounds and their decoder on an existing kit.
# Set PORT=/dev/cu.usbmodem... to select one board explicitly.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

if [[ -z "${PORT:-}" ]]; then
    shopt -s nullglob
    ports=( /dev/cu.usbmodem* /dev/ttyACM* /dev/ttyUSB* )
    if (( ${#ports[@]} != 1 )); then
        echo "Connect one Pico or set PORT to its serial device." >&2
        exit 1
    fi
    PORT="${ports[0]}"
fi

# Check every expected file before making changes to the board.
files=()
while read -r name; do
    file="sounds/$name.wav"
    [[ -s "$file" ]] || { echo "Missing $file" >&2; exit 1; }
    files+=("$file")
done <<< "$(python3 -B -c 'from things import THINGS
for name, _ in THINGS: print(name)')"

mpremote connect "$PORT" exec 'import os
for folder in ("lib", "sounds"):
    if folder not in os.listdir():
        os.mkdir(folder)' \
    + fs cp lib/speaker.py :lib/speaker.py \
    + fs cp "${files[@]}" :sounds/
echo "Uploaded speaker.py and ${#files[@]} sounds. Run 07-play-sounds.py to listen."
