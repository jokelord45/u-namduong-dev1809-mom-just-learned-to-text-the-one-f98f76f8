#!/usr/bin/env python3
"""Mom Just Learned to Text: The One-Liner — write the entry text."""

import os

TEXT = (
    "DON'T TELL YOUR BROTHER, BUT HIS NEW HAIRCUT MAKES HIM LOOK "
    "DIVORCED. WAIT. WHY IS YOUR BROTHER TYPING? MOM"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 120, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
