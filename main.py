"""Houseplant's One-Line Complaint — writes /output/entry.txt."""

import os

ENTRY = (
    "Seven days, no water. I now identify as a crisp, "
    "and the cactus keeps asking if I'm still okay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
