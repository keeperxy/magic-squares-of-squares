"""Finite fourth-power obstruction from two-prime.md. Python 3.8+."""

from math import gcd, isqrt


PRIMES = (5, 7, 11, 13, 17, 19, 23, 37, 41, 61, 73)
PERIOD = 720


def primes_dividing(d):
    for p in range(2, isqrt(d) + 1):
        if d % p == 0:
            yield p
            while d % p == 0:
                d //= p
    if d > 1:
        yield d


def locally_fourth(value, primes):
    return all(pow(value, (p - 1) // 4, p) == 1 for p in primes)


def candidates():
    for r in range(2, isqrt(131072 - 1) + 1):
        for s in range(1, r):
            d = r * r + s * s
            if d >= 131072 or d % 2 == 0 or gcd(r, s) != 1:
                continue
            primes = list(primes_dividing(d))
            x, y = r * r - s * s, 2 * r * s
            if d < 16384 and y % 9 == 0 and locally_fourth(3, primes):
                yield "111", d, x, y, 1, 1, 1, 3
            if locally_fourth(2, primes):
                yield "211", d, x, y, 2, 1, 1, 4
            if d < 4096:
                for u, leg in ((1, x), (-1, y)):
                    for m in range(1, leg + 1, 2):
                        if leg % m or m % 8 not in (1, 7) or isqrt(m) ** 2 == m:
                            continue
                        a = (1 if m % 8 == 1 else -1) * (4 * leg * leg // m)
                        if locally_fourth(a * u, primes):
                            yield "112", d, x, y, u, u, 2, a


def multiply(z, w, p):
    a, b = z
    c, d = w
    return (a * c - b * d) % p, (a * d + b * c) % p


def square(z, p):
    return multiply(z, z, p)


def fourth_powers(p):
    return {square(square((a, b), p), p) for a in range(p) for b in range(p)}


def allowed(case, p, fourths):
    family, d, x, y, u, v, w, a = case
    inv = pow(d, -1, p)
    t = square((x * inv, y * inv), p)
    z = (1, 0)
    scale = pow(a, -1, p)
    residues = set()
    for n in range(PERIOD):
        value = ((u * z[0] + w * t[0] + v) * scale % p, (u * z[1] + w * t[1]) * scale % p)
        if (family != "111" or n % 3 != 2) and value in fourths:
            residues.add(n)
        z = multiply(z, t, p)
    if z != (1, 0):
        raise ArithmeticError("period does not apply")
    return residues


def verify():
    fourths = {p: fourth_powers(p) for p in PRIMES}
    counts = {name: [0] * (1 + len(PRIMES)) for name in ("111", "112", "211")}
    for case in candidates():
        family, d, _, _, _, _, _, a = case
        counts[family][0] += 1
        residues = set(range(PERIOD))
        for j, p in enumerate(PRIMES, start=1):
            if (d * a) % p:
                residues &= allowed(case, p, fourths[p])
            if not residues:
                break
            counts[family][j] += 1
        if residues:
            raise ArithmeticError((case, residues))
    for family, row in counts.items():
        print(family, "initially and after each prime", row)
    if [row[0] for row in counts.values()] != [91, 667, 1665]:
        raise ArithmeticError("candidate count")


if __name__ == "__main__":
    verify()
