#!/usr/bin/env python3
"""Write a short DIY perfume recipe inspired by Bleu de Chanel.

An original kitchen recipe using only the public notes below; it does
not claim to be the proprietary formula. The gram weights form a
balanced pyramid: lemon and a little mint on top, grapefruit and
ginger in the heart, and cedarwood, sandalwood and incense anchoring
the base. Mint and incense are kept low because both easily dominate.
"""

import os

TOP = [("lemon", 2.2), ("mint", 0.5)]
HEART = [("grapefruit", 1.8), ("ginger", 1.0)]
BASE = [("cedarwood", 2.0), ("sandalwood", 1.8), ("incense", 0.7)]
ALCOHOL_G = 40.0  # 10 g oils + 40 g alcohol = one 50 g bottle


def layer(items):
    return ", ".join(f"{name} {grams:.1f} g" for name, grams in items)


def build_recipe():
    total = sum(g for _, g in TOP + HEART + BASE)
    assert abs(total - 10.0) < 1e-9, total
    return (
        "Bleu-inspired kitchen perfume (my own take, not the original formula)\n"
        f"Top: {layer(TOP)}\n"
        f"Heart: {layer(HEART)}\n"
        f"Base: {layer(BASE)}\n"
        f"Total oils: {total:.1f} g. On a 0.1 g scale, tare a clean glass "
        "beaker and weigh in the base oils first, then heart, then top, "
        f"stirring as you go. Add {ALCOHOL_G:.0f} g perfumer's alcohol "
        "(50 g in all), funnel into a dark glass spray bottle and shake "
        "gently. Macerate 3 weeks in a cool, dark cupboard, shaking every "
        "few days; if cloudy, pour through a coffee filter, then rest 2 days.\n"
        "Patch test first: dab a little of the diluted perfume on your "
        "inner forearm, wait 24 hours, and skip it if you get redness, "
        "itching or burning; keep away from eyes and broken skin."
    )


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip()
    if os.path.isdir("/output"):
        path = "/output/entry.txt"
    else:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {path}: {len(text)} chars")


if __name__ == "__main__":
    main()
