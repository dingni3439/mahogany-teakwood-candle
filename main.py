import os

RECIPE = """An original inspired-by candle from the public notes of Mahogany Teakwood:
rich mahogany, black teakwood, dark oak, frosted lavender. Makes one 216 g candle.
Weigh 200 g soy wax and melt it in a double boiler to 75 C. While it melts,
stick a 1.2 g cotton wick (sized for a 75 mm jar) to the jar's base and centre
it with a wick holder. Blend the fragrance: mahogany 6 g, black teakwood 5 g,
dark oak 3 g, frosted lavender 2 g (16 g total, an 8% load). Take the wax off
the heat, cool to 60 C, stir the fragrance in slowly for 2 minutes, then pour
at about 55 C. Leave it undisturbed overnight and cure 7 to 10 days before the
first burn so the dark woods settle. Safety: trim the wick to 5 mm before every
light, burn on a heatproof surface, and never leave it unattended."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")


if __name__ == "__main__":
    main()
