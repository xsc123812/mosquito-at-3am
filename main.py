"""The Mosquito That Found You at 3 A.M. — one-line entry for make.fun."""

import os

LINE = (
    "3 a.m., behind your bedroom curtain, I chose your left ankle"
    "\u2014five stars, would bite again."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
