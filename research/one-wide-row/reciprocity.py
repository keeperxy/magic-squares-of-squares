"""Finite Jacobi calculation for aligned odd weights, see reciprocity.md."""

from itertools import product
from math import gcd

from local import edge_bases, orientations
from projected import require


def square(z):
    x, y = z
    return x*x-y*y, 2*x*y


def jacobi(a, n):
    require(n > 0 and n % 2, "positive odd denominator")
    a %= n
    sign = 1
    while a:
        while a % 2 == 0:
            a //= 2
            if n % 8 in (3, 5):
                sign *= -1
        if a % 4 == n % 4 == 3:
            sign *= -1
        a, n = n % a, a
    return sign if n == 1 else 0


def possible(beta, exponent):
    a, b = square(square(beta))
    c = beta[0]**2+beta[1]**2
    constants = (2*a*(2*b+c**2), 2*a*(2*b-c**2))
    t = beta
    for _ in range(exponent+1):
        t = square(t)
    moduli = (t[0]+t[1], t[0]-t[1])
    require(all(v % 8 == 1 for v in moduli), "dyadic unit")
    require(all(gcd(m, v) == 1 for m in moduli for v in constants),
            "common divisor")
    # The sign of each large modulus is unknown. Use its signed residue
    # modulo the absolute odd part of each constant after reciprocity.
    for odd_part, first, second in product((1, -1), repeat=3):
        valid = True
        for direction, m, sign in ((-1, moduli[0], first), (1, moduli[1], second)):
            for d in constants:
                num = direction*odd_part*d
                value = jacobi(m, abs(d)//2)
                if num < 0:
                    value *= sign
                if value != 1:
                    valid = False
        if valid:
            return True
    return False


def main():
    corners = list(orientations(bytearray([0, 0] + [1]*254)))
    allowed = edge_bases(2897)
    edges = [alpha for alpha in orientations(allowed)
             if (alpha[0]**2+alpha[1]**2)**2 < 2**23]
    for name, groups in (("corner", corners), ("edge", edges)):
        for exponent in (2, 3, 4):
            keep = sorted(alpha for alpha in groups
                          if possible(alpha if name == "corner" else square(alpha),
                                      exponent))
            print(name, "orientations", len(groups), "exponent", exponent,
                  "survive", keep)
            expected = [] if name == "corner" else [(1, 16), (1, 24), (1, 40)]
            require(keep == expected, "Jacobi survivors")


if __name__ == "__main__":
    main()
