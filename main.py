import os

CARD = """MIDNIGHT CHILI-PEANUT NOODLES — 10 min, serves 1
100g spaghetti/any dried noodles · 1 egg (optional) · handful frozen peas
SAUCE (in your eating bowl): 2 tbsp peanut butter, 1 tbsp soy sauce, 1 tbsp rice vinegar/lemon juice, 2 tsp sugar/honey, 1–2 tsp chili crisp/hot sauce, 1 small grated garlic clove (or ¼ tsp powder)
1. Boil noodles in well-salted water; peas in for last 2 min, egg for last 6 min (jammy yolk).
2. Reserve 120ml (½ cup) pasta water; drain. Whisk 3 tbsp hot water into sauce till glossy, like warm honey.
3. Tip noodles into bowl; toss 30 sec, adding pasta water 1 tbsp at a time till strands shine, no sauce pooling.
4. Halve egg on top; extra chili crisp + black pepper (spring onion/crushed peanuts if handy).
PRO TIP: Swirl hot pasta water in the empty bowl, tip out, build sauce there — peanut butter melts silky, never clumps; one less pan.
SWAPS: tahini for peanut butter (+1 tsp sugar); ½ tsp chili flakes in 1 tbsp hot oil for chili crisp."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(CARD)
