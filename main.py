#!/usr/bin/env python3
"""Even-square sum, rewritten dec21 in the submitting session.

Reads whitespace-separated integers (negatives and very large
values included) and prints the sum of squares of the even ones.
Reads /input/<id>.in files and writes /output/<id>.out files when
the input directory exists, otherwise uses stdin and stdout.
"""
import os
import sys


def even_square_sum(data: bytes) -> str:
    total = 0
    for token in data.split():
        number = int(token)
        if number % 2 == 0:  # negatives: -4 % 2 == 0, still even
            total += number * number
    return str(total) + "\n"


def process_files(names) -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    for name in names:
        with open(os.path.join("/input", name), "rb") as handle:
            payload = handle.read()
        destination = os.path.join(output_dir, name[:-3] + ".out")
        with open(destination, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(even_square_sum(payload))
        os.chmod(destination, 0o644)


def main() -> int:
    if os.path.isdir("/input"):
        names = sorted(n for n in os.listdir("/input") if n.endswith(".in"))
        if names:
            process_files(names)
            return 0
    sys.stdout.write(even_square_sum(sys.stdin.buffer.read()))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
