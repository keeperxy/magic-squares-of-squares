"""Eliminate positive Laurent layers along a coordinate with a triangular face."""

from collections import Counter
from fractions import Fraction


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1],
            a[2]*b[0] - a[0]*b[2],
            a[0]*b[1] - a[1]*b[0])


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b, strict=True))


def neg(a):
    return tuple(-x for x in a)


def v2(nonzero):
    require(nonzero, "Expected a nonzero minor")
    return (nonzero & -nonzero).bit_length() - 1


def equations(m, s):
    # Coefficient pair of each monomial in the two Laurent equations.
    eq = {}
    for j, column in enumerate(zip(*m)):
        pair = (s[j] * (1, 1, -1, 0)[j], s[j] * (1, -1, 0, -1)[j])
        eq[column] = pair
        eq[neg(column)] = neg(pair)
    require(len(eq) == 8, "Repeated or zero column")
    return eq


def cancel(eq, terms, i, parity=-1):
    """Eliminate positive powers in the whole polynomial, highest layer first."""
    if not any(n[i] for n, c in terms):
        return
    k = max(n[i] for n in eq)
    face = [n for n in eq if n[i] == k]
    require(len(face) == 3, "The reduction uses an exceptional row")
    ref = face[2]
    u, v = sub(face[0], ref), sub(face[1], ref)
    area = cross(u, v)[i]
    require(area, "The leading monomials must span a triangle")
    # Eliminate one of the three leading terms from the two equations.
    relations = []
    for omit in (face[1], face[0]):
        a, b = eq[omit]
        rel = {n: b*x - a*y for n, (x, y) in eq.items() if b*x != a*y}
        require({n for n in rel if n[i] == k} == set(face) - {omit},
                "Expected precisely two terms on the face")
        require(all(abs(rel[n]) in (1, 2) for n in rel if n[i] == k),
                "Only division by powers of two is allowed")
        relations.append(rel)

    height = max(abs(n[i]) for n, c in terms)
    layers = [Counter() for _ in range(height + 1)]
    for n, c in terms:
        if n[i] > 0:
            layers[n[i]][n] += c
        elif n[i] < 0:
            layers[-n[i]][neg(n)] += parity * c
    for degree in range(height, 0, -1):
        residual = Counter()
        for n, coefficient in layers[degree].items():
            if not coefficient:
                continue
            # Move to one representative of this lattice class. Translation
            # replaces one current term and adds only strictly lower terms.
            coords = (cross(n, v)[i] // area, cross(u, n)[i] // area)
            for j, steps in enumerate(coords):
                rel = relations[j]
                src, dst = (face[j], ref) if steps > 0 else (ref, face[j])
                for _ in range(abs(steps)):
                    shift = sub(n, src)
                    factor = -Fraction(coefficient, rel[src])
                    for r, value in rel.items():
                        new_degree = r[i] + shift[i]
                        if 0 < new_degree < degree:
                            e = tuple(a + b for a, b in zip(r, shift))
                            layers[new_degree][e] += factor * value
                    n = sub(n, sub(src, dst))
                    coefficient = factor * rel[dst]
            residual[n] += coefficient
        require(not any(residual.values()), f"Uncancelled pole on row {i}, degree {degree}")
