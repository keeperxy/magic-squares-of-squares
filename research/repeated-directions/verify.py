"""Verify the repeated-direction theorem using integer arithmetic only."""

from collections import Counter
from itertools import product
import json
from math import gcd, prod

from cases import HERE, RAYS, SPLITS, excluded, matrices, omitted, require
from local import basis, coefficients


def smooth(n):
    if not n:
        return False
    for p in (2, 3):
        while n % p == 0:
            n //= p
    return abs(n) == 1


def isolate(rows, k):
    """Can an integer combination give a 2,3-unit in coordinate k alone?"""
    for j in range(len(rows[0])):
        if k == j:
            continue
        remaining = []
        pivot = None
        for row in rows:
            if row[j]:
                if pivot is None:
                    pivot = row
                    continue
                while row[j]:
                    q = pivot[j] // row[j]
                    pivot, row = row, [x-q*y for x, y in zip(pivot, row)]
            if any(row):
                remaining.append(row)
        rows = remaining
        if not rows:
            return False
    return smooth(gcd(*(abs(row[k]) for row in rows)))


def bound(matrix, d, parity):
    edges = sum(omitted(row) >= 2 for row in matrix)
    floors = ((5, 13, 17), (5, 13, 17), (5, 17, 41), (17, 41, 73))
    return prod(floors[edges])**2 * (24 if (d-parity) % 2 else 1)


def size(d, parity, vector):
    """Use |a|+|b| < 1 and round each monomial bound up separately."""
    total = 0
    for (_, u, v), coeff in zip(basis(d, parity), vector, strict=True):
        den = (u+v)**(u+v)
        total += (abs(coeff)*u**u*v**v + den-1) // den
    return total


def verify(matrix, sectors, d, parity, target, vectors):
    require(type(d) is int and d > 0 and parity in (0, 1) and target in range(3))
    require(vectors and all(type(a) is int for v in vectors for a in v))
    limit = bound(matrix, d, parity)
    for v in vectors:
        require(0 < size(d, parity, v) < limit)
    for i, (row, sector) in enumerate(zip(matrix, sectors, strict=True)):
        rows = [coefficients(row, sector, d, parity, v, i == target) for v in vectors]
        if i == target:
            require(rows[0])
            # On an open sector cover all possible minima, including ties.
            # On one ray a single isolated term of weight one suffices.
            checks = (isolate(rows, j) for j in range(len(rows[0])))
            require(any(checks) if len(RAYS[sector]) == 1 else all(checks))


def required(stats):
    """Require local certificates unless a product of inequalities suffices."""
    pending = set()
    for i, matrix in enumerate(matrices()):
        for shape in product(SPLITS["Z"], repeat=3):
            if excluded(matrix, shape):
                stats["first height"] += 1
            else:
                pending.add((i, "".join(shape)))
    return pending


def subdivide(matrix, shape, stats):
    """Refine every open sector above one at the slope two."""
    require("H" in shape)
    for row in product(*(SPLITS["H"] if b == "H" else b for b in shape)):
        if excluded(matrix, row):
            stats["second height"] += 1
        else:
            yield "".join(row)


def main():
    stats = Counter()
    data = {}
    for line in (HERE / "certificates.jsonl").read_text().splitlines():
        i, shape, *proof = json.loads(line)
        require(type(i) is int and (i, shape) not in data)
        data[i, shape] = proof

    pending = required(stats)
    need = set()
    for key in sorted(pending):
        i, shape = key
        if key in data:
            need.add(key)
            stats["first local"] += 1
        else:
            stats["refined"] += 1
            for smaller in subdivide(matrices()[i], shape, stats):
                need.add((i, smaller))
    require(data.keys() == need)
    for i, shape in sorted(data, key=lambda x: data[x][0]):
        try:
            d, parity, target, vectors = data[i, shape]
            verify(matrices()[i], shape, d, parity, target, vectors)
        except Exception as error:
            raise ArithmeticError(f"Failed at matrix {i}, sectors {shape}") from error
        stats["certificates"] += 1
        stats["polynomials"] += len(vectors)
        stats["second local"] += int((i, shape) not in pending)
    for stage in sorted(stats):
        print(stage, stats[stage])
    print("All repeated-direction cases excluded.")


if __name__ == "__main__":
    main()
