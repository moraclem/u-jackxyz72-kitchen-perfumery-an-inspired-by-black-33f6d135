#!/usr/bin/env python3
"""Write one beginner Black Opium inspired-by recipe (60g, ~20% EDP)."""
import os

# Grams, in 0.5g kitchen-scale steps. Fragrance totals 12.0g (20% of 60g).
INGREDIENTS = [
    ("coffee absolute/CO2", 3.0),
    ("vanilla absolute", 3.0),
    ("jasmine absolute", 1.5),
    ("orange blossom absolute", 1.5),
    ("pear accord", 1.0),
    ("pink pepper oil", 0.5),
    ("patchouli oil", 0.5),
    ("cedarwood oil", 1.0),
    ("perfumer's alcohol", 48.0),
]
assert abs(sum(g for _, g in INGREDIENTS) - 60.0) < 1e-9
assert abs(sum(g for _, g in INGREDIENTS[:-1]) - 12.0) < 1e-9

ENTRY = """Black Opium inspired-by, 60g batch, ~20% EDP (not proprietary)
Weigh into a clean glass bottle, 0.5g kitchen-scale steps:
3.0g coffee absolute/CO2, 3.0g vanilla absolute, 1.5g jasmine absolute, 1.5g orange blossom absolute, 1.0g pear accord, 0.5g pink pepper oil, 0.5g patchouli oil, 1.0g cedarwood oil, 48.0g perfumer's alcohol (190-proof). Fragrance 12.0g + alcohol 48.0g = 60.0g.
Check each supplier/IFRA maximum first; if lower, cut that material and make up the difference with alcohol to 60.0g.
Add base first: patchouli, cedarwood, vanilla, coffee; swirl 1 minute. Add heart: jasmine, orange blossom; swirl. Add top: pear, pink pepper; swirl. Pour alcohol in slowly, cap, shake 30 seconds. Avoid flame. Keep dark and cool 14 days, shaking once daily; rest undisturbed 2 more days, then paper-filter only if cloudy. Cure sealed 7 more days before use; scent rounds out by week 3.
Patch test: 1 drop inside elbow, wait 24h; stop if red, itchy or burning, and never use on broken skin."""


def main():
    # Gate is 1-1000 chars; this entry deliberately uses 970-995 of it.
    assert 970 <= len(ENTRY) <= 995, len(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} chars, {sum(g for _, g in INGREDIENTS):.1f}g total")


if __name__ == "__main__":
    main()
