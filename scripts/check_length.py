#!/usr/bin/env python3
"""Holds code to 100 lines per file and 20 lines per function.

Files and functions already over the limit are listed with their current
length in scripts/length_baseline.txt. They may shrink but not grow, and
nothing new may cross a limit. Run with --write to refresh the baseline
after shrinking something.
"""

import re
import subprocess
import sys
from pathlib import Path

FILE_LIMIT = 100
FUNCTION_LIMIT = 20
SOURCES = ("*.rs", "*.ts", "*.tsx", "*.mjs", "*.py", "*.sh")
SKIP = ("web/src/wasm/",)
BASELINE = Path(__file__).with_name("length_baseline.txt")
FUNCTION_HEAD = re.compile(
    r"^\s*(?:pub(?:\([a-z]+\))?\s+)?(?:async\s+)?(?:const\s+)?(?:unsafe\s+)?fn\s+(\w+)"
    r"|^\s*(?:export\s+)?(?:async\s+)?function\s+(\w+)"
    r"|^\s*(?:private\s+|public\s+|static\s+|async\s+)*(\w+)\s*\([^;]*\)\s*(?::\s*[^=;]+)?\{\s*$"
    r"|^\s*(?:export\s+)?const\s+(\w+)\s*=\s*(?:async\s*)?\([^)]*\)\s*(?::\s*[^=]+)?=>\s*\{\s*$"
    r"|^\s*def\s+(\w+)"
)
KEYWORDS = {"if", "for", "while", "switch", "catch", "match", "return"}


def tracked_files() -> list[str]:
    out = subprocess.run(["git", "ls-files", *SOURCES], capture_output=True, text=True, check=True)
    return [f for f in out.stdout.split() if not f.startswith(SKIP)]


def block_length(lines: list[str], start: int, python: bool) -> int:
    if python:
        indent = len(lines[start]) - len(lines[start].lstrip())
        end = start + 1
        while end < len(lines) and (not lines[end].strip() or len(lines[end]) - len(lines[end].lstrip()) > indent):
            end += 1
        return end - start
    depth, seen = 0, False
    for offset, line in enumerate(lines[start:]):
        depth += line.count("{") - line.count("}")
        seen = seen or "{" in line
        if seen and depth <= 0:
            return offset + 1
        if not seen and line.rstrip().endswith(";"):
            return 0
    return len(lines) - start


def measure(path: str) -> dict[str, int]:
    lines = Path(path).read_text(encoding="utf-8").splitlines()
    found = {path: len(lines)} if len(lines) > FILE_LIMIT else {}
    for number, line in enumerate(lines):
        head = FUNCTION_HEAD.match(line)
        name = head and next(g for g in head.groups() if g)
        if not name or name in KEYWORDS:
            continue
        length = block_length(lines, number, path.endswith(".py"))
        if length > FUNCTION_LIMIT:
            found[f"{path}:{name}"] = max(length, found.get(f"{path}:{name}", 0))
    return found


def read_baseline() -> dict[str, int]:
    if not BASELINE.exists():
        return {}
    pairs = (line.rsplit(" ", 1) for line in BASELINE.read_text(encoding="utf-8").splitlines() if line)
    return {key: int(value) for key, value in pairs}


def main() -> int:
    current: dict[str, int] = {}
    for path in tracked_files():
        current.update(measure(path))
    if "--write" in sys.argv:
        BASELINE.write_text("".join(f"{k} {v}\n" for k, v in sorted(current.items())), encoding="utf-8")
        print(f"baseline: {len(current)} entries")
        return 0
    allowed = read_baseline()
    failures = [f"{k}: {v} lines (allowed {allowed.get(k, 'none')})" for k, v in current.items() if v > allowed.get(k, 0)]
    for failure in sorted(failures):
        print(failure)
    print(f"length: {len(current)} over the limit, all within the baseline" if not failures else "length: failed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
