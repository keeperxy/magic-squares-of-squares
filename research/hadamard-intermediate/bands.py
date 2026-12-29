"""Verify the proposed interval exclusion in bands.md. AI-generated, unrefereed.

Only the free coordinates of each witness are stored. Modular linear algebra
recovers a candidate vector. The proof checks on it are exact over Z.
"""

from itertools import product
import json
from math import gcd
from pathlib import Path

from flint import fmpz_mat, nmod_mat

import check as series
from check import check
from small_gaps import FLOOR, TOP, small_gaps


MODULI = (2305843009213693951, 2305843009213693921, 2305843009213693907,
          2305843009213693723, 2305843009213693693, 2305843009213693669)


def joint(i, j, d, e, radius):
    """Selected exponent vectors of U_i^a U_j^b M^t."""
    for a, b, t in product(range(d+1), range(-e, e+1), range(-radius, radius+1)):
        if (a, b, t) <= (0, 0, 0):
            continue
        if a == 0 or b <= 1-e or (a == 1 and (b, t) < (1, 0)):
            yield {tuple(t+a*(p in (0, i+1))+b*(p in (0, j+1))
                         for p in range(4)): 1}


def cases():
    """Each key specifies the slots and the slope ranges, without search sizes."""
    for slots in series.PATTERNS:
        for i, j in product(range(3), repeat=2):
            if i == j:
                continue
            for b in (5, 7):
                for a in range(3, b+1, 2):
                    if a < b or i < j:
                        yield slots, i, j, a, a+2, b, b+2, b
        for i in range(3):
            for a in range(3, 6):
                yield slots, i, a, a+1, 9


def split(record):
    """Return coverage key, basis description, gain and witness data."""
    slots, *params, gain, data = record
    check(len(slots) == 3 and all(type(x) is int for x in [*slots, *params, gain]))
    check(gain >= 1)
    if len(params) == 10:
        i, j, low, high, lo2, hi2, other, d, e, radius = params
        return (tuple(slots), *params[:7]), (i, j, d, e, radius), gain, data
    i, low, high, other, d, radius = params
    return (tuple(slots), *params[:4]), (i, d, radius), gain, data


def prepare(basis):
    # Table rows only depend on this basis and the individual group.
    series.coefficient.cache_clear()
    if len(basis) == 5:
        series.use(list(joint(*basis)))
    else:
        series.use(series.projected(*basis))


def constraints(key, gain):
    """Forbidden coefficients for all three groups and one target row."""
    slots, i = key[:2]
    if len(key) == 8:
        _, _, j, low, high, lo2, hi2, other = key
        limits = {i: (low, high), j: (lo2, hi2)}
        target = 3-i-j
    else:
        _, _, low, high, other = key
        limits = {i: (low, high)}
        target = (i+1) % 3
    rows = []
    for group, slot in enumerate(slots):
        low, high = limits.get(group, (other, None))
        table = series.table(group, slot, low, high, gain)
        for (x, y), row in table.items():
            if x < 0 and high is None:
                rows.append(row)
            elif (2*(high if x < 0 else low)-1)*x+y < gain:
                rows.append(row)
        if group == target:
            check(high is None)
            leading = table[0, gain]
    return fmpz_mat(rows), leading


def unpack(matrix, data, bound):
    """Lift kernel coordinates in the free-column order of row reduction."""
    count = len(data)
    check(count > 0 and all(type(x) is int for row in data for x in row))
    n = matrix.ncols()
    coeffs = [[0]*n for _ in range(count)]
    modulus = 1
    for p in MODULI:
        kernel, dim = nmod_mat(matrix, p).nullspace()
        check(dim > 0 and all(len(row) == dim for row in data))
        # FLINT puts the basis into the first dim columns.
        values = fmpz_mat([row + [0]*(n-dim) for row in data])
        residues = (kernel*nmod_mat(values.transpose(), p)).transpose()
        inverse = pow(modulus, -1, p)
        for row, res in zip(coeffs, residues.tolist(), strict=True):
            for a, v in enumerate(res):
                row[a] += modulus*(((int(v)-row[a])*inverse) % p)
        modulus *= p
        if modulus > 2*bound:
            break
    check(modulus > 2*bound)
    return [[x if 2*x < modulus else x-modulus for x in row] for row in coeffs]


def verify(matrix, leading, gain, data):
    bound = 24 * FLOOR**(2*gain)
    rows = unpack(matrix, data, bound)
    check((matrix*fmpz_mat(rows).transpose()).is_zero())
    divisor = 0
    for row in rows:
        check(sum(abs(x)*y for x, y in zip(row, series.costs, strict=True)) < bound)
        value = sum(x*int(y) for x, y in zip(row, leading, strict=True))
        divisor = gcd(divisor, value)
    check(divisor > 0)
    for p in (2, 3, 7, 11, 19, 23, 31, 43):
        while divisor % p == 0:
            divisor //= p
    check(divisor == 1)
    return len(rows)


def main():
    check(TOP >= 9)
    small_gaps()
    required = set(cases())
    basis = None
    count = boxes = 0
    with Path(__file__).with_name("bands.jsonl").open(encoding="ascii") as f:
        for line in f:
            key, new_basis, gain, data = split(json.loads(line))
            required.remove(key)
            if new_basis != basis:
                basis = new_basis
                prepare(basis)
            matrix, leading = constraints(key, gain)
            count += verify(matrix, leading, gain, data)
            boxes += 1
    check(not required)
    print(f"Verified {boxes} boxes using {count} Laurent expressions.")


if __name__ == "__main__":
    main()
