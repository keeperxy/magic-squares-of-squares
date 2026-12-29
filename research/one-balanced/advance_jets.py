"""Shared routines for the balanced-prime jet certificates. Use python-flint 0.9.0."""

from functools import cache
from math import lcm

from flint import fmpz_mat, fmpz_poly, nmod_mat, nmod_poly

ZERO = fmpz_poly([])
ONE = fmpz_poly([1])
Z = fmpz_poly([0, 1])


def half(f):
    a = f // 2
    assert 2*a == f
    return a


def convolution(a, b, j, interior=False):
    indices = range(1, j) if interior else range(j + 1)
    return sum((a[i] * b[j-i] for i in indices), ZERO)


def append_inverse(a, inverse, j):
    inverse.append(-sum((a[i] * inverse[j-i] for i in range(1, j+1)), ZERO))


def append_root(a, root, j):
    root.append(half(a[j] - convolution(root, root, j, True)))


def jet_matrix(initial, shifted, edge, depth, order, cols):
    """Integer columns of 16^depth times each trace, in q=t/16 and w."""
    length = depth + order
    assert depth < order

    @cache
    def series(m, n):
        if (m, n) in initial:
            return initial[m, n]
        if n and m:
            a, b = series(m, 0), series(0, n)
        else:
            a, b = series(m//2, n//2), series(m-m//2, n-n//2)
        return [convolution(a, b, j) for j in range(length)]

    @cache
    def coefficients(m, n):
        return [[(u-j if shifted else u, x)
                 for u, x in enumerate(f.coeffs()) if x]
                for j, f in enumerate(series(m, n))]

    def terms(n, m, l, h):
        for sign in (1, -1):
            scale = 2**(4*(depth + sign*h) + (max(0, sign*m) if edge else 0))
            for i, line in enumerate(coefficients(sign*m, sign*n)[:order-sign*h]):
                for k, x in line:
                    yield (i + sign*h, k + sign*l), x*scale

    rows = sorted({i for c in cols for i, _ in terms(*c)})
    matrix = fmpz_mat(len(rows), len(cols))
    index = {x: j for j, x in enumerate(rows)}
    for j, c in enumerate(cols):
        for row, x in terms(*c):
            i = index[row]
            matrix[i, j] = matrix[i, j] + x
    return matrix


def evaluation(cols, residues, edge):
    """Half the trace modulo 11. The inputs have order dividing 12, except D."""
    field = nmod_poly([1, 0, 1], 11)
    rows = []
    for t, a, w, b in residues:
        row = []
        for n, j, l, h in cols:
            value = (pow(a, j % 120, field) * pow(b, n % 12, field)
                     * pow(w, l % 12, field) * pow(t, h % 12, field)) % field
            scale = pow(2, max(j, 0), 11) if edge else 1
            row.append(int(value[0])*scale % 11)
        rows.append(row)
    return nmod_mat(rows, 11)


def mod11(a):
    m = nmod_mat(a.nrows(), a.ncols(), 11)
    for i in range(a.nrows()):
        for j in range(a.ncols()):
            m[i, j] = int(a[i, j] % 11)
    return m


def echelon(m):
    reduced, rank = m.rref(inplace=True)
    j = 0
    pivots = []
    for i in range(rank):
        while not reduced[i, j]:
            j += 1
        pivots.append(j)
        j += 1
    return reduced, pivots


def select(a, values):
    """Select a small set of columns using the evaluation rows."""
    mod = mod11(a)
    _, rows = echelon(mod.transpose())
    reduced, pivot = echelon(mod)
    factor = nmod_mat(values.nrows(), reduced.nrows(), 11)
    for i in range(values.nrows()):
        for j, k in enumerate(pivot):
            factor[i, j] = values[i, k]
    _, extra = echelon(values - factor * reduced)
    return rows, pivot, extra


def restrict(a, rows, cols):
    return fmpz_mat(len(rows), len(cols), [a[i, j] for i in rows for j in cols])


def candidates(a, rows, pivot, extra):
    """Find short relations on the selected rows. Verification is separate."""
    n, m = len(pivot), len(extra)
    x = restrict(a, rows, pivot).solve(restrict(a, rows, extra))
    den = lcm(*(int(v.denominator) for v in x.entries()))
    kernel = fmpz_mat(n + m, m)
    for i in range(n):
        for j in range(m):
            kernel[i, j] = int(den*x[i, j])
    for j in range(m):
        kernel[n+j, j] = -den
    basis = restrict(kernel.hnf(), range(m), range(m))
    coords = basis.transpose().solve(kernel.transpose())
    assert all(v.denominator == 1 for v in coords.entries())
    return fmpz_mat(m, n+m, [int(v) for v in coords.entries()]).lll()


def verify(label, initial, cols, residues, shifted, edge, depth, order, limit, special=None, cap=None):
    """Check all used equations, size bounds and nonvanishing certificates."""
    a = jet_matrix(initial, shifted, edge, depth, order, cols)
    field = nmod_poly([1, 0, 1], 11)
    tuples = list(residues(field))
    values = evaluation(cols, tuples, edge)
    rows, pivot, extra = select(a, values)
    extra = extra[:cap]
    selected = pivot + extra
    small = [cols[j] for j in selected]
    r = candidates(a, rows, pivot, extra)
    # Check every Laurent coefficient on the complete matrix over Z.
    errors = restrict(a, range(a.nrows()), selected) * r.transpose()
    good = []
    for err, coeff in zip(errors.transpose().table(), r.table(), strict=True):
        if any(err):
            continue
        size = sum(abs(int(x)) << (1 + ((abs(j)+1)//2 if edge else 0))
                   for (_, j, _, _), x in zip(small, coeff))
        if size < 2**limit:
            good.append(coeff)
    assert good
    ev = nmod_mat(values.nrows(), len(selected),
                  [row[i] for row in values.table() for i in selected], 11)
    nonzero = ev * mod11(fmpz_mat(good)).transpose()
    missing = [t for t, row in zip(tuples, nonzero.table()) if not any(row)]
    if missing:
        assert special is not None
        special(small, good, missing, field)
    print(label, a.nrows(), len(cols), len(good), len(tuples), len(missing), limit, flush=True)
