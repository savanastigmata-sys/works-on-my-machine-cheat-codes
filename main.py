"""One-line excuse entry: writes the line to /output/entry.txt."""

import os

LINE = (
    "My laptop had admin since 2023, the hackathon flag on, and Tuesday's "
    "build cached; the CEO's fresh browser at 09:15 had none of my three "
    "cheat codes — just a blank page."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
