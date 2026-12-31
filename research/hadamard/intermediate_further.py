"""Further certificates using the thirteen signed root entries."""

import json
from pathlib import Path

from intermediate_plus import verify

CHECKS = {
    "P10": (19, [(9, 1, 7), (10, 1, 7), (11, 1, 0)], 73**14),
    "P12": (20, [(11, 1, 7), (12, 1, 7), (13, 1, 0)], 73**14),
    "P14": (21, [(13, 1, 8), (14, 1, 8), (15, 1, 0)], 73**16),
}


def main():
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert data.keys() == CHECKS.keys()
    for name, spec in CHECKS.items():
        verify(name, data[name], *spec)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
