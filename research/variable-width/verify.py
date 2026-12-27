#!/usr/bin/env python3
"""Verify the variable-width Laurent certificates without numerical fitting."""

import argparse
from collections import Counter
import json
from math import gcd, isqrt

from families import HERE, full as full_row, remaining
from faces import require
from integer_values import edge, necessary_multiple, possible
from interpolation import forced_zero
from pole_orders import Face, ZERO, expand, remove_positive_t


UNSPLIT = [[0, 1, 1, 1]]
SPLIT = [[0, 1, 1, 2], [1, 2, 1, 1]]
THREE = [[0, 1, 1, 3], [1, 3, 1, 2], [1, 2, 1, 1]]
SHAPES = ((2, 1), (2, 2), (3, 1))


def parse_terms(raw):
    terms = {}
    require(type(raw) is list and raw, "Expected polynomial terms")
    for item in raw:
        require(type(item) is list and len(item) == 5 and all(type(x) is int for x in item),
                "Malformed polynomial term")
        t, c = tuple(item[:-1]), item[-1]
        require(t > ZERO and t not in terms and c, "Invalid exponent or coefficient")
        terms[t] = c
    return terms


def verify_interval(matrix, s, interval, index, witnesses, stats):
    require(type(index) is int and 0 <= index < 3, "Invalid residue index")
    full = full_row(matrix)
    require(not full or index != 2, "No residue on a full row")
    faces = [Face(matrix, s, i, interval) for i in range(2 if full else 3)]
    require(type(witnesses) is list and witnesses, "Missing interval witnesses")
    common = 0
    for parity, raw, primes in witnesses:
        require(type(parity) is int and parity in (1, -1), "Invalid parity")
        terms = parse_terms(raw)
        if full:
            require(all(t[3] == 0 for t in terms), "Use of full generator")
        poly = expand(terms, parity)
        first = remove_positive_t(poly, matrix, s) if not interval[0] else poly
        residues = [face.reduce(poly if j else first) for j, face in enumerate(faces)]
        if type(primes) is int:
            values = forced_zero(matrix, s, parity, terms, primes)
            stats["interpolated"] += 1
        else:
            require(type(primes) is list and all(type(p) is int for p in primes) and
                    primes == sorted(set(primes)), "Invalid sieve list")
            values = possible(matrix, s, parity, terms, primes)
            stats["sieved"] += bool(primes)
        bound = necessary_multiple(faces[index], residues[index], values, parity, index)
        common = gcd(common, bound)
        stats["witnesses"] += 1
    step = 8 if edge(matrix[index]) else 4
    require(common and all(common % (p*p) or any(p % d == 0 for d in range(3, isqrt(p)+1, 2))
                           for p in range(step+1, isqrt(common)+1, step)),
            "A possible split prime square remains")
    stats["intervals"] += 1


def verify(h, l):
    stats = Counter()
    partitions = (UNSPLIT, SPLIT, THREE) if (h, l) == (3, 1) else (UNSPLIT, SPLIT)
    path = HERE / "data" / f"k-{h}-{l}.jsonl"
    with path.open(encoding="ascii") as stream:
        for i, (matrix, s) in enumerate(remaining(h, l, stats), start=1):
            m, signs, patches = json.loads(next(stream))
            require(all(type(x) is int for row in (*m, signs) for x in row) and
                    m == list(map(list, matrix)) and signs == list(s), "Out of order")
            bounds = [u[0] for u in patches]
            require(bounds in partitions and
                    all(type(x) is int for b in bounds for x in b), "Incomplete intervals")
            try:
                for patch in patches:
                    verify_interval(matrix, s, *patch, stats)
            except Exception as exc:
                raise ValueError(f"{path.name} line {i}, {matrix}, {s}") from exc
        require(not stream.read(), "Extra data after the last certificate")
    # Each omitted ratio has a separate fixed-width proof.
    require(sum(stats[key] for key in ("unsigned", "constant", "linear", "signed",
                                       "unequal", "full", "zero", "wide"))
            == 8*stats["patterns"], "Incomplete census")
    print(f"Verified (k,{h},{l}) on the open intervals")
    keys = ("patterns", "unsigned", "constant", "linear", "signed", "unequal",
            "zero", "full", "wide", "intervals", "witnesses", "sieved", "interpolated")
    for k in keys:
        if stats[k]:
            print(f"{stats[k]:6d}  {k}")
    cutoffs = "2, 3" if THREE in partitions else "2"
    print(f"Also apply the fixed-width arguments for k = {cutoffs}.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--widths", type=int, nargs=2)
    options = parser.parse_args()
    for shape in ([tuple(options.widths)] if options.widths else SHAPES):
        require(shape in SHAPES, "Unexpected width list")
        verify(*shape)
