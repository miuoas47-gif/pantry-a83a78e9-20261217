#!/usr/bin/env python3
"""Midnight Pantry Rescue recipe card: deterministic output, no inputs."""
import os
from pathlib import Path

CARD = """MIDNIGHT PANTRY RESCUE: Crispy Chickpea Peanut Noodles
Serves 1 | 12 min | pantry only

INGREDIENTS
- 80g noodles
- 120g canned chickpeas, drained; save 60ml liquid
- 1 tbsp peanut butter, 2 tsp soy sauce, 1 tsp vinegar/lime
- 1 tsp chili crisp, 1 tsp sugar/honey, 1 grated garlic clove
- 1 tsp oil, salt; optional peas/onion/sesame

METHOD
1. Boil noodles in salted water till tender; save 120ml
   water, drain, don't rinse.
2. Fry chickpeas in oil, medium-high, 5-6 min till
   crisp-edged and golden; salt lightly.
3. Whisk peanut butter, soy, vinegar, sugar, chili, garlic,
   chickpea liquid + 2 tbsp hot noodle water.
4. Off heat, toss noodles + sauce in chickpea pan 30 sec;
   loosen with noodle water if sticky.
5. Adjust: soy = salt, vinegar = bright, chili = heat.
   Top with peas/onion/sesame if handy.

PRO TIP: Crisp chickpeas before saucing, toss off heat:
crunch stays, peanut sauce stays silky, not split.
"""


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(CARD, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
