#!/usr/bin/env python3
"""Reject staged repository files that are 50 MB or larger."""

from pathlib import Path
import subprocess
import sys

LIMIT_BYTES = 50 * 1024 * 1024


def staged_files() -> list[Path]:
    output = subprocess.check_output(
        ["git", "diff", "--cached", "--name-only", "--diff-filter=ACMR", "-z"],
    )
    return [Path(name.decode("utf-8", errors="surrogateescape"))
            for name in output.split(b"\0") if name]


def main() -> int:
    oversized = []
    for path in staged_files():
        if path.is_file():
            size = path.stat().st_size
            if size >= LIMIT_BYTES:
                oversized.append((path, size))

    if oversized:
        print("Submission files must be smaller than 50 MB:", file=sys.stderr)
        for path, size in oversized:
            print(f"  {path}: {size / (1024 * 1024):.1f} MB", file=sys.stderr)
        return 1

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
