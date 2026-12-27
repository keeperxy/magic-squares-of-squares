"""Reproduce the split-parity, one balanced edge exclusions.

AI-generated, unrefereed. Run python3 -B prove.py from this directory.
An optional pattern number from 1 to 4 selects just that pattern.
"""

from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "global-gaussian"))

from low_degree import PATTERNS
from midpoint import require
from mixed import parse

import boundary
import construct
import lift


# For each of the two bits d: search degree, rows retained, shift, chart power.
SETTINGS = (
    ((22, 40, 43, 2), (22, 40, 43, 2)),
    ((20, 40, 41, 0), (22, 45, 43, 1)),
    ((20, 40, 41, 0), (22, 45, 43, 1)),
    ((22, 45, 43, 0), (22, 45, 43, 0)),
)


def prove(number):
    require(1 <= number <= 4)
    name = PATTERNS[number-1]
    settings = SETTINGS[number-1]
    rows = parse(name)
    covered = []
    print("Pattern", number, name, flush=True)
    for degree in sorted(set(s[0] for s in settings)):
        bits = [i for i, s in enumerate(settings) if s[0] == degree]
        for d, m, bank in construct.candidates(rows, degree, bits):
            _, take, shift, power = settings[d]
            require(m in (0, 1) and len(bank) >= take)
            tab = sorted(set(t for row in bank[:take] for t in row))
            vectors = [[row.get(t, 0) for t in tab] for row in bank[:take]]
            print("Corner switch", 1-2*m, "candidates", len(bank), "used", take,
                  "terms", len(tab), "degree in roots", max(map(boundary.degree, tab)), flush=True)
            boundary.verify(rows, m, tab, vectors)
            print("Full and edge principal parts verified", flush=True)
            counts, depth = lift.certify(tab, vectors, 1-2*m, shift, power, number == 1)
            print("Chart counts", counts, "maximum depth", depth, flush=True)
            covered.append(m)
    require(sorted(covered) == [0, 1])
    print("Excluded", name, flush=True)


if __name__ == "__main__":
    require(len(sys.argv) <= 2 and len(PATTERNS) == len(SETTINGS) == 4)
    for case in ([int(sys.argv[1])] if len(sys.argv) == 2 else range(1, 5)):
        prove(case)
