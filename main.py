#!/usr/bin/env python3
"""Baccarat Rouge 540 inspired-by home recipe.

Builds the recipe text and writes it to /output/entry.txt, where the
make.fun judge reads it.
"""
from pathlib import Path

HEADLINE = (
    "Baccarat Rouge 540, at home -- an inspired-by blend "
    "(not the commercial formula)."
)

MATERIALS = (
    "What you need (buy from a perfumery supplier; use skin-safe, "
    "IFRA-compliant materials):\n"
    "- Top: saffron infusion 3 drops, jasmine absolute 6 drops\n"
    "- Heart: ambroxan (amberwood) 8 drops, ambergris tincture 4 drops\n"
    "- Base: fir balsam 5 drops, cedarwood 6 drops, "
    "sugar cane absolute 3 drops, oakmoss absolute 2 drops\n"
    "- Perfumer's alcohol, 30 ml; a dark glass bottle; a pipette"
)

METHOD = (
    "How to mix, in order:\n"
    "1. Pour the alcohol into the bottle. Add the top notes first, then "
    "the heart, then the base, swirling gently after each group.\n"
    "2. Dilute to a wearable 20% strength: about 6 ml of the blend to "
    "24 ml of alcohol.\n"
    "3. Macerate 4 weeks in a cool, dark place, shaking once a week. "
    "The scent rounds out and the saffron softens."
)

USAGE = (
    "To use and store: patch-test on your inner arm first, then one "
    "spray on warm skin (wrists or neck). Keep the bottle upright, "
    "away from light and heat; use within a year."
)

PARTS = (HEADLINE, MATERIALS, METHOD, USAGE)
OUTPUT_FILE = Path("/output/entry.txt")
PARAGRAPH_BREAK = "\n\n"


def render_recipe(sections):
    """Join the recipe sections into the final entry text."""
    return PARAGRAPH_BREAK.join(sections)


def save_entry(text, destination=OUTPUT_FILE):
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(text, encoding="utf-8")


def main():
    text = render_recipe(PARTS)
    save_entry(text)
    print(text)


if __name__ == "__main__":
    main()
