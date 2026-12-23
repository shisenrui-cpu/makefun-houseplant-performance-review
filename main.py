"""One line: the annual performance review your houseplant files on you."""

import os

LINE = (
    "Annual review: 2/5 \u2014 excellent south-window placement, "
    "but watering is 'whenever guests ask if I'm dead,' and my "
    "yellowest leaf has filed for transfer."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
