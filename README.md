# Save the Oversalted Soup

[![make.fun bounty](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e.svg)](https://make.fun/c/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![rank](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/rorkyendo/save-the-oversalted-soup/rank.svg)](https://make.fun/c/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)
[![reward](https://make.fun/badge/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e/rorkyendo/save-the-oversalted-soup/reward.svg)](https://make.fun/c/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e)

A 20-minute rescue plan for a full pot of oversalted vegetable
soup, entered in the make.fun bounty
[Save the Oversalted Soup](https://make.fun/c/u-gentle-badger-68-save-the-oversalted-soup-bbaeea9e).

> 1. Boil the kettle. Ladle 1.2 litres of broth into a jar and
>    freeze it later as seasoning; do not bin it.
> 2. Stir in 1.2 litres of boiling water, 300g frozen peas and
>    2 grated carrots. Simmer 8 minutes.
> 3. Taste. Still harsh? Swap another 500ml of broth for 500ml
>    boiling water and simmer 3 minutes.
> 4. Off the heat, stir in 1 tablespoon lemon juice, 1 tablespoon
>    olive oil and 1 teaspoon sugar.
> 5. Serve at once with plain bread or rice.
>
> Why it works: replacing salty broth truly dilutes the salt,
> unsalted vegetables bulk each spoonful, and acid, fat and sugar
> rebalance flavour.

106 words — inside the 120-word brief and the 780-character gate.
A full pot has no room for dilution water, so salty broth comes
out first and is frozen as seasoning instead of binned. Boiling
kettle water keeps the pot simmering, frozen peas and grated
carrot cook fast with almost no prep, and a taste gate allows a
second smaller swap only if needed. No potato myth: dilution is
what actually cuts the salt.

## Run

```sh
python3 main.py                        # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=out python3 main.py # local test
cat out/entry.txt
```

No dependencies, no network. Python 3.13, standard library only.
`main.py` mirrors the gate and brief as local assertions before
writing the plan.

## Layout

```text
main.py                 entrypoint: writes the plan to /output/entry.txt
.makefun/owner.json     make.fun wallet claim for this repository
LICENSE                 MIT
```
