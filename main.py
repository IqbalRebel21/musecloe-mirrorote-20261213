"""Write one funny note to stick on a bathroom mirror in the morning."""

import os

NOTE = "Hey, pillow-crease — you're still my favorite face in this house."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry:
        entry.write(NOTE)


if __name__ == "__main__":
    main()
