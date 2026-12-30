"""Append the axis and center equations of joint-aligned.md."""

from collections import Counter
from math import gcd, isqrt

from aligned_matrix import character, dimension, factors, matrix, require, unit


def odd_support(n):
    return [p for p, k in factors(n).items() if k % 2]


def four_norm_matrix(A, B, n):
    """Use all columns from free-support/vertex-norms, even at even orders."""
    cols = [q for q in factors(A*A - B*B) if q % 24 in (1, 23)]
    rows = set(factors(n))
    if cols:
        for v in (n*n + A*A, n*n + B*B, 5*n*n + 8*A*B, 5*n*n - 8*A*B):
            rows.update(odd_support(unit(v, 2)))
    # Reciprocity gives (q*/p)=(p/q).
    return cols, [[character(p, q) for q in cols] for p in sorted(rows)]


def four_norm_kernel(A, B, n):
    return dimension(four_norm_matrix(A, B, n)[1])


def projected(rows, columns):
    """Dimension of the projection of the binary kernel onto columns."""
    keep = set(columns)
    removed = [i for i in range(len(rows[0])) if i not in keep]
    return dimension(rows) - dimension([[r[i] for i in removed] for r in rows])


def joint(A, B, n):
    blocks, original = matrix(A, B, n)
    base, plus, minus = blocks
    J = B*B - A*A
    P, S = odd_support(n), odd_support(J)
    labels = base + plus + minus
    start = len(labels)
    width = start

    def append(primes):
        nonlocal width
        result = {p: width+i for i, p in enumerate(primes)}
        width += len(result)
        return result

    w = append(P)
    z = append(p for p in P if p % 8 == 1)
    t = append(S)
    x = {p: base.index(p) for p in P}
    y = {q: base.index(q) for q in S}
    x.update(append(p for p in factors(n) if p not in x))
    y.update(append(q for q in factors(J) if q not in y and character(3, q)))
    rows = [r + [0]*(width - start) for r in original]

    def equation(*indices):
        row = [0]*width
        for i in indices:
            row[i] ^= 1
        rows.append(row)

    for q in S:
        partners = [p for p in P if character(p, q)]
        equation(*(w[p] for p in partners), *([y[q]] if len(partners) % 2 else []))
    for p in P:
        axis = [y[q] for q in S if character(q, p)]
        equation(*axis, *([x[p]] if p % 8 == 5 else []))
    first = len(rows)

    for q in y:
        partners = [p for p in P if character(p, q)]
        equation(*(z[p] for p in partners if p in z))
        if q not in S:
            equation(*(w[p] for p in partners), *([y[q]] if len(partners) % 2 else []))
    for p in P:
        # Row p of the symmetric Legendre matrix with zero row sums.
        M = [r for r in P if r != p and character(r, p)]
        if len(M) % 2:
            M.append(p)
        if p % 8 == 5:
            equation(w[p], x[p], *(z[r] for r in M if r in z))
        else:
            equation(*(z[r] for r in M if r in z))
            tau = pow(2, (p-1)//4, p) != 1
            theta = character(A+B, p)
            equation(*(w[r] for r in M), *([z[p]] if tau else []))
            equation(*(t[q] for q in S if character(q, p)), *([z[p]] if theta else []))
    equation(*(z[p] for p in z if p % 16 == 9))
    equation(*(z[p] for p in z if pow(2, (p-1)//4, p) != 1))

    def char_H(p):
        return [i for i in range(len(base), start) if character(labels[i], p)]

    def char_j(p):
        # Only used at split primes not in the base.
        return [i for i in range(len(base)+len(plus)) if character(labels[i], p)]

    for p, k in factors(n).items():
        if p not in P:
            axis = [y[q] for q in S if character(q, p)]
            equation(*axis, *([x[p]] if p % 8 == 5 else []))
            equation(*axis, *char_H(p))
            if k % 4:
                sign = character(unit(n, p)*(A+B), p)
                equation(*char_j(p), *([x[p]] if sign else []))

    for q in factors(J):
        if q not in S:
            equation(*char_H(q), *([y[q]] if q in y else []))
            if q in y and q % 4 == 1:
                sign = character(2*unit(J, q)*(n*n-4*A*B), q)
                equation(*char_j(q), *([y[q]] if sign else []))
    return original, rows[:first], rows, [y[q] for q in S]


def limits(A, B, n):
    old, first, final, axis = joint(A, B, n)
    columns = range(len(old[0]))
    result = [(projected(rows, columns), projected(rows, axis))
              for rows in (old, first, final)]
    for i, minimum in enumerate((3, 1)):
        require(minimum <= result[2][i] <= result[1][i] <= result[0][i])
    return result


def triples(bound):
    for x in range(1, isqrt(bound)+1, 2):
        for y in range(2, isqrt(bound-x*x)+1, 2):
            if gcd(x, y) == 1:
                yield x*x-y*y, 2*x*y, x*x+y*y


def summarize(bound):
    counts = Counter()
    for A, B, n in triples(bound):
        counts["all"] += 1
        if four_norm_kernel(A, B, n):
            continue
        counts["verified"] += 1
        old, first, final = limits(A, B, n)
        counts["reduced"] += final[0] < old[0]
        for label, (classes, axis) in [("before", old), ("first", first), ("final", final)]:
            counts[label + "_references"] += classes == 3
            counts[label + "_axis"] += axis == 1
    return counts


if __name__ == "__main__":
    for n, A, B, expected in (
        (17, -15, 8, [(4, 2), (3, 1), (3, 1)]),
        (53, 45, 28, [(4, 2), (3, 1), (3, 1)]),
        (65, -63, 16, [(4, 1), (3, 1), (3, 1)]),
        (205, 133, 156, [(4, 1), (4, 1), (3, 1)]),
        (425, -87, 416, [(5, 3), (4, 2), (3, 1)]),
        (625, -527, 336, [(4, 2), (4, 2), (3, 1)]),
        (2929, -1679, 2400, [(4, 2), (4, 2), (3, 1)]),
    ):
        require(four_norm_kernel(A, B, n) == 0)
        require(limits(A, B, n) == expected)
        print(n, (A, B), *expected)
    counts = summarize(10000)
    require(counts == {
        "all": 1593, "verified": 1554, "reduced": 272,
        "before_references": 1027, "before_axis": 1265,
        "first_references": 1184, "first_axis": 1449,
        "final_references": 1241, "final_axis": 1466,
    })
    print(counts)
