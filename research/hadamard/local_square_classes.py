"""Square classes for two explicit fields Q(i,sqrt(a),sqrt(b)).

Use the basis 1, w, v, wv, i, iw, iv, iwv over Q with
w=(1+sqrt(a))/2, v=(1+sqrt(b))/2. Local binary vectors use XOR.
Both a and b are 5 modulo 8. The calling certificate specifies
the local decomposition of each odd prime and the subfield in
which the ordinate is tested.
"""

from functools import cache
from itertools import product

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


def dyadic_unit(x):
    a, b, c, d = x
    return (a - c) % 2 or (b - d) % 2


class Field:
    def __init__(self, a, b, primes):
        check(a % 8 == b % 8 == 5)
        self.a, self.b, self.primes = a, b, primes
        self.w2, self.v2 = (a - 1) // 4, (b - 1) // 4
        self.squares = {
            mod(self.mul2(x, x), 8) for x in product(range(4), repeat=2)
        }

    def mul2(self, x, y):
        # omega^2=omega+w2
        a, b = x
        c, d = y
        return a * c + self.w2 * b * d, a * d + b * c + b * d

    def mul4(self, x, y):
        # nu^2=nu+v2
        a, b = x[:2], x[2:]
        c, d = y[:2], y[2:]
        ac, bd = self.mul2(a, c), self.mul2(b, d)
        return add(ac, scale(self.v2, bd)) + sub(self.mul2(add(a, b), add(c, d)), ac)

    def mul(self, x, y):
        # i^2=-1
        a, b = x[:4], x[4:]
        c, d = y[:4], y[4:]
        return sub(self.mul4(a, c), self.mul4(b, d)) + add(self.mul4(a, d), self.mul4(b, c))

    def norm(self, x):
        a, b = x[:4], x[4:]
        z = add(self.mul4(a, a), self.mul4(b, b))
        a, b = z[:2], z[2:]
        a, b = sub(self.mul2(a, add(a, b)), scale(self.v2, self.mul2(b, b)))
        return a * a + a * b - self.w2 * b * b

    def supported(self, x):
        n = abs(self.norm(x))
        if not n:
            return False
        for p in self.primes:
            while n % p == 0:
                n //= p
        return n == 1

    def dmul(self, x, y):
        # Dyadic basis 1,omega,i,i*omega.
        a, b = x[:2], x[2:]
        c, d = y[:2], y[2:]
        return sub(self.mul2(a, c), self.mul2(b, d)) + add(self.mul2(a, d), self.mul2(b, c))

    @cache
    def dyadic_bits(self):
        # Modulo 8 suffices, as 6 > 2*v_(1+i)(2)=4.
        units = [z for z in product(range(8), repeat=4) if dyadic_unit(z)]
        bits = {mod(self.dmul(z, z), 8): 0 for z in units}
        check(len(bits) == 96)
        k = 0
        for z in units:
            if z in bits:
                continue
            new = {mod(self.dmul(z, u), 8): b + (1 << k) for u, b in bits.items()}
            check(not bits.keys() & new.keys())
            bits.update(new)
            k += 1
        check(k == 5 and len(bits) == len(units))
        return bits

    def dclass(self, x):
        value = 0
        while not dyadic_unit(x):
            # Divide by 1+i.
            a, b, c, d = x
            x = (a + c) // 2, (b + d) // 2, (c - a) // 2, (d - b) // 2
            value += 1
            check(value < 28)
        return (value % 2) * 32 + self.dyadic_bits()[mod(x, 8)]

    def dsquare(self, x):
        # Here x is in the unramified quadratic field.
        a, b, c, d = x
        check(c == d == 0)
        value = 0
        while not (a % 2 or b % 2):
            a, b = a // 2, b // 2
            value += 1
            check(value < 28)
        return value % 2 == 0 and (a % 8, b % 8) in self.squares


class Completion:
    def local(self, x):
        return tuple(
            sum(a * b for a, b in zip(x, z)) % self.modulus for z in zip(*self.basis)
        )


class Dyadic(Completion):
    p = 2
    width = 6

    def __init__(self, field, sign, *, real=False):
        self.field = field
        self.real = real
        # sqrt(b) = sign*r*sqrt(a), with r^2=b/a and r=1 mod 4.
        modulus = 2**40
        r = 1
        for k in range(3, 43):
            if (field.a * r * r - field.b) % (2 ** (k + 1)):
                r += 2 ** (k - 1)
        check((field.a * r * r - field.b) % (4 * modulus) == 0)
        r *= sign
        nu = ((1 - r) // 2, r, 0, 0)
        self.basis = (E4, (0, 1, 0, 0), nu, field.dmul((0, 1, 0, 0), nu))
        self.basis += tuple(field.dmul(t, (0, 0, 1, 0)) for t in self.basis)
        self.modulus = modulus

    def bits(self, x):
        return self.field.dclass(self.local(x))

    def square(self, x):
        if self.real:
            return self.field.dsquare(self.local(x))
        return self.bits(x) == 0


def lift_sqrt(x, p, n):
    r = next(i for i in range(1, p) if (i * i - x) % p == 0)
    for _ in range(6):
        r = (r - (r * r - x) * pow(2 * r, -1, n)) % n
    check((r * r - x) % n == 0)
    return r


class Odd(Completion):
    width = 2

    def __init__(self, field, p, signs, *, unramified, ramified, base=None):
        self.p = p
        self.modulus = n = p**24
        # The local basis is 1,xi,zeta,xi*zeta. Omit unused terms.
        # xi^2=U unramified, zeta^2=R ramified.
        self.base = base
        self.U = unramified.get(p, 0)
        self.R = ramified.get(p, 0)
        if self.U:
            check(pow(self.U, (p-1)//2, p) == p-1)
        if self.R:
            self.invunit = pow(self.R // p, -1, n)
        check(len(signs) == 3 - bool(self.U) - bool(self.R))
        it = iter(signs)

        def root(x):
            if x == self.U:
                return 0, 1, 0, 0
            if x == self.R:
                return 0, 0, 1, 0
            return (next(it) * lift_sqrt(x, p, n)) % n, 0, 0, 0

        def omega(x):
            return mod(scale(pow(2, -1, n), add(E4, root(x))), n)

        w, v, i = omega(field.a), omega(field.b), root(-1)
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
        if base and self.base == 'unramified':
            check(c == d == 0)  # Test in the subfield before adjoining zeta.
        if self.R and not (base and self.base == 'unramified'):
            while not (a % p or b % p):
                a, b, c, d = c, d, (a // p) * self.invunit, (b // p) * self.invunit
                value += 1
                check(value < 36)
        else:
            while not (a % p or b % p):
                a, b = a // p, b // p
                value += 1
                check(value < 20)
        if base and self.base == 'rational':
            check(b == 0)
            residue = a
        else:
            residue = a * a - self.U * b * b if self.U else a
        character = pow(residue, (p - 1) // 2, p)
        check(character in (1, p - 1))
        return 2 * (value % 2) + int(character != 1)

    def square(self, x):
        return self.bits(x, True) == 0


def pack(group, z):
    return sum(place.bits(z) << (place.width * i) for i, place in enumerate(group))


def bits(z, groups, width):
    vector = shift = 0
    for group in groups:
        vector += pack(group, z) << shift
        shift += group[0].width * len(group)
    check(shift == width)
    return vector
