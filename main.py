"""Write the honest restart popup line to /output/entry.txt."""

import os

LINE = (
    "Restart required. After 47 minutes of rocking, the baby finally "
    "slept — so I lit up at maximum brightness. "
    "[Restart now] [Wake everyone later]."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry line must fit the 199-character gate"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
