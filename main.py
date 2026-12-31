"""The bus explains itself, in exactly one sentence."""

import os

EXCUSE = (
    "I promised the kid in the dinosaur backpack at 7:58 we'd beat his "
    "dad's car to school for once, so I rolled past your wave at 8:05 — "
    "you were the one red light standing between him and the first "
    "morning his dad ever lost."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
