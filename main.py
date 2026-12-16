#!/usr/bin/env python3
"""Save the Oversalted Soup — make.fun entry.

Writes a rescue plan (at most 120 words, numbered steps with real
amounts and times, ordinary staples only, one line on why it works,
no brands or links) to /output/entry.txt, as the competition
requires. MAKEFUN_OUTPUT_DIR overrides the output directory for
local testing; the grader's /output is the default.

The plan: a full pot has no room for dilution water, so salty broth
comes out first and is frozen as seasoning instead of binned.
Boiling kettle water plus fast-cooking unsalted peas and grated
carrot replace it without losing simmer time, a taste gate allows
a second smaller swap, and lemon, olive oil and sugar rebalance
flavour honestly — they do not remove salt, dilution does.
"""

import os

PLAN = """\
1. Boil the kettle. Ladle 1.2 litres of broth into a jar and freeze it later as seasoning; do not bin it.
2. Stir in 1.2 litres of boiling water, 300g frozen peas and 2 grated carrots. Simmer 8 minutes.
3. Taste. Still harsh? Swap another 500ml of broth for 500ml boiling water and simmer 3 minutes.
4. Off the heat, stir in 1 tablespoon lemon juice, 1 tablespoon olive oil and 1 teaspoon sugar.
5. Serve at once with plain bread or rice.
Why it works: replacing salty broth truly dilutes the salt, unsalted vegetables bulk each spoonful, and acid, fat and sugar rebalance flavour."""


def main() -> None:
    # Gate and brief checks, mirrored locally so a bad edit fails
    # before submission: 1-780 characters, at most 120 words,
    # numbered steps, amounts and times, why-line last, no links.
    assert PLAN.strip(), "entry must not be only whitespace"
    assert 1 <= len(PLAN) + 1 <= 780, "entry outside 1-780 characters"
    assert len(PLAN.split()) <= 120, "plan over 120 words"
    lines = PLAN.splitlines()
    assert [line[:2] for line in lines[:5]] == [
        "1.", "2.", "3.", "4.", "5."
    ], "five numbered steps first"
    assert lines[-1].startswith("Why it works:"), "why line ends it"
    assert len(lines) == 6, "five steps plus one why line, no more"
    # Timeline a stressed cook can trust: kettle and ladling overlap,
    # then 8 + 3 minutes of simmering leaves slack inside 20.
    assert "Taste. Still harsh?" in PLAN, "taste gate before swap two"
    assert "do not bin it" in PLAN, "removed broth is saved"
    for needed in ("1.2 litres", "300g", "500ml", "8 minutes",
                   "3 minutes", "1 tablespoon lemon juice",
                   "freeze it later as seasoning"):
        assert needed in PLAN, f"missing: {needed}"
    assert "http" not in PLAN and "www." not in PLAN, "no links"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w",
              encoding="utf-8") as f:
        f.write(PLAN + "\n")


if __name__ == "__main__":
    main()
