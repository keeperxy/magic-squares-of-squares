"""One balanced edge, three full rows, m=3 and opposite corner signs."""
from flint import nmod_poly

import advance_edge as edge
import advance_jets as jets

# Each term is an exponent shift (n, j, l, h) and its coefficient.
EQUATIONS = (
    [(n, 0, l, h, 2) for n in (1, -1) for l, h in ((0, 0), (1, 2))]
    + [(0, 2, 0, 0, -4), (0, -2, 1, 2, -1)],
    [(n, 0, l, h, 2*n*s) for n in (1, -1) for l, h, s in ((0, 0, 1), (1, 2, -1))]
    + [(0, 2, -1, 1, -4), (0, -2, 2, 1, -1)],
)


def pivot(row, pivots):
    while row:
        k = max(row)
        c = row[k]
        if k not in pivots:
            inverse = pow(c, -1, 11)
            pivots[k] = {i: x*inverse % 11 for i, x in row.items()}
            return
        for i, x in pivots[k].items():
            value = (row.get(i, 0)-c*x) % 11
            if value:
                row[i] = value
            else:
                del row[i]


def compact_columns(nmax, depth):
    """Select a smaller subset. No assertion relies on the discarded columns."""
    cols = sorted(edge.columns('three', nmax, depth),
                  key=lambda p: (p[0], p[1], abs(p[3]), p[2]))
    index = {p: i for i, p in enumerate(cols)}
    pivots = {}
    for n, j, l, h in cols:
        if abs(j)+2*n > nmax-2 or h+2 > depth:
            continue
        for eq in EQUATIONS:
            row = {}
            for dn, dj, dl, dh, c in eq:
                p = (n+dn, j+dj, l+dl, h+dh)
                if p < (0, 0, 0, 0):
                    p = tuple(-x for x in p)
                k = index.get(p)
                if k is None:
                    break
                row[k] = (row.get(k, 0)+c*pow(2, -max(j+dj, 0), 11)) % 11
            else:
                pivot({i: x for i, x in row.items() if x}, pivots)
    return [p for i, p in enumerate(cols) if i not in pivots]


def check(nmax, depth, order, bits):
    cols = compact_columns(nmax, depth)
    jets.verify('three', edge.expand('three', depth+order), cols,
                lambda field: edge.residues('three', field), True, True, depth, order, bits)


def check_full(nmax, depth, order, bits):
    """Keep all nonpivot columns to allow shorter integer combinations."""
    cols = compact_columns(nmax, depth)
    matrix = jets.jet_matrix(edge.expand('three', depth+order), True, True, depth, order, cols)
    field = nmod_poly([1, 0, 1], 11)
    values = jets.evaluation(cols, list(edge.residues('three', field)), True)
    rows, pivot, _ = jets.select(matrix, values)
    extra = sorted(set(range(len(cols)))-set(pivot))
    selected = pivot+extra
    vec = jets.candidates(matrix, rows, pivot, extra)
    permuted = jets.restrict(matrix, range(matrix.nrows()), selected)
    assert (permuted*vec.transpose()).is_zero()
    norms = [sum(abs(int(c)) << (1+(abs(cols[k][1])+1)//2)
                 for c, k in zip(row, selected, strict=True)) for row in vec.table()]
    assert max(norms) < 1 << bits
    vals = jets.nmod_mat(values.nrows(), len(selected),
                         [r[k] for r in values.table() for k in selected], 11)
    residues = vals*jets.mod11(vec).transpose()
    assert residues.nrows() == 96 and all(any(row) for row in residues.table())
    print('full', matrix.nrows(), matrix.ncols(), vec.nrows(), residues.nrows(), 0, bits)


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Run without -O.')
    check_full(18, 30, 37, 343)
    check(20, 34, 42, 1430)
