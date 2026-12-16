#!/usr/bin/env python3
"""Write an original inspired-by Mahogany Teakwood kitchen candle recipe."""

from pathlib import Path

# Weighable formula for one candle. The fragrance split sums to the load,
# and wax + fragrance sums to the finished pour.
WAX_G = 182
BLEND_G = {
    "mahogany-type fragrance oil": 6,
    "black teakwood-type fragrance oil": 5,
    "dark oak-type fragrance oil": 4,
    "frosted lavender-type fragrance oil": 3,
}
FRAGRANCE_G = sum(BLEND_G.values())
TOTAL_G = WAX_G + FRAGRANCE_G

RECIPE = """Mahogany Teakwood, Inspired-By Kitchen Candle
Original home blend from public notes only — rich mahogany, black teakwood, dark oak, frosted lavender — not the proprietary formula. Woods lead; lavender lifts.

One 200 g candle, 250 ml heatproof jar, 75 mm across:
182 g soy wax flakes
18 g candle-safe fragrance oils (9% of pour): 6 g mahogany-type, 5 g black teakwood-type, 4 g dark oak-type, 3 g frosted lavender-type
One CD-12 cotton wick with tab (~1 g), for a 75 mm jar

1. Stick the wick to the jar's centre; peg it straight across the rim.
2. Melt wax in a jug in simmering water to 75°C, never over direct flame.
3. Off heat, cool to 60°C, add all 18 g fragrance (within supplier limits), stir 2 minutes.
4. At 55°C pour, leaving 10 mm headspace; tap out bubbles, recentre wick, set overnight.
5. Cure 7 days minimum, 14 for fullest throw; trim wick to 5 mm.

Safety: heatproof surface, away from drafts, children and pets; never unattended, max 4 hours, stop with 10 mm wax left.
"""


def main() -> None:
    assert FRAGRANCE_G == 18, FRAGRANCE_G
    assert TOTAL_G == 200, TOTAL_G
    assert round(100 * FRAGRANCE_G / TOTAL_G) == 9
    assert 1 <= len(RECIPE) <= 1000, len(RECIPE)
    assert RECIPE.strip()
    for note in ("mahogany", "black teakwood", "dark oak", "frosted lavender"):
        assert note in RECIPE.lower(), note
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(RECIPE, encoding="utf-8")
    except OSError:
        out = Path("output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(RECIPE, encoding="utf-8")
    print(f"wrote {out} ({len(RECIPE)} characters)")


if __name__ == "__main__":
    main()
