"""Write the Velvet Espresso room-scent recipe to /output/entry.txt."""

import os

ENTRY = """Velvet Espresso Room Simmer
Ingredients: 600 ml water; 24 g coarsely ground dark-roast coffee (4 level tbsp); 1/2 vanilla pod, split, seeds scraped in; 8 g cacao nibs (1 tbsp); 12 g dark brown sugar (1 tbsp); 3 g orange zest, no pith; 2 cardamom pods, cracked; 0.5 g sea salt.
Method: 1) Add all to a 1-litre pan. 2) Medium heat to small bubbles, ~5 minutes; never boil. 3) Lowest heat, lid ajar, simmer 90-120 minutes, adding 100 ml hot water every 30 minutes. 4) Cool, strain, refrigerate up to 3 days; re-simmer once, discard.
Scent: espresso cushioned by creamy vanilla, cacao depth below, a whisper of orange and cardamom, caramel rounding each edge - a luxury cafe at dusk, never bitter or sugary. Room scent only: do not drink or apply to skin; never leave simmering unattended.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
