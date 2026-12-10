# donut-duel-recipes-02 — "Donut Duel: Recipes Go Head to Head"
# Python 3 stdlib-only. Writes ONE original donut recipe to
# $MAKEFUN_OUTPUT_DIR when set, else /output, else ./output (local
# fallback). NEVER writes into the repo: writing into the repo exits 1
# in the sandbox grader.
# Deterministic: the same bytes on every run.
#
# Gate (from the official kit competition.yaml / RULES.txt):
#   - /output/entry.txt is UTF-8 text, 1-1000 characters, not only whitespace
#   - a donut recipe: ingredients with exact amounts, a step-by-step method
#     with times and temperatures, and a topping or glaze, written so a
#     beginner can cook from it
#
# v1 — angle: brown-butter pandan donuts with a gula melaka glaze:
# Southeast-Asian twist, real ratios (250g flour / 7g yeast / 120ml milk /
# 1 egg / 30g fat), two rises, fry at 175C, brown butter made in the pan
# (step 1), oil depth 5cm + bread-cube test (step 5). 898 characters.
#   v1 had TWO real defects a beginner would trip on, found on review
#   after the v1 test run (898 chars, byte-identical, gate OK):
#   (1) step 4 said "cut 8 rings" with no ring or hole size — a
#   first-timer cuts solid discs, or a hole so small it closes up in
#   the 20-min rest and the fry, so the "rings" come out as balls
#   with raw centres; (2) step 7 said "dip donuts straight from the
#   fryer while still hot" — a hot donut melts the gula melaka glaze
#   so it slides off instead of coating, and the coconut will not
#   stick; the glaze can never set on a 175C-fresh donut.
#
# REVISED v2 — fixes both defects:
#   (1) step 4 now sizes the rings: 8cm cutter, 2.5cm hole;
#   (2) step 5 drains 2 min then cools 5 min until just warm, and
#   step 7 dips WARM donuts, glaze setting in 2 min. Kept from v1:
#   the pandan + gula melaka pairing, the exact amounts, the two
#   rises, the brown butter made in the pan, the bread-cube test.

import os
import sys

# The entry recipe — exactly as judged.
# GATE: /output/entry.txt must be UTF-8, 1-1000 characters, not only whitespace.
ENTRY = """Brown-Butter Pandan Donuts with Gula Melaka Glaze (makes 8)

Dough: 250g plain flour, 7g instant yeast, 40g caster sugar, 1/2 tsp salt, 120ml warm milk (40°C), 1 egg, 30g brown butter (see step 1), 1 tsp pandan extract.
Glaze: 80g gula melaka, 2 tbsp hot water, 1 tbsp coconut cream, pinch of salt; toasted desiccated coconut to finish.

1. Melt 35g butter over medium heat 3-4 min until amber and nutty-smelling; cool 5 min.
2. Whisk flour, yeast, sugar, salt. Add milk, egg, pandan and brown butter; knead 8 min until smooth and stretchy.
3. Cover; rise 60 min until doubled.
4. Roll to 1.5cm; cut 8 rings (8cm cutter, 2.5cm hole). Rest 20 min.
5. Heat 5cm oil to 175°C (a bread cube browns in 30 sec). Fry 60-75 sec per side until deep gold; drain 2 min, then cool 5 min until just warm.
6. Melt gula melaka with water 2 min; stir in coconut cream and salt.
7. Dip warm donuts; glaze sets in 2 min; sprinkle coconut. Serve within 2 hours.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        out_dir = "/output" if os.path.isdir("/output") else "./output"
    repo_root = os.path.dirname(os.path.abspath(__file__))
    out_abs = os.path.abspath(out_dir)
    # Never write the entry into the repository itself, except the
    # conventional local ./output directory (ignored by .gitignore).
    if out_abs != os.path.join(repo_root, "output") and (
        out_abs == repo_root or out_abs.startswith(repo_root + os.sep)
    ):
        print("refusing to write into the repository", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)
    text = ENTRY
    if not (1 <= len(text) <= 1000) or not text.strip():
        print("gate failed: entry must be 1-1000 non-blank characters", file=sys.stderr)
        return 1
    print("wrote %s (%d characters)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
