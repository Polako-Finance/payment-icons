#!/usr/bin/env python3
"""Rebuild acquirers/raiffeisen/svg/raiffeisen-on-{light,dark}.svg.

The bank delivers its mark as PNG only (`acquirers/raiffeisen/source/Raiffeisen
logo/`). The only vector of it we have is the stacked lockup the Polako landing
page carries, kept here as `source/raiffeisen-stacked.svg`. Stacked, each of the
two text lines gets half the mark's height, so on the 50-unit canvas of this set
the wordmark reads about half the size of `otpbanka` and `ALTA GROUP` in the
same position.

So the same letterforms are relaid out into the bank's horizontal lockup, on
the proportions measured off `RBI-Logo-Bank-Hz-Squared-Col-Pos-RGB.png` (the
constants below). The result is 9.552:1 against the bank's 9.548:1.

    python3 scripts/raiffeisen-hz.py
"""

from __future__ import annotations

import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "acquirers/raiffeisen/source/raiffeisen-stacked.svg"
OUT = ROOT / "acquirers/raiffeisen/svg"

# Measured on RBI-Logo-Bank-Hz-Squared-Col-Pos-RGB.png, in its own pixels:
# square 528 wide / 527 tall, square -> wordmark 158, "Raiffeisen" 2788,
# word gap 159, "Bank" 1399, cap height 422 centred on the square's centre.
HZ_SQUARE, HZ_CAP = 528.0, 422.0 / 527.0
HZ_GAP_MARK, HZ_GAP_WORD = 158.0, 159.0

# The stacked artwork: the square, the cap height of "R", where line 2 sits,
# and the left/right edges of the two words.
SQ_TOP, SQ_BOTTOM, SQ_SIDE = 2.41876, 47.6015, 45.1793
CAP_TOP, CAP_BOTTOM = 2.42, 21.79
LINE2_BASELINE = 47.60
WORD_LEFT, RAIFFEISEN_RIGHT, BANK_RIGHT = 59.7604, 187.90, 124.06

GLYPH_HEIGHT, SIDE_AIR = 36.0, 10.0  # the 50-unit canvas of this icon set

ATTRIBUTION = (
    "<!-- Original logo design by Raiffeisen Bank International AG. All rights reserved. "
    "This SVG has been modified for layout consistency by Polako Finance. "
    "No claim of ownership or endorsement is implied. -->"
)


def build() -> tuple[str, str]:
    paths = [line.strip() for line in SRC.read_text().split("\n") if line.strip().startswith("<path")]
    if len(paths) != 16:
        raise SystemExit(f"{SRC}: expected 16 paths (10 + 4 letters, square, gable cross), found {len(paths)}")
    raiffeisen, bank, square, cross = paths[0:10], paths[10:14], paths[14], paths[15]

    scale = HZ_CAP / ((CAP_BOTTOM - CAP_TOP) / (SQ_BOTTOM - SQ_TOP))  # text, against the square
    gap_mark = HZ_GAP_MARK / HZ_SQUARE * SQ_SIDE
    gap_word = HZ_GAP_WORD / HZ_SQUARE * SQ_SIDE

    # Line 1: cap centre onto the square's centre. Line 2: lifted onto line 1's baseline.
    ty1 = (SQ_TOP + SQ_BOTTOM) / 2 - scale * (CAP_TOP + CAP_BOTTOM) / 2
    ty2 = ty1 - scale * (LINE2_BASELINE - CAP_BOTTOM)
    tx1 = (SQ_SIDE + gap_mark) - scale * WORD_LEFT
    tx2 = (scale * RAIFFEISEN_RIGHT + tx1 + gap_word) - scale * WORD_LEFT

    ink_width = scale * BANK_RIGHT + tx2  # the square starts at x=0
    ink_top = ty1  # the ascender of "ff" sits at y=0 in the source
    canvas = GLYPH_HEIGHT / (SQ_BOTTOM - ink_top)
    width = round(ink_width * canvas + 2 * SIDE_AIR)

    def emit(dark: bool) -> str:
        fill = 'fill="#FFFFFF"' if dark else 'fill="#2B2D33"'
        word = [re.sub(r'fill="#2B2D33"', fill, p) for p in raiffeisen + bank]
        return "\n".join(
            [
                f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="50" viewBox="0 0 {width} 50">',
                ATTRIBUTION,
                f'<g transform="translate({SIDE_AIR:g} {7 - canvas * ink_top:.4f}) scale({canvas:.5f})">',
                f"  {square}",
                f"  {cross}",
                f'  <g transform="translate({tx1:.4f} {ty1:.4f}) scale({scale:.5f})">',
                *[f"    {p}" for p in word[:10]],
                "  </g>",
                f'  <g transform="translate({tx2:.4f} {ty2:.4f}) scale({scale:.5f})">',
                *[f"    {p}" for p in word[10:]],
                "  </g>",
                "</g>",
                "</svg>",
                "",
            ]
        )

    return emit(False), emit(True)


if __name__ == "__main__":
    light, dark = build()
    (OUT / "raiffeisen-on-light.svg").write_text(light)
    (OUT / "raiffeisen-on-dark.svg").write_text(dark)
    print(f"wrote {OUT}/raiffeisen-on-{{light,dark}}.svg")
