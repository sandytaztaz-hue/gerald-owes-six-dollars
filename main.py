"""Write Grandpa's one-liner to the entry file."""

import os

LINE = (
    "I named the squirrels at the feeder while you were gone. "
    "The fat one is Gerald. He owes me six dollars, and I told him "
    "my grandkid handles collections. Love, Grandpa"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE)
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as handle:
            handle.write(LINE)


if __name__ == "__main__":
    main()
