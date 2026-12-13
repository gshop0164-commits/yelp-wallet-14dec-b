"""The wallet reviews its owner's management like a disappointed regular."""

import os

LINE = (
    "★★☆☆☆ Great location (his back pocket), terrible management: three "
    "streaming services, a gym untouched since March, and $42 'emergency' "
    "sushi. I'm a wallet, not a safe house for receipts."
)


def publish() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LINE)


if __name__ == "__main__":
    publish()
