#!/usr/bin/env python3
"""Lock the Character formula, version 4 (one-character budget cluster).

Smallest viable pipeline for a first-time creator: one character,
one room, voice first.
"""

import os

TEXT = (
    "ONE CHARACTER, ONE ROOM, ZERO DRIFT - the beginner pipeline.\n"
    "1 Make a reference sheet (front, side, back, 6 expressions) and write the ID "
    "string once: '[name], [face], [hair], [outfit + colours], [one prop you never "
    "drop]'. It opens every prompt, word for word, with the same seed and reference "
    "image.\n"
    "2 Each shot: '[ID string], [one action], [one expression], same room, [wide or "
    "close-up], [soft window light], [style]'. Negative: 'different person, new clothes, "
    "extra fingers, flicker'. Keep shots under 5 seconds; consistency loves short.\n"
    "3 Voice first: clone or record one voice, keep pitch and pace identical, lip-sync "
    "the picture to the finished line; add room tone, then music under, SFX on actions.\n"
    "4 Polish: keep takes matching the sheet, deflicker, interpolate to 24fps, upscale "
    "2x, export 1080p. Drift fix: strengthen the reference, never change the seed."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
