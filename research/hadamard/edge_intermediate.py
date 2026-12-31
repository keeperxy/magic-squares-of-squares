"""An all-height signed interval for an intermediate Gaussian edge."""
from collections import defaultdict
from functools import lru_cache
from itertools import product
import json
from math import isqrt
from pathlib import Path

from split_y_13 import HALF, ring

# Valuations use the two parameters X,t.  The entries are the
# powers to multiply each function by before expanding at the origin.
SHIFTS = (
    ((0, 0), (2, 0), (3, 2), (1, 0), (3, 3), (3, 4), (3, 5)),
    ((0, 0), (2, 4), (0, 1), (2, 5), (3, 3), (3, 4), (3, 5)),
)


def terms(coeff):
    for (i, j, m), c in coeff.items():
        yield i, j, m, c, 0
        yield -i, -j, m, c, 1


def check_origin(coeff, b, a, order):
    # X=z^b q, t=z^a.  An extra Laurent variable q keeps all
    # monomials of equal weight separate.
    blocks = []
    for i, j, m, c, k in terms(coeff):
        x, y = SHIFTS[k][m]
        n = b*(i-x)+a*(j-y)
        if n < order:
            blocks.append((n, i-x, m, c, k))
    cap = order-1-min(n for n, *_ in blocks)
    mon, _ = ring(cap)
    d, h = mon(2*b, 2), mon(2*a)
    y = -2*(1+HALF**2*d**2*(1+6*h**2+h**4+4*d**2*h**4))**HALF
    s = (d**3*h**2*(1+h)+HALF*((h-1)*y+d*(h**3-h**2+5*h-1)))**HALF
    sb = (h+1+HALF*(d*y*(1-h)+d**2*(1-h+5*h**2-h**3)))**HALF
    q = (y-d*(1-h)**2)*(1+d**2*h)**(-1)
    v, vb = s*q, sb*q
    real = [s*sb, v*sb, v*vb]
    basis = [[mon(), y, s, v, *real], [mon(), y, sb, vb, *real]]
    value = defaultdict(int)
    for n, i, m, c, k in blocks:
        for (u, w, _), v in basis[k][m].items():
            if n+u < order:
                value[n+u, i+w] += c*v
    assert not any(value.values())


@lru_cache(None)
def pole_basis(cap):
    # z=t, U=Xt^2.  Keep Y by its monic equation.
    mon, rel = ring(cap)
    z, u, ui, y = mon(1), mon(0, 1), mon(0, -1), mon(0, 0, 1)
    h = z**2
    rel.update(1+4*u**4+6*h**2+h**4+4*ui**4*z**8)
    s = (1+h+HALF*ui**4*z**4*((h-1)*y+h**3-h**2+5*h-1))**HALF
    tau = (y-(1-h)**2)*(1+ui**4*z**6)**(-1)
    v = tau*s
    real = [s, v*z*ui**2, v*tau*z**2*ui**4]
    return [[mon(), y, s, v, *real],
            [mon(), y, mon(), tau*z**2*ui**4, *real]]


def check_pole(coeff, depth=30):
    # Separate the coefficient of conjugate(S) with pole order at most 5.
    basis = pole_basis(depth)
    value = defaultdict(int)
    for i, j, m, c, k in terms(coeff):
        block = int(m >= 4 or (k and m in (2, 3)))
        start = j-2*i-4*(k and m == 1)
        assert 5*block-start <= depth+1
        for (n, w, h), v in basis[k][m].items():
            if start+n < 5*block:
                value[block, start+n, i+w, h] += c*v
    assert not any(value.values())


def verify(rows, checks):
    coeff = {}
    for i, j, m, values in rows:
        assert all(type(v) is int for v in (i, j, m, *values))
        assert 0 <= m <= 6
        for offset, c in enumerate(values):
            if c:
                key = (i, j+offset, m)
                assert key not in coeff
                coeff[key] = c
    assert sum(c for (_, _, m), c in coeff.items() if not m) % 2 == 1
    assert sum(c for (i, _, m), c in coeff.items() if not m and i % 2 == 0) % 2 == 1
    check_pole(coeff)
    for b, a, order in checks:
        check_origin(coeff, b, a, order)
    weights = (1, 4, 4, 7, 16, 28, 49)
    bound = sum(abs(c)*weights[m] for (_, _, m), c in coeff.items())
    print(len(coeff), bound, flush=True)
    return bound


def edge_primes():
    tests = (7, 17, 31, 47)
    # A full row at 17 would give t and 1+t fourth powers, 1-t square.
    fourths = {s**4 % 17 for s in range(1, 17)}
    squares = {s*s % 17 for s in range(1, 17)}
    assert not any((1+t) % 17 in fourths and (1-t) % 17 in squares
                   for t in fourths)

    for q in tests:
        group = {(x, y) for x in range(q) for y in range(q)
                 if (x*x+y*y) % q == 1}

        def square_set(values):
            return {((x*x-y*y) % q, 2*x*y % q) for x, y in values}

        sq = square_set(group)
        fourth = square_set(sq)
        for part in (fourth, sq-fourth):
            same = {y for _, y in part}
            other = {y for _, y in sq-part}
            assert not any((a+b) % q in same and (a-b) % q in other
                           for a in same for b in same)

    for p in range(17, 2857, 8):
        if any(p % d == 0 for d in range(3, isqrt(p)+1, 2)):
            continue
        if pow(2, (p-1)//4, p) == 1:
            assert p >= 73
            assert p % 3 != 1 or any(pow(p, (q-1)//2, q) != 1 for q in tests)


def check_vertical(rows):
    coeff = {(i, j+n, m): c for i, j, m, values in rows
             for n, c in enumerate(values) if c}
    shifted = [(i-SHIFTS[k][m][0], j-SHIFTS[k][m][1], m, k, c)
               for i, j, m, c, k in terms(coeff)]
    depth = max(-i for i, *_ in shifted)
    if depth <= 0:
        return
    mon, _ = ring(depth-1)
    h = mon(0, 2)
    r = 1-h**2
    # X=z*r, d=X^2. The squares are normalized by 1-h, 1+h.
    d = mon(2)*r**2
    y = -2*(1+HALF**2*d**2*(1+6*h**2+h**4+4*d**2*h**4))**HALF
    s2 = -HALF*y+mon(2)*r*(1+h)*(
        d**2*h**2*(1+h)+HALF*(h**3-h**2+5*h-1))
    sb2 = 1+HALF*mon(2)*r*(1-h)*(y*(1-h)+d*(1-h+5*h**2-h**3))
    s, sb = s2**HALF, sb2**HALF
    q = (y-d*(1-h)**2)*(1+d**2*h)**(-1)
    v, vb = s*q, sb*q
    real = [s*sb, v*sb, v*vb]
    roots = [[mon(), y, s, v, *real], [mon(), y, sb, vb, *real]]
    powers = [r**n for n in range(depth)]
    blocks = [[mon(c=0) for _ in range(7)] for _ in range(2)]
    for i, j, m, k, c in shifted:
        if i < 0:
            blocks[k][m] += mon(depth+i, j, c=c)*powers[depth+i]
    sums = [mon(c=0) for _ in range(4)]
    for k in range(2):
        for m in range(7):
            kind = 0 if m < 2 else 1+k if m < 4 else 3
            sums[kind] += blocks[k][m]*roots[k][m]
    assert not any(sums)


def candidates(limit, odd_gap):
    tests = (7, 17, 31, 47)
    for p in range(73, limit+1, 8):
        if pow(2, (p-1)//4, p) != 1:
            continue
        if odd_gap and (p % 3 != 1 or any(pow(p, (q-1)//2, q) != 1 for q in tests)):
            continue
        if any(p % d == 0 for d in range(3, isqrt(p)+1, 2)):
            continue
        coords = [(a, isqrt(p-a*a)) for a in range(1, isqrt(p)+1, 2)
                  if isqrt(p-a*a)**2 == p-a*a]
        assert len(coords) == 1
        yield p, *coords[0]


@lru_cache(None)
def tables(q):
    assert q % 4 == 3 and all(q % d for d in range(2, isqrt(q)+1))

    class Gaussian(tuple):
        def __new__(cls, a, b=0):
            return tuple.__new__(cls, (a % q, b % q))

        def __neg__(self):
            return Gaussian(-self[0], -self[1])

        def __add__(self, other):
            a, b = self
            if type(other) is int:
                return Gaussian(a+other, b)
            return Gaussian(a+other[0], b+other[1])

        __radd__ = __add__

        def __sub__(self, other):
            return self + (-other)

        def __rsub__(self, other):
            return -self + other

        def __mul__(self, other):
            a, b = self
            if type(other) is int:
                return Gaussian(a*other, b*other)
            c, d = other
            return Gaussian(a*c-b*d, a*d+b*c)

        __rmul__ = __mul__

        def __pow__(self, n):
            if n < 0:
                assert self*self.bar() == (1, 0)
                return self.bar()**(-n)
            if n == 0:
                return Gaussian(1)
            if n == 1:
                return self
            a = self**(n//2)
            return a*a if n % 2 == 0 else a*a*self

        def bar(self):
            return Gaussian(self[0], -self[1])

    real_roots = defaultdict(list)
    for x in range(q):
        real_roots[x*x % q].append(x)
    half = pow(2, -1, q)

    def roots(c):
        # If (x+iy)^2=c then n=x^2+y^2 has n^2=c*bar(c).
        for n in real_roots.get((c*c.bar())[0], ()):
            for x in real_roots.get((n+c[0])*half % q, ()):
                for y in real_roots.get((n-c[0])*half % q, ()):
                    if 2*x*y % q == c[1]:
                        yield Gaussian(x, y)

    squares = {Gaussian(x, y)**2 for x in range(q)
               for y in real_roots.get((1-x*x) % q, ())}
    assert len(squares) == (q+1)//2
    return Gaussian, roots, squares


def possible(q, u, shift, rows):
    G, roots, squares = tables(q)
    delta = u**4
    coeff = [defaultdict(lambda: G(0)) for _ in range(7)]
    for i, j, m, values in rows:
        unit = u**i
        for n, c in enumerate(values):
            if c:
                coeff[m][j+n-2*i] += c*unit

    result = set()
    for z in squares:
        t = shift*z
        h = t**2
        y2 = 1+4*delta+6*h**2+h**4*(1+4*delta.bar())
        values = None
        for y in roots(y2):
            if y.bar()*h**2 != y:
                continue
            s2 = 1+h+pow(2, -1, q)*delta.bar()*h**2*(
                (h-1)*y+h**3-h**2+5*h-1)
            v2 = 4*delta*(1+h)-2*h**3+10*h**2-2*h+2+2*(h-1)*y
            for s, v in product(roots(s2), roots(v2)):
                if v*(1+h**3*delta.bar()) != s*(y-(1-h)**2):
                    continue
                mixed = v*s.bar()*t*(u**(-2))
                if mixed[1]:
                    continue
                if values is None:
                    powers = {i: t**i for row in coeff for i in row}
                    values = [sum((c*powers[i] for i, c in row.items()), G(0))
                              for row in coeff]
                basis = (G(1), y, s, v, s*s.bar(), mixed, v*v.bar())
                result.add(sum((x*v)[0] for x, v in zip(values, basis)) % q)
    return result


def residual(rows, bound, a, b, order):
    # (B,A)=(b,a), so (k,m)=((a+b)/2,(a-b)/2).
    assert (a-b) % 2 == 0 and order in (4, 8, 12)
    low = isqrt(isqrt(bound))
    if order == 8:
        low = isqrt(low)
    elif order == 12:
        low = 1
        while (low+1)**order <= bound:
            low += 1
    assert low**order <= bound < (low+1)**order
    tested = []
    cache = {}
    last = max_count = 0
    for p, x, y in candidates(low, b % 2):
        tested.append(p)
        g = p**order
        cap = bound//g
        max_count = max(max_count, cap)
        for mu in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            # Bit i represents J=first+2*i, from the least signed odd value.
            first = -cap+1-cap%2
            count = 1-first
            survivors = (1 << count)-1
            for q in range(3, 332, 4):
                if any(q % z == 0 for z in range(3, isqrt(q)+1, 2)):
                    continue
                G, _, squares = tables(q)
                lam = G(x*x-y*y, 2*x*y)*pow(p, -1, q)
                u, shift = G(*mu)*lam**(2*a+b), lam**a
                key = q, u, shift in squares
                if key not in cache:
                    cache[key] = possible(q, u, shift, rows)
                good = cache[key]
                if len(good) == q:
                    continue
                # Eight copies of the q-bit mask fit in exactly q bytes.
                mask = sum(1 << i for i in range(q) if g*(first+2*i) % q in good)
                block = sum(mask << (q*i) for i in range(8)).to_bytes(q, "little")
                copies = (count+8*q-1)//(8*q)
                survivors &= int.from_bytes(block*copies, "little")
                if not survivors:
                    break
            assert survivors == 0
            last = max(last, q)
    print(b, a, order, low, len(tested), max_count, last, flush=True)


CHECKS = {
    "A": ((3, 1, 5),),
    "B": ((3, 1, 0), (2, 1, 6), (5, 3, 9)),
    "C": ((5, 3, 5), (3, 2, 5), (4, 3, 3)),
    "D": ((4, 3, 2), (1, 1, 3)),
    "E": ((1, 1, 0), (2, 3, 6)),
    "F": ((2, 3, 5), (1, 2, 6), (3, 7, 8)),
    "G": ((1, 3, 5), (3, 7, 5)),
    "N4": ((3, 1, 1), (4, 1, 5), (9, 2, 5)),
    "N5": ((9, 2, 7), (5, 1, 6)),
    "P4": ((1, 3, 3), (1, 4, 6), (2, 9, 5)),
    "P5": ((2, 9, 6), (1, 5, 4)),
    "P6": ((1, 5, 2), (1, 6, 4)),
    "P7": ((1, 6, 2), (1, 7, 4)),
    "P8": ((1, 7, 2), (1, 8, 4)),
    "P9": ((1, 8, 2), (1, 9, 4)),
    "P10": ((1, 9, 2), (1, 10, 4)),
}


def lower_bound(b, a, tests):
    best = 0
    for u, v, g in tests:
        if b*v == a*u:
            best = max(best, b*g//u)
    for (u, v, g), (r, s, h) in zip(tests, tests[1:]):
        det = u*s-v*r
        x, y = b*s-a*r, a*u-b*v
        if x*det >= 0 and y*det >= 0:
            best = max(best, (x*g+y*h)//det)
    return best


def main():
    edge_primes()
    data = json.loads(Path(__file__).with_suffix(".json").read_text())
    assert len(data) == len(CHECKS)
    rows = dict(zip(CHECKS, data))
    bounds = {name: verify(rows[name], tests) for name, tests in CHECKS.items()}
    check_vertical(rows["N5"])
    assert bounds["N5"] < min(73**12, 2857**6)
    assert max(bounds["B"], bounds["E"]) < 73**12
    assert max(bounds.values()) < 73**13
    assert all(5*g >= b+a for tests in CHECKS.values() for b, a, g in tests if g)
    remaining = set()
    for k in range(2, 33):
        for m in range(1-k, k):
            b, a = k-m, k+m
            if m == 0 or b >= 5*a or a > 10*b:
                continue
            base = 2857 if b % 2 else 73
            if any(base**lower_bound(b, a, tests) > bounds[name]
                   for name, tests in CHECKS.items()):
                continue
            remaining.add((b, a))
    assert remaining == {
        (1, 5), (1, 7), (1, 9), (2, 10), (2, 12), (2, 14), (2, 16),
        (2, 18), (2, 20), (4, 38),
    }
    for b, a in sorted(remaining):
        name = "P"+str((a+b-1)//b)
        g = lower_bound(b, a, CHECKS[name])
        residual(rows[name], bounds[name], a, b, g)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
