"""Integer bounds for the three-row approximations in aligned.md."""

from math import isqrt, prod

from projected import require


def primes(limit):
    return [p for p in range(5, limit+1, 4)
            if all(p % j for j in range(2, isqrt(p)+1))]


def orders(h, r, m, split):
    """Odd split-prime valuations of the first nonzero determinant coefficient."""
    for p in split:
        if p > 8*h:
            break
        q, order = p, 0
        while q <= 8*h:
            # binomial(2*r+m, m)
            order += (2*r+m)//q - (2*r)//q - m//q
            # Odd integers from 4*r+1 to 4*r+4*m+1, divided by m! (m+1)!
            order += ((4*r+4*m+1)//q+1)//2 - ((4*r)//q+1)//2
            order -= m//q + (m+1)//q
            q *= p
        require(order >= 0, "odd denominator")
        if order:
            yield p, order


def interval(h, edge, split):
    k = (h-3)//6
    m, r = 2*k, h-k
    goal = 2**23 if edge else 256
    v = list(orders(h, r, m, split))
    j = 0
    while prod(p**(a//(4*(j+1))) for p, a in v) >= goal:
        j += 1
    require(j < k, "lost precision")
    z, w = (53, 50) if edge else (81, 50)
    dyadic = 4*(3*m+2) + 8*r - 2*(m+1) if edge else 0
    left = (240*(2*r+1)*100**r*10000**j * 150**(m+1)
            * 6**(2*r+1)*z**(6*m+6)*2**dyadic)
    right = goal**(4*(k-j))*99**r*5**(2*r+1)*w**(6*m+6)
    require(left < right, ("archimedean estimate", h, edge, j))
    return j


def large():
    """Exponential bounds evaluated at the first index and on one step."""
    k = 128
    require(5**(k//4) > (8*(6*k+8))**3, "derivative threshold")
    require(5*(6*k+8)**12 > (6*k+14)**12, "derivative growth")
    require(240*(10*k+17) < 2**(k//4), "linear factor")
    require((10*k+27)**4 < 2*(10*k+17)**4, "linear growth")
    require(100**(10*(5*k+8)) < 2**k*99**(10*(5*k+8)), "Taylor factor")
    require(100**50 < 2*99**50, "Taylor growth")
    for phi, bound in ((81, 26), (53, 19)):
        for t, extra in ((k, 1), (1, 0)):
            left = 150**(2*t+extra)*6**(10*t+17*extra)*phi**(12*t+6*extra)
            right = 2**(bound*t)*5**(10*t+17*extra)*50**(12*t+6*extra)
            require(left < right, ("large estimate", phi, t))


def main():
    split = primes(8*770)
    for edge in (False, True):
        values = [interval(h, edge, split) for h in range(50, 771)]
        print("Light corners" if edge else "Light edges",
              len(values), "intervals, maximum derivative", max(values))
    large()
    print("Induction from K = 128 verified")


if __name__ == "__main__":
    main()
