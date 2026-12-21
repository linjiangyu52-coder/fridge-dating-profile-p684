#!/usr/bin/env python3
"""Your Fridge Writes Your Dating Profile - make.fun entry.

The fridge is the one witness who sees the owner unedited: the height he
claims online versus the man who shuffles up at 2 a.m. in his socks, and
the secret nightly affair he is having with a cheesecake. So the fridge
writes his dating profile as testimony, not advertising - the numbers he
inflated, the hour he keeps, and the exact words he whispers to dessert
when he thinks nobody with a light inside is listening.
"""

import os

# The fridge's final testimony. Three beats: the inflated profile, the
# real man at the door, and the cheesecake getting the romantic line
# no date has ever heard from him.
LINE = (
    "6'0\" online, 5'9\" at my door at 2 a.m. in socks, whispering "
    "'we have to stop meeting like this' to a cheesecake."
)


def render() -> str:
    """Return the single line, normalised to one line of plain text."""
    return " ".join(LINE.split())


def main() -> None:
    line = render()
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "exactly one line"
    out_path = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path) or ".", exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)
    print(f"({len(line)} chars -> {out_path})")


if __name__ == "__main__":
    main()
