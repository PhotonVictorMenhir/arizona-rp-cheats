#!/usr/bin/env python3
"""arizona-rp-cheats helper (build plain)."""
import argparse
import json
from pathlib import Path

BUILD = "jsg3-cda4ce"
TOPICS = ['core', 'utils', 'misc']


def parse_report(path: Path) -> list:
    rows = []
    for line in path.read_text().splitlines():
        if line.strip() and not line.startswith("#"):
            key, _, value = line.partition("=")
            rows.append((key.strip(), value.strip()))
    return rows

if __name__ == "__main__":
    import sys
    src = sys.argv[1] if len(sys.argv) > 1 else "data.txt"
    print(BUILD, len(parse_report(Path(src))))
# mg2y-672c
# 2q86mm
