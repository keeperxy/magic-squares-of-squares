"""Verify all lists of Laurent witnesses with the Python standard library."""

import json
from pathlib import Path

from checks import cases, verify
from cover import verify_cover
from fourth import verify_fourth
from full import verify_full


def read(name):
    path = Path(__file__).with_name(name)
    return [json.loads(line) for line in path.read_text().splitlines()]


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so all proof checks are active.")
    records = read("branches.jsonl")
    assert [tuple(r[0]) for r in records] == list(cases())
    for record in records:
        verify(record)
    count = sum(8 if r[0][4] == 1 else 1 for r in records)
    print(f"Verified {len(records)} witnesses for {count} missing residues.")
    records = read("cover.jsonl")
    verify_cover(records)
    print(f"Verified {len(records)} witnesses using the common phase.")

    records = read("fourth.jsonl")
    assert [r[0] for r in records] == [
        [4, -1, 1, 0], [5, -1, 1, 0],
        [1, 1, 1, -1, 0], [1, 1, 1, -1, 1],
        [1, -1, 1, -1, 0], [1, -1, 1, -1, 1],
        [4, -1, 1, 1], [5, -1, 1, 1],
    ]
    for record in records:
        verify_fourth(record)
    print(f"Verified {len(records)} witnesses for subsets of the fourth roots.")
    records = read("full.jsonl")
    verify_full(records)
    print(f"Verified {len(records)} witnesses for the full row.")
