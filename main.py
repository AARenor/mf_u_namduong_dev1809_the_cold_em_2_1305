"""Write one cold-email subject-line formula to the make.fun output file."""

import os
import sys

TEXT = (
    "Formula: I {small thing I did} — {when}. Example: I read your 2019 post "
    "on yeast prices — still holding?"
)


def output_dir() -> str:
    if "MAKEFUN_OUTPUT_DIR" in os.environ:
        return os.environ["MAKEFUN_OUTPUT_DIR"]
    if "OUTPUT_DIR" in os.environ:
        return os.environ["OUTPUT_DIR"]
    return "/output"


def main() -> None:
    assert 1 <= len(TEXT) <= 280
    folder = output_dir()
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(TEXT)
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
