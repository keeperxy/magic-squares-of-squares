"""Finite adjudication of the listed two-edge cases. See two-edges.md."""

from collections import Counter

from half_lift import bounded, certificate, signed_jets, weighted
from half_sections import section_basis
from midpoint import SIGNS, require
from sections import orbits, with_constant


DEGREES = {
    '----/--0+/--+0/-+-+': 10,
    '----/--++/-+-0/-+0-': 12,
    '----/--++/-+-0/-++0': 12,
}


def normalized(pattern):
    """Use the fixed switch of the second column."""
    return tuple(tuple(('-0+'.index(c)-1) * (-1 if j == 1 else 1)
                       for j,c in enumerate(row)) for row in pattern.split('/'))


def prove():
    status = Counter()
    unresolved = 0
    for pattern, degree in DEGREES.items():
        matrix = normalized(pattern)
        total = 0
        for sign in (1,-1):
            m = int(sign < 0)
            representatives = list(orbits(matrix))
            require(len(representatives) == 2)
            for i, representative in enumerate(representatives):
                for epsilon in SIGNS:
                    parts, U = section_basis(matrix, representative, degree, m, epsilon)
                    terms = [(v,k) for d,k in parts for v in with_constant(d)]
                    W = weighted(terms, U)
                    gram = W*W.transpose()
                    for choice, jets in signed_jets(parts, U, sign):
                        Q, records = bounded(W, gram, jets)
                        result = certificate(U, terms, choice, Q, records)
                        if result:
                            status[result] += 1
                        else:
                            print('Unresolved', pattern, i, epsilon, choice, flush=True)
                            unresolved += 1
                        total += 1
                    print(pattern, 'm', m, 'branch', i, 'epsilon', epsilon,
                          'sections', U.nrows(), 'checked', total, flush=True)
        require(total == 128)
    print('Certificates by depth and method', sorted(status.items()))
    print('Certified', sum(status.values()), 'unresolved', unresolved)
    require(not unresolved)


if __name__ == '__main__':
    prove()
