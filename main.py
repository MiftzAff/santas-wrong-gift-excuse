"""Santa's funniest excuse for delivering the wrong gift."""

import os

LINE = (
    "In my defense, your handwriting said 'socks,' Rudolph was using his "
    "nose as a flashlight, and the gift tags all froze together - ho ho oops."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, "the excuse must fit the 200-character gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
