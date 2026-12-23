"""Entry for make.fun bounty: The Mosquito That Found You at 3 A.M.: One Line.

Writes one funny line (at most 100 characters), spoken by the mosquito,
naming the time, the place in the room, and the bite spot, to
/output/entry.txt as required by the competition rules.
"""

import os

LINE = (
    "3:03 a.m., bathroom mirror: it bit my eyelid, "
    "so now I wink at danger involuntarily."
)


def main() -> None:
    assert 1 <= len(LINE) <= 100, len(LINE)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
