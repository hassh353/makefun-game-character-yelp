"""One-line Yelp review from a game character, written to /output/entry.txt."""

import os

ENTRY = (
    "\u2605\u2605\u2606\u2606\u2606 He skips every cutscene, then asks the chat who "
    "betrayed us; I have died twice while he was reading the patch "
    "notes aloud."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
