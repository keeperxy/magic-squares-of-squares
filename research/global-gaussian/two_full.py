"""Finite two-full-direction proof. See two-full.md for the precise scope."""

from collections import Counter
from math import prod

from direction_bounds import excluded, patterns
from dyadic_sections import certify, sections
from midpoint import PERMS, SWITCHES, orient, require
from one_full import name
from sections import orbits, twist
from split_sections import split_basis


# Precisely the inputs covered by mixed.md, two-edges.md and hard-edges.md.
REMAINING = {
    '----/--0+/-0-+/-++-', '----/--0+/--+0/-+-+',
    '----/--0+/-0+-/-+-+', '----/--0+/-+-0/-++-',
    '----/--0+/-0++/-+-+', '----/--0+/-+-+/-+0-',
    '----/--++/-0-+/-+-0', '----/--++/-+-0/-+0-',
    '----/--++/-0-+/-+0-', '----/--++/-+-0/-++0',
}


def canonical(matrix):
    """Either full row can be used as the first, all-minus row."""
    for row in matrix[1:]:
        if 0 not in row:
            for p in PERMS:
                candidate = tuple(sorted(orient(tuple(-row[j]*t[j] for j in p))
                                         for t in matrix))
                if candidate < matrix:
                    return False
    return True


def classify(matrix):
    full = [r for r in matrix if 0 not in r]
    mid = [r for r in matrix if 0 in r]
    opposite = prod(full[1]) < 0
    corners = sum(0 in r[:2] for r in mid)
    incident = [any(abs(sum(x*y for x,y in zip(r,s))) == 3 for s in full)
                for r in mid]
    if opposite:
        return "opposite", 8
    if corners == 2:
        if any(incident):
            return "corners", 8
        return "corners", 10 if full[1][1] == -1 else 12
    if any(incident):
        if not corners:
            return "incident", 6 if all(incident) else 10
        attached_corner = any(h and 0 in r[:2] for h,r in zip(incident, mid))
        return "incident", 10 if attached_corner and full[1][1] == -1 else 8
    return "remaining", None


def families():
    for m in patterns(2):
        if not canonical(m):
            continue
        category, degree = classify(m)
        if excluded(m):
            continue
        switches = [s for s in SWITCHES if not excluded(m, s)]
        if switches:
            yield m, category, degree, switches


def prove(only=None):
    counts, status = Counter(), Counter()
    remaining = Counter()
    missing = 0
    for m, category, degree, switches in families():
        if only and category != only:
            continue
        counts[category, "matrices"] += 1
        counts[category, "signs"] += len(switches)
        if degree is None:
            remaining[name(m)] += 1
            require(len(switches) == 8)
            print("Remaining", name(m), len(switches), "signs", flush=True)
            continue
        total = 0
        for representative, transforms in orbits(m).items():
            basis = split_basis(m, representative, degree)
            for z in transforms:
                for s in switches:
                    records = sections(twist(basis, s, z, degree), degree)
                    result = certify(records, degree, max_order=3)
                    if result:
                        status[result] += 1
                    else:
                        print("Unresolved", name(m), s, representative, z, flush=True)
                        missing += 1
                    total += 1
        counts[category, "branches"] += total
        print(name(m), category, "degree", degree, total, "signed branches", flush=True)
    print("Census", sorted(counts.items()))
    print("Certificates by depth and method", sorted(status.items()))
    print("Certified", sum(status.values()), "unresolved", missing)
    require(not missing)
    if not only:
        require(sum(status.values()) == 2240)
        require(remaining == Counter(REMAINING))


if __name__ == "__main__":
    prove()
