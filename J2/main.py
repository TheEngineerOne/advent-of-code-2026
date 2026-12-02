#!/usr/bin/env python

from pathlib import Path
import sys

pattern = "roygbv"
occurrences = {char: 0 for char in pattern}


def get_lines(path: str | Path, *, keep_empty: bool = False) -> list[str]:
    """Read a text file line by line without trailing newline characters."""
    lines: list[str] = []
    with open(path, "r", encoding="utf-8") as file:
        for line in file:
            cleaned = line.rstrip("\r\n")
            if keep_empty or cleaned.strip():
                lines.append(cleaned)
    return lines


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "example.txt"
    lines = get_lines(path)
    print(f"Loaded {len(lines)} lines from {path}")
    instructions = lines[0]
    pos = 0
    count1 = 0
    for instruction in instructions:
        if instruction == pattern[pos]:
            count1 += 6
            continue
        while instruction != pattern[pos]:
            pos += 1
            pos = pos % len(pattern)
            count1 += 1
    print(count1)


if __name__ == "__main__":
    main()
