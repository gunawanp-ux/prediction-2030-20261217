"""One funny, realistic one-line prediction about the world in 2030."""

import os

# The joke: the robot barista of 2030 knows everything about you --
# your order, your name, even your breakup -- yet the oldest cafe
# tradition survives untouched: your name, spelled wrong on the cup.
ENTRY = (
    "In 2030 the robot barista remembers my usual order, my name, and "
    "my breakup — and still spells my name wrong on the cup."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry is {len(ENTRY)} chars, limit is 160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
