"""Kitchen Perfumery: an inspired-by Libre recipe.

Writes the entry text to /output/entry.txt (UTF-8, LF newlines).
Entry length: 779 characters including the trailing newline
(limit 1-800 characters).
"""

import os

ENTRY = """Kitchen Perfumery: Inspired-by Libre (30 g bottle)
An original kitchen-table take on Libre's notes,
not the original formula.
Top: lavender, mandarin, blackcurrant, petitgrain.
Heart: lavender, orange blossom, jasmine.
Base: musk, vanilla, cedar, ambergris. Lavender does
double duty: bright top, floral heart.
Weigh on a 0.1 g scale into a clean 30 g bottle:
perfumer's alcohol 21.3 g, lavender oil 2.4 g,
mandarin oil 1.2 g, blackcurrant bud absolute 0.3 g,
petitgrain oil 0.6 g, orange blossom oil 0.9 g,
jasmine absolute 0.6 g, musk accord 0.9 g,
vanilla oleoresin 0.9 g, cedarwood oil 0.6 g,
ambergris accord 0.3 g. Total 30.0 g.
Cap, shake gently, macerate 2 weeks in a cool dark
cupboard, shaking daily; then rest 2 days and spray.
Patch-test first; stop if it irritates.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
