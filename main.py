"""Leave one short note on the bathroom mirror, coffee before questions."""

import os

NOTE = "Coffee first. Then we discuss why there's a traffic cone in our bathtub."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE)


if __name__ == "__main__":
    main()
