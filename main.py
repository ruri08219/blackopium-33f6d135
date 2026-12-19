import os

ENTRY = """Black Opium Inspired-By Perfume (20g)
Original blend from public notes, not the proprietary formula. Weigh on a 0.1g scale.
Top: pear accord 0.4g, pink pepper oil 0.2g
Heart: jasmine absolute 0.4g, orange blossom oil 0.4g
Base: black coffee absolute 0.8g, vanilla absolute 0.8g, patchouli oil 0.2g, cedarwood oil 0.2g
Carrier: perfumer's alcohol 16.6g
Total: 20.0g (oils 3.4g + alcohol 16.6g), 30ml spray bottle.
1. Weigh base, heart, and half the top (0.2g pear + 0.1g pink pepper) into the bottle.
2. Add alcohol, cap, shake 1 minute.
3. Macerate 14 days in a dark cupboard; shake 10 seconds daily.
4. Day 14: add the other 0.2g + 0.1g top, shake 30 seconds, then cure 3 days. Late top keeps the pear-pepper sparkle over the coffee-vanilla base.
Safety: patch-test on inner elbow, wait 24h before wearing; keep from flame and eyes, store cool and dark.
"""

# Grams in tenths of a gram, so the sums are exact integers.
OILS_TENTHS = {
    "pear accord": 4,
    "pink pepper oil": 2,
    "jasmine absolute": 4,
    "orange blossom oil": 4,
    "black coffee absolute": 8,
    "vanilla absolute": 8,
    "patchouli oil": 2,
    "cedarwood oil": 2,
}
ALCOHOL_TENTHS = 166
PUBLIC_NOTES = [
    "pear",
    "pink pepper",
    "jasmine",
    "orange blossom",
    "black coffee",
    "vanilla",
    "patchouli",
    "cedar",
]
REQUIRED_PARTS = PUBLIC_NOTES + [
    "perfumer's alcohol 16.6g",
    "Macerate 14 days",
    "cure 3 days",
    "patch-test on inner elbow",
]
BOTTLE_ML = 30


def check_gate(text):
    """Mirror the sealed gate: UTF-8 text of 1-1000 chars, not only whitespace."""
    if not text.strip():
        raise SystemExit("gate: entry is only whitespace")
    if not 1 <= len(text) <= 1000:
        raise SystemExit(f"gate: entry is {len(text)} chars, outside 1-1000")
    text.encode("utf-8")  # raises if not encodable as UTF-8
    oils = sum(OILS_TENTHS.values())
    if oils != 34:
        raise SystemExit(f"gate: oils sum to {oils / 10}g, not the stated 3.4g")
    total = oils + ALCOHOL_TENTHS
    if total != 200:
        raise SystemExit(f"gate: grams sum to {total / 10}g, not the stated 20.0g")
    for part in REQUIRED_PARTS:
        if part not in text:
            raise SystemExit(f"gate: recipe is missing {part!r}")
    # Plausible fill: perfumer's alcohol ~0.79 g/ml, fragrance oils ~0.9 g/ml.
    fill_ml = (ALCOHOL_TENTHS / 10) / 0.79 + (oils / 10) / 0.9
    if fill_ml > BOTTLE_ML:
        raise SystemExit(f"gate: 20.0g fills {fill_ml:.0f}ml, over the {BOTTLE_ML}ml bottle")


check_gate(ENTRY)
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
print(ENTRY, end="")
