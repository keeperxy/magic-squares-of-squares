"""One application of the universal valuation formula at a square denominator."""

from math import gcd, prod

from common_parts import ROWS, chi, power, require
from outer_classes import candidates as assignments, off_center
from ten_million import candidates, factor_numbers


def check():
    x, y = 3539, 2280
    size = x*x+y*y
    n = size**2
    a, b = power((x, y), 4)
    k = a*a-b*b
    factors, primes = factor_numbers([size, abs(k)])
    require(size == 17722921 and factors == ((size, 1),))
    require(primes == ((1039, 1), (28582970239, 1), (443213367996239, 1)))
    # A missing prime from L would have to survive both inert tests.
    possible = assignments([q for q, _ in primes])
    left = [(s, g) for s in ROWS for g in possible if abs(prod(g)) != abs(k)]
    require(len(left) == 96)
    for p, count in ((3, 32), (11, 0)):
        require(p % 4 == 3 and n*k % p)
        r, t = a*pow(n, -1, p) % p, b*pow(n, -1, p) % p
        data = off_center(p)
        left = [(s, g) for s, g in left
                if tuple(chi(z, p) for z in g) in data.get((s, r, t), ())]
        require(len(left) == count)
        print("Assignments omitting a prime after", p, ":", count)
    values = candidates(n, a, b)
    # K is squarefree and coprime to M. In these representatives each
    # q | K occurs as a rational generator with exponent zero or one.
    parts = {gcd(k, gcd(u, v)) for u, v in values}
    require(len(values) == 16 and parts == {1, abs(k)})
    print("Initial half classes:", len(values))
    print("Possible supports inside K:", sorted(parts))


if __name__ == "__main__":
    check()
