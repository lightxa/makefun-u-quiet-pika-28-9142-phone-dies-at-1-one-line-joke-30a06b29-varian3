"""One-line joke entry: Phone Dies at 1%."""

import os

LINE = (
    "The login code landed at 1%; my phone glanced at it "
    "and took the secret to its grave."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
