"""Local certificate for a shared diagonal, Python 3.9+ standard library."""

from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm

BOUND = 1_000_000
PRIMES = (41, 29, 59, 19, 31, 11, 5, 7, 17, 179, 73, 107, 53, 269)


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
        if rest != 1 or p % 8 != 1 or q % 8 != 1:
            continue
        # Last flag selects w_t/w_i (True) or w_t/sigma (False).
        for delta in (0, 1):
            yield (a, b, M), gen[p], gen[q], delta, True
        for alpha, beta in ((gen[p], gen[q]), (gen[q], gen[p])):
            yield (a, b, M), alpha, beta, 0, False
            for y in (b, -b):
                if 0 < a + 2*y < 6*M:
                    yield (a, y, M), alpha, beta, 1, False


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
    def allowed(self, t, delta, matched):
        """For each i' collect the allowed j' from the three square conditions."""
        d, S, P = self.d, self.squares, self.P
        table = [set() for _ in range(d)]
        for i in range(d):
            for j in range(d):
                a = S[(i + j) % d]
                b = S[(j - i - delta*self.c) % d]
                w = S[((i if matched else 0) + j + t) % d]
                if (a+b-1-w) % P:
                    continue
                if (a+w) % P in self.twice_squares and (b+w) % P in self.twice_squares:
                    table[i].add(j)
        return table

    @lru_cache(maxsize=None)
    def projection(self, t, a, b, delta, matched):
        """Bit n marks the nth exponent tuple modulo five in lexicographic order."""
        if self.d % 5:
            raise ArithmeticError("cannot project this index cycle")
        table = self.allowed(t, delta, matched)
        pairs = {(i % 5, j % 5) for i, targets in enumerate(table) for j in targets}
        mask = 0
        for n, (k, l, i, j) in enumerate(product(range(5), repeat=4)):
            if ((a*k + self.c*i) % 5, (b*l + self.c*j) % 5) in pairs:
                mask |= 1 << n
        return mask

    def lift(self, data, H, N, rows):
        t, a, b, delta, matched = data
        c, d = self.c, self.d
        newH, newN = lcm(H, d), lcm(N, self.m)
        allowed = self.allowed(t, delta, matched)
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
    total = 0
    for t, alpha, beta, delta, matched in models():
        total += 1
        mask = (1 << 625) - 1
        for place in places[:5]:
            if t[2] % place.P:
                mask &= place.projection(place.label(t), place.label(alpha) % 5,
                                         place.label(beta) % 5, delta, matched)
                if not mask:
                    break
        if not mask:
            continue
        counts[0] += 1
        H, N = 1, 1
        for r, place in enumerate(places, 1):
            if t[2] % place.P:
                data = (place.label(t), place.label(alpha), place.label(beta), delta, matched)
                if H == 1:
                    H, N, rows = place.first(data)
                else:
                    H, N, rows = place.lift(data, H, N, rows)
                if not rows:
                    break
            counts[r] += 1
        else:
            raise ArithmeticError(f"local conditions insufficient for {t, alpha, beta, delta, matched}")
    if total != 180_998 or counts[0] != 37_710 or counts[-1]:
        raise ArithmeticError("coverage")
    print("Initial count", total)
    print("After projection and each successive place", counts)


if __name__ == "__main__":
    verify()
