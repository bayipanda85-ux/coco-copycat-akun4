"""A DIY perfume in the spirit of Coco Mademoiselle.

Built only from the fragrance's public notes: Sicilian orange and
bergamot on top, May rose, jasmine and lychee in the heart, and
patchouli, vetiver, vanilla and white musk at the base. This is an
original inspired-by blend for a beginner's kitchen table, not a
copy of any commercial formula: drop counts, one small spray
bottle, a week of patience, and a patch test before wearing it.
"""

import os

# The recipe itself, kept under the 800-character gate. Amounts are
# for a 30 ml bottle: about 55 drops of oils in perfumer's alcohol
# is a gentle eau-de-toilette strength a beginner can adjust.
RECIPE = (
    "Sunlit Chypre, 30 ml: pour 28 ml perfumer's alcohol (or 190-proof "
    "vodka) into a clean spray bottle. Top: 12 drops bergamot, 10 sweet "
    "orange. Heart: 8 rose, 6 jasmine, 4 lychee fragrance oil. Base: 3 "
    "patchouli, 2 vetiver, 4 vanilla, 6 white musk fragrance oil. Cap, "
    "shake gently, rest 48 hours, then macerate 7 days in a dark cupboard, "
    "shaking daily. Patch-test on your wrist first; keep away from flame "
    "and broken skin. Bright citrus over a soft floral heart, drying to "
    "clean musk — inspired by the notes, blended your way."
)

MAX_CHARS = 800


def check(text: str) -> str:
    """Enforce the gate: non-blank text of at most 800 characters."""
    if not text.strip():
        raise ValueError("an empty bottle is not a recipe")
    if len(text) > MAX_CHARS:
        raise ValueError(f"{len(text)} chars is over the {MAX_CHARS} cap")
    return text


def note_pyramid() -> list[tuple[str, list[tuple[str, int]]]]:
    """The blend by layer, so a beginner can rebalance it by nose.

    Citrus carries the opening and fades first, the florals are the
    part people remember, and the base is deliberately light:
    patchouli and vetiver can shout, so they get the fewest drops.
    """
    return [
        ("top", [("bergamot", 12), ("sweet orange", 10)]),
        ("heart", [("rose", 8), ("jasmine", 6), ("lychee", 4)]),
        ("base", [("patchouli", 3), ("vetiver", 2),
                  ("vanilla", 4), ("white musk", 6)]),
    ]


def write_entry(text: str) -> str:
    """Write the recipe where the grader reads it, world-readable."""
    folder = "/output"
    try:
        os.makedirs(folder, exist_ok=True)
    except OSError:
        folder = "output"
        os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    os.chmod(path, 0o644)
    return path


def main() -> None:
    recipe = check(RECIPE)
    path = write_entry(recipe)
    print(f"{recipe} ({len(recipe)} chars) -> {path}")
    for layer, notes in note_pyramid():
        drops = sum(count for _, count in notes)
        names = ", ".join(f"{name} x{count}" for name, count in notes)
        print(f"  {layer} ({drops} drops): {names}")


if __name__ == "__main__":
    main()
