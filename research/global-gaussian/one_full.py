"""Finite rank-four proof with one full direction and three midpoint primes."""

from collections import Counter
from itertools import groupby

from direction_bounds import residual
from dyadic_sections import certify, sections
from midpoint import require
from sections import orbits, regular_functions, twist


def name(matrix):
    return "/".join("".join("-0+"[u+1] for u in row) for row in matrix)


def proof():
    status = Counter()
    missing = 0
    count = 0
    for m, group in groupby(residual(), key=lambda item: item[0]):
        sign_choices = [s for _, s in group]
        count += len(sign_choices)
        total = 0
        degree = 8 if name(m) == '----/--0+/-+-0/-++0' else 6
        for representative, transforms in orbits(m).items():
            basis = regular_functions(m, representative, degree)
            for z in transforms:
                for s in sign_choices:
                    total += 1
                    records = sections(twist(basis, s, z, degree), degree)
                    result = certify(records, degree)
                    if result:
                        status[result] += 1
                    else:
                        print("Unresolved", name(m), s, representative, z, flush=True)
                        missing += 1
        print(name(m), len(sign_choices), "signs,", total, "signed branches", flush=True)
    print("Signed matrices", count)
    print("Certificates by depth and method", sorted(status.items()))
    print("Certified", sum(status.values()), "unresolved", missing)
    require(count == 76 and sum(status.values()) == 1312 and missing == 0)


if __name__ == "__main__":
    proof()
