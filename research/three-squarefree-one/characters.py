"""Certificate for characters.md. Python 3.10+ and PARI/GP on PATH."""

from ast import literal_eval
from collections import Counter
from functools import lru_cache
from math import gcd, isqrt, prod
from subprocess import run


BOUND = 100_000
DIAGONAL_LEFT = "diagonal left"
DIAGONAL_RIGHT = "diagonal right"
SIDE_RIGHT = "side right, negative norm"
AUXILIARY = (5, 7, 3, 17, 11, 13, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
             67, 71, 73, 79, 83, 89, 97, 101, 103, 107, 109, 113)


def sign4(n):
    return 1 if n % 4 == 1 else -1


def eta(n):
    return 1 if n % 16 in (1, 15) else -1


def two(n):
    return 1 if n % 8 in (1, 7) else -1


@lru_cache(maxsize=50_000)
def chi(n, p):
    t = pow(n, (p - 1) // 2, p)
    return -1 if t == p - 1 else t


def quartic(p):
    return 1 if pow(2, (p - 1) // 4, p) == 1 else -1


def factor_all(numbers):
    """Return prime divisors with multiplicities. Certify primes and products."""
    numbers = sorted(numbers)
    code = (
        'default(nbthreads,1);\n'
        'fac(n)={my(v=Vec(factor(n)[,1])); '
        'for(i=1,#v,if(!isprime(v[i]),error("nonprime"))); print(v)};\n'
    )
    code += "".join(f"fac({n})\n" for n in numbers)
    result = run(["gp", "-q", "-f"], input=code, text=True,
                 capture_output=True, check=True)
    if result.stderr:
        raise ArithmeticError(result.stderr)
    out = {}
    for n, line in zip(numbers, result.stdout.splitlines(), strict=True):
        factors = []
        for p in literal_eval(line):
            k = 0
            while n % p**(k + 1) == 0:
                k += 1
            factors.append((p, k))
        if prod(p**k for p, k in factors) != n:
            raise ArithmeticError(n)
        out[n] = factors
    return out


def quotients():
    """Return the type, shared gcd P, denominator G and numerator (u,v)."""
    for n in range(1, isqrt(5 * BOUND // 4) + 1):
        for m in range(1, isqrt(5 * BOUND // 2) + 1, 2):
            P = abs(m*m - 2*n*n)
            if P > BOUND or isqrt(P)**2 == P or gcd(m, n) != 1:
                continue
            a, b = m*m + 2*n*n, 2*m*n
            if a >= 4*P:
                continue
            yield DIAGONAL_LEFT, P, P, a, b
            u, v = a*a + 2*b*b, 2*a*b
            if u < 4*P*P:
                yield SIDE_RIGHT, P, P*P, u, v
            if u < 3*P*P:
                yield DIAGONAL_RIGHT, P, P*P, u, v
            for j in (-1, 1):
                r, t = a + 2*j*b, a + j*b
                if r > 0 and t > 0 and r*r + 2*t*t < 3*P*P:
                    yield DIAGONAL_RIGHT, P, P*P, r*r + 2*t*t, 2*r*t


def divisors(factors, accept):
    ds = [1]
    for p, k in factors:
        if accept(p):
            ds = [d*p**i for d in ds for i in range(k + 1)]
    return ds


def support(factors, z):
    return [p for p, k in factors if z % p == 0]


def repeated(factors, z):
    for p, k in factors:
        for i in range(1, k + 1):
            if z % p**i == 0:
                yield p


def line_gcds(kind, P, u, v, C, D, F):
    g, U = (P, 1) if kind == SIDE_RIGHT else (1, P)
    delta = prod(quartic(p)**k for p, k in F[U])
    bounds = (v, C, C, D, D) if kind == DIAGONAL_RIGHT else (u, v, C, v, D)
    fv, fx, fy, fm, fl = (F[n] for n in bounds)
    for V in divisors(fv, lambda p: p % 8 == 1 and chi(P, p) == 1):
        if prod(quartic(p) for p in repeated(fv, V)) != delta:
            continue
        if any(chi(V, p) != 1 for p, k in F[P]):
            continue
        diagonal = support(fv, V) + [p for p, k in F[U]]

        def central(factors, first):
            for z in divisors(factors, lambda p: p % 4 == 1):
                if any(chi(z, p) != (eta(p) if first else 1) for p, k in F[g]):
                    continue
                if delta == -1:
                    counts = Counter(repeated(factors, z))
                    if not any(p % 8 == 5 and k % 2 for p, k in counts.items()):
                        continue
                if all(chi(z, p) == quartic(p) for p in diagonal):
                    yield z

        def outer(factors):
            def eligible(p):
                return p % 8 in (1, 7) and chi(U, p) == chi(V, p)
            for z in divisors(factors, eligible):
                if all(chi(z, p) == 1 for p in diagonal):
                    yield z

        xs = list(central(fx, True))
        if not xs:
            continue
        ys = list(central(fy, False))
        if not ys:
            continue
        ms, ls = list(outer(fm)), list(outer(fl))
        for X in xs:
            mx = [M for M in ms if gcd(X, M) == 1 and eta(g*M) == two(X)
                  and all(chi(X, p) == eta(p)*chi(U, p) for p in support(fm, M))]
            if not mx:
                continue
            lx = [L for L in ls if all(chi(X, p) == chi(U, p) for p in support(fl, L))]
            for Y in ys:
                if gcd(X, Y) != 1:
                    continue
                mxy = [M for M in mx if all(chi(Y, p) == chi(U, p) for p in support(fm, M))]
                if not mxy:
                    continue
                for L in lx:
                    if eta(L) != two(Y):
                        continue
                    if any(chi(Y, p) != eta(p)*chi(U, p) for p in support(fl, L)):
                        continue
                    for M in mxy:
                        if gcd(M, L) == 1:
                            yield 1, g, U, V, X, Y, M, L


@lru_cache(maxsize=None)
def local_image(p, sides, a, b, sign):
    """Compute projective character vectors over F_p, up to global sign."""
    roots = [[] for _ in range(p)]
    for z in range(p):
        roots[z*z % p].append(z)

    def mid(x, z):
        return roots[(x*x + z*z) * ((p + 1) // 2) % p]

    def symbol(x, y, z):
        return chi((2*y + x + z) % p or (2*y - x - z) % p, p)

    image = set()

    def record(x, s, t, d, ys, yt, e):
        for rs in mid(s, d):
            for rt in mid(t, d):
                row = (symbol(x, ys, s), symbol(x, yt, t), symbol(x, e, d),
                       symbol(s, e, t), symbol(ys, e, rt), symbol(yt, e, rs),
                       symbol(s, rs, d), symbol(t, rt, d))
                image.add(row)
                image.add(tuple(-z for z in row))

    for x in (0, 1):
        for s in (range(p) if x else [1]):
            for ys in mid(x, s):
                z = sign * (a*s + 2*b*ys) % p
                y = (b*s + a*ys) % p
                if sides:
                    for d in roots[(s*s + z*z - x*x) % p]:
                        for e in mid(x, d):
                            record(x, s, z, d, ys, y, e)
                else:
                    for t in roots[(x*x + z*z - s*s) % p]:
                        for yt in mid(x, t):
                            record(x, s, t, z, ys, yt, y)
    return image


def obstruction(row, F):
    kind, P, G, u, v = row
    C, D = (u*u + G*G) // 2, abs(u*u - 2*G*G)
    options = list(line_gcds(kind, P, u, v, C, D, F))
    if not options:
        return 0
    for p in AUXILIARY:
        if P % p == 0:
            continue
        inv = pow(G, -1, p)
        image = local_image(p, kind == DIAGONAL_RIGHT, u*inv % p, v*inv % p, sign4(u*G))
        options = [g for g in options if tuple(chi(sign4(d)*d, p) for d in g) in image]
        if not options:
            return p
    raise ArithmeticError(("unresolved quotient", row, options[0]))


def main():
    rows = list(quotients())
    numbers = {1}
    for kind, P, G, u, v in rows:
        if u*u - 2*v*v != G*G or gcd(u, v) != 1:
            raise ArithmeticError((P, G, u, v))
        numbers.update((P, u, v, (u*u + G*G) // 2, abs(u*u - 2*G*G)))
    F = factor_all(numbers)
    for kind in (DIAGONAL_LEFT, DIAGONAL_RIGHT, SIDE_RIGHT):
        counts = Counter()
        for row in rows:
            if row[0] != kind:
                continue
            if kind != SIDE_RIGHT and any(p % 8 != 1 for p, k in F[row[1]]):
                continue
            counts[obstruction(row, F)] += 1
        print(kind, sum(counts.values()), dict(sorted(counts.items())), flush=True)


if __name__ == "__main__":
    main()
