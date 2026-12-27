"""Finite linear algebra for rank three with one wide direction."""

from collections import Counter
from itertools import combinations
from math import gcd

from projected import require
from reduction import SIGNS, orient


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def minor(a, b, c):
    return sum(a[i]*(b[(i+1) % 3]*c[(i+2) % 3] - b[(i+2) % 3]*c[(i+1) % 3])
               for i in range(3))


def minors(basis):
    return tuple((-1)**i * minor(*(r[:i]+r[i+1:] for r in basis)) for i in range(4))


def aligned(plane):
    for i in range(4):
        triples = [r[:i]+r[i+1:] for r in plane]
        if all(all(t) for t in triples) and len({orient(t) for t in triples}) == 1:
            return True
    return False


def main():
    rows = sorted({orient(tuple(0 if i == o else t for i, t in enumerate(s)))
                   for o in range(5) for s in SIGNS})
    require(len(rows) == 24, "incomplete sign directions")
    planes, normal_types = set(), set()
    for basis in combinations(rows, 3):
        h = minors(basis)
        if not any(h):
            plane = tuple(c for c in rows if not any(minors((*basis[:2], c))))
            require(len(plane) == 3 and aligned(plane), "unaligned dependent triple")
            planes.add(plane)
        else:
            normal_types.add(tuple(sorted(abs(x)//gcd(*h) for x in h)))
    print("Planes with at least three directions", len(planes))
    print("Primitive absolute normal types", sorted(normal_types))
    cases = Counter()
    for h in sorted(normal_types):
        if h[1] == 0:
            require(h in ((0, 0, 0, 1), (0, 0, 1, 1)), "short relation")
            continue
        count = sum(dot(r, h) == 0 for r in rows)
        for o, coeff in enumerate(h):
            if not coeff:
                require(h in ((0, 1, 1, 1), (0, 1, 1, 2)), "zero coefficient")
                continue
            for k in range(2, coeff+1):
                if coeff % k:
                    continue
                for m in range(1, k):
                    if gcd(m, k) != 1:
                        continue
                    v = tuple(x*(m if i == o else k) for i, x in enumerate(h))
                    if any(dot(s, v) == 0 for s in SIGNS):
                        cases[h, k, m, count] += 1
                        require(k in (2, 3) and count == 3, "additional case")
    print("Normal type, k, m, number of narrow directions")
    for row in sorted(cases):
        print(*row)


if __name__ == "__main__":
    main()
