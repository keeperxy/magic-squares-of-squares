"""Fixed residue classes and variable Jacobi obstructions for G = 7."""

from fractions import Fraction
from math import gcd, isqrt


def require(ok):
    if not ok:
        raise ArithmeticError("incomplete certificate")


def prime(p):
    return p >= 2 and all(p % i for i in range(2, isqrt(p)+1))


def mul(x, y, p=None):
    a, b = x[0]*y[0]+2*x[1]*y[1], x[0]*y[1]+x[1]*y[0]
    return (a % p, b % p) if p else (a, b)


def power(x, n, p):
    out = (1, 0)
    while n:
        if n & 1:
            out = mul(out, x, p)
        n //= 2
        x = mul(x, x, p)
    return out


def base(p):
    require(prime(p) and p not in (2, 7))
    inv = pow(7, -1, p)
    return 11*inv % p, 6*inv % p


def predicate(p, eps):
    """Necessary conditions on T, allowing the exceptional case p = q."""
    root = {i*i % p: i for i in range((p+1)//2)}
    t = base(p)
    c, d = mul(t, t, p)
    h = (p+1)//2

    def allowed(T):
        a, b = T
        f = (1+b*(b+eps*(c*b-d*a))) % p
        if f not in root:
            return False
        V2 = mul((a, -b), (a, -b), p)
        u, v = c+eps*(1-V2[0]), -d-eps*V2[1]
        n = (u*u-2*v*v) % p
        if n == 0:
            return True
        inv = pow(n, -1, p)
        for y in (root[f], -root[f]):
            L = mul((3, 2*y), (u*inv, -v*inv), p)
            I = (L[0]-1)*h % p
            if I not in root or (L[0]+1) % p not in root:
                continue
            J = (mul(L, V2, p)[0]-1)*h % p
            Z = (mul(L, (c, -d), p)[0]-1)*h % p
            if (I+J)*h % p in root and (Z+(J if eps == 1 else I))*h % p in root:
                return True
        return False

    return allowed


N = 5737172641200
STAGES = [
    (120, [5, 11, 19, 29, 31, 41, 59]),
    (9, [53, 73, 107, 179, 269, 271]),
    (4, [17, 97, 241, 2161]),
    (7, [13, 71, 83, 113, 139, 251, 673, 1009, 2017]),
    (11, [23, 43, 89, 109, 131, 197, 353]),
    (13, [79, 181, 313, 389, 467]),
    (17, [67, 101, 103, 137, 239]),
    (19, [37, 191, 227, 379, 457, 647]),
    (5, [149, 151, 349, 401, 1949]),
    (31, [61, 311, 557, 619, 1301]),
    (53, [211, 317, 743, 1483, 1697]),
    (2, [193, 449, 577]),
]


def fixed(eps):
    modulus, remaining = 1, {(0, 0)}
    for step, places in STAGES:
        remaining = {(k+i*modulus, m+j*modulus) for k, m in remaining
                     for i in range(step) for j in range(step)}
        modulus *= step
        for p in places:
            allowed = predicate(p, eps)
            t = base(p)
            period = p-(1 if p % 8 in (1, 7) else -1)
            require(modulus % period == 0)
            x, y = [(1, 0)], [(1, 0)]
            for _ in range(period):
                x.append(mul(x[-1], mul(t, t, p), p))
                y.append(mul(y[-1], (3, 2), p))
            require(x[-1] == y[-1] == (1, 0))
            memo, keep = {}, set()
            for k, m in remaining:
                T = mul(x[k % period], y[m % period], p)
                if T not in memo:
                    memo[T] = allowed(T)
                if memo[T]:
                    keep.add((k, m))
            remaining = keep
    require(modulus == 4*N and {(k % N, m % N) for k, m in remaining}
            == {(0, 0), (1, 1), (1, N-1)})
    print("Base classes", eps, len(remaining), "modulo", modulus)


def lift(j, r, places):
    """Intersect allowed linear forms in the two lifts modulo r."""
    require(prime(r))
    for index, p in enumerate(places):
        allowed = predicate(p, -1)
        t = base(p)
        t2 = mul(t, t, p)
        T0 = mul(t2, (3, 2*j), p)
        x, y = power(t2, N, p), power((3, 2), N, p)
        generator = x if x != (1, 0) else y
        z, table = (1, 0), {}
        for i in range(r):
            table[z] = i
            z = mul(z, generator, p)
        require(z == (1, 0) and len(table) == r and x in table and y in table)
        a, b = table[x], table[y]
        good = {i for z, i in table.items() if allowed(mul(T0, z, p))}
        if index == 0:
            u, v, first = a, b, good
        elif index == 1:
            inv = pow(u*b-v*a, -1, r)
            remaining = {((b*i-v*h)*inv % r, (u*h-a*i)*inv % r)
                         for i in first for h in good}
        else:
            remaining = {(k, m) for k, m in remaining if (a*k+b*m) % r in good}
    require(remaining == {(0, 0)})
    print("Additional factor", r, "for", j)


def factors(n):
    require(n > 0)
    out, p = {}, 2
    while p*p <= n:
        if n % p == 0:
            n //= p
            out[p] = out.get(p, 0)+1
        else:
            p = 3 if p == 2 else p+2
    if n > 1:
        out[n] = 1
    return out


def coefficients(eps, j, order):
    """Compute A, B and the odd primes used in the reciprocity formula."""
    t = (Fraction(11, 7), Fraction(6, 7))
    c, d = mul(t, t)
    T0 = mul((c, d), (3, 2*j)) if j else (1, 0)
    l, m = mul(mul(T0, T0), (1+eps*c, -eps*d))
    scale = 7**(4 if j else 2)
    trace, slope = {2: (-2, 0), 3: (-1, 1), 4: (0, 2), 6: (1, 3)}[order]
    A = scale*(3-eps*c+l*Fraction(trace, 2))
    B = scale*m*slope
    require(A.denominator == B.denominator == 1)
    A, B = int(A), int(B)
    if order == 2:
        return 1, 0, factors(abs(A))
    common = gcd(A, B)
    a, b = A//common, B//common
    D, E = {3: (3, 2), 4: (1, 2), 6: (1, 6)}[order]
    require(common in (1, 2, 4) and a % 2 and gcd(a, D) == 1)
    require(D == 1 or A % 3 == 1)
    return a, b, factors(D*b*b+E*a*a)


def rotations(eps, j, rows):
    r = 7 if j else 5
    modulus = N*{0: 1, -1: 17, 1: 283*3187}[j]
    require(modulus % r == 0)
    keep = {(i, h, parity) for i in range(r) for h in range(r) for parity in (1, 2)}
    for order, P, C, divisors in rows:
        require(C % 24 == 0 and C % r and r*r % order == 1)
        a, b, fac = coefficients(eps, j, order)
        require(fac[P] % 2 == 1)
        for p in fac:
            if p == 2:
                continue
            x, y = power(base(p), C, p), power((1, 1), C, p)
            if p != P:
                require(x == y == (1, 0))
        x, y = power(base(P), C, P), power((1, 1), C, P)
        require(power(x, r, P) == power(y, r, P) == (1, 0))
        for divisor in divisors:
            require(modulus % (C*divisor) == 0 and gcd(divisor, r*order) == 1)
            inv = pow(C*divisor, -1, r)
            new = set()
            for i, h, parity in keep:
                H = mul(power(x, i*inv % r, P), power(y, h*inv % r, P), P)
                X, Y = mul(H, H, P)
                sign = 1 if pow(r, parity, order)*divisor % order == 1 else -1
                test = a*(a*X+sign*b*Y)
                if pow(test, (P-1)//2, P) != P-1:
                    new.add((i, h, parity))
            keep = new
    require(keep == {(0, 0, 1), (0, 0, 2)})
    print("Only the zero vector remains", eps, j, "modulo", r)


if __name__ == "__main__":
    for epsilon in (1, -1):
        fixed(epsilon)
    lift(-1, 17, [1733, 3467, 5779, 6359])
    lift(1, 283, [5659, 6793, 9623, 11321, 11887, 12451, 14149])
    lift(1, 3187, [6373, 50993, 57367, 108359, 127481, 133853, 140227, 159349])
    rotations(1, 0, [(3, 2161, 432, [1, 19]), (4, 9241, 1848, [1, 31])])
    rotations(-1, 0, [(3, 59, 168, [1, 17, 19, 323]), (6, 31, 312, [1, 17, 19, 323])])
    rotations(-1, -1, [(2, 13, 4488, [1, 5, 25]), (6, 3821, 90168, [1, 5, 25])])
    rotations(-1, 1, [(2, 83, 76488, [1, 5, 25]), (4, 2947729, 212025864, [1, 5, 25])])
