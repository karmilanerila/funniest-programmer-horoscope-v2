#!/usr/bin/env python3
"""Funniest One-Line Programmer Horoscope — V2 entry.

The program composes one horoscope line and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt. The line is the whole work: a star-sign
forecast that reads straight until the last few words, where a feature
flag meant to die in Q1 turns out to outrank its owner in the org chart.
"""

import os
import sys

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 159

_SIGN = "Taurus"
_PLANET = "Venus"
_SETUP = "grants your feature flag a second life"
_TWIST = "it was meant to die in Q1, and it now outranks you in the org chart"


def compose() -> str:
    """Assemble the horoscope line from its forecast setup and twist."""
    return f"{_SIGN}, {_PLANET} {_SETUP}: {_TWIST}."


def validate(line: str) -> list:
    """Collect every gate violation; an empty list means the line is valid."""
    problems = []
    if not GATE_MIN_CHARS <= len(line) <= GATE_MAX_CHARS:
        problems.append(
            f"length {len(line)} outside the {GATE_MIN_CHARS}-{GATE_MAX_CHARS} gate"
        )
    if not line.strip():
        problems.append("line is only whitespace")
    if line != line.strip():
        problems.append("line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        problems.append("line must be a single line")
    return problems


def emit(line: str, directory: str) -> str:
    """Write the line as plain UTF-8 bytes, readable by the grader.

    Written directly with open("wb") + chmod 0644: the grader runs as
    user 65534, so no tempfile/mkstemp (0600) and no removal of /output.
    """
    os.makedirs(directory, exist_ok=True)
    target = os.path.join(directory, "entry.txt")
    with open(target, "wb") as handle:
        handle.write(line.encode("utf-8"))
    os.chmod(target, 0o644)
    with open(target, "rb") as handle:
        written = handle.read().decode("utf-8")
    if written != line:
        raise SystemExit("entry.txt read-back does not match the composed line")
    return target


def main() -> None:
    line = compose()
    problems = validate(line)
    if problems:
        print("entry rejected: " + "; ".join(problems), file=sys.stderr)
        raise SystemExit(1)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    emit(line, out_dir)


if __name__ == "__main__":
    main()
