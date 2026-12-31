"""Local obstruction for the two partial sides. Python 3.9+, standard library."""

from functools import lru_cache
from math import gcd, isqrt, lcm

BOUND = 200_000
PRIMES = (41, 29, 59, 19, 31, 11, 5, 7, 17, 179, 73, 107, 53)


def require(condition, message):
    if not condition:
        raise ArithmeticError(message)


def ratios():
    """Primitive norm-one ratios up to simultaneous inversion."""
    for r in range(1, isqrt(3 * BOUND) + 1, 2):
        for s in range(1, isqrt((3 * BOUND - r * r) // 2) + 1):
            M = abs(r * r - 2 * s * s)
            u = r * r + 2 * s * s
            if 1 < M <= BOUND and u < 3 * M and gcd(r, s) == 1:
                yield u, -2 * r * s, M


def models():
    """Factor M and orient a norm-one generator for each of its primes."""
    largest = [0] * (BOUND + 1)
    for p in range(2, BOUND + 1):
        if not largest[p]:
            for j in range(p, BOUND + 1, p):
                largest[j] = p
    generators = {p: (a, b) for a, b, p in ratios() if largest[p] == p}

    def orient(p, u, v):
        a, b = generators[p]
        if (u * a - 2 * v * b) % p:
            b = -b
        require(a * a - 2 * b * b == p * p and gcd(a, b) == 1, "generator")
        require((u * a - 2 * v * b) % p == (v * a - u * b) % p == 0, "orientation")
        return a, b, p

    for u, v, M in ratios():
        p, g, rest = largest[M], 0, M
        while rest % p == 0:
            g += 1
            rest //= p
        if rest == 1:
            continue
        q = largest[rest]
        while rest % q == 0:
            rest //= q
        if rest == 1:
            require(u*u - 2*v*v == M*M and gcd(u, v) == 1, "primitive numerator")
            yield (u, v, M), orient(p, u, v), orient(q, u, v), g


def powers(P):
    """A full cycle of norm-one pairs modulo simultaneous sign."""
    group = {(a, b) for a in range(P) for b in range(P) if (a*a - 2*b*b) % P == 1}
    for a, b in sorted(group):
        x, y = 1, 0
        index, squares = {}, []
        while (x, y) not in index:
            index[x, y] = index[-x % P, -y % P] = len(squares)
            squares.append((x + 2*y)**2 % P)
            x, y = (a*x + 2*b*y) % P, (a*y + b*x) % P
        if index.keys() == group:
            return index, squares
    raise ArithmeticError("no cycle")


class Local:
    def __init__(self, P):
        self.P = P
        self.index, squares = powers(P)
        self.h = h = len(squares)
        self.c = self.index[3 % P, 2 % P]
        self.m = h // gcd(h, self.c)
        # For indices of t and w1/lambda, list possible indices of w3/lambda.
        by_value = [set() for _ in range(P)]
        for j, value in enumerate(squares):
            by_value[value].add(j)
        self.allowed = [[by_value[(squares[z] + squares[(z+t) % h] - 1) % P]
                         for z in range(h)] for t in range(h)]

    def label(self, ratio):
        x, y, d = ratio
        inv = pow(d, -1, self.P)
        return self.index[x * inv % self.P, y * inv % self.P]

    def lift(self, data, H, N, rows):
        t, a, b, g = data
        c, h = self.c, self.h
        newH, newN = lcm(H, h), lcm(N, self.m)
        ok, keep = self.allowed[t], []
        for k0, l0, i0, j0 in rows:
            for k in range(k0, newH, H):
                for l in range(l0, newH, H):
                    x = a*(k-g) - b*l
                    y = a*k + b*l
                    for i in range(i0, newN, N):
                        target = ok[(x + c*i) % h]
                        if target:
                            for j in range(j0, newN, N):
                                if (y + c*j) % h in target:
                                    keep.append((k, l, i, j))
        return newH, newN, keep

    @lru_cache(maxsize=3000)
    def first(self, data):
        return self.lift(data, 1, 1, [(0, 0, 0, 0)])


def verify():
    places = [Local(P) for P in PRIMES]
    counts = [0] * (len(places) + 1)
    for t, alpha, beta, g in models():
        counts[0] += 1
        H, N = 1, 1
        for r, place in enumerate(places, 1):
            if t[2] % place.P:
                data = (place.label(t), place.label(alpha), place.label(beta), g)
                if H == 1:
                    H, N, rows = place.first(data)
                else:
                    H, N, rows = place.lift(data, H, N, rows)
                if not rows:
                    break
            counts[r] += 1
        else:
            raise ArithmeticError(f"local conditions insufficient for {t}")
    require(counts[0] == 25_528 and counts[-1] == 0, "coverage")
    print("Initial count and counts after each place", counts)


if __name__ == "__main__":
    verify()
