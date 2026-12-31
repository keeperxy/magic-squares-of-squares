"""Intermediate order checks for C/B between 3 and 4."""

import json
from pathlib import Path

from intermediate_other import verify


def main():
    negative, positive = json.loads(Path(__file__).with_suffix(".json").read_text())
    checks = [(3, 1, 5), (7, 2, 7), (4, 1, 0)]
    verify("A", negative, 15, -1, checks, 0, min(2857**7, 73**14))
    checks = [(3, 1, 2), (7, 2, 8), (4, 1, 0)]
    verify("B", positive, 19, 1, checks, 0, min(2857**8, 73**16))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
