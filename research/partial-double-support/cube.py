"""Check norm obstructions for an exact third share in a common gcd."""

from math import isqrt


def prime(n):
    return n >= 2 and all(n % d for d in range(2, isqrt(n) + 1))


def twice_divisible(n, diagonal):
    """Return two eligible bases whose squared product divides n, or None."""
    # The smaller prime is at most the fourth root.
    residues = (1,) if diagonal else (1, 7)
    for p in range(7, isqrt(isqrt(n)) + 1):
        if p % 8 not in residues or n % (p*p) or not prime(p):
            continue
        rest = n // (p*p)
        for q in range(p + 1, isqrt(rest) + 1):
            if q % 8 in residues and rest % (q*q) == 0 and prime(q):
                return p, q
    return None


def norms():
    for mult in (64, 512):
        for j in (-3, -2, -1, 1, 2, 3):
            yield False, mult*j, -1, 0
    for n in range(-1615, 3253):
        if n % 8 == 7:
            yield True, 128*n, 480, 3
    for n in range(-793, 794):
        if n % 8 == 0:
            yield True, 256*n, 1152, 3
    for n in range(-4, 5):
        yield True, 32*n, -1, 0


def check():
    trace = [2, 6]
    for _ in range(4):
        trace.append(6*trace[-1] - trace[-2])
    count = 0
    for t in trace[1::2]:
        for diagonal, a, b, c in norms():
            u, v = a-c, b+c*t
            n = abs(u*u + t*u*v + v*v)
            if n == 0:
                raise ArithmeticError(("zero norm", t, a, b, c))
            witness = twice_divisible(n, diagonal)
            if witness:
                raise ArithmeticError((t, a, b, c, n, witness))
            count += 1
    print("Norms checked:", count)


if __name__ == "__main__":
    check()
