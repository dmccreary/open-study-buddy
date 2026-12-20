#!/usr/bin/env bash
# Make a stand-in voice clip for anything that has no recording yet,
# using the macOS "say" command. Reads the names from ../things.py and
# writes the files that are missing:
#
#   questions/<name>.wav   "What sound does the doorbell make?"
#   sounds/<name>.wav      "Ding, dong!"
#
#   tools/make-audio.sh
#   VOICE=Shelley tools/make-audio.sh    # a different voice
#
# It never replaces a file that exists, so your recordings are safe. Apple
# licenses its system voices for personal, non-commercial use only, so
# record your own voice before you publish or sell anything.
#
# To use a recording, convert it first:
#   ffmpeg -i doorbell.m4a -ac 1 -ar 16000 -c:a pcm_s16le questions/doorbell.wav
#   ffmpeg -i ding.mp3 -ac 1 -ar 8000 -c:a adpcm_ima_wav -block_size 256 sounds/doorbell.wav

set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/.."

VOICE="${VOICE:-Samantha}"
WORDS_PER_MINUTE="${WORDS_PER_MINUTE:-140}"     # slow and clear

if ! command -v say >/dev/null 2>&1; then
    echo "Error: this needs the macOS 'say' command." >&2
    exit 1
fi

speak() {
    local file="$1" text="$2"
    if [[ -f "$file" ]]; then
        return
    fi
    say -v "$VOICE" -r "$WORDS_PER_MINUTE" -o "$file" \
        --file-format=WAVE --data-format=LEI16@16000 "$text"
    echo "  made $file"
}

mkdir -p questions sounds
python3 -B -c '
from things import THINGS
for name, says in THINGS:
    print(name + "|" + says)
' | while IFS='|' read -r name says; do
    speak "questions/$name.wav" "What sound does the ${name//_/ } make?"
    speak "sounds/$name.wav" "$says"
done

du -ch questions sounds | tail -1
