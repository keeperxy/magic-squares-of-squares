"""Balanced edge, z=c. The trace sums have no factor from the block Q_c."""

from advance_edge import columns, expand, residues
from advance_jets import verify


def check(case):
    cols = [c for c in columns(case, 6, 9) if c[2] == 0]
    cols.sort(key=lambda c: (abs(c[3]), abs(c[1]), abs(c[0])))
    verify(case, expand(case, 25), cols, lambda field: residues(case, field),
           False, True, 9, 16, 62)


if __name__ == "__main__":
    check("edge")
    check("positive")
