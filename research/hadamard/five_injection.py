"""Finite local arithmetic for the five-denominator elliptic cover.

All square-class vectors are packed in integers, with XOR as addition.
Global elements use the basis 1, w, v, wv, i, iw, iv, iwv, with
w=(1+sqrt(29))/2 and v=(1+sqrt(221))/2. See five-injection.md.
"""

from functools import partial
from itertools import product

from local_square_classes import (
    E8, I, NU, O4, O8, OMEGA, Field, Dyadic, Odd, add, bits as vector,
    check, pack, rank, scale, sub,
)

BAD = (2, 5, 7, 13, 17, 29)
FIELD = Field(29, 221, BAD)
dyadic = partial(Dyadic, FIELD, real=True)
odd = partial(Odd, FIELD, unramified={7: -1, 17: 29, 29: 221},
              ramified={13: 221, 17: 221, 29: 29})
mul, supported = FIELD.mul, FIELD.supported


def places():
    # Groups are the primes of H above one prime of the real subfield.
    yield (dyadic(1),)
    yield (dyadic(-1),)
    for p, n in ((5, 2), (7, 2), (13, 1), (17, 0), (29, 0)):
        for signs in product((1, -1), repeat=n):
            if p == 7:
                yield (odd(p, signs, base='rational'),)
            else:
                yield tuple(odd(p, signs + (i,)) for i in (1, -1))


GROUPS = tuple(places())
bits = partial(vector, groups=GROUPS, width=52)


UNITS = (
    (0, 1, 0, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 0, 0, 0),
    (1, -1, 0, 0, 0, 0, 0, 0),
    (1, 1, 0, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, -1, 0, 0, 0),
    (1, 0, 0, 0, 0, -1, 0, 0),
    (1, 0, 0, 0, 0, 1, 0, 0),
    (1, 1, 1, 0, 0, 0, 0, 0),
    (1, -1, 0, 0, -1, 0, 0, 0),
    (1, -1, 0, 0, 1, 0, 0, 0),
    (1, -1, -1, 0, 0, -1, 1, 0),
    (1, -1, -1, 0, 0, 1, -1, 0),
    (1, -2, 0, 0, 0, 0, 0, 0),
    (1, 2, 0, 0, 0, 0, 0, 0),
    (1, 0, -2, 0, 0, 0, 0, 0),
    (2, 0, 1, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, -2, 0, 0, 0),
    (1, 0, 0, 0, 0, -2, 0, 0),
    (1, 1, 2, 0, 0, 0, 0, 0),
    (1, 2, 1, 0, 0, 0, 0, 0),
    (2, -1, 1, 0, 0, 0, 0, 0),
    (2, -1, 2, 0, 0, 0, 0, 0),
    (2, 1, 0, 0, -1, 0, 0, 0),
    (2, -1, 0, 0, 0, -2, -1, 0),
    (1, 0, 1, 0, -2, 0, -1, 0),
    (0, 2, -2, 1, 0, -1, -1, 0),
)


def curve(j):
    P = add(scale(9, E8), scale(5, OMEGA))
    Q = add(scale(34, E8), scale(5, NU))
    D = scale(j, add(mul(P, Q), scale(49, E8)))
    C = scale(7 * j, sub(P, Q))
    return (D, C)


def point_class(X, group, params):
    D, C = params
    # X here denotes four times the actual local abscissa.
    u = sub(X, scale(4, D))
    w = scale(4, C)
    v = mul(X, add(mul(u, u), mul(w, w)))
    if X == O8 or group[0].square(v):
        return pack(group, sub(u, mul(w, I)))


def maxdim(group):
    p = group[0].p
    return 3 if p == 2 else 1 if p == 7 else 2


# For each group of places, local abscissas X=a+b*w+c*v on the unscaled curve.
SAMPLES = {
    1: (
        (
            (0, 0, 0),
            (-1, 0, 1),
            (0, 1, 3),
        ),
        (
            (-1, 0, 1),
            (-3, -1, 3),
            (-6, 6, -6),
        ),
        (
            (0, 0, 0),
            (-2, 0, 2),
        ),
        (
            (0, 0, 0),
            (1, 1, -1),
        ),
        (
            (0, 0, 0),
            (-2, -1, -1),
        ),
        (
            (0, 0, 0),
            (-2, 1, -2),
        ),
        ((0, 0, 0),),
        ((1, 1, -3),),
        ((1, -1, -1),),
        ((0, 0, 0),),
        (
            (0, 0, 0),
            (-1, 0, -1),
        ),
        (
            (0, 0, 0),
            (-1, -1, 0),
        ),
        (
            (0, 0, 0),
            (0, -1, 0),
        ),
        (
            (0, 0, 0),
            (-1, 1, -1),
        ),
    ),
    13: (
        (
            (0, 0, 0),
            (-1, 0, 1),
            (0, 1, 3),
        ),
        (
            (-1, 0, 1),
            (2, -2, 2),
            (-3, -1, 3),
        ),
        (
            (0, 0, 0),
            (0, -1, -1),
        ),
        (
            (0, 0, 0),
            (-1, -1, 1),
        ),
        (
            (0, 0, 0),
            (1, -1, 1),
        ),
        (
            (0, 0, 0),
            (0, 0, -2),
        ),
        ((0, 0, 0),),
        ((-3, 0, 1),),
        ((-1, 1, 1),),
        ((0, 0, 0),),
        (
            (0, 0, 0),
            (1, -3, 0),
        ),
        (
            (0, 0, 0),
            (2, -3, 0),
        ),
        (
            (0, 0, 0),
            (-1, 1, 0),
        ),
        (
            (0, 0, 0),
            (-1, -1, -1),
        ),
    ),
}


def verify(j, global_rows):
    D, C = curve(j)
    M = add(mul(D, D), mul(C, C))
    check(supported(C) and supported(M))
    local_rows = []
    shift = 0
    check(len(SAMPLES[j]) == len(GROUPS) == 14)
    for group, samples in zip(GROUPS, SAMPLES[j]):
        classes = [point_class(abc + (0,) + O4, group, (D, C)) for abc in samples]
        check(all(classes) and rank(classes) == len(classes) == maxdim(group))
        local_rows.extend(t << shift for t in classes)
        shift += group[0].width * len(group)
    check(len(local_rows) == 26)
    # The kernel at v1 is the intersection with the subspace generated
    # by local rows away from v1, i.e. with the first three rows omitted.
    total = rank(global_rows + local_rows)
    restricted = rank(global_rows + local_rows[3:])
    check(total == restricted == 49)
    print(f"j={j}, admissible dimension {52 - total}, kernel at v1 {49 - restricted}")


if __name__ == "__main__":
    check(all(supported(z) for z in UNITS))
    global_rows = [bits(z) for z in UNITS]
    check(rank(global_rows) == len(global_rows) == 26)
    print("Independent global classes supported on S:", len(global_rows))
    for j in (1, 13):
        verify(j, global_rows)
