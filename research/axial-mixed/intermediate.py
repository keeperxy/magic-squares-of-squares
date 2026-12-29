"""Finite checks for the proposed intermediate-row extension. AI-generated, unrefereed."""

from pathlib import Path
from itertools import chain, product

import verify as first
from remaining import verify as base


def read_extra():
    polys = None
    for line in Path(__file__).with_name("intermediate.txt").read_text().splitlines():
        if line.startswith("#"):
            if polys is not None:
                yield (*header, polys)
            name, *numbers = line[1:].split()
            header = (name, *map(int, numbers))
            polys = [{} for _ in base.weights]
        else:
            k, j, *row = map(int, line.split())
            assert 0 <= k < len(polys) and j >= 0 and row
            for i, c in enumerate(row):
                if c:
                    assert (i, j) not in polys[k]
                    polys[k][i, j] = c
    yield (*header, polys)


def original():
    for name, alpha, eps, i, m, bound, polys in base.read():
        yield name, alpha, eps, i, 0, 0, m, bound, polys


def dyadic(polys, eps, i, da, db, m):
    assert m > 0
    d = (m-1)//2
    for u in range(d+1):
        for v in range(d+1-u):
            assert not base.evaluate(polys, 16*u + 8*da, 16*v + 8*db, eps, i, m)


def obstruct(polys, eps, m, bound):
    """Cover both common signs of w and R_b and both p_0 signs at three."""
    assert 1 <= bound <= 81
    values = {n*2**m % 81 for n in range(1-bound, bound)}
    directions = [(1, u) for u in range(9)] + [(3*u, 1) for u in range(3)]
    result = 0
    for t in (1, -1):
        # Changing the common sign leaves the first 16 coordinates unchanged.
        P = polys[:16] + [{key: t*c for key, c in p.items()} for p in polys[16:]]
        for sign in (1, -1):
            c = base.origin(P, eps, sign)

            def quadratic(u, v):
                h = (base.evaluate(P, 3*u, 3*v, eps, sign)-c) % 81
                assert h % 9 == 0
                return h // 9

            A, B = quadratic(1, 0), quadratic(0, 1)
            C = quadratic(1, 1)-A-B
            afactor = base.vanish_a(P, eps, sign) if not c and not B else 0
            bfactor = base.vanish_b(base.clear(P), eps) if not c and not A else False
            for u, v in directions:
                q = A*u*u + C*u*v + B*v*v
                nonzero = (q % 9 or (bfactor and (C*u+B*v) % 9)
                           or (afactor and (A*u+C*v) % 9) or (afactor == 2 and A))
                for scale in (0, 1, 4, 7):
                    target = (c + 9*scale*q) % 81
                    excluded = target not in values or (target == c == 0 and nonzero)
                    result = 2*result + int(bool(excluded))
    return result


signs = (1, -1)


def groups():
    for name in base.cases:
        for alpha, eps, i in product(signs, repeat=3):
            yield name, alpha, eps, i, 0, 0
    for name in ("b", "c", "e", "f"):
        if name in ("b", "c"):
            for eps, i in product(signs, repeat=2):
                yield name, 1, eps, i, int(name == "b"), int(name == "c")
        else:
            for alpha, eps, i in product(signs, repeat=3):
                for da, db in ((0, 1), (1, 0), (1, 1)):
                    yield name, alpha, eps, i, da, db


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    covered = dict.fromkeys(groups(), 0)
    for name, alpha, eps, i, da, db, m, bound, polys in chain(original(), read_extra()):
        group = name, alpha, eps, i, da, db
        if name in ("b", "c"):
            assert not any(polys[16:])
            first.boundary(polys[:16], name)
        else:
            base.boundary(base.clear(polys), name, alpha)
        dyadic(polys, eps, i, da, db, m)
        base.real_bound(polys, m, bound)
        mask = obstruct(polys, eps, m, bound)
        covered[group] |= mask
        print(group, m, bound, mask.bit_count())
    assert all(mask == (1 << 192)-1 for mask in covered.values())
    print("All checks passed.")
