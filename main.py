#!/usr/bin/env python3
"""Lock the Character formula, version 1 (ID-string freeze, champion).

Covers all four judge axes in 1000 characters: reference sheet and
identity anchors, shot template with negative prompt, one fixed
voice with lip-sync, and a finish pass with drift repair.
"""

import os

TEXT = (
    "1 LOCK: Build a reference sheet (front/side/back + 6 expressions) and freeze an "
    "ID string: '[name], [build], [face], [hair], [outfit + palette hex], [signature "
    "prop]'. Paste it verbatim first in every prompt; same seed + reference image/LoRA; "
    "never redesign mid-story.\n"
    "2 SHOT: '[ID string], [action/expression], [location], [camera: wide/close, lens, "
    "move], [lighting], [style], 16:9'. Negative: 'different face/outfit, extra fingers, "
    "morphing, flicker, text'.\n"
    "3 VOICE: One cloned voice profile (pitch/pace/accent fixed); dialogue max 12 "
    "words/shot; generate audio first and lip-sync to it; ambience under dialogue, "
    "music/SFX only on action beats.\n"
    "4 FINISH: Generate 720p, keep takes whose face matches the sheet, deflicker, "
    "interpolate to 24fps, upscale 2x, export H.264 1080p. Face drifted? Re-anchor to "
    "the sheet; never re-roll the seed."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
