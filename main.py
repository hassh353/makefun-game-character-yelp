"""One-line Yelp review from a game character, written to /output/entry.txt."""

import os

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 Every cliff, he sends me over first to 'test "
    "the fall damage,' then reloads and calls my death 'scouting.'"
)

# Gate checks from the brief: one line, at most 199 characters,
# with a star rating.
assert 1 <= len(ENTRY) <= 199, f"entry is {len(ENTRY)} characters"
assert "\n" not in ENTRY
assert ENTRY.startswith("\u2605\u2605\u2606\u2606\u2606")


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
