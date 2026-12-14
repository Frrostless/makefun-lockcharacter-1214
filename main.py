#!/usr/bin/env python3
"""Lock the Character formula, version 3 (continuity-bible cluster).

Wardrobe/prop/background continuity tables plus match-cut transitions.
"""

import os

TEXT = (
    "THE CONTINUITY BIBLE (one page, never edited mid-film): face + hair + proportions; "
    "outfit with palette hex; signature prop; voice profile (pitch, pace, accent); "
    "style line. Copy the bible's ID string into every prompt unchanged, same seed, "
    "same reference image.\n"
    "SHOT TEMPLATE: '[ID string], [action], [expression], [location from bible], "
    "[camera + move], [lighting], [style]'. Negative: 'different character, wardrobe "
    "change, morphing hands, flicker, subtitles'. Log each shot's outfit state, prop "
    "hand and background so the next shot matches; end shots on a movement the next "
    "shot continues (match cut).\n"
    "SOUND: One voice for the whole film, lines under 12 words, lip-sync to finished "
    "audio; ambience continuous across cuts, music/SFX cued to actions.\n"
    "FINISH: 720p takes, reject any off-bible face, deflicker, interpolate to 24fps, "
    "upscale 2x, export 1080p H.264."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
