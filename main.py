"""Kitchen Bleu: a 30 g inspired-by perfume recipe, written to /output/entry.txt."""

import os

# Fragrance oils in grams, grouped as a simple pyramid. The base is the
# heaviest part so the citrus opening dries down to wood and incense
# instead of vanishing, and the mint is kept small so it reads as a
# fresh lift rather than toothpaste.
TOP = [
    ("lemon", 1.00),
    ("mint", 0.25),
]
HEART = [
    ("grapefruit", 0.85),
    ("ginger", 0.45),
]
BASE = [
    ("cedarwood", 1.10),
    ("sandalwood", 0.85),
    ("incense", 0.50),
]
ALCOHOL_GRAMS = 25.00
TOTAL_GRAMS = 30.00


def grams(value):
    """Format a weight the way a kitchen scale shows it: two decimals."""
    return f"{value:.2f} g"


def note_line(label, notes):
    parts = ", ".join(f"{name} {grams(weight)}" for name, weight in notes)
    return f"{label}: {parts}."


def build_recipe():
    oil_total = sum(weight for _, weight in TOP + HEART + BASE)
    base_total = sum(weight for _, weight in BASE)
    # The base must outweigh either lighter layer on its own, or the
    # dry-down has nothing to hold the citrus and ginger up.
    assert base_total > sum(weight for _, weight in TOP)
    assert base_total > sum(weight for _, weight in HEART)
    assert abs(oil_total + ALCOHOL_GRAMS - TOTAL_GRAMS) < 0.001
    lines = [
        "Kitchen Bleu, 30 g (oils weighed to 0.01 g)",
        (
            note_line("Top", TOP)
            + " "
            + note_line("Heart", HEART)
            + " "
            + note_line("Base", BASE)
            + f" Perfumer's alcohol (95%) {grams(ALCOHOL_GRAMS)}."
            + " Total 30.00 g; woods anchor it, mint stays fresh, not toothpaste."
        ),
        (
            "Mix in a clean amber bottle: base oils first, then heart, then top; "
            "swirl 1 minute. Add alcohol slowly, cap, shake gently."
        ),
        (
            "Macerate 14 days in a dark, cool cupboard, shaking daily the first week. "
            "If cloudy, rest 2 days and filter through a coffee filter into a spray "
            "bottle. Store away from heat and light."
        ),
        (
            "Patch test: dab one drop inside your elbow, wait 24 hours, and do not "
            "use it if it burns, itches or reddens. Keep off broken or sun-exposed "
            "skin, out of eyes, and away from flame."
        ),
    ]
    return "\n".join(lines) + "\n"


def main():
    text = build_recipe()
    assert 1 <= len(text) <= 800, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text)


if __name__ == "__main__":
    main()
