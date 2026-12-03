"""Fridge Raid Breakfast entry: one 10-minute high-protein student recipe.

Writes the recipe text to /output/entry.txt (falling back to ./entry.txt
when /output is not available) and checks it against the competition gate:
UTF-8 text of 1 to 1000 characters, not only whitespace.
"""

import os

ENTRY = """Cram-Session Fried Oats on Yogurt Toast (1 serving, 10 min, one pan)

Ingredients: 50g rolled oats; 2 large eggs; 80g frozen peas; 30g frozen spinach; 100g Greek yogurt; 1 thick slice wholemeal bread; 15g grated cheddar; 1 tsp oil; 1/2 tsp smoked paprika; 1/4 tsp garlic powder; 1/4 tsp salt; 1/4 tsp black pepper; hot sauce; 170ml hot water.

Steps:
1. Toast bread in a dry pan on medium heat, 1 minute a side. Set aside, boil kettle.
2. Same pan: heat the oil, add peas and spinach, stir 1 minute until thawed.
3. Add oats, paprika, garlic powder and hot water. Simmer 3 minutes, stirring, until thick.
4. Push oats to one side. Crack eggs into the gap, scramble 1-2 minutes until just set, then fold through.
5. Off the heat, stir in cheddar, salt and pepper. Spread half the yogurt on toast, pile oats on top, dollop on the rest, add hot sauce. Crisp toast, creamy oats, sweet peas, cool tangy yogurt.

Protein: ~39g per serving (eggs 12, yogurt 9, oats 6, veg 5, cheddar 4, bread 3)."""


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} outside gate 1..1000"
    assert text.strip(), "entry is only whitespace"
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    except OSError:
        out_path = "./entry.txt"
        with open(out_path, "w", encoding="utf-8") as f:
            f.write(text + "\n")
    print(f"wrote {out_path}: {len(text)} characters")


if __name__ == "__main__":
    main()
