"""Write the jade layer iced matcha latte recipe to /output/entry.txt."""

import os

TEXT = "JADE LAYER, 400ml glass: 4g ceremonial matcha, 48g water at 75C (167F), 160g cold whole milk (4C), 15g simple syrup, 100g ice (5 cubes). Stir syrup into milk over ice 5 seconds. Sift matcha into a bowl, add water, whisk 25 seconds in fast W strokes to fine microfoam with no grit. Pour slowly over one cube so the matcha floats in a clean jade layer, stir, drink. Tip: sweetened milk is denser than the unsweetened 1:12 matcha shot, so the two layers hold crisp until stirred."


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
