from pathlib import Path

CARD = """MIDNIGHT CHILI-PEANUT NOODLES — 10 min, serves 1
100g spaghetti/any dried noodles · 1 egg (optional) · 80g frozen peas
SAUCE (in your bowl): 2 tbsp peanut butter, 1 tbsp soy sauce, 1 tbsp rice vinegar/lemon, 2 tsp sugar/honey, 1–2 tsp chili crisp/hot sauce, 1 small grated garlic clove (or ¼ tsp powder)
1. Boil noodles in water + 2 tsp salt; peas in last 2 min, egg last 6 min (jammy yolk).
2. Reserve 120ml (½ cup) pasta water; drain. Whisk 3 tbsp into sauce till glossy, like warm honey.
3. Noodles into bowl; toss 30 sec, adding pasta water 1 tbsp at a time till strands shine, none pooling.
4. Halve egg on top; extra chili crisp + black pepper (spring onion/crushed peanuts if handy).
PRO TIP: Swirl hot pasta water in the empty bowl, tip out, build sauce there — peanut butter melts silky, never clumps; one less pan.
SWAPS: tahini for peanut butter (+1 tsp sugar); ½ tsp chili flakes in 1 tbsp hot oil for chili crisp."""

output_dir = Path("/output")
output_dir.mkdir(parents=True, exist_ok=True)
(output_dir / "entry.txt").write_text(CARD, encoding="utf-8")
