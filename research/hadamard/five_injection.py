"""Finite local arithmetic for the five-denominator elliptic cover.

All square-class vectors are packed in integers, with XOR as addition.
Global elements use the basis 1, w, v, wv, i, iw, iv, iwv, with
w=(1+sqrt(29))/2 and v=(1+sqrt(221))/2. See five-injection.md.
"""

from functools import cache
from itertools import product

BAD = (2, 5, 7, 13, 17, 29)
O4 = (0, 0, 0, 0)
E4 = (1, 0, 0, 0)
O8 = O4 + O4
E8 = E4 + O4
OMEGA = (0, 1, 0, 0) + O4
NU = (0, 0, 1, 0) + O4
I = O4 + E4


def check(ok):
    if not ok:
        raise ArithmeticError("verification failed")


def add(x, y):
    return tuple(a + b for a, b in zip(x, y))


def sub(x, y):
    return tuple(a - b for a, b in zip(x, y))


def scale(a, x):
    return tuple(a * b for b in x)


def mod(x, n):
    return tuple(a % n for a in x)


def mul2(x, y):
    # omega^2=omega+7
    a, b = x
    c, d = y
    return a * c + 7 * b * d, a * d + b * c + b * d


def mul4(x, y):
    # nu^2=nu+55
    a, b = x[:2], x[2:]
    c, d = y[:2], y[2:]
    ac, bd = mul2(a, c), mul2(b, d)
    return add(ac, scale(55, bd)) + sub(mul2(add(a, b), add(c, d)), ac)


def mul(x, y):
    # i^2=-1
    a, b = x[:4], x[4:]
    c, d = y[:4], y[4:]
    return sub(mul4(a, c), mul4(b, d)) + add(mul4(a, d), mul4(b, c))


def norm(x):
    a, b = x[:4], x[4:]
    z = add(mul4(a, a), mul4(b, b))
    a, b = z[:2], z[2:]
    a, b = sub(mul2(a, add(a, b)), scale(55, mul2(b, b)))
    return a * a + a * b - 7 * b * b


def supported(x):
    n = abs(norm(x))
    if not n:
        return False
    for p in BAD:
        while n % p == 0:
            n //= p
    return n == 1


def insert(basis, x):
    while x:
        k = x.bit_length() - 1
        if k not in basis:
            basis[k] = x
            return True
        x ^= basis[k]
    return False


def rank(rows):
    basis = {}
    return sum(insert(basis, x) for x in rows)


def dmul(x, y):
    # Dyadic basis 1,omega,i,i*omega.
    a, b = x[:2], x[2:]
    c, d = y[:2], y[2:]
    return sub(mul2(a, c), mul2(b, d)) + add(mul2(a, d), mul2(b, c))


def dyadic_unit(x):
    a, b, c, d = x
    return (a - c) % 2 or (b - d) % 2


@cache
def dyadic_bits():
    # Modulo 8 suffices, as 6 > 2*v_(1+i)(2)=4.
    units = [z for z in product(range(8), repeat=4) if dyadic_unit(z)]
    bits = {mod(dmul(z, z), 8): 0 for z in units}
    check(len(bits) == 96)
    k = 0
    for z in units:
        if z in bits:
            continue
        new = {mod(dmul(z, u), 8): b + (1 << k) for u, b in bits.items()}
        check(not bits.keys() & new.keys())
        bits.update(new)
        k += 1
    check(k == 5 and len(bits) == len(units))
    return bits


def dclass(x):
    value = 0
    while not dyadic_unit(x):
        # Divide by 1+i.
        a, b, c, d = x
        x = (a + c) // 2, (b + d) // 2, (c - a) // 2, (d - b) // 2
        value += 1
        check(value < 28)
    return (value % 2) * 32 + dyadic_bits()[mod(x, 8)]


def dsquare(x):
    # Here x is in the unramified quadratic field.
    a, b, c, d = x
    check(c == d == 0)
    value = 0
    while not (a % 2 or b % 2):
        a, b = a // 2, b // 2
        value += 1
        check(value < 28)
    return value % 2 == 0 and (a % 8, b % 8) in DSQ


DSQ = {mod(mul2(x, x), 8) for x in product(range(4), repeat=2)}


class Completion:
    def local(self, x):
        return tuple(
            sum(a * b for a, b in zip(x, z)) % self.modulus for z in zip(*self.basis)
        )


class Dyadic(Completion):
    p = 2
    width = 6

    def __init__(self, sign):
        # b = sign*r*a, r^2=221/29 and r=1 mod 4.
        modulus = 2**40
        r = 1
        for k in range(3, 43):
            if (29 * r * r - 221) % (2 ** (k + 1)):
                r += 2 ** (k - 1)
        check((29 * r * r - 221) % (4 * modulus) == 0)
        r *= sign
        nu = ((1 - r) // 2, r, 0, 0)
        self.basis = (E4, (0, 1, 0, 0), nu, dmul((0, 1, 0, 0), nu))
        self.basis += tuple(dmul(t, (0, 0, 1, 0)) for t in self.basis)
        self.modulus = modulus

    def bits(self, x):
        return dclass(self.local(x))

    def square(self, x):
        return dsquare(self.local(x))


def lift_sqrt(x, p, n):
    r = next(i for i in range(1, p) if (i * i - x) % p == 0)
    for _ in range(6):
        r = (r - (r * r - x) * pow(2 * r, -1, n)) % n
    check((r * r - x) % n == 0)
    return r


class Odd(Completion):
    width = 2

    def __init__(self, p, signs):
        self.p = p
        self.modulus = n = p**24
        # The local basis is 1,xi,zeta,xi*zeta. Omit unused terms.
        # xi^2=U unramified, zeta^2=R ramified.
        self.U = {7: -1, 17: 29, 29: 221}.get(p, 0)
        self.R = {13: 221, 17: 221, 29: 29}.get(p, 0)
        if self.R:
            self.invunit = pow(self.R // p, -1, n)
        it = iter(signs)

        def root(x):
            if x == self.U:
                return 0, 1, 0, 0
            if x == self.R:
                return 0, 0, 1, 0
            return (next(it) * lift_sqrt(x, p, n)) % n, 0, 0, 0

        def omega(x):
            return mod(scale(pow(2, -1, n), add(E4, root(x))), n)

        w, v, i = omega(29), omega(221), root(-1)
        self.basis = (E4, w, v, self.mul(w, v))
        self.basis += tuple(self.mul(t, i) for t in self.basis)

    def mul(self, x, y):
        a, b, c, d = x
        e, f, g, h = y
        u, r = self.U, self.R
        return mod(
            (
                a * e + b * f * u + c * g * r + d * h * u * r,
                a * f + b * e + r * (c * h + d * g),
                a * g + c * e + u * (b * h + d * f),
                a * h + d * e + b * g + c * f,
            ),
            self.modulus,
        )

    def bits(self, x, base=False):
        a, b, c, d = self.local(x)
        p = self.p
        value = 0
        # In a ramified place divide by zeta, otherwise by p.
        if self.R:
            while not (a % p or b % p):
                a, b, c, d = c, d, (a // p) * self.invunit, (b // p) * self.invunit
                value += 1
                check(value < 36)
        else:
            while not (a % p or b % p):
                a, b = a // p, b // p
                value += 1
                check(value < 20)
        if base and p == 7:
            check(b == 0)
            residue = a
        else:
            residue = a * a - self.U * b * b if self.U else a
        character = pow(residue, (p - 1) // 2, p)
        check(character in (1, p - 1))
        return 2 * (value % 2) + int(character != 1)

    def square(self, x):
        return self.bits(x, True) == 0


def places():
    # Groups are the primes of H above one prime of the real subfield.
    yield (Dyadic(1),)
    yield (Dyadic(-1),)
    for p, n in ((5, 2), (7, 2), (13, 1), (17, 0), (29, 0)):
        for signs in product((1, -1), repeat=n):
            if p == 7:
                yield (Odd(p, signs),)
            else:
                yield tuple(Odd(p, signs + (i,)) for i in (1, -1))


GROUPS = tuple(places())


def pack(group, z):
    return sum(place.bits(z) << (place.width * i) for i, place in enumerate(group))


def bits(z):
    vector = shift = 0
    for group in GROUPS:
        vector += pack(group, z) << shift
        shift += group[0].width * len(group)
    check(shift == 52)
    return vector


# Explicit S-units, checked by their norms and independent local classes.
UNITS = (
    (0, 1, 0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 0, 0, 0),
    (1, -1, 0, 0, 0, 0, 0, 0),
    (1, 1, 0, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, -1, 0, 0, 0),
    (1, 0, 0, 0, 0, -1, 0, 0),
    (1, 0, 0, 0, 0, 1, 0, 0),
    (1, 1, 1, 0, 0, 0, 0, 0),
    (1, -1, 0, 0, -1, 0, 0, 0),
    (1, -1, 0, 0, 1, 0, 0, 0),
    (1, -1, -1, 0, 0, -1, 1, 0),
    (1, -1, -1, 0, 0, 1, -1, 0),
    (1, -2, 0, 0, 0, 0, 0, 0),
    (1, 2, 0, 0, 0, 0, 0, 0),
    (1, 0, -2, 0, 0, 0, 0, 0),
    (2, 0, 1, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, -2, 0, 0, 0),
    (1, 0, 0, 0, 0, -2, 0, 0),
    (1, 1, 2, 0, 0, 0, 0, 0),
    (1, 2, 1, 0, 0, 0, 0, 0),
    (2, -1, 1, 0, 0, 0, 0, 0),
    (2, -1, 2, 0, 0, 0, 0, 0),
    (2, 1, 0, 0, -1, 0, 0, 0),
    (2, -1, 0, 0, 0, -2, -1, 0),
    (1, 0, 1, 0, -2, 0, -1, 0),
    (0, 2, -2, 1, 0, -1, -1, 0),
)


def curve(j):
    P = add(scale(9, E8), scale(5, OMEGA))
    Q = add(scale(34, E8), scale(5, NU))
    D = scale(j, add(mul(P, Q), scale(49, E8)))
    C = scale(7 * j, sub(P, Q))
    return (D, C)


def point_class(X, group, params):
    D, C = params
    # X here denotes four times the actual local abscissa.
    u = sub(X, scale(4, D))
    w = scale(4, C)
    v = mul(X, add(mul(u, u), mul(w, w)))
    if X == O8 or group[0].square(v):
        return pack(group, sub(u, mul(w, I)))


def maxdim(group):
    p = group[0].p
    return 3 if p == 2 else 1 if p == 7 else 2


# For each group of places, local abscissas X=a+b*w+c*v on the unscaled curve.
SAMPLES = {
    1: (
        (
            (0, 0, 0),
            (-1, 0, 1),
            (0, 1, 3),
        ),
        (
            (-1, 0, 1),
            (-3, -1, 3),
            (-6, 6, -6),
        ),
        (
            (0, 0, 0),
            (-2, 0, 2),
        ),
        (
            (0, 0, 0),
            (1, 1, -1),
        ),
        (
            (0, 0, 0),
            (-2, -1, -1),
        ),
        (
            (0, 0, 0),
            (-2, 1, -2),
        ),
        ((0, 0, 0),),
        ((1, 1, -3),),
        ((1, -1, -1),),
        ((0, 0, 0),),
        (
            (0, 0, 0),
            (-1, 0, -1),
        ),
        (
            (0, 0, 0),
            (-1, -1, 0),
        ),
        (
            (0, 0, 0),
            (0, -1, 0),
        ),
        (
            (0, 0, 0),
            (-1, 1, -1),
        ),
    ),
    13: (
        (
            (0, 0, 0),
            (-1, 0, 1),
            (0, 1, 3),
        ),
        (
            (-1, 0, 1),
            (2, -2, 2),
            (-3, -1, 3),
        ),
        (
            (0, 0, 0),
            (0, -1, -1),
        ),
        (
            (0, 0, 0),
            (-1, -1, 1),
        ),
        (
            (0, 0, 0),
            (1, -1, 1),
        ),
        (
            (0, 0, 0),
            (0, 0, -2),
        ),
        ((0, 0, 0),),
        ((-3, 0, 1),),
        ((-1, 1, 1),),
        ((0, 0, 0),),
        (
            (0, 0, 0),
            (1, -3, 0),
        ),
        (
            (0, 0, 0),
            (2, -3, 0),
        ),
        (
            (0, 0, 0),
            (-1, 1, 0),
        ),
        (
            (0, 0, 0),
            (-1, -1, -1),
        ),
    ),
}


def verify(j, global_rows):
    D, C = curve(j)
    M = add(mul(D, D), mul(C, C))
    check(supported(C) and supported(M))
    local_rows = []
    shift = 0
    check(len(SAMPLES[j]) == len(GROUPS) == 14)
    for group, samples in zip(GROUPS, SAMPLES[j]):
        classes = [point_class(abc + (0,) + O4, group, (D, C)) for abc in samples]
        check(all(classes) and rank(classes) == len(classes) == maxdim(group))
        local_rows.extend(t << shift for t in classes)
        shift += group[0].width * len(group)
    check(len(local_rows) == 26)
    # The kernel at v1 is the intersection with the subspace generated
    # by local rows away from v1, i.e. with the first three rows omitted.
    total = rank(global_rows + local_rows)
    restricted = rank(global_rows + local_rows[3:])
    check(total == restricted == 49)
    print(f"j={j}, admissible dimension {52 - total}, kernel at v1 {49 - restricted}")


if __name__ == "__main__":
    check(all(supported(z) for z in UNITS))
    global_rows = [bits(z) for z in UNITS]
    check(rank(global_rows) == len(global_rows) == 26)
    print("Independent global classes supported on S:", len(global_rows))
    for j in (1, 13):
        verify(j, global_rows)
