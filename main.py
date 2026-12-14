"""Alarm Clock Excuse — writes one funny line to entry.txt in the output dir."""

import os

ENTRY = (
    "Last night you begged me to be ruthless at seven; at 7:01 you "
    "negotiated like a hostage-taker — I don't take orders from both of you."
)
assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
