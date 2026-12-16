import os

ENTRY = """Blue Hour - inspired-by eau de parfum (50.0g)
42.5g perfumer's alcohol (190-proof)
Oils 7.5g (15%): grapefruit 1.8g, lemon 1.2g, mint 0.4g, ginger 0.7g, cedarwood 1.4g, sandalwood 1.2g, incense 0.8g.
Citrus opens bright; mint/ginger add cool spice; cedarwood/sandalwood/incense dry down woody. Mint stays low so it freshens without turning medicinal.
Weigh oils on a 0.1g scale into glass, base notes first; swirl 1 minute. Add alcohol slowly, stir until clear, seal in dark glass and label date. Macerate cool and dark 3-4 weeks: shake daily in week 1, then weekly. If cloudy, chill overnight, coffee-filter, rest 48h and decant to a sprayer; test on a blotter.
Flammable; avoid eyes and flame. Patch test: one spray inside elbow, wait 24h; do not use if redness, itching or burning occurs."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
