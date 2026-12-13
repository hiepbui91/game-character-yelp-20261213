"""One-line Yelp review from a game character rating its player."""

import os

LINE = (
    "★★☆☆☆ Died to the same spike pit 47 times, blamed 'lag' every time, "
    "and still won't touch the 99 health potions he's saving for a special "
    "occasion — apparently my funeral."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
