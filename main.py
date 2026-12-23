"""Write the mosquito's one line to /output/entry.txt.

The line names the time (3:07 a.m.), the place in the room (the bedside
fan, swung away on its oscillation), and the bite spot (the left ankle
bone), in the mosquito's own smug voice. It is a fixed string, so every
run produces byte-identical output.
"""

import os

LINE = (
    "3:07 a.m.: your bedside fan swung away, so I bit your left ankle "
    "bone. Great security."
)


def main() -> None:
    # Gate: 1-100 characters, one line only. Brief: the line must name the
    # time, the place in the room, and the bite spot -- check all three so
    # a future edit to LINE cannot silently drop one and lose on criterion 1.
    assert 1 <= len(LINE) <= 100, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    for required in ("3:07 a.m.", "bedside fan", "left ankle bone"):
        assert required in LINE, required
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
