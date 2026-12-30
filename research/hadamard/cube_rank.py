"""Tests for the three cube references and fixed-axis rank criterion."""

from collections import Counter
from math import gcd

from aligned_matrix import character, dimension, factors, require, unit
from joint_aligned import limits, odd_support, triples


def cube(A0, B0, p):
    """Check the cubing and build only the two discriminant and center tests."""
    if 3*A0*A0 < B0*B0:
        B0 = -B0
    A, B, n = A0*(A0*A0-3*B0*B0), B0*(3*A0*A0-B0*B0), p**3
    K0, K = A0*A0-B0*B0, A*A-B*B
    lam = K//K0
    require(A*A+B*B == n*n and gcd(A, B) == 1 and B > 0)
    require(factors(p) == {p: 1} and K == lam*K0 and lam < 0)
    require(all(v == 1 and q % 24 in (1, 23) for q, v in factors(lam).items()))
    require(not character(lam, p))

    ds = [5*n*n-8*s*A*B for s in (1, -1)]
    blocks = [odd_support(d) for d in ds]
    width = 1 + sum(map(len, blocks))
    rows = []
    offset = 1
    for s, d, block in zip((1, -1), ds, blocks):
        h = -4*A*B+s*n*n
        value = (-K*K0+h*A0*B0)**2 - n*n*d*(A0*B0)**2
        require(value == K*K0*n*n*(A0-s*B0)**2)
        for q, k in factors(d).items():
            if k % 2 == 0:
                require(k == 2 and character(unit(d, q), q) and not character(lam, q))
        for q in block:
            row = [0]*width
            row[0] = character(p, q)
            for i, r in enumerate(block, offset):
                row[i] = character(r if r != q else unit(d, q), q)
            rows.append(row)
        row = [0]*width
        row[0] = character(B+s*A, p)
        for i, q in enumerate(block, offset):
            row[i] = character(q, p)
        rows.append(row)
        offset += len(block)
    require(dimension(rows) == 2)
    return (A, B, n), lam, blocks


def verify():
    cubes = {}
    for A0, B0, p in triples(21):
        triple, lam, blocks = cube(A0, B0, p)
        print(triple, lam, blocks)
        cubes[triple] = lam
    require(cubes == {(117, 44, 125): -1679, (-2035, 828, 2197): -29039,
                      (-495, 4888, 4913): -146879})
    counts = Counter()
    for triple in triples(10000):
        r, a = limits(*triple)[-1]
        k = r-a
        require(k >= 2)
        if triple in cubes or triple[2] < 137:
            require(k == 2)
        counts[k] += 1
    require(counts == {2: 1327, 3: 230, 4: 32, 5: 3, 6: 1})
    print(counts)


if __name__ == "__main__":
    verify()
