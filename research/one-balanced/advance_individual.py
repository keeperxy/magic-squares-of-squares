"""Weighted certificates for the individual full blocks at a balanced edge."""

from advance_edge import divided_value, expand, residues
from advance_jets import verify


def columns(case, bounds):
    a, b, c = bounds
    k = 1 if case == "plus" else 2
    for n in range(25):
        for j in range(-24, 25):
            if abs(-k*n-j) > a or abs(k*n-j) > b:
                continue
            if case == "plus" and j % 2:
                continue
            for l in range(-24, 25):
                if abs(4*l+2*j) > c:
                    continue
                for h in range(-17, 18):
                    if (l+h) % 3 == 0 and (n, j, l, h) >= (0, 0, 0, 0):
                        yield n, j, l, h


def special(cols, good, missing, field):
    for t, d, w, c in missing:
        assert c == 1 and (2*d*d)**2 % field == 1
        assert pow(w, 3, field) == -1 and (t*t-w*w) % field == 0
    # Change variables to the 'both' quadratic in the edge proof.
    new = []
    shifts = []
    for n, j, l, h in cols:
        assert (l+h) % 3 == 0 and j % 2 == 0
        r = (l+h)//3
        new.append((n+4*h-6*r, j+2*r, r, h))
        shifts.append(max(j, 0)+r-max(j+2*r, 0))
    floor = min(shifts)
    for coeff in reversed(good):
        scaled = [int(x) << (s-floor) for x, s in zip(coeff, shifts)]
        if divided_value(new, scaled, 4):
            return
    raise AssertionError("Missing fourth-order certificate")


def check(case, bounds):
    cols = list(columns(case, bounds))
    verify(f"{case} {bounds}", expand(case, 35), cols,
           lambda field: residues(case, field), True, True, 17, 18, 180,
           special if case == "plus" else None)


if __name__ == "__main__":
    check("three", (24, 4, 4))
    check("three", (4, 4, 24))
    check("plus", (4, 4, 24))
