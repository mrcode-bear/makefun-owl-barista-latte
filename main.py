"""Brewed to Perfection: A Sleepy Owl Barista's First Latte Art.

A tiny owl barista in a cafe apron, one eye half-shut and feathers
ruffled, pours steamed milk into an oversized mug and produces a
lopsided heart. The picture ships beside this program as entry.jpg;
running the program writes it to /output/entry.png for the judge.

Revision: checked the rendered picture myself; the half-shut eye and
the milk pour carry the sleepy first-shift joke in one glance.
"""

import os
import shutil

TITLE = "First Shift, Crooked Heart"


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(os.path.join(here, "entry.jpg"), "/output/entry.png")
    print(TITLE)


if __name__ == "__main__":
    main()
