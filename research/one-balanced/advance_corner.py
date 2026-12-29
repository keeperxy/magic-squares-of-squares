"""Small mixed determinants for the balanced corner. Standard-library Python."""

from itertools import product
from math import gcd, isqrt


def multiply(z, w):
    x, y = z
    a, b = w
    return x*a - y*b, x*b + y*a


def fourth(z):
    z2 = multiply(z, z)
    return multiply(z2, z2)


def audit(p, x, y):
    assert x*x + y*y == p
    count = 0
    limit = 2000 * p**5
    radius = isqrt(isqrt(limit))
    for u in range(1, radius + 1, 2):
        for v in range(2, radius + 1, 2):
            b = u*u + v*v
            if 2*b <= p**4 or b*b > limit or b % p == 0 or gcd(u, v) != 1:
                continue
            count += 1
            q = fourth(multiply((u, v), (u, v)))
            den = p**2 * b**4
            for sign in (-1, 1):
                r = q[0] * p**2
                t = multiply(q, fourth((x, sign*y)))[0]
                for i, j in product((1, -1), repeat=2):
                    a, c = i*r, j*t
                    value = (den + a - c)**2 + 4*(den + a)*(den - c)
                    assert isqrt(value)**2 != value
    print(p, count, "pairs excluded")


if __name__ == "__main__":
    for data in [(5, 1, 2), (13, 3, 2), (17, 1, 4)]:
        audit(*data)
