"""Your Dog's One-Line Yelp Review of Living With You.

Writes the single entry line (191 characters) to /output/entry.txt.
Deterministic: no randomness, no network, no clock.
"""

import os

# 191 characters, within the 1-199 limit.
ENTRY = (
    "4 stars. He sleeps muzzled, leashed by the face to a humming box, "
    "exactly where I left him for 7 hours. Best-trained human I've had; "
    "minus one because his hose hisses when I steal his pillow."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
