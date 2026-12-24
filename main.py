"""Santa's Funniest Excuse for the Wrong Gift — make.fun entry."""

import os

LINE = (
    "Ho ho ho, my bad \u2014 I let Prancer read your list, and he swore "
    "'PlayStation' said 'hay station,' so enjoy your premium oats."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
