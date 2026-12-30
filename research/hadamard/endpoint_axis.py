"""Enumerate the remaining even powers for the deficient endpoint lemma."""

from math import isqrt


def check(p):
    # rho = r + i*s is a square of norm P. Conjugation preserves the test.
    P = p**2
    for y in range(2, isqrt(p) + 1, 2):
        x = isqrt(p - y*y)
        if x*x + y*y == p:
            break
    else:
        raise ValueError(f"No split representation for {p}")
    r, s = x*x - y*y, 2*x*y
    i = -r * pow(s, -1, P) % P
    roots = [a for a in range(P) if (2*a*a - 1) % P == 0]
    assert len(roots) == 2 and (i*i + 1) % P == 0

    # Modulo rho, w = a + i*b equals c or -c. Negation exchanges them.
    c = roots[0] * pow(r - i*s, 2, P) % P
    D = P**2
    A, B = r*r - s*s, 2*r*s
    count = squares = 0
    for b in range(1 - 2*P, 2*P):
        limit = isqrt(4*D - 1 - b*b)
        start = (c - i*b + limit) % P - limit
        for a in range(start, limit + 1, P):
            count += 1
            F, G = a*A - b*B, b*A + a*B
            U = a*a + b*b
            norm = ((D - U)*F)**2 + (G*U)**2
            if norm and isqrt(norm)**2 == norm:
                squares += 1
    print(p, P, count, squares)
    assert squares == 0


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    for p in range(17, 205, 8):
        if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
            continue
        if pow(2, (p - 1)//4, p) == 1:
            check(p)
