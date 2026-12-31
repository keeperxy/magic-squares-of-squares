"""Verify the mixed side bound below one twentieth."""

import json
from pathlib import Path

from mixed_high_diagonal import check, finite


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    rows = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert [r[:4] for r in rows] == [[1, 0, 23, 39], [1, -1, 23, 39]]
    assert [r[5] for r in rows] == [0, -3]
    finite([check(row) for row in rows])


if __name__ == "__main__":
    main()
