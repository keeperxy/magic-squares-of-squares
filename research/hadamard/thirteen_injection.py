"""Finite local arithmetic for the thirteen-denominator elliptic cover.

All square-class vectors are packed in integers, with XOR as addition.
Global elements use the basis 1, w, v, wv, i, iw, iv, iwv, with
w=(1+sqrt(53))/2 and v=(1+sqrt(365))/2. See thirteen-injection.md.
"""

from functools import partial
from itertools import product

from local_square_classes import (
    E8, I, NU, O8, OMEGA, Field, Dyadic, Odd, add, bits as vector,
    check, insert, pack, rank, scale, sub,
)

BAD = (2, 5, 7, 13, 17, 53, 73)
FIELD = Field(53, 365, BAD)
dyadic = partial(Dyadic, FIELD)
odd = partial(Odd, FIELD, unramified={5: 53, 7: -1, 73: 53},
              ramified={5: 365, 53: 53, 73: 365})
mul, supported = FIELD.mul, FIELD.supported


def places():
    # Groups are primes of H above a single prime of Q(i,sqrt(53)).
    yield (dyadic(1), dyadic(-1))
    for sign in (1, -1):
        yield (odd(5, (sign,), base='unramified'),)
        yield tuple(odd(7, (sign, v)) for v in (1, -1))
        for p in (13, 17):
            for i in (1, -1):
                yield tuple(odd(p, (sign, v, i)) for v in (1, -1))
        yield tuple(odd(53, (v, sign)) for v in (1, -1))
        yield (odd(73, (sign,), base='unramified'),)


GROUPS = tuple(places())
bits = partial(vector, groups=GROUPS, width=68)


UNITS = (
    (0, 1, 0, 0, 0, 0, 0, 0),
    (0, 0, 1, 0, 0, 0, 0, 0),
    (0, 0, 0, 0, 1, 0, 0, 0),
    (1, -1, 0, 0, 0, 0, 0, 0),
    (1, 0, -1, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, -1, 0, 0, 0),
    (1, -2, 0, 0, 0, 0, 0, 0),
    (1, 2, 0, 0, 0, 0, 0, 0),
    (2, 1, 0, 0, 0, 0, 0, 0),
    (1, 0, -2, 0, 0, 0, 0, 0),
    (2, 0, 1, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, -2, 0, 0, 0),
    (1, 0, 0, 0, 2, 0, 0, 0),
    (1, 2, 0, 0, -2, 0, 0, 0),
    (1, 2, 0, 0, 2, 0, 0, 0),
    (2, 1, 0, 0, -2, 0, 0, 0),
    (2, 1, 0, 0, 2, 0, 0, 0),
    (1, -1, -2, -1, 0, 0, 0, 0),
    (2, 0, 0, 0, -3, 0, 0, 0),
    (3, 0, 0, 0, 0, -2, 0, 0),
    (0, 3, -1, 0, 0, 0, 0, 0),
    (0, 3, 1, 0, 0, 0, 0, 0),
    (1, -3, 1, 0, 0, 0, 0, 0),
    (2, -3, 1, 0, 0, 0, 0, 0),
    (3, -3, 1, 0, 0, 0, 0, 0),
    (2, 3, 0, 0, -1, 0, 0, 0),
    (1, -3, 2, 1, 0, 0, 0, 0),
    (1, 1, 3, 1, 0, 0, 0, 0),
    (2, 0, -1, 0, -3, 0, -2, 0),
    (2, 0, -1, 0, -3, 0, -1, 0),
    (0, 2, -1, 0, 0, -3, 1, 0),
    (4, 0, 1, 0, -6, 0, 0, 0),
    (5, 0, -1, 0, -6, 0, -1, 0),
    (0, 2, -1, 0, 0, -7, 2, 0),
)


def curve(j):
    P = add(scale(172, E8), scale(65, OMEGA))
    Q = add(scale(29, E8), scale(13, NU))
    Qp = sub(scale(71, E8), Q)
    B = scale(119, I)
    R = scale(j, mul(sub(P, Qp), sub(B, Q)))
    Rp = scale(j, mul(sub(P, Q), sub(B, Qp)))
    return R, Rp


def conjugate(x):
    # The nonidentity automorphism of H/F sends nu to 1-nu.
    a, b, c, d, e, f, g, h = x
    return a + c, b + d, -c, -d, e + g, f + h, -g, -h


def split_class(group, left, right):
    # The two values are expressed at the first prime of the pair.
    # The global square class coordinates use both prime embeddings.
    first, second = group
    return first.bits(left) + (second.bits(conjugate(right)) << first.width)


def torsion(group, R, Rp):
    result = [pack(group, scale(-1, R))]
    if len(group) == 2:
        # At x=R the first factor is replaced by the derivative.
        result.append(split_class(group, mul(R, sub(R, Rp)), sub(R, Rp)))
    return result


def maxdim(group):
    return 6 if group[0].p == 2 else len(group)


def candidates(group, R, Rp):
    yield from torsion(group, R, Rp)
    shifts = (O8, R, Rp) if len(group) == 2 else (O8,)
    for h in range(1, 8):
        for a, b, c, d in product(range(-h, h + 1), repeat=4):
            if max(abs(a), abs(b), abs(c), abs(d)) != h:
                continue
            for shift in shifts:
                X = add(shift, (a, b, 0, 0, c, d, 0, 0))
                left, right = sub(X, R), sub(X, Rp)
                V = mul(X, mul(left, right))
                if V != O8 and group[0].square(V):
                    if len(group) == 2:
                        yield split_class(group, left, right)
                    else:
                        yield group[0].bits(left)


def verify(j, global_rows):
    R, Rp = curve(j)
    check(Rp == conjugate(R) and supported(R) and supported(sub(R, Rp)))
    local_rows = []
    pos = 0
    for group in GROUPS:
        basis = {}
        for v in candidates(group, R, Rp):
            if insert(basis, v):
                local_rows.append(v << pos)
                if len(basis) == maxdim(group):
                    break
        check(len(basis) == maxdim(group))
        pos += group[0].width * len(group)
    check(len(local_rows) == 34 and pos == 68)
    odd = local_rows[6:]
    T = torsion(GROUPS[0], R, Rp)
    Y = pack(GROUPS[0], add(E8, scale(4, Rp)))
    check(rank(T) == 2)
    ranks = [
        rank(global_rows + addon)
        for addon in (local_rows, odd, odd + T, odd + T + [Y])
    ]
    check(ranks == [66, 62, 63, 64])
    print(f"j={j}, verified combined ranks {ranks}")


if __name__ == "__main__":
    check(all(supported(z) for z in UNITS))
    global_rows = [bits(z) for z in UNITS]
    check(rank(global_rows) == len(UNITS) == 34)
    for j in (1, -1547):
        verify(j, global_rows)
