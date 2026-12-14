# SPDX-License-Identifier: MIT
"""Write the Lock the Character, Lock the Look entry to the output directory.

The formula text lives in entry.txt and is written unchanged after
validation, so repeated runs are byte-identical.
"""
import os
from pathlib import Path

ENTRY = '1 ANCHORS: fixed reference sheet (front/side/expressions) + identity line: face, hair, outfit, palette, proportions; reuse verbatim every shot. 2 TEMPLATE: [anchor] + [action] + [camera] + [lighting] + [style], negative: morphing, extra fingers, wardrobe change. 3 CONTINUITY: same seed/reference image or LoRA, locked wardrobe/props/background, match last frame to next first frame. 4 SOUND: one voice profile, timed dialogue, lip-sync pass, ambience/music/SFX under voice. 5 QC: upscale, interpolate, fix flicker/artifacts, export 1080x1920. 6 FIX: face drift=re-anchor; outfit swap=negative+seed; flicker=lower motion.'


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 1000):
        raise ValueError(f"entry must be 1-1000 characters, got {len(text)}")
    text.encode("utf-8")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


# Direct execution only; importing this module writes nothing.
if __name__ == "__main__":
    main()
