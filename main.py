#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes a single upgraded instant-noodle recipe for ONE pack to
/output/entry.txt. Stdlib only, no network, deterministic output.
"""

import os

RECIPE = """MISO-PEANUT NOODLES - one pack, 12 min

BROTH: 1 tsp miso, 1 tbsp peanut butter, 1 tsp chilli crisp, 1 tsp rice vinegar, in the sachet.
PROTEIN: 1 pork sausage (60 g), out of its skin, fried into crumbles.
VEG: 2 spring onions, sliced; 40 g peas; 1 carrot, grated.
EGG: 1 egg, boiled 6.5 min, halved - jammy yolk.
TOPPINGS: 1 tsp sesame seeds, 1 lime wedge, chilli crisp.

1. Boil 500 ml water; add egg, 6.5 min; cool in water.
2. Fry sausage crumbles, 1 tsp oil, medium-high, 4 min.
3. Boil noodles + peas in 400 ml water, medium, 2 min.
4. Stir in sachet, miso, peanut butter, chilli crisp, vinegar; low, 1 min, glossy.
5. Off heat, add carrot + spring onions; rest 30 sec. Top with egg, sausage, sesame, lime.

VARIATIONS: (a) Tuna: 100 g tinned tuna + lime, no sausage. (b) Tahini: 1 tbsp tahini + 1 tsp honey, no peanut butter.

TIPS: 1. Cook noodles 1 min under pack time; they finish in the broth. 2. Taste first; miso and sachet are salty. 3. Serve at once; noodles left in broth go soggy.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
