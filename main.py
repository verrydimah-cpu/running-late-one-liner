"""The Funniest One-Line Excuse for Being Late: print one excuse line."""

import os

LINE = "Sorry — I left on time, but my keys were hiding in the pocket I'd already checked six times."


def main() -> None:
    print(LINE)
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
