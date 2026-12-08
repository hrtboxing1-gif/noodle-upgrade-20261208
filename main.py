#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Packet, One Genius Upgrade".

The program has one job: place the one-sentence noodle upgrade into
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Standard library only; it talks to no network.
"""
import os
import sys
from pathlib import Path

UPGRADE = "Brown the dry noodle block in sesame oil until it crackles, then drown it in the broth \u2014 the toasted edges drink up the soup like fresh hand-pulled noodles."
LIMIT = 180


def die(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def validate(line):
    if not line.strip():
        die("the upgrade is empty")
    if line != line.strip():
        die("the upgrade has leading or trailing whitespace")
    if "  " in line:
        die("the upgrade has a double space")
    if "\n" in line or "\r" in line:
        die("the upgrade must fit on one line")
    if len(line) > LIMIT:
        die(f"the upgrade is {len(line)} characters; the limit is {LIMIT}")
    if not line.endswith("."):
        die("the upgrade must end with a full stop")


def main():
    validate(UPGRADE)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(UPGRADE, encoding="utf-8")
    if target.read_text(encoding="utf-8") != UPGRADE:
        die("the file just written does not round-trip")
    shipped = Path(__file__).resolve().parent.joinpath("entry.txt")
    if shipped.read_text(encoding="utf-8") != UPGRADE:
        die("entry.txt in this repository does not match the upgrade")
    print(f"wrote the {len(UPGRADE)}-character upgrade to {target}")


if __name__ == "__main__":
    main()
