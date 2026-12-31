"""Finite residue tests for the two mixed block quotients."""
from itertools import product
from math import isqrt


PRIMES = (3, 5, 7, 11, 13, 17, 19, 23, 31, 41, 47, 59, 73, 83, 89, 97, 107, 131, 233)


def tables(p):
    assert all(p % q for q in range(2, isqrt(p)+1))
    if p % 4 == 1:
        powers = {pow(t, 4 if p % 8 == 1 else 2, p) for t in range(1, p)}
        assert not any((1+t) % p in powers and (1-t) % p in powers for t in powers)

    def mul(z, w):
        a, b = z
        c, d = w
        return (a*c-b*d) % p, (a*d+b*c) % p

    def add(z, w):
        return (z[0]+w[0]) % p, (z[1]+w[1]) % p

    def sub(z, w):
        return (z[0]-w[0]) % p, (z[1]-w[1]) % p

    # For each possible vertex z^4/conjugate(z)^4, list all z^4.
    fourth = {}
    for z in product(range(p), repeat=2):
        norm = (z[0]**2+z[1]**2) % p
        if not norm:
            continue
        a = mul(z, z)
        b = mul(a, a)
        vertex = mul(mul(b, b), (pow(norm, -4, p), 0))
        fourth.setdefault(vertex, set()).add(b)
    assert len(fourth) == (p-(-1)**(p//2))//4

    rows = [set(), set()]
    for u, x in product(fourth, repeat=2):
        r, s = u
        t, h = x
        vs = [v for v in fourth if (2*(t*v[1]-s*v[0])-3*s*t-r*h) % p == 0]
        ws = [w for w in fourth if (2*(r*w[1]-h*w[0])+s*t+3*r*h) % p == 0]
        a = mul(u, x)
        for v, w in product(vs, ws):
            b = mul(v, w)
            if mul((2, 0), sub(mul(a, b), (1, 0))) != mul(add(u, x), sub(v, w)):
                continue
            if mul((2, 0), sub(b, a)) != mul(sub(u, x), add(v, w)):
                continue
            rows[0].add((v, (t, -s)))
            rows[1].add((w, (r, -h)))
    return [{mul(a, b) for v, a in row for b in fourth[v]} for row in rows]


def search(values, radius):
    assert values[3] == {(1, 0), (2, 0)}
    assert values[5] == {(1, 0)}
    # Conjugation permits positive imaginary part. Lift the real coordinate
    # from 1 modulo 80 for each positive imaginary multiple of 480.
    lifts = []
    m = 80
    for p in (7, 13, 17, 41):
        choices = [[] for _ in range(p)]
        for x, y in values[p]:
            choices[y].append(x)
        lifts.append((m, p, pow(m, -1, p), choices))
        m *= p
    tests = [97, 73, 89, 3, 233, 11, 31, 23, 47, 59, 83, 107, 19, 131]
    hits = []
    count = 0
    for y in range(480, radius+1, 480):
        xs = [1]
        for a, p, b, choices in lifts:
            xs = [x+a*((t-x)*b % p) for x in xs for t in choices[y % p]]
        d = isqrt(radius**2-y**2)
        for t in xs:
            for x in range((t+d) % m-d, d+1, m):
                count += 1
                if all((x % p, y % p) in values[p] for p in tests):
                    hits.append((x, y))
    return count, hits


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    data = {p: tables(p) for p in PRIMES}
    for side, r in enumerate((113**2, 1777**2)):
        n, points = search({p: row[side] for p, row in data.items()}, r)
        assert all(x*x+y*y == r*r for x, y in points)
        print(r, n, points)
