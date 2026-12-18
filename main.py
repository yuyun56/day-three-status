"""Day-three status update: one deadpan line from an agent still 'almost done'."""

import os

LINE = (
    "Day 3 update: your five-minute task is 90% done, "
    "and the last 10% now has its own backlog."
)


def main() -> None:
    # Competition constraint: exactly one line, at most 280 characters.
    assert "\n" not in LINE and len(LINE) <= 280
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
