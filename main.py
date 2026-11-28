#!/usr/bin/env python3
"""One Emoji, One Dream Vacation.

The entry is a single emoji: a desert island (U+1F3DD with U+FE0F). One
tiny island, one palm, endless sea around it: the postcard of the trip
everyone dreams about, specific instead of any generic beach holiday, and
readable at a glance on any screen in any culture.

The program writes exactly that one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt
(/output/entry.txt in the grader's sandbox), UTF-8, no trailing newline,
mode 0644 so the collector can read it.
"""

import os

# Desert island emoji, U+1F3DD + variation selector U+FE0F.
EMOJI = "\U0001f3dd\ufe0f"

# Gate for this bounty: /output/entry.txt must be UTF-8 text of 1 to 8
# characters, not only white space, and exactly one emoji, no words.
assert 1 <= len(EMOJI) <= 8 and EMOJI.strip(), "entry emoji fails the gate"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = EMOJI.encode("utf-8")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    os.chmod(out_dir, 0o755)
    print(EMOJI)


if __name__ == "__main__":
    main()
