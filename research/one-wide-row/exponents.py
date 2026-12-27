"""Generate and validate the finite Jacobi problems of exponents.md."""

from functools import cache
from itertools import product
from math import gcd, isqrt

from local import edge_bases, is_prime, orientations
from projected import require
from reciprocity import square


FORCED = 600600
STEPS = (2, 3, 2, 5, 3, 2, 7, 2, 11, 13, 5, 17, 19, 23)


def multiply(u, v, p):
    a, b = u
    c, d = v
    return (a*c-b*d) % p, (a*d+b*c) % p


def power(u, n, p):
    z = 1, 0
    while n:
        if n % 2:
            z = multiply(z, u, p)
        n //= 2
        u = multiply(u, u, p)
    return z


def norm(z):
    return sum(a*a for a in z)


@cache
def auxiliary_primes(old, new):
    divisors = sorted({j for k in range(1, isqrt(new)+1) if new % k == 0
                       for j in (k, new//k)})
    return [p for d in divisors if old % d for p in (4*d-1, 4*d+1)
            if p <= 5000 and is_prime(p)]


def restrict(p, beta, n, s, t, classes):
    """Check mixed discriminant (n > 0) or both aligned factors (n = 0)."""
    a, b = square(square(beta))
    c = norm(beta)**2
    if c % p == 0 or (n == 0 and a % p == 0):
        return classes
    w = pow(c, -1, p)
    z = a*w % p, b*w % p
    period = (p-(1 if p % 4 == 1 else -1))//4
    g, shift = square(z), power((z[0], -z[1]), n, p)
    out = []
    for k in classes:
        phase = power(g, k % period, p)
        if n:
            x, y = s*phase[0], t*multiply(phase, shift, p)[0]
            tests = ((1+x-y)**2+4*(1+x)*(1-y),)
        else:
            x, y = phase
            u, v = 2*a*x+2*b*y, c*y
            tests = ((u+v)*2*a, (u-v)*2*a)
        if all(pow(d, (p-1)//2, p) in (0, 1) for d in tests):
            out.append(k)
    return out


def force(beta, n, s, t, center):
    classes = [0, 1] if n == 1 else [center % 2]
    modulus = 2
    for v in STEPS:
        new = modulus*v
        classes = [j+i*modulus for j in classes for i in range(v)]
        for p in auxiliary_primes(modulus if modulus > 2 else 1, new):
            classes = restrict(p, beta, n, s, t, classes)
            if len(classes) <= 1:
                break
        modulus = new
        require(center % modulus in classes, "lost the distinguished residue")
        if modulus % FORCED == 0 and all((j-center) % FORCED == 0 for j in classes):
            return
    raise ArithmeticError(("residue sieve insufficient", beta, n, s, t, center))


def bound(p, c, aligned):
    """An integer upper bound for the binary exponent from Theorem 2.2."""
    n = 3 if aligned else 4
    places = 3 if is_prime(p) else 5
    log_coeff = (2 if aligned else 6) + 4*c.bit_length()
    return (212*n**4*places*(4*n*places).bit_length()
            + 16*n**3 + 40*n**3*p.bit_length() + 100*n**4*log_coeff)


def mixed_constants(beta, n, s, t, center):
    """Values at the two quarter-turns, removing a square factor."""
    a, b = square(square(beta))
    c = norm(beta)**2
    if n == 2:
        a, b, c = *square((a, b)), c*c
    require(a*a+b*b == c*c, "unit circle")
    result = []
    for e in (1, -1):
        # x = -s*e*Im(z^(2*center)), y = -t*e*Im(z^(2*center-n))
        if center == 0:
            x, y = 0, t*e*b
        elif 2*center == n:
            x, y = -s*e*b, 0
        elif center == n:
            x, y = -s*e*2*a*b, -t*e*b*c
        else:
            require(2*center == -n, "unexpected shift")
            x, y = s*e*b*c, t*e*2*a*b
        h = c if max(abs(2*center), abs(2*center-n)) == n else c*c
        value = (h+x-y)**2+4*(h+x)*(h-y)
        # One of c+b, c-b is a known square divisor.
        factor = max(j for j in (c+b, c-b) if value % j == 0)
        require(isqrt(factor)**2 == factor and value > 0, "missing square")
        result.append(value//factor)
    return result


def aligned_constants(beta, center):
    a, b = square(square(beta))
    c = norm(beta)**2
    if center == 0:
        # Keep only positive coefficients of the product at eighth roots.
        return [max(1, 3*c*c+e*8*a*b) for e in (1, -1)]
    return [2*a*(-2*b*c+e*(a*a-b*b)) for e in (1, -1)]


def problems():
    for alpha in orientations(bytearray([0, 0]+[1]*623)):
        p = norm(alpha)
        for n in (1, 2):
            if p**n >= 625:
                continue
            for s, t in product((1, -1), repeat=2):
                center = (1 if s == 1 else 0) if n == 1 else t
                force(alpha, n, s, t, center)
                constants = mixed_constants(alpha, n, s, t, center)
                name = f"M_{alpha[0]}_{alpha[1]}_{n}_{s}_{t}"
                yield name, alpha, constants, 0, bound(p, p**n, False)
    for edge in (False, True):
        allowed = edge_bases(2897) if edge else bytearray([0, 0]+[1]*254)
        for alpha in orientations(allowed):
            p = norm(alpha)
            if edge:
                require(p*p < 2**23, "edge range")
            beta = square(alpha) if edge else alpha
            for center in (0, 1):
                if center == 0 and (not edge or p not in (257, 577, 1601)):
                    continue  # Excluded by reciprocity.py
                force(beta, 0, 0, 0, center)
                constants = aligned_constants(beta, center)
                name = f"{'E' if edge else 'C'}_{alpha[0]}_{alpha[1]}_{center}"
                yield name, beta, constants, 1 if center else 2, bound(p, norm(beta), True)


def main():
    for name, beta, constants, mode, limit in problems():
        require(all(constants), "zero Jacobi numerator")
        print(name, *beta, *constants, mode, limit)


if __name__ == "__main__":
    main()
