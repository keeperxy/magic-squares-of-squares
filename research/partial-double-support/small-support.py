"""Local certificate for a shared side, Python 3.9+ standard library."""

from functools import lru_cache
from math import gcd, isqrt, lcm

BOUND = 20_000
PRIMES = (41, 29, 59, 19, 31, 11, 5, 7, 17, 179, 73, 107, 53)


def ratios():
    """Primitive norm-one numerators, keeping the positive second coordinate."""
    for r in range(1, isqrt(6 * BOUND) + 1, 2):
        for s in range(1, isqrt((6 * BOUND - r*r) // 2) + 1):
            M = abs(r*r - 2*s*s)
            a = r*r + 2*s*s
            if 1 < M <= BOUND and a < 6*M and gcd(r, s) == 1:
                yield a, 2*r*s, M


def models():
    largest = [0] * (BOUND + 1)
    for p in range(2, BOUND + 1):
        if not largest[p]:
            for j in range(p, BOUND + 1, p):
                largest[j] = p
    gen = {p: (a, b, p) for a, b, p in ratios() if largest[p] == p}
    for a, b, M in ratios():
        p, rest = largest[M], M
        while rest % p == 0:
            rest //= p
        if rest == 1:
            continue
        q = largest[rest]
        while rest % q == 0:
            rest //= q
        if rest != 1:
            continue
        # In the first case either primitive line can be the matching one.
        for delta in (0, 1):
            for eps in (1, -1):
                yield (a, b, M), gen[p], gen[q], delta, eps
        # In the mixed case eps = 0 signals that the side is line i.
        for alpha, beta in ((gen[p], gen[q]), (gen[q], gen[p])):
            yield (a, b, M), alpha, beta, 0, 0
            for y in (b, -b):
                if 0 < a + 2*y < 6*M:
                    yield (a, y, M), alpha, beta, 1, 0


def powers(P):
    """Cycle of norm-one pairs up to sign, as in research/pair-local."""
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
        self.index, self.squares = powers(P)
        self.d = len(self.squares)
        self.c = self.index[3 % P, 2 % P]
        self.m = self.d // gcd(self.d, self.c)
        self.twice_squares = {2*x*x % P for x in range(P)}

    def label(self, ratio):
        a, b, M = ratio
        inv = pow(M, -1, self.P)
        return self.index[a*inv % self.P, b*inv % self.P]

    @lru_cache(maxsize=None)
    def allowed(self, t, delta, eps):
        """For each I collect the allowed J from the three square conditions."""
        d, S, P = self.d, self.squares, self.P
        table = [set() for _ in range(d)]
        for i in range(d):
            for j in range(d):
                a = S[(i + j) % d]
                b = S[(j - i - delta*self.c) % d]
                w = S[((i if eps else 0) + j + t) % d]
                if (w + (eps or 1)*(a - b) - 1) % P:
                    continue
                diag = a if eps < 0 else b
                if (a+b) % P in self.twice_squares and (w+diag) % P in self.twice_squares:
                    table[i].add(j)
        return table

    def lift(self, data, H, N, rows):
        t, a, b, delta, eps = data
        c, d = self.c, self.d
        newH, newN = lcm(H, d), lcm(N, self.m)
        allowed = self.allowed(t, delta, eps)
        keep = []
        for k0, l0, i0, j0 in rows:
            for k in range(k0, newH, H):
                for i in range(i0, newN, N):
                    target = allowed[(a*k + c*i) % d]
                    if not target:
                        continue
                    for l in range(l0, newH, H):
                        for j in range(j0, newN, N):
                            if (b*l + c*j) % d in target:
                                keep.append((k, l, i, j))
        return newH, newN, keep

    @lru_cache(maxsize=3000)
    def first(self, data):
        return self.lift(data, 1, 1, [(0, 0, 0, 0)])


def verify():
    places = [Local(P) for P in PRIMES]
    counts = [0] * (len(places) + 1)
    for t, alpha, beta, delta, eps in models():
        counts[0] += 1
        H, N = 1, 1
        for r, place in enumerate(places, 1):
            if t[2] % place.P:
                data = (place.label(t), place.label(alpha), place.label(beta), delta, eps)
                if H == 1:
                    H, N, rows = place.first(data)
                else:
                    H, N, rows = place.lift(data, H, N, rows)
                if not rows:
                    break
            counts[r] += 1
        else:
            raise ArithmeticError(f"local conditions insufficient for {t, alpha, beta, delta, eps}")
    if counts[0] != 28_008 or counts[-1]:
        raise ArithmeticError("coverage")
    print("Initial count and counts after each place", counts)


if __name__ == "__main__":
    verify()
