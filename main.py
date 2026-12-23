#!/usr/bin/env python3
"""Validate and emit the one-line breakfast entry (stdlib only).

The entry upgrades one egg with a single addition (chili crisp); this
script checks its format and writes verified copies for the bounty runner.
"""
import os
import sys
from pathlib import Path

LIMIT = 180
HERE = Path(__file__).resolve().parent


def load_entry() -> str:
    text = (HERE / "entry.txt").read_text(encoding="utf-8")
    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"entry.txt must hold exactly one non-empty line, got {len(lines)}")
    entry = lines[0]
    if not 1 <= len(entry) < LIMIT:
        raise SystemExit(f"entry must be 1..{LIMIT - 1} characters, got {len(entry)}")
    if "http://" in entry or "https://" in entry or "www." in entry:
        raise SystemExit("entry must not contain a URL")
    if "#" in entry:
        raise SystemExit("entry must not contain a hashtag")
    return entry


def write_best_effort(entry: str) -> int:
    targets = []
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        targets.append(Path(out_dir) / "entry.txt")
    targets.append(Path("/output/entry.txt"))
    targets.append(HERE / "output" / "entry.txt")
    ok = 0
    for target in targets:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(entry + "\n", encoding="utf-8")
            if target.read_text(encoding="utf-8").strip() == entry:
                ok += 1
        except OSError:
            continue
    return ok


def main() -> int:
    entry = load_entry()
    written = write_best_effort(entry)
    print(entry)
    print(f"({len(entry)} characters, limit under {LIMIT}; wrote {written} verified output copies)", file=sys.stderr)
    return 0 if written >= 1 else 1


if __name__ == "__main__":
    raise SystemExit(main())
