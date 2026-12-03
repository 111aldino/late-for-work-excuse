#!/usr/bin/env python3
"""Late-for-work excuse entry - draft with candidates."""
import os

CANDIDATES = [
    "Sorry I'm late, my cat was sitting on my work pants and would only move for the good tuna.",
    "Sorry I'm late, our elevator hosted a tiny wedding and I got stuck holding the ring pillow.",
    "Sorry I'm late, my toddler hid my keys in a toy dinosaur and would only trade them for fruit snacks.",
    "Sorry I'm late, a goose claimed my parking spot and I had to wait for it to finish its meeting.",
    "Sorry I'm late, the hallway goat escaped again and somehow I became the official goat negotiator.",
]

# Final pick: elevator wedding - absurd twist, one concrete detail (ring pillow),
# deadpan door delivery, fresh angle, 91 chars (near-shortest for tie-break).
SELECTED = CANDIDATES[1]


def main():
    line = SELECTED.strip()
    assert 1 <= len(line) <= 120, f"length {len(line)} out of range"
    assert "\n" not in line
    out_path = "/output/entry.txt"
    try:
        os.makedirs("/output", exist_ok=True)
    except OSError:
        out_path = "./output/entry.txt"
        os.makedirs("./output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
