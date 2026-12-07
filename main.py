"""One Line, One Excuse — make.fun bounty entry.

Writes a single funny, believable excuse for a game studio delaying
its biggest game into entry.txt (and prints it).
"""

import os

ENTRY = (
    "The delay is because the final boss escaped from the game into our "
    "office network, and HR says we can't ship the game until he signs "
    "a severance agreement."
)


def main():
    # One sentence, one line, 1-200 chars: the gate the sealed scorer checks.
    assert "\n" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
