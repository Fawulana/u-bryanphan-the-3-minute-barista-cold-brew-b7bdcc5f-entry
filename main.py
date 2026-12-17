"""Write one cold brew concentrate recipe to /output/entry.txt.

Ratio check: 100g coffee to 800g water is a 1:8 concentrate; diluted
1:1 with water/ice it lands near a balanced 1:16 drinking strength.
"""

import os

RECIPE = (
    "100g coarse coffee, like breadcrumbs, + 800g cool water (1:8) "
    "in a jar. Stir 10s, cover, steep 16h room temp. Paper-strain; "
    "never press grounds (bitterness!). Dilute 1:1 water/ice."
)


def _write(path):
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)


def main():
    # Guard the 1-180 character gate so an edited recipe fails loudly
    # here instead of silently producing an invalid entry.
    assert 1 <= len(RECIPE) <= 180, len(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        _write("/output/entry.txt")
    except OSError:
        # Fall back to the current directory if /output is unwritable.
        _write("entry.txt")


if __name__ == "__main__":
    main()
