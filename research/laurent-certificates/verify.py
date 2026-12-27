#!/usr/bin/env python3
"""Replay the three-row proof from integer polynomials and a fresh census."""

import argparse
from collections import Counter
import json
from pathlib import Path

from dyadic import direct, obstruction
from integrality import integral
from patterns import census, equations, signed_columns, SIGNS


HERE = Path(__file__).resolve().parent
WIDTHS = ((2, 1, 1),)


def path(widths):
    return HERE / "data" / ("-".join(map(str, widths)) + ".jsonl")


def decode(proof):
    if not isinstance(proof, list) or len(proof) < 3:
        raise ValueError("Expected a nonempty polynomial")
    radius, parity, *entries = proof
    if type(radius) is not int or radius < 0:
        raise ValueError("Invalid translation radius")
    if type(parity) is not int or parity not in (1, -1):
        raise ValueError("Invalid parity")
    terms = {}
    for entry in entries:
        if len(entry) != 4 or any(type(t) is not int for t in entry):
            raise ValueError("Nonintegral term")
        x, y, z, c = entry
        e = (x, y, z)
        if e <= (0, 0, 0) or not c or e in terms:
            raise ValueError("Invalid or repeated exponent")
        terms[e] = c
    return radius, parity, terms


def check(matrix, signs, proof):
    columns = signed_columns(matrix, signs)
    rows = equations(columns)
    reason = direct(rows)
    if proof == []:
        if not reason:
            raise ValueError("Missing certificate")
        return reason
    if reason:
        raise ValueError("Unexpected polynomial for a direct case")
    radius, parity, terms = decode(proof)
    if not integral(rows, radius, parity, terms):
        raise ValueError("No half-space reduction")
    reason = obstruction(columns, rows, parity, terms)
    if not reason:
        raise ValueError("No local contradiction")
    return reason


def verify(widths, source):
    matrices = census(widths)
    counts = Counter()
    for i, (m, line) in enumerate(zip(matrices, source, strict=True)):
        matrix, proofs = json.loads(line)
        if matrix != list(map(list, m)):
            raise ValueError(f"Incorrect class at position {i}")
        for signs, proof in zip(SIGNS, proofs, strict=True):
            try:
                counts[check(m, signs, proof)] += 1
            except ValueError as error:
                raise ValueError(f"Class {i}, signs {signs}, {error}") from error
    print(f"{widths}  {len(matrices)} matrices, {counts.total()} signed cases")
    for method, n in sorted(counts.items()):
        print(f"  {n:5}  {method}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--widths", nargs=3, type=int)
    args = parser.parse_args()
    for widths in ([tuple(args.widths)] if args.widths else WIDTHS):
        with path(widths).open(encoding="utf-8") as source:
            verify(widths, source)


if __name__ == "__main__":
    main()
