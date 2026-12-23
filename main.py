"""Entry for the make.fun bounty: the empty mug speaks at 3 p.m."""

import os

# Even a mug has limits, and the plant is not helping its case.
LINE = (
    "It's 3 p.m., I'm bone dry, and you've refilled the plant twice. "
    "I hold coffee, not grudges — but I'm learning."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
