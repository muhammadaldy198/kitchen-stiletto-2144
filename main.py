"""Write the perfume recipe to /output/entry.txt."""

import os

TEXT = """Good Girl-inspired, base-first: 100g batch, warm floral-gourmand that wears 8 hours.
Cosmetic fragrance oils, these notes only. Top: almond 2g, coffee 2g. Heart: tuberose 4g, jasmine sambac 3g. Base: tonka bean 2g, cacao 2g, vanilla 3g. Perfumer's alcohol 82g.
1. Weigh base into a clean glass bottle: vanilla, tonka, cacao. Add heart, then top last so the bright opening is not buried.
2. Pour in the alcohol slowly, cap, roll (never shake hard) 1 minute until clear.
3. Macerate dark, cool, 14 days; roll daily 7 days, then leave still. Paper-test day 7/14: coffee bites, rest 7 more; florals vanish, next batch move 1g vanilla to tuberose.
4. Patch test: 1 spray inner elbow, wait 24 hours; stop if red or itchy. Flammable: keep from flame, eyes and children; external use only, never neat oils on skin.
Label with the date; discard if it turns cloudy or sharp. Spray once on wrist, do not rub: almond-coffee first, tuberose-jasmine heart, tonka-cacao-vanilla drydown."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT + "\n")


if __name__ == "__main__":
    main()
