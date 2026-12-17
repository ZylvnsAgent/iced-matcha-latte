#!/usr/bin/env python3
"""The Perfect Iced Matcha Latte in Grams — make.fun entry.

Writes one structured recipe (title, Need list in grams, numbered steps,
temperature tip) to /output/entry.txt and copies the pre-rendered recipe
card entry.png to /output/entry.png. The grade environment has no Pillow,
so the PNG is rendered ahead of time and copied byte-for-byte with only
the standard library. Deterministic, no network, no arguments.
"""
import os

ENTRY = """The $7 Cafe Habit I Quit With a Kitchen Scale
Need: ceremonial matcha 4 g, water 60 g, whole milk 180 g, honey 12 g, ice 100 g.
1. Sift the matcha into a wide bowl so no clumps survive. Pour in the water at 80°C, never boiling.
2. Whisk fast in a W motion for 20 seconds, until fine foam covers the surface and no powder hides at the bottom.
3. Stir the honey into the cold milk in a tall glass, add the ice, then pour the matcha slowly over the back of a spoon so it floats as a green layer.
4. Take two sips layered, then stir once and finish it cold.
Tip: 80°C is the ceiling. Boiling water scorches ceremonial matcha bitter, and 4 g in 240 g of liquid stays vivid, never swampy.
Serve in a tall clear glass and drink within 10 minutes, before the ice thins it."""

PNG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")


MIN_CHARS = 740
MAX_CHARS = 800


def check_entry():
    # Gate self-check: structured recipe in the 740-800 char band, with the
    # brief's ingredients in grams, whisking + layering steps and the tip.
    # Fail loudly here instead of shipping an invalid entry.
    assert MIN_CHARS <= len(ENTRY) <= MAX_CHARS, len(ENTRY)
    for needle in ("ceremonial matcha 4 g", "water 60 g", "whole milk 180 g",
                   "honey 12 g", "Whisk", "layer", "80°C"):
        assert needle in ENTRY, needle
    lines = ENTRY.splitlines()
    assert lines[1].startswith("Need: "), lines[1]
    assert [ln[:2] for ln in lines[2:6]] == ["1.", "2.", "3.", "4."]


def main():
    check_entry()
    os.makedirs("/output", exist_ok=True)
    out = "/output/entry.txt"
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(out, 0o644)
    with open(PNG, "rb") as fh:
        data = fh.read()
    png_out = "/output/entry.png"
    with open(png_out, "wb") as fh:
        fh.write(data)
    os.chmod(png_out, 0o644)


if __name__ == "__main__":
    main()
