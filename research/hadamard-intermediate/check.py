"""Hadamard intermediate rows. Proposed AI-generated proof, unrefereed."""
from collections import Counter, defaultdict
from fractions import Fraction
from functools import cache
from itertools import product
from math import gcd, prod
from pathlib import Path
import sys

from flint import fmpz_mat as Mat

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "three-near-full"))
from verify import coefficient, determinant, representative


def check(ok):
    if not ok:
        raise ArithmeticError("Failed certificate check")


def prescription(name):
    """A list of exponent vectors suffices for the one-unbounded-row stage."""
    rows = (HERE / name).read_text().splitlines()
    return [{tuple(map(int, row.split())): 1} for row in rows]


def projected(i, R, T):
    """Products of pair phases times 1 or a bilinear determinant."""
    a, b = 0, i + 1
    c, d = (j for j in range(4) if j not in (a, b))
    factors = {(b, d): 1, (b, c): -1, (a, d): -1 if i == 0 else 1,
               (a, c): -1 if i == 0 else -2}
    terms = []
    for z in range(2):
        for r in range(R + 1 - z):
            for j in range(-2*T, 2*T + 1):
                if (r + j) % 2 or (r == 0 and j <= 0):
                    continue
                v = tuple((j + r * (1 if u in (a, b) else -1)) // 2
                          for u in range(4))
                if not z:
                    terms.append({v: 1})
                    continue
                p = defaultdict(int)
                for (m, n), f in factors.items():
                    for g, h in product((-1, 1), repeat=2):
                        w = tuple(v[u] + g*(u == m) + h*(u == n) for u in range(4))
                        p[w] += -f if i == 2 and 1 in (m, n) else f
                terms.append(p)
    return terms


def use(terms):
    global powers, transform, costs
    powers = sorted({v for t in terms for v in t})
    check(all(len(v) == 4 and sum(v) % 2 == 0 for v in powers))
    transform = Mat([[t.get(v, 0) for t in terms] for v in powers])
    costs = [sum(map(abs, t.values())) for t in terms]
    table.cache_clear()
    evaluations.cache_clear()


@cache
def table(i, o, low, high, gain=1):
    """All coefficients possibly of weight <= gain, including infinite high."""
    r = o ^ (i + 1)
    params = []
    for j in range(4):
        if j in (r, o):
            continue
        A = Fraction(determinant(j, o), determinant(r, o))
        B = Fraction(determinant(r, j), determinant(r, o))
        beta, delta = 2*B/A, 4/A**2
        check(beta.denominator == delta.denominator == 1)
        params.append((j, A, int(beta), int(delta)))
    starts = []
    for col, v in enumerate(powers):
        for sign in (-1, 1):
            u = [sign*t for t in v]
            a = sum(u)//2 - u[r] - u[o]
            b = a + u[o]
            c = sign * Fraction(2)**(a+b)
            factors = []
            for j, A, beta, delta in params:
                c *= (-A)**(-u[j])
                factors.append((beta, delta, -u[j]))
            starts.append((col, a, b, c, *factors))
    # Clear both linear denominators for each fixed negative X degree.
    bounds = {}
    if high is None:
        for x in range(min(t[1] for t in starts), 0):
            active = [t for t in starts if t[1] <= x]
            D = sum(max(0, max(2*(x-t[1])-t[j][2] for t in active)) for j in (4, 5))
            bounds[x] = D + max(t[2]+t[4][2]+t[5][2] for t in active)
    rows = defaultdict(lambda: [0]*len(powers))
    for col, a, b, c, left, right in starts:
        x = a
        while True:
            if x < 0 and high is None:
                top = bounds[x]
            else:
                top = gain - (2*(high if x < 0 else low)-1)*x
            if x >= 0 and top < b:
                break
            for y in range(b, top+1):
                z = coefficient(left, right, x-a, y-b)
                if z:
                    rows[x, y][col] += c*z
            x += 1
    integers = []
    for row in rows.values():
        scale = max(c.denominator for c in row)
        check(scale & (scale-1) == 0)
        integers.append([int(c*scale) for c in row])
    result = (Mat(integers)*transform).tolist()
    return {k: row for k, row in zip(rows, result) if any(row)}


def mul(a, b, q):
    return ((a[0]*b[0]-a[1]*b[1]) % q, (a[0]*b[1]+a[1]*b[0]) % q)


@cache
def root(d, h):
    a = 1 - 64*d*d
    y = 1
    for j in range(3, h+1):
        if (y*y-a) >> j & 1:
            y += 1 << (j-1)
    check((y*y-a) % (2 << h) == 0 and y % 4 == 1)
    return y


@cache
def evaluations(signs, h):
    q = 1 << h
    L = max(max(map(abs, v)) for v in powers)
    result = []
    for x in range(h//2+1):
        for y in range(h//2+1-x):
            if x == y == 0:
                continue
            values = []
            for s, d in zip(signs, (x, y, x+y, x-y)):
                w = (s*root(d, h), 8*d)
                f = [(1, 0)]
                for _ in range(L):
                    f.append(mul(f[-1], w, q))
                values.append(f + [(a, -b) for a, b in f[:0:-1]])
            a, b, c, d = values
            result.append([mul(mul(a[i], b[j], q), mul(c[k], d[l], q), q)[1]
                           for i, j, k, l in powers])
    return Mat(result)*transform


def triangular(M, modulus):
    """Row elimination with the rows modulus*I implicit, for witness discovery."""
    n = M.ncols()
    rows = [[int(a) % modulus for a in r] for r in M.tolist()]
    H = []
    for j in range(n):
        d = modulus
        v = [0]*(n-j-1)
        for r in rows:
            if r[0] % d == 0:
                continue
            g = gcd(d, r[0])
            b = pow(r[0]//g, -1, d//g)
            a = (g-b*r[0])//d
            v = [(a*x+b*y) % modulus for x, y in zip(v, r[1:])]
            d = g
            if d == 1:
                break
        H.append([0]*j+[d]+v)
        rest = []
        for r in rows + [[modulus]+[0]*len(v)]:
            k = r[0]//d
            tail = [(x-k*y) % modulus for x, y in zip(r[1:], v)] if k else r[1:]
            if any(tail):
                rest.append(tail)
        rows = rest
    for j in reversed(range(n)):
        for k in range(j+1, n):
            t = H[j][k]//H[k][k]
            if t:
                for l in range(k, n):
                    H[j][l] -= t*H[k][l]
    return Mat(H)


def shorten(Z, heavy):
    rows = [[int(a) for a in row] for row in Z.tolist()]
    if not heavy:
        return Mat(rows).lll()
    weights = [1 if x == 1 else 8 for x in costs]
    scaled = Mat([[x*y for x, y in zip(row, weights)] for row in rows])
    return Mat([[x//y for x, y in zip(row, weights)]
                for row in scaled.lll(delta=0.97).tolist()])


def reduced(A, heavy):
    X, d = A.nullspace()
    if not d:
        return None
    K = Mat([r[:d] for r in X.tolist()])
    if heavy and d >= 45:
        # The free coordinates in FLINT's output give a scalar identity block.
        q = max(abs(int(next(x for x in r if x))) for r in K.tolist()
                if sum(bool(x) for x in r) == 1)
        H = triangular(K, q)
    else:
        H = Mat(K.hnf().tolist()[:d])
    return shorten((K*H.inv()).transpose(), heavy)


def restrict(R, E, h, heavy):
    d = R.nrows()
    if heavy:
        K = triangular(E*R.transpose(), 1 << h).transpose()
    else:
        rows = [[int(a) % (1 << h) for a in r] for r in (E*R.transpose()).tolist()]
        rows += [[int(i == j) << h for j in range(d)] for i in range(d)]
        K = Mat(Mat(rows).hnf().tolist()[:d]).transpose()
    return shorten((K.inv()*(1 << h))*R, heavy)


def verify_rows(A, b, R, bound, E=None, h=3):
    passed = []
    g = 0
    for r in R.tolist():
        if sum(abs(x)*y for x, y in zip(r, costs)) >= bound << (h-3):
            continue
        z = sum(x*y for x, y in zip(r, b))
        if not z or gcd(g, int(z)) == g:
            continue
        passed.append(r)
        g = gcd(g, int(z))
        for p in (2, 3):
            while g % p == 0:
                g //= p
        if g == 1:
            V = Mat(passed).transpose()
            check((A*V).is_zero())
            if E is not None:
                check(all(z % (1 << h) == 0 for z in E*V))
            return len(passed)
    return 0


STATS = Counter()


def attempt(s, target, limits, h=0, heavy=False):
    # A bare integer L denotes the OPEN interval (L,L+1).
    edges = sum(i >= 2 for i in s)
    floors = [(5, 13, 17), (5, 13, 17), (5, 17, 41), (17, 41, 73)][edges]
    opened = sum(type(lim) == int for lim in limits)
    bound = 24*(prod(floors)*prod(floors[:opened]))**2
    A = []
    b = None
    for i, (o, lim) in enumerate(zip(s, limits)):
        wide = type(lim) == int
        l, u = (lim, lim+1) if wide else lim
        L, U = (1, 6) if u is not None else (4, None)
        check(L <= l and (U is None or u <= U))
        for (x, y), row in table(i, o, L, U).items():
            if x < 0 and u is None:
                A.append(row)
                continue
            wt = (2*(l if x >= 0 else u)-1)*x + y
            kill = wt < 0 or (x, y) == (0, 0) if wide else wt < 1
            if i == target:
                check(not wide)
                if (x, y) == (0, 1):
                    b = row
                # Both finite and infinite target intervals are left open.
                elif wt <= 1 and (x <= 0 or wt < 1):
                    kill = True
            if kill:
                A.append(row)
    if b is None:
        return False
    A = Mat(A)
    R = reduced(A, heavy)
    if R is None:
        return False
    n = verify_rows(A, b, R, bound)
    if n:
        STATS['direct'] += 1
        STATS['expressions'] += n
        return True
    if not h:
        return False
    n = 0
    for t in product((-1, 1), repeat=3):
        E = evaluations((1, *t), h)
        m = verify_rows(A, b, restrict(R, E, h, heavy), bound, E, h)
        if not m:
            return False
        n += m
    STATS['interpolated'] += 1
    STATS['expressions'] += n
    return True


PATTERNS = sorted({representative(s) for s in product(range(4), repeat=3)})
check(len(PATTERNS) == 20)


def one_large():
    for source, target in [('finite.txt', (3, 6)), ('basis.txt', (6, None))]:
        use(prescription(source))
        missing = []
        for i, s in product(range(3), PATTERNS):
            for a, b in product([1, (2, 3), (3, 4)], repeat=2):
                limits = [a, b]
                limits.insert(i, target)
                if not attempt(s, i, limits):
                    missing.append((s, i, limits))
        if source != 'basis.txt':
            use(prescription('basis.txt'))
        for s, i, limits in missing:
            if attempt(s, i, limits, 20):
                continue
            j = limits.index((3, 4))
            for piece in [(3, 3), 3, (4, 4)]:
                limits[j] = piece
                check(attempt(s, i, limits, 20))
        print("One large slope", target, dict(STATS), flush=True)


def two_large():
    for i in range(3):
        use(projected(i, 4, 10))
        missing = []
        for s in PATTERNS:
            for t in [1, (2, 2)]:
                limits = [(4, None)]*3
                limits[i] = t
                if not attempt(s, (i+1) % 3, limits):
                    missing.append((s, limits))
        if missing:
            use(projected(i, 5, 11))
            for s, limits in missing:
                check(attempt(s, (i+1) % 3, limits, 24))
        print("Two large slopes, remaining partition", i, dict(STATS), flush=True)


def through_three():
    for i in range(3):
        if i == 0:
            stages = [(6, 16, 48, [s for s in PATTERNS if s[0] >= 2]),
                      (4, 12, 16, [s for s in PATTERNS if s[0] < 2])]
        else:
            stages = [(5, 15, 34, PATTERNS)]
        for R, T, h, patterns in stages:
            use(projected(i, R, T))
            for s in patterns:
                for t in [(3, 3), 2]:
                    limits = [(4, None)]*3
                    limits[i] = t
                    check(attempt(s, (i+1) % 3, limits, h, heavy=True))
        print("Through three, remaining partition", i, dict(STATS), flush=True)


if __name__ == "__main__":
    one_large()
    two_large()
    through_three()
    print("Verified the three Hadamard slope exclusions.")
