"""Exact open-cone certificates for the four sign pairs. Proposed, AI-generated, unrefereed."""

from collections import Counter, defaultdict
from functools import cache, lru_cache
from itertools import product
import json
from math import isqrt
from pathlib import Path

from verify import (INDICES, PAIRS, SIGNS, census, congruent, degrees, determinant,
                    ordered, parse, prototype, quadrant, require, residue, sub)


ZERO = (0, 0, 0)
SHORT = ((0, 1), (1, 4))
LONG = ((1, 4), (1, 2))
NEXT = ((1, 5), (1, 4))
SMALL = ((0, 1), (1, 5))
DEEP = ((1, 6), (2, 9))
LOW = ((0, 1), (1, 6))
SEVENTH = ((1, 7), (1, 6))
TINY = ((0, 1), (1, 7))
EIGHTH = ((1, 8), (2, 13))
RANGES = {"both": (LONG, LONG), "one": (SHORT, LONG), "next": (SHORT, NEXT),
          "deep": (SMALL, DEEP), "border": (DEEP, DEEP), "seventh": (LOW, SEVENTH),
          "eighth": (TINY, EIGHTH), "tie": (EIGHTH, EIGHTH)}
INERT = (7, 11, 19, 23, 31, 43, 47)


def dot(a, b):
    return sum(u*v for u, v in zip(a, b, strict=True))


def edge(row, corners):
    return next(i for i, t in enumerate(row) if abs(t) == 1) not in corners


def sign(t, s):
    return (-1)**(sum(u for u, v in zip(t, s, strict=True) if v < 0) % 2)


@cache
def angles(rows, corners):
    """Possible signs and sines divided by 8, reduced modulo 8."""
    span = {ZERO}
    for row in rows:
        unit = 2 if edge(row, corners) else 1
        for marker in (1, 2):
            c = [unit * ((t == marker) - (t == -marker)) for t in row]
            v = tuple(x-c[0] for x in c[1:])
            span = {tuple((x+j*y) % 8 for x, y in zip(t, v))
                    for t in span for j in range(8)}

    out = []
    for s in SIGNS:
        d = [v*s[i]*s[j] for v, (i, j) in zip(prototype(corners), PAIRS)]
        for t in span:
            q = (0,) + t
            if sum(c*(q[i]-q[j]) for c, (i, j) in zip(d, PAIRS)) % 8 == 0:
                out.append((s[1:], t))
    return out


def small_classes(rows, corners, polynomials):
    mod256 = set()
    for s, q in angles(rows, corners):
        values = [sum(c*sign(t, s)*(1-32*dot(t, q)**2) for t, c in poly.items())
                  for poly in polynomials]
        mod256.add(tuple(v % 256 for v in values))
    mod9 = {tuple(sum(c*sign(t, s[1:]) for t, c in poly.items()) % 9
                  for poly in polynomials) for s in SIGNS}
    return {256: mod256, 9: mod9}


@cache
def circle(p):
    def multiply(u, v):
        a, b = u
        x, y = v
        return (a*x-b*y) % p, (a*y+b*x) % p

    units = [(a, b) for a, b in product(range(p), repeat=2) if (a*a+b*b) % p == 1]
    squares = {multiply(z, z) for z in units}
    for g in sorted(squares):
        w = [(1, 0)]
        for _ in range(len(squares)-1):
            w.append(multiply(w[-1], g))
        if set(w) == squares and multiply(w[-1], g) == (1, 0):
            return w
    raise ArithmeticError("Missing circle generator")


@cache
def inert_ratios(p, corners):
    """The four signed phases in the physical corner and edge order."""
    points = circle(p)
    by_sine = defaultdict(list)
    for i, (_, y) in enumerate(points):
        by_sine[y].append(i)
    order = corners + tuple(i for i in INDICES if i not in corners)
    out = set()
    for a, b in product(tuple(by_sine), repeat=2):
        for choices in product(by_sine[a], by_sine[b], by_sine[(a+b) % p], by_sine[(a-b) % p]):
            w = tuple(choices[order.index(j)] for j in INDICES)
            out.add(tuple((t-w[0]) % len(points) for t in w[1:]))
    return out


def inert_classes(p, corners, polynomials):
    re = [x for x, _ in circle(p)]
    return {tuple(sum(c*re[dot(t, v) % len(re)] for t, c in poly.items()) % p
                  for poly in polynomials) for v in inert_ratios(p, corners)}


def fourth_power(row, other, h):
    """Does the binomial at this pole force 2 to be a fourth power?"""
    values = {t: degrees(row, t) for t in h}
    top = tuple(map(max, zip(*values.values())))
    a, b = (t for t, d in values.items() if d == top)
    return abs(h[a]) != abs(h[b]) and all(x % 2 == 0 for x in degrees(other, sub(a, b)))


@lru_cache(maxsize=3)
def primes(limit):
    good = bytearray([1]) * (limit+1)
    for j in range(2, isqrt(limit)+1):
        if good[j]:
            good[j*j::j] = bytearray((limit-j*j)//j+1)
    return tuple(p for p in range(5, limit+1, 4) if good[p])


def bounds(poly):
    center = poly.get(ZERO, 0)
    radius = sum(abs(c) for t, c in poly.items() if t != ZERO)
    return center-radius, center+radius


def compatible(x, y):
    """None means no restriction. The two groups need distinct primes."""
    if x == set() or y == set():
        return False
    return x is None or y is None or len(x | y) > 1


def domain(index, pair, residues, constraints, classes):
    lo = max(bounds(poly)[0] for poly in pair)
    hi = min(bounds(poly)[1] for poly in pair)
    require(lo <= hi, "Empty input interval")
    levels = [{s[index] for s in tuples} for tuples in classes.values()]
    allowed = list(zip(classes, levels))
    candidates = []
    for r, (is_edge, fourth, power) in zip(residues, constraints, strict=True):
        require(not fourth or is_edge, "Unexpected fourth-power condition")
        limit = isqrt(max(abs((r-lo).numerator), abs((r-hi).numerator)))
        if power == 4:
            limit = isqrt(limit)
        candidates.append([(p, p**power) for p in primes(limit) if (not is_edge or p % 8 == 1)
                           and (not fourth or pow(2, (p-1)//4, p) == 1)])

    allowed.sort(key=lambda t: len(t[1])/t[0])

    def possible(j):
        return all(j % p in values for p, values in allowed)

    out = {}
    checked = set()

    def check_integer(j):
        if j not in checked and possible(j):
            checked.add(j)
            choices = []
            for v, ps in zip(residues, candidates):
                n = (v-j).numerator
                choices.append({p for p, mod in ps if n % mod == 0} if n else None)
            if compatible(*choices):
                out[j] = choices

    # A zero numerator may occur even when the bounded prime list is empty.
    for r in residues:
        if r.denominator == 1 and lo <= r <= hi:
            check_integer(int(r))

    axis = min(range(2), key=lambda k: sum((hi-lo)//mod+1 for _, mod in candidates[k]))
    r, s = residues[axis], residues[1-axis]
    other = [(q, n, s.numerator * pow(s.denominator, -1, n) % n)
             for q, n in candidates[1-axis]]
    for p, m in candidates[axis]:
        first = (r.numerator * pow(r.denominator, -1, m) - lo) % m + lo
        if first > hi:
            continue
        count = (hi-first)//m + 1
        if count <= 300:
            for j in range(first, hi+1, m):
                check_integer(j)
            continue

        # Intersect a long progression with the other prime's progression
        # before enumerating, using the Chinese remainder theorem.
        for q, n, t in other:
            if p == q:
                continue
            start = (t-first) * pow(m, -1, n) % n
            if start >= count:
                continue
            for j in range(first+start*m, hi+1, m*n):
                if j in checked or not possible(j):
                    continue
                choices = out.setdefault(j, [set(), set()])
                choices[axis].add(p)
                choices[1-axis].add(q)
    return out


def intersection(options):
    active = [s for s in options if s is not None]
    return set.intersection(*active) if active else None


def possible_values(domains, classes):
    """Intersect the joint residue restrictions using bits for the second integer."""
    if len(domains) == 1:
        yield from ((j,) for j in domains[0])
        return
    first, second = domains
    values = list(second)
    masks = {}
    for modulus, table in classes.items():
        by_residue = [0]*modulus
        for i, j in enumerate(values):
            by_residue[j % modulus] |= 1 << i
        matches = [0]*modulus
        for u, v in table:
            matches[u] |= by_residue[v]
        masks[modulus] = matches
    for a in first:
        bits = (1 << len(values)) - 1
        for modulus, matches in masks.items():
            bits &= matches[a % modulus]
            if not bits:
                break
        while bits:
            i = bits.bit_length()-1
            yield a, values[i]
            bits ^= 1 << i


def verify(pattern, corners, intervals, witnesses):
    h = determinant(corners)
    rows = tuple(zip(*pattern))
    # The larger moduli are justified by the gap argument in ranges.md.
    constraints = [(edge(row, corners), fourth_power(row, rows[1-k], h),
                    4 if intervals[k] in (DEEP, SEVENTH, EIGHTH) else 2)
                   for k, row in enumerate(rows)]
    pairs, residues = [], []
    require(1 <= len(witnesses) <= 2, "Unexpected witness count")
    for first, second in witnesses:
        x, y = parse(first), parse(second)
        congruent(x, y, h)
        congruent(x, {tuple(-u for u in t): c for t, c in x.items()}, h)
        pairs.append((x, y))
        for row, poly, interval in zip(rows, (x, y), intervals, strict=True):
            if interval == SEVENTH:
                require(all(degrees(row, t) != (2, -5) for t in poly),
                        "Uncancelled term of possible degree -1")
        residues.append([residue(row, poly, h, interval)
                         for row, poly, interval in zip(rows, (x, y), intervals, strict=True)])

    polys = [min(pair, key=lambda p: sum(map(abs, p.values()))) for pair in pairs]
    classes = small_classes(rows, corners, polys)
    for p in INERT:
        classes[p] = inert_classes(p, corners, polys)
    domains = [domain(n, xy, r, constraints, classes)
               for n, (xy, r) in enumerate(zip(pairs, residues))]
    for values in possible_values(domains, classes):
        x, y = (intersection(d[j][i] for j, d in zip(values, domains)) for i in range(2))
        require(not compatible(x, y), f"Unresolved values {values}, primes {x}, {y}")


def symmetric(pattern):
    """Interchanging rows may also permute the two physical corners in the census."""
    pts = {(x, y) for x, y in pattern}
    return any({(a*y, b*x) for x, y in pattern} == pts for a, b in product((1, -1), repeat=2))


def main():
    patterns = [p for p in census() if not ordered(p) and len(set(map(quadrant, p))) == 4]
    stats = Counter()
    with Path(__file__).with_name("ranges.jsonl").open(encoding="ascii") as data:
        for label, intervals in RANGES.items():
            for pattern in patterns:
                both = intervals[0] == intervals[1]
                for switch in range(1 if both or symmetric(pattern) else 2):
                    for corners in PAIRS:
                        key, points, swap, indices, witnesses = json.loads(next(data))
                        require(key == label and tuple(map(tuple, points)) == pattern
                                and swap == switch and tuple(indices) == corners,
                                "Wrong record order")
                        verify(pattern, corners, intervals[::-1] if switch else intervals, witnesses)
                        stats[label, len(witnesses)] += 1
        require(not data.read(), "Extra certificates")
    for label in RANGES:
        print(f"{label} range, {stats[label, 1]} single and {stats[label, 2]} joint certificates")


if __name__ == "__main__":
    main()
