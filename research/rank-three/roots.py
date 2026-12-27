"""Verify every local root choice and its assumption on group multiplicities."""

from itertools import product

from models import MAX_TOTAL, coordinates
from dyadic import primitive
from faces import equations as laurent_equations, require
from local import mixed, whole
from patterns import equations, orient, scale, signed_columns
from poles import eliminate, face_root, lifted, projected, remove_factors, split_edges
from sieve import projected_points, triples


def sieve_primes(record):
    primes = record["primes"]
    require(type(primes) is list and all(type(p) is int for p in primes) and
            primes == sorted(set(primes)), "Malformed sieve list")
    return primes


def records(proof, options, dimension):
    """Match the ordered Cartesian product of the root sets exactly."""
    for choice, record in zip(product(*options), proof["cases"], strict=True):
        require(set(record) == {"roots", "terms", "primes"} and
                all(type(t) is int for t in record["roots"]) and tuple(record["roots"]) == choice,
                "Missing or out-of-order local roots")
        values = []
        seen = set()
        for item in record["terms"]:
            require(type(item) is list and len(item) == dimension+2 and
                    all(type(x) is int for x in item), "Malformed term")
            n, kind, c = tuple(item[:-2]), item[-2], item[-1]
            require(n > (0,)*dimension and kind in (0, 1) and c and (n, kind) not in seen,
                    "Repeated or invalid term")
            seen.add((n, kind))
            values.append((n, kind, c))
        require(values, "Missing terms")
        yield choice, values, sieve_primes(record)


def check_branches(basis, signs, coords, rows, proof):
    unchanged = {"type", "basis", "cases", "directions"}
    require(set(proof) in (unchanged, unchanged | {"factors"}), "Unexpected branch data")
    h = remove_factors(eliminate(basis, signs), proof.get("factors", []))
    options = split_edges(h, coords)
    directions = list(map(tuple, proof["directions"]))
    require(directions and directions == sorted(set(directions)) and
            all(all(type(t) is int for t in v) and v in options for v in directions),
            "Invalid or repeated split direction")
    edges = {v: options[v] for v in directions}
    for choice, values, primes in records(proof, edges.values(), 2):
        projected(h, coords, values, dict(zip(edges, choice)))
        mixed(basis, signs, rows, values, primes, True, h if proof.get("factors") else None)
    projected_points.cache_clear()
    return {i for i, v in enumerate(coords) if any(v[:2]) and orient(primitive(v[:2])) in edges}


def check_edges(basis, signs, coords, columns, rows, proof):
    require(set(proof) == {"type", "basis", "cases", "rows", "deltas", "half"},
            "Unexpected edge data")
    half = proof["half"]
    require(type(half) is bool, "Expected a half-phase flag")
    eq = laurent_equations(tuple(scale(2, r) for r in basis) if half else basis, signs)
    indices = proof["rows"]
    require(indices and indices == sorted(set(indices)) and
            all(type(i) is int and 0 <= i < len(coords) for i in indices), "Invalid row list")
    deltas = tuple(map(tuple, proof["deltas"]))
    options = []
    for index, delta in zip(indices, deltas, strict=True):
        require(len(delta) == 3 and all(type(t) is int for t in delta), "Malformed bisector")
        start = face_root(eq, coords[index], delta)
        options.append((start, start+2))

    for choice, values, primes in records(proof, options, 3):
        selections = {i: (d, t) for i, d, t in zip(indices, deltas, choice)}
        lifted(eq, coords, values, selections)
        kinds = {kind for n, kind, c in values}
        if len(kinds) == 1 and (not half or all(x % 2 == 0 for n, _, _ in values for x in n)):
            divisor = 2 if half else 1
            terms = {tuple(x // divisor for x in n): c for n, kind, c in values}
            whole(basis, signs, columns, rows, 1-2*kinds.pop(), terms, primes)
        else:
            mixed(basis, signs, rows, values, primes, half)
    triples.cache_clear()
    return set(indices)


def selection(matrix, signs, proof):
    basis = tuple(map(tuple, proof["basis"]))
    coords = coordinates(matrix, basis)
    columns = signed_columns(basis, signs)
    rows = equations(columns)
    if proof["type"] == "branches":
        return check_branches(basis, signs, coords, rows, proof)
    require(proof["type"] == "edges", "Expected a local square-root proof")
    return check_edges(basis, signs, coords, columns, rows, proof)


def cover(shape, matrix, signs, proof):
    """Every possible set of repeated groups must avoid one selection."""
    if proof["type"] == "cover":
        require(set(proof) == {"type", "alternatives"}, "Unexpected cover data")
        proofs = proof["alternatives"]
    else:
        proofs = [proof]
    needed = [selection(matrix, signs, p) for p in proofs]
    for mask in product((False, True), repeat=len(shape)):
        repeated = {i for i, flag in enumerate(mask) if flag}
        if sum(shape) + sum(shape[i] for i in repeated) <= MAX_TOTAL:
            require(any(repeated.isdisjoint(group) for group in needed),
                    f"Uncovered repeated groups {repeated}")
    return {"branches": "projected square roots", "edges": "triangular square roots",
            "cover": "multiple group distributions"}[proof["type"]]
