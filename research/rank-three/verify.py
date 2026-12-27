#!/usr/bin/env python3
"""Verify the additional rank-three width lists with integer and rational arithmetic."""

import argparse
from collections import Counter
import json

from models import IDENTITY, SHAPES, coordinates, path, relation, remaining
from dyadic import direct, height
from faces import require
from integrality import integral
from local import at_three, divided_line, inconsistent, whole
from patterns import equations, signed_columns
from poles import eliminate, projected, remove_factors, single_head, triangles
from roots import cover, sieve_primes
from sieve import exclude, triples


# Mathematical inputs for specific four- and five-group systems.
INPUTS = {
    (0, 0, 1, 2): "phase-square",
    (0, 1, 2, 3): "unequal-character",
    (0, 1, 5, 6): "unequal-character",
    (1, 1, 3, 3): "paired-six",
    (2, 2, 3, 3): "paired-six",
    (1, 1, 6, 6): "paired-six",
    (5, 5, 6, 6): "paired-six",
    (0, 1, 1, 4): "three-term-characters",
    (0, 1, 2, 2): "three-term-characters",
    (0, 2, 2, 3): "three-term-characters",
    (0, 1, 3, 4): "unequal-character",
    (1, 1, 4, 4): "paired-characters",
    (3, 3, 4, 4): "paired-characters",
}


def cited_proof(shape, matrix):
    if shape in ((2, 2, 1, 1), (2, 2, 2, 1), (2, 2, 1, 1, 1),
                 (3, 3, 1, 1), (2, 2, 2, 2), (2, 2, 2, 1, 1)):
        magnitudes = tuple(map(abs, relation(matrix)))
        key = tuple(sorted(magnitudes))
        if (key in ((0, 1, 1, 3), (0, 1, 1, 6)) and
                sorted(magnitudes[:2]) != [0, 1]):
            return "three-offsets/angular-relations"
        return INPUTS.get(key)
    return None


def polynomial(entries):
    require(type(entries) is list and entries, "Expected polynomial terms")
    result = {}
    for entry in entries:
        require(type(entry) is list and len(entry) == 4 and all(type(t) is int for t in entry),
                "Malformed polynomial entry")
        x, y, z, c = entry
        require((x, y, z) > (0, 0, 0), "Expected canonical exponent")
        require(c and (x, y, z) not in result, "Zero or duplicate term")
        result[x, y, z] = c
    return result


def check_poles(method, basis, signs, coords, terms, parity):
    if method == "triangle":
        triangles(basis, signs, coords, terms, parity)
    elif method == "projection":
        require(all(not e[2] for e in terms), "Third variable was not eliminated")
        plane = [((x, y), int(parity == -1), c) for (x, y, z), c in terms.items()]
        projected(eliminate(basis, signs), coords, plane)
    else:
        raise ValueError(f"Unknown proof type {method}")


def forced(basis, signs, coords, rows, proof):
    """Adjoin sine equations after proving each integral value must be zero."""
    extra = []
    for record in proof["witnesses"]:
        require(set(record) == {"terms", "primes"}, "Invalid forced witness")
        terms = polynomial(record["terms"])
        check_poles(proof["method"], basis, signs, coords, terms, -1)
        values = [(t, 1, c) for t, c in terms.items()]
        exclude(basis, signs, values, False, sieve_primes(record), 24, height(-1, terms))
        extra.append(terms)
    require(extra and inconsistent([*rows, *extra]), "No obstruction from forced equations")
    for j in range(len(extra)):
        require(not inconsistent([*rows, *extra[:j], *extra[j+1:]]), "Unneeded equation")


def check(shape, matrix, signs, proof):
    method = proof["type"]
    if method in ("branches", "edges", "cover"):
        return cover(shape, matrix, signs, proof)
    basis = tuple(map(tuple, proof["basis"])) if "basis" in proof else matrix
    coords = coordinates(matrix, basis)
    columns = signed_columns(basis, signs)
    rows = equations(columns)
    keys = set(proof) - {"type", "basis"}
    if method == "direct":
        require(not keys, "Unused direct data")
        reason = direct(rows)
        if reason:
            return reason
        if divided_line(rows):
            return "divided line"
        require(at_three(basis, signs), "No direct obstruction")
        return "line at 3"
    if method == "single":
        require(keys == {"factors"}, "Incorrect factor data")
        reduced = remove_factors(eliminate(basis, signs), proof["factors"])
        require(single_head(reduced, coords), "No isolated leading monomial")
        return "single leading monomial"
    if method == "forced":
        require(keys == {"witnesses", "method"}, "Incorrect forced witness data")
        forced(basis, signs, coords, rows, proof)
        return "forced sine equations"

    expected = {"terms", "parity", "primes"}
    require(keys == (expected | {"radius"} if method == "box" else expected),
            "Incorrect witness fields")
    parity = proof["parity"]
    require(type(parity) is int and parity in (1, -1), "Invalid parity")
    terms = polynomial(proof["terms"])
    if method == "box":
        radius = proof["radius"]
        require(coords == IDENTITY and type(radius) is int and radius >= 0,
                "Invalid coordinate box")
        require(integral(rows, radius, parity, terms), "No Laurent span proof")
    else:
        check_poles(method, basis, signs, coords, terms, parity)
    return method + " / " + whole(basis, signs, columns, rows, parity, terms, sieve_primes(proof))


def unique(pairs):
    result = dict(pairs)
    require(len(result) == len(pairs), "Duplicate certificate key")
    return result


def verify(shape, file):
    census, methods = Counter(), Counter()
    for matrix, signs in remaining(shape, census):
        reference = cited_proof(shape, matrix)
        if reference:
            methods["uses " + reference] += 1
            continue
        try:
            m, s, proof = json.loads(next(file), object_pairs_hook=unique)
            require(all(type(x) is int for row in (*m, s) for x in row) and
                    tuple(map(tuple, m)) == matrix and tuple(s) == signs,
                    "Missing or out-of-order signed system")
            methods[check(shape, matrix, signs, proof)] += 1
            triples.cache_clear()
        except (ValueError, KeyError, TypeError, StopIteration) as error:
            raise ValueError(f"{shape}, {matrix}, signs {signs}: {error}") from error
    require(next(file, None) is None, "Unexpected extra certificate")
    require(methods.total() == census["remaining"], "Incomplete coverage")
    print(f"{shape} {dict(census)}")
    for key, count in sorted(methods.items()):
        print(f"  {count:5}  {key}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--widths", type=int, nargs="+")
    args = parser.parse_args()
    for shape in ([tuple(args.widths)] if args.widths else SHAPES):
        require(shape in SHAPES, "Unexpected width list")
        if not path(shape).exists():
            verify(shape, iter(()))
        else:
            with path(shape).open(encoding="utf-8") as file:
                verify(shape, file)


if __name__ == "__main__":
    main()
