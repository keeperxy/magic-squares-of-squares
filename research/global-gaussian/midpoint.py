"""Finite certificates for the four balanced exceptional primes theorem.

Only the Python standard library is needed. See midpoint.md for the two
inequalities, the reduction modulo 7 and the infinitesimal lifting argument.
"""

from collections import Counter
from itertools import combinations, combinations_with_replacement, product
from math import gcd, prod


SIGNS = (-1, 1)
COLUMNS = range(4)
SWITCHES = [(1,) + t for t in product(SIGNS, repeat=3)]
PERMS = [(a, 1-a, b+2, 3-b) for a, b in product((0, 1), repeat=2)]
# Offset multipliers modulo the power of the omitted prime.
MULT = ((0, 1, 1, -1), (1, 0, 1, 1), (1, -1, 0, 2), (1, 1, 2, 0))


def require(condition):
    if not condition:
        raise ArithmeticError("Certificate failed")


def orient(v):
    return min(v, tuple(-a for a in v))


def pairs(matrix):
    """Report each comparison (prime, slots, signed exponents, sign)."""
    for i, row in enumerate(matrix):
        slot = row.index(0)
        mult = MULT[slot]
        for j, k in combinations(COLUMNS, 2):
            if mult[j] and abs(mult[j]) == abs(mult[k]):
                sigma = row[j] * row[k]
                delta = tuple(t[j] - sigma*t[k] for t in matrix)
                require(delta[i] == 0 and any(delta))
                yield i, j, k, delta, sigma * mult[j] * mult[k]


def exponent(i, delta):
    return tuple(4 if u == i else -abs(d) for u, d in enumerate(delta))


def matrices(n):
    rows = sorted({orient(t) for t in product((-1, 0, 1), repeat=4)
                   if t.count(0) == 1})
    images = {
        row: [orient(tuple(row[j] * s[j] for j in p))
              for p in PERMS for s in SWITCHES]
        for row in rows
    }
    for m in combinations_with_replacement(rows, n):
        if not (any(0 in t[:2] for t in m) and any(0 in t[2:] for t in m)):
            continue
        cols = set(map(orient, zip(*m)))
        if len(cols) < 4 or (0,)*n in cols:
            continue
        if m == min(tuple(sorted(t)) for t in zip(*(images[r] for r in m))):
            yield m


def exclude(m):
    """Use up to nine factors, allowing repetitions. Each bound is strict."""
    rows = {exponent(i, d) for i, j, k, d, s in pairs(m)}
    bases = []
    for i, t in enumerate(m):
        corner = 0 in t[:2]
        bases.append(5 if corner else 17)
        if corner:
            rows.add(tuple(6 if i == j else -2 for j in range(len(m))))
    # Remove weaker inequalities with the same right hand side.
    rows = [r for r in sorted(rows)
            if not any(w != r and all(a >= b for a, b in zip(w, r)) for w in rows)]
    for h in range(1, 10):
        for terms in combinations_with_replacement(rows, h):
            v = tuple(map(sum, zip(*terms)))
            if min(v) >= 0 and prod(b**e for b, e in zip(bases, v)) >= 2**h:
                return h
    return 0


FIRST = ((-1,-1,-1,0), (-1,0,1,-1), (-1,0,1,1), (-1,1,-1,0))
M = ((-1,-1,-1,0), (-1,0,1,-1), (-1,1,0,1), (0,-1,1,1))
PAIRS = list(pairs(M))
A = [exponent(i, delta) for i, j, k, delta, s in PAIRS]


def determinant(a, b, c):
    return sum(a[i]*(b[i-2]*c[i-1] - b[i-1]*c[i-2]) for i in range(3))


def circuits():
    """Cancel all four prime powers with one inequality per prime."""
    groups = [[j for j, row in enumerate(PAIRS) if row[0] == i] for i in COLUMNS]
    for indices in product(*groups):
        rows = [A[j][:3] for j in indices]
        m = [(-1)**i * determinant(*(rows[:i]+rows[i+1:])) for i in COLUMNS]
        g = gcd(*m)
        if m[0] < 0:
            g = -g
        require(g and all(u*g > 0 for u in m))
        c = [0]*len(A)
        for j, u in zip(indices, m):
            c[j] = u//g
        require(all(sum(u*v for u, v in zip(c, col)) == 0 for col in zip(*A)))
        yield c


CIRCUITS = list(circuits())


def possible_switches():
    """Determine the finite lists of quotient sizes and fourth roots."""
    for signs in SWITCHES:
        h = [int(s*signs[j]*signs[k] == -1) for i, j, k, d, s in PAIRS]
        limits = [(c, 2**sum(u*v for u, v in zip(c, h))) for c in CIRCUITS]
        # An individual integer quotient >= 4 violates a product bound.
        require(all(any(c[j] and 4**(2*c[j]) >= limit for c, limit in limits)
                    for j in range(len(A))))
        choices = [(1, 3) if bit else (1, 2, 3) for bit in h]
        for sizes in product(*choices):
            if any(prod(v**(2*u) for u, v in zip(c, sizes)) >= limit
                   for c, limit in limits):
                continue
            # The residue is i^l. In the positive case, l=0 selects
            # the even coordinate and l=2 the odd coordinate.
            roots = [(1, 3) if bit else (2*(v % 2),) for bit, v in zip(h, sizes)]
            for ell in product(*roots):
                ok = True
                for i in (1, 3):
                    j, k, t = [j for j in COLUMNS if M[i][j]]
                    a, b, c = [l for l, pair in zip(ell, PAIRS) if pair[0] == i]
                    ok &= (a + M[i][j]*M[i][k]*c - b) % 4 == 0
                if ok:
                    yield signs, sizes, ell


# Powers of 2+2i in the norm-one group over F_7.
U = [(1, 0), (2, 2), (0, 1), (-2, 2), (-1, 0), (-2, -2), (0, -1), (2, -2)]
require(len({(x % 7, y % 7) for x, y in U}) == 8)
for (x, y), (a, b) in zip(U, U[1:]+U[:1]):
    require((x*x + y*y) % 7 == 1 and (2*x - 2*y - a) % 7 == (2*x + 2*y - b) % 7 == 0)


def dot(a, b):
    return sum(u*v for u, v in zip(a, b))


def weights():
    """Read off all seven-adic residue classes of the three norm ratios."""
    result = {}
    for tail in product(range(1, 7), repeat=3):
        v = (1,) + tail
        fields = tuple(prod(pow(x, e, 7) for x, e in zip(v, row)) % 7 for row in A)
        result.setdefault((tuple(pow(x, 3, 7) for x in v), fields), []).append(v)
    return result


def nonzero_rank_seven(rows):
    a = [list(v) for v in rows]
    for j in range(7):
        idx = next((i for i in range(j, len(a)) if a[i][j] % 7), None)
        if idx is None:
            return False
        a[j], a[idx] = a[idx], a[j]
        for i in range(j+1, len(a)):
            t = a[i][j] * pow(a[j][j], -1, 7)
            a[i] = [(x-t*y) % 7 for x, y in zip(a[i], a[j])]
    return True


def value_derivative(z, ell):
    # Value and angular derivative of f_ell. All operations are modulo 7.
    x, y = z
    return ((4*(1-x), 4*y), (1-y, -x), (4*(1+x), -4*y), (1+y, x))[ell]


def sieve():
    norm_table = weights()
    cases = list(possible_switches())
    residues = 0
    surviving = set()
    for v in product(range(8), repeat=4):
        # beta_i = (2+2i)^v_i, so beta_i^4 is the character of B_i.
        chi = tuple(pow(-1, (x-v[0]) % 2, 7) for x in v)
        phases = [U[(2*dot(v, col)) % 8] for col in zip(*M)]
        args = [U[dot(v, d) % 8] for _, _, _, d, _ in PAIRS]
        for signs, sizes, ell in cases:
            a, b, c, d = [s*z[1] for s, z in zip(signs, phases)]
            if (a+b-c) % 7 or (a-b-d) % 7:
                continue
            fd = [value_derivative(z, l) for z, l in zip(args, ell)]
            values = tuple(f * pow(k*k, -1, 7) % 7 for (f, df), k in zip(fd, sizes))
            for ratios in norm_table.get((chi, values), ()):
                residues += 1
                surviving.add((signs, sizes, ell))
                # These lifts are actual characteristic-zero solutions of the
                # auxiliary system, as can be checked using only fourth roots.
                require(ratios == (1,)*4 and sizes == (1,)*8)
                require(all(x % 2 == 0 for x in v))
                require(all(y == 0 for x, y in phases))
                require(all(y == 0 and (l != 2 or x == 1)
                            for (x, y), l in zip(args, ell)))
                require(all(l != 0 for l in ell))
                # The last signs impose f_l = 1 exactly. Differentiate in
                # the four circle parameters and three logarithmic ratios.
                jac = []
                for (f, df), row, pair in zip(fd, A, PAIRS):
                    jac.append([df*x for x in pair[3]] + [-f*x for x in row[1:]])
                for lam in ((1,1,-1,0), (1,-1,0,-1)):
                    w = [t*s*z[0] for t, s, z in zip(lam, signs, phases)]
                    jac.append([2*dot(w, row) for row in M] + [0]*3)
                require(nonzero_rank_seven(jac))
    return len(cases), len(surviving), residues


if __name__ == "__main__":
    for n in range(2, 5):
        histogram = Counter()
        remainder = []
        for m in matrices(n):
            steps = exclude(m)
            if steps:
                histogram[steps] += 1
            else:
                remainder.append(m)
        require(remainder == ([FIRST, M] if n == 4 else []))
        print(n, "primes, exclusions by length", sorted(histogram.items()),
              "remaining", len(remainder))
    print("Choices, surviving choices, nonsingular torsion residues", sieve())
