#!/usr/bin/env python3
"""Write the ExcuseO'Clock App Store description to /output/entry.txt.

The competition gate requires UTF-8 text of 1-500 characters. The sealed
judging brief scores the text as an App Store description, so the entry
opens with the core benefit, names concrete features, and closes with a
download invitation.
"""

from pathlib import Path

ENTRY = (
    "ExcuseO'Clock turns 'I'm running late' panic into a boss-safe "
    "message in three seconds. Set minutes late, pick a culprit "
    "— traffic, train, alarm, rogue cat — then tap once to copy a "
    "polished excuse matched to your boss's mood. Strict-Boss Mode stays "
    "professional, Severity Dial scales from five minutes to meltdown, "
    "and History prevents repeats. Download free; arrive calm, "
    "coffee in hand, dignity intact."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 500:
        raise SystemExit(f"entry length {len(ENTRY)} outside 1-500 gate")
    text = ENTRY.encode("utf-8").decode("utf-8")
    try:
        out = Path("/output/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        out = Path("out/entry.txt")
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} characters to {out}")


if __name__ == "__main__":
    main()
