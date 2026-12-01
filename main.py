#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the miso-butter garlic ramen recipe to /output/entry.txt.
Deterministic: the same text on every run. Standard library only.

The recipe text is 976 characters: it must stay within the gate of
1 to 1000 characters of UTF-8 text, so count it before changing a word.
"""

import os

RECIPE = """MISO-BUTTER GARLIC RAMEN — 1 pack chicken noodles.

BROTH BOOST: 1 tbsp white miso, 1 tsp butter, 1 tsp sesame oil, 1 tsp rice vinegar, pinch sugar, pack seasoning.
PROTEIN: 1 egg, jammy (6½ min); 50 g firm tofu, crisped in oil.
VEG: handful baby spinach, 3 mushrooms sliced.
TOPPINGS: 1 tsp chilli crisp, 1 spring onion sliced, ½ tsp toasted sesame seeds.

1. Boil water; cook egg 6½ min, cool, peel, halve.
2. Fry tofu 2 min a side on medium-high till golden.
3. Boil 500 ml water; add noodles, cook 2 min 30 s, drain, keep 100 ml.
4. Off heat, whisk in miso, butter, sesame oil, vinegar, sugar, seasoning.
5. Add noodles, spinach, mushrooms; toss 30 s on low until spinach wilts.
6. Serve; top with egg, tofu, chilli crisp, spring onion, sesame seeds.

VARIATIONS: (a) Spicy: swap vinegar for 1 tsp gochujang. (b) Creamy: add 2 tbsp milk at step 4.
TIPS: (1) Cook noodles short; finish in broth. (2) Miso off heat keeps flavour alive. (3) Eat at once, before noodles swell."""


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
