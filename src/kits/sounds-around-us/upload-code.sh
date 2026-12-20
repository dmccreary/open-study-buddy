#!/usr/bin/env bash
# Upload the Sounds Around Us kit to a Raspberry Pi Pico 2 with mpremote:
# the drivers, the settings, the numbered tests, the voice clips, and the
# pictures. It works from any folder.
#
#   ./upload-code.sh
#   PORT=/dev/cu.usbmodem14301 ./upload-code.sh    # pick the port yourself
#   INSTALL_MAIN=1 ./upload-code.sh                # also install the game
#                                                  # as main.py
#
# Quit or disconnect Thonny first. Only one program can use the Pico's
# serial port at a time.

set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")"

if ! command -v mpremote >/dev/null 2>&1; then
    echo "Error: mpremote is not installed. Run: pip install mpremote" >&2
    exit 1
fi

if [[ -z "${PORT:-}" ]]; then
    shopt -s nullglob
    ports=( /dev/cu.usbmodem* /dev/ttyACM* /dev/ttyUSB* )
    shopt -u nullglob
    if (( ${#ports[@]} == 0 )); then
        echo "Error: no Pico found. Plug it in and try again." >&2
        exit 1
    fi
    PORT="${ports[0]}"
    if (( ${#ports[@]} > 1 )); then
        echo "Found more than one board: ${ports[*]}"
        echo "Using the first. Set PORT=... to choose another."
    fi
fi
echo "Using $PORT"

if ! mpremote connect "$PORT" exec "pass"; then
    echo "Error: could not talk to the Pico. Quit Thonny and try again." >&2
    exit 1
fi

# upload_folder FOLDER PATTERN -- copy matching files to the same folder
# on the Pico.
upload_folder() {
    local folder="$1" pattern="$2"
    echo "Uploading $folder/ ..."
    mpremote connect "$PORT" fs mkdir ":$folder" >/dev/null 2>&1 || true
    mpremote connect "$PORT" fs cp "$folder"/$pattern ":$folder/"
}

upload_folder lib "*.py"
echo "Uploading programs ..."
mpremote connect "$PORT" fs cp ./*.py :
upload_folder questions "*.wav"
upload_folder sounds "*.wav"
upload_folder pictures "*.pic"

if [[ -n "${INSTALL_MAIN:-}" ]]; then
    echo "Installing the game as main.py ..."
    mpremote connect "$PORT" fs cp 08-main-template.py :main.py
fi

echo "Done. Run 02-probe.py next."
