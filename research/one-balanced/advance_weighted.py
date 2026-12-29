"""Extra weighted corner certificates for the nonsquare argument."""

from advance_corner_jets import columns, expand, exponents, residues
from advance_jets import verify


def check(case, limit):
    cols = [c for c in columns(case, 1, 4, 8)
            if abs(exponents(case, c[1], c[0])[1]) <= 2]
    cols.sort(key=lambda c: (abs(c[3]), abs(c[2]), abs(c[1]), abs(c[0])))
    verify(case, expand(case, 1, 32), cols, lambda field: residues(case, 1, field),
           False, False, 8, 24, limit)


if __name__ == "__main__":
    check("mixed", 98)
    check("reverse", 80)
