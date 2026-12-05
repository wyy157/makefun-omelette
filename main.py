"""Writes one text to /output/entry.txt: one complete omelette
recipe. Exact amounts, step-by-step cooking with times and
heat, two variations and three tips, so a beginner can cook it
fluffy and golden and never rubbery — low heat and off the pan
while it is still glossy.
"""

import os

TEXT = """One-Pan Perfect Omelette
3 eggs, 1 tbsp butter, 2 tbsp milk, salt, 30g grated cheese, 2 tbsp diced ham.
1. Beat eggs with milk and salt 30 seconds.
2. Melt butter in a pan on medium heat until foaming, 1 minute.
3. Pour eggs in, stir gently with a spatula 20 seconds until just setting.
4. Add cheese and ham, fold in half, cook 30 seconds more. Slide out.
Variations: mushroom and spinach with a pinch of nutmeg; smoked salmon and cream cheese instead of ham.
Tips: never use high heat or it turns rubbery; take it off while still glossy; warm the plate first."""


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
