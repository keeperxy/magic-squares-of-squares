"""Check the signed exclusions using only Python's standard library."""

import argparse
import json
from collections import Counter
from functools import cache
from itertools import product
from math import gcd, isqrt
from pathlib import Path

from census import SHAPES, census
from faces import cancel, cross, dot, equations, require, v2


@cache
def circle(p):
    require(3 < p < 200 and p % 4 == 3 and
            all(p % q for q in range(2, isqrt(p) + 1)), "Expected an inert prime")

    def multiply(a, b):
        x, y = a
        u, v = b
        return ((x*u - y*v) % p, (x*v + y*u) % p)

    squares = {multiply(z, z) for z in product(range(p), repeat=2)
               if dot(z, z) % p == 1}
    for base in sorted(squares):
        powers = [(1, 0)]
        for _ in range(len(squares) - 1):
            powers.append(multiply(powers[-1], base))
        if set(powers) == squares and multiply(powers[-1], base) == (1, 0):
            return tuple(y for x, y in powers)
    raise ValueError("Square subgroup generator not found")


def check_values(m, s, terms, primes):
    # Changing every phase to its inverse changes the sign of the value.
    length = sum(abs(c) for _, c in terms)
    values = set(range(24, length, 24))
    for p in primes:
        sine = circle(p)
        order = len(sine)
        residues = set()
        for t in product(range(order), repeat=3):
            a, b, c, d = (sign * sine[dot(n, t) % order]
                          for sign, n in zip(s, zip(*m)))
            if (a+b-c) % p == (a-b-d) % p == 0:
                residues.add(sum(z * sine[dot(n, t) % order] for n, z in terms) % p)
        values = {v for v in values if v % p in residues}
    require(not values, "A nonzero integer value survived the sieve")


def check_signed(m, s, proof):
    eq = equations(m, s)
    u, v = (tuple(dot(row, tuple(a*b for a, b in zip(s, rel))) for row in m)
            for rel in ((1, 1, -1, 0), (1, -1, 0, -1)))
    uv = cross(u, v)
    if "tangent" in proof:
        require(set(proof) == {"tangent"} and type(proof["tangent"]) is int,
                "Invalid tangent certificate")
        require(any(uv) and any(dot(uv, n) == 0 for n in list(zip(*m))[:2]),
                "Expected a zero corner on the tangent")
        gap = v2(gcd(*uv)) - v2(gcd(*u, *v))
        require(gap == proof["tangent"] and gap < 5, "Tangent does not imply uniqueness")
        return "tangent"

    require(set(proof) == {"terms", "primes"} and
            all(type(p) is int for p in proof["primes"]) and
            all(len(row) == 4 for row in proof["terms"]), "Invalid Laurent certificate")
    terms = [(tuple(row[:3]), row[3]) for row in proof["terms"]]
    require(terms and all(any(n) and c and all(type(t) is int for t in (*n, c))
                          for n, c in terms), "Invalid Laurent term")
    for i in range(3):
        cancel(eq, terms, i)
    check_values(m, s, terms, proof["primes"])
    w = tuple(sum(c * n[j] for n, c in terms) for j in range(3))
    minors = (*uv, *cross(v, w), *cross(w, u))
    require(v2(dot(uv, w)) < 5 + v2(gcd(*minors)), "Insufficient 2-adic precision")
    return "Laurent"


def distinct_keys(pairs):
    data = dict(pairs)
    require(len(data) == len(pairs), "Duplicate certificate key")
    return data


def verify(path):
    records = {}
    with path.open(encoding="utf-8") as file:
        for line in file:
            record = json.loads(line, object_pairs_hook=distinct_keys)
            require(set(record) == {"matrix", "signs", "proof"}, "Invalid record")
            m, s = tuple(map(tuple, record["matrix"])), tuple(record["signs"])
            require(all(type(x) is int for row in (*m, s) for x in row),
                    "Expected integer entries")
            require((m, s) not in records, "Duplicate signed system")
            records[m, s] = record["proof"]

    for shape in SHAPES:
        stats, systems = census(shape)
        print(f"{shape} {dict(stats)}", flush=True)
        methods = Counter()
        for m, s in systems:
            require((m, s) in records, f"Missing signed system {m}, {s}")
            try:
                method = check_signed(m, s, records.pop((m, s)))
            except ValueError as exc:
                raise ValueError(f"{m}, {s} failed verification") from exc
            methods[method] += 1
        print(f"{shape} verified {dict(methods)}", flush=True)
    require(not records, "Unexpected signed systems in the certificate file")
    print("Both classifications complete, no signed systems left.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, nargs="?",
                        default=Path(__file__).with_name("certificates.jsonl"))
    verify(parser.parse_args().file)
