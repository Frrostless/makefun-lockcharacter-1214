#!/usr/bin/env python3
"""Lock the Character formula, version 5 (failure-first diagnostic).

Orthogonal rebuild of the v1 four-section checklist: opens with the
three causes of drift and routes each symptom to its fix, covering
character consistency, voice, picture quality and the shot template
with troubleshooting inside 1000 characters. Selected after R1 by a
dual-judge gate (4/4 vs the v1 final); TEXT is the judged wording.
"""

import os

TEXT = (
    "Drift has 3 causes only: your words change, your reference changes, or the shot "
    "asks too much. Fix in that order.\n"
    "FACE CHANGES SHOT TO SHOT -> prompt drift. Freeze an ID string '[name], [build], "
    "[face], [hair], [outfit + palette hex], [signature prop]', paste verbatim first, "
    "every prompt, same seed + reference sheet (front/side/back, 6 expressions)/LoRA; "
    "never redesign mid-story.\n"
    "OUTFIT SWAPS, EXTRA FINGERS -> overloaded shot. One action/expression, 3-5s, "
    "template '[ID], [action], [place], [camera: wide/close, lens, move], [light], "
    "[style], 16:9'; negative 'different face/outfit, morphing, extra limbs, flicker, "
    "text'.\n"
    "VOICE/MOUTH WRONG -> audio came last. One cloned voice (pitch/pace/accent fixed), "
    "max 12 words/shot, audio first, lip-sync to it; ambience under, music/SFX on "
    "beats.\n"
    "LOOKS CHEAP -> finish, don't regenerate: generate 720p, keep matching takes, "
    "deflicker, interpolate 24fps, upscale 2x, export H.264 1080p. Still drifted? "
    "Re-anchor to the sheet; never re-roll the seed."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
