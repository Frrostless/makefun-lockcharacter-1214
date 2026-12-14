#!/usr/bin/env python3
"""Lock the Character formula, version 2 (storyboard-first cluster).

Keyframe-first workflow: approve stills before spending on motion.
"""

import os

TEXT = (
    "STORYBOARD FIRST, MOTION SECOND.\n"
    "1 SHEET: One character sheet (turnaround + expressions + outfit palette hex) and "
    "one location plate per scene. Every shot prompt starts with the same ID string: "
    "'[name, face, hair, outfit, signature prop]', same seed and reference image.\n"
    "2 KEYFRAMES: Generate each shot as a still first: '[ID string], [pose/expression], "
    "[location plate], [camera], [lighting], [style]'. Negative: 'new face, new outfit, "
    "extra limbs, text'. Approve the still against the sheet before animating; animate "
    "only approved frames, 3-5 seconds each, camera move named in the prompt.\n"
    "3 SOUND: Record or clone one voice once; cut dialogue to the keyframes, lip-sync "
    "after; room tone throughout, music ducked under speech, SFX on visible actions.\n"
    "4 FINISH: Deflicker, interpolate to 24fps, upscale 2x, export 1080p H.264. A "
    "drifting shot returns to its approved still, never to chance."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
