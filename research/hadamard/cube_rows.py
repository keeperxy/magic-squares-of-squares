"""Rule out each missing normalized row in a vertex cube relation."""

from collections import Counter
from itertools import permutations, product
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "rank-three"))

from verify import check
from sieve import triples


DIRECTIONS = tuple(sorted(permutations((-2, -1, 2))))


def insert(row, slot, value):
    return row[:slot] + (value,) + row[slot:]


def cases():
    for slot in (0, 2):
        for signs in product((-1, 1), repeat=3):
            for missing in DIRECTIONS:
                yield slot, (1,) + signs, missing


def main():
    expected = set(cases())
    seen = Counter()
    with (HERE / "cube_rows.jsonl").open(encoding="utf-8") as stream:
        for line in stream:
            slot, signs, missing, terms, primes = json.loads(line)
            if not all(type(t) is int for t in (slot, *signs, *missing)):
                raise ValueError("Nonintegral case")
            key = slot, tuple(signs), tuple(missing)
            if key not in expected:
                raise ValueError(f"Unexpected or repeated case {key}")
            expected.remove(key)
            basis = tuple(insert(e, slot, -2) for e in ((1, 0, 0), (0, 1, 0), (0, 0, 1)))
            matrix = tuple(insert(v, slot, 2) for v in DIRECTIONS if v != key[2])
            proof = {"type": "triangle", "basis": basis, "parity": 1,
                     "terms": terms, "primes": primes}
            result = check((2,) * 5, matrix, key[1], proof)
            seen[slot, result] += 1
            if len(expected) % 6 == 0:
                triples.cache_clear()
    if expected:
        raise ValueError(f"Unverified cases {expected}")
    for (slot, method), count in sorted(seen.items()):
        print("corner" if slot == 0 else "edge", method, count)
    print(f"All {seen.total()} missing-row cases excluded")


if __name__ == "__main__":
    main()
