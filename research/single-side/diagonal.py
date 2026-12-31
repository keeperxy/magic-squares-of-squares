"""Finite-field tables for the single diagonal. No integer grid search."""

from itertools import product
from math import gcd, isqrt


def require(ok):
    if not ok:
        raise ArithmeticError("incomplete character table")


class Field:
    def __init__(self, p):
        require(p > 2 and all(p % a for a in range(2, isqrt(p)+1)))
        self.p = p
        self.roots = {i*i % p: i for i in range(p)}
        self.s = self.roots[2]

    def chi(self, a):
        require(a % self.p)
        return 1 if a % self.p in self.roots else -1

    def midpoint(self, z):
        """Character of C/gcd for (A/C)^2 = z."""
        p, r, s = self.p, self.roots, self.s
        require((2-z) % p in r)
        a = r[z % p]
        return self.chi((s+1)*(s+a if (s+a) % p else s-a))

    def endpoint(self, z):
        """Character of A/gcd for (B/A)^2 = z, at p = 1 mod 8."""
        p, r, s = self.p, self.roots, self.s
        require(p % 8 == 1)
        return self.chi((s+1)*(r[z % p]+s*r[(1+z)*((p+1)//2) % p]))


def central(p):
    F = Field(p)
    D = {a: F.midpoint(1+a) for a in range(p)
         if (1+a) % p in F.roots and (1-a) % p in F.roots}
    signs = set()
    for a, b in product(D, repeat=2):
        c, d = (a+b) % p, (a-b) % p
        if c in D and d in D:
            signs.add(tuple(D[h] for h in (a, b, c, d)))
    require(signs == {(1, 1, 1, 1), (1, -1, -1, -1), (-1, 1, -1, -1)})
    print("central", p, "positive offsets", sorted(h for h in D if D[h] == 1),
          "negative offsets", sorted(h for h in D if D[h] == -1))


def corner(p):
    F = Field(p)
    D = {z: F.endpoint(z) for z in F.roots if (1+z) % p in F.roots}
    triples = {(a, b, c) for a, b, c in product(D, repeat=3)
               if (1+a-b-c) % p == 0
               and (a+b) % p in F.roots and (a+c) % p in F.roots}
    if p == 17:
        require(all(D[a] == D[b] for a, b, c in triples if D[b] == D[c]))
        require({row for row in triples if D[row[1]] == D[row[2]] == -1}
                == {(16, 0, 0)})
        require({(a, b, c) for a, b, c in triples if D[a] == D[c] == -D[b]}
                == {(0, 1, 0), (8, 1, 8), (16, 1, 16)})
    else:
        require({(a, b, c) for a, b, c in triples if D[a] == D[b] == D[c] == -1}
                == {(20, 31, 31)})
        require(F.chi(20) == F.midpoint(23) == 1)
        require({row for row in triples if D[row[1]] == D[row[2]] == -D[row[0]]}
                == {(39, 20, 20)})
        require(D[20] == D[4] == -1 and D[39] == D[1] == 1)
        require(F.midpoint(20) == F.midpoint(1) == 1)
        require(F.chi(F.roots[20]) == F.chi(F.roots[39]) == -1)
        choices = [(F.roots[z], -F.roots[z]) for z in (20, 39, 21*21 % p, 20)]
        for i, b, y, e in product(*choices):
            u, v = 2*y*e-i*b, i*e-b*y
            require(u*v % p in (2, p-2))
    print("corner", p, len(triples), "triples", sorted(D.items()))


def free(q, side):
    F = Field(q)
    R = F.roots
    for z in sorted(R):
        w = (1-z) % q
        if not z or not w or w not in R or (1+z) % q not in R or (1+w) % q not in R:
            continue
        signs = {1, -1}
        if q % 8 == 1:
            if F.chi(R[w]) != (1 if side else F.chi(R[z])):
                continue
            signs = {F.chi(R[z])}
        eta = F.midpoint(0)
        yield signs, F.midpoint(w)*eta, F.midpoint(z)*eta


def table(side, target):
    """For the side, target is eta(p)^(g+k) when the free exponent is odd."""
    def matches(x, y):
        if target is None:
            return True
        return (y == 1 and x == target) if side else x == y

    allowed = {}
    for q in range(7, 401):
        if q % 8 not in (1, 7) or any(q % a == 0 for a in range(2, isqrt(q)+1)):
            continue
        allowed[q] = set().union(*(S for S, x, y in free(q, side) if matches(x, y)))
    print("side" if side else "diagonal", "odd exponent required", target is not None,
          "target", target)
    for S in (set(), {1}, {-1}):
        print(sorted(S), [q for q in allowed if allowed[q] == S])
    print("possible for even g, q = 1 mod 8",
          [q for q in allowed if q % 8 == 1 and 1 in allowed[q]])


def small_even(p):
    G = p*p
    F = Field(p)
    require(pow(2, (p-1)//4, p) == p-1)
    for v in range(1, 3*G):
        u = isqrt(G*G+2*v*v)
        if u >= 4*G or u*u != G*G+2*v*v or gcd(u, v) != 1:
            continue
        # Every prime of Y is 1 mod 4. Test even the composite divisors.
        choices = [y for y in range(1, v+1, 4) if v % y == 0
                   and all(y % r for r in range(3, y+1, 4))]
        for y in choices:
            if F.chi(y) == -1:
                require((v, y) == (58, 29) and v//y == 2 and y % 8 == 5)
        print("even", G, u, v, "Y and character", [(y, F.chi(y)) for y in choices])


if __name__ == "__main__":
    for p in (7, 31, 47):
        central(p)
    for p in (17, 41):
        corner(p)
    for target in (None, 1):
        table(False, target)
    for target in (None, 1, -1):
        table(True, target)
    for p in (17, 41):
        small_even(p)
