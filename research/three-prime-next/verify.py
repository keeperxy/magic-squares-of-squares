#!/usr/bin/env python3
"""Enumerate the signs, exceptional slots and exponent classes in Theorems B and C."""
import itertools

# Residues of the ordinary offsets when slot o is exceptional, as
# (sign, exponent of 2), up to a common nonzero factor.
RATIO = {0: {1: (1, 0), 2: (1, 0), 3: (-1, 0)},
         1: {0: (1, 0), 2: (1, 0), 3: (1, 0)},
         2: {0: (1, 0), 1: (-1, 0), 3: (1, 1)},
         3: {0: (1, 0), 1: (1, 0), 2: (1, 1)}}

ROWS = list(itertools.product((1, -1), repeat=4))


def orthogonal(u, v):
    return sum(x * y for x, y in zip(u, v)) == 0


TRIPLES = [(r0, r1, r2) for r0 in ROWS for r1 in ROWS if orthogonal(r0, r1)
           for r2 in ROWS if orthogonal(r0, r2) and orthogonal(r1, r2)]


def sign_rule(rows, inter, cls, slot, gpar, quart2, leg):
    """Lemma 2 at every intermediate prime."""
    for i in inter:
        ordinary = [j for j in range(4) if j != slot[i]]
        for j, k in ((ordinary[0], ordinary[1]), (ordinary[0], ordinary[2])):
            lhs = -1 if (cls[i] == 5 and rows[i][j] != rows[i][k]) else 1
            for q in inter:
                if q != i and gpar[q] and slot[q] in (j, k):
                    lhs *= leg[(i, q)]
            (sj, ej), (sk, ek) = RATIO[slot[i]][j], RATIO[slot[i]][k]
            rhs = -1 if (sj * sk == -1 and cls[i] == 5) else 1
            if (ej + ek) % 2:
                rhs *= quart2[i]
            if lhs != rhs:
                return False
    return True


def configurations(inter, cls, slot):
    """Yield (gpar, quart2, leg, rows) passing the sign rule."""
    for gpar in itertools.product((0, 1), repeat=len(inter)):
        for quart2 in itertools.product((1, -1), repeat=3):
            if any(cls[p] == 5 and quart2[p] == -1 for p in range(3)):
                continue
            for symbols in itertools.product((1, -1), repeat=3):
                leg = {(0, 1): symbols[0], (1, 0): symbols[0],
                       (0, 2): symbols[1], (2, 0): symbols[1],
                       (1, 2): symbols[2], (2, 1): symbols[2]}
                for rows in TRIPLES:
                    if sign_rule(rows, inter, cls, slot, gpar, quart2, leg):
                        yield gpar, quart2, leg, rows


def dyadic_feasible(inter, cls, slot, modulus=4):
    """Residues (a, gamma) mod `modulus` compatible with Lemmas 2 and 3.

    Returns a dict (a, gamma) -> set of (rows, quart2) witnesses' rows.
    """
    found = {}
    for gpar, quart2, leg, rows in configurations(inter, cls, slot):
        bsets = []
        for q in range(3):
            if cls[q] == 5:
                bsets.append([b for b in range(modulus) if b % 2])
            else:
                bsets.append([b for b in range(modulus) if b % 2 == 0
                              and (b % 4 == 0) == (quart2[q] == 1)])
        for a in itertools.product(range(modulus), repeat=3):
            for gam in itertools.product(range(modulus), repeat=len(inter)):
                if any(gam[i] % 2 != gpar[i] for i in inter):
                    continue
                sets = []
                for q in range(3):
                    c = [rows[q][j] * a[q] for j in range(4)]
                    if q in inter:
                        c[slot[q]] = rows[q][slot[q]] * (a[q] - gam[q])
                    r1, r2 = c[0] + c[1] - c[2], c[0] - c[1] - c[3]
                    sets.append({((r1 * b) % modulus, (r2 * b) % modulus)
                                 for b in bsets[q]})
                ok = any(((-u[0] - v[0]) % modulus, (-u[1] - v[1]) % modulus)
                         in sets[2] for u in sets[0] for v in sets[1])
                if ok:
                    found.setdefault((a, gam), set()).add((rows, quart2))
    return found


def check_case_one():
    """Theorem B: p, q intermediate and 5 mod 8, third prime full."""
    inter = [0, 1]
    for cls in ((5, 5, 1), (5, 5, 5)):
        for slot in itertools.product((0, 1), repeat=2):
            feas = dyadic_feasible(inter, cls, slot)
            if slot[0] == slot[1]:
                assert not feas, (cls, slot)
                assert not any(True for _ in configurations(inter, cls, slot))
                continue
            assert feas
            for (a, gam), witnesses in feas.items():
                mp, mq, al = (a[0] - gam[0]) % 4, (a[1] - gam[1]) % 4, a[2]
                if cls[2] == 1:
                    assert mp % 2 == 0 and mq % 2 == 0
                    if (mp + mq) % 4:
                        assert al % 2 == 1
                        # then 2 is not a fourth power modulo the full prime
                        assert all(q2[2] == -1 for _, q2 in witnesses)
                else:
                    assert mp * mq % 2 == 0 and (mp + mq + al) % 2 == 0
                    if al % 2 == 0:
                        assert (al - mp - mq) % 4 == 0
                # sign matrix: the full row equals one intermediate row on
                # the corners and is opposite to it on both edges, up to sign
                for rows, _ in witnesses:
                    full = rows[2]
                    hits = 0
                    for r in rows[:2]:
                        for sg in (1, -1):
                            if tuple(sg * x for x in full) == \
                                    (r[0], r[1], -r[2], -r[3]):
                                hits += 1
                    assert hits == 1
            print(f"Case I  classes {cls} slots {slot}: "
                  f"{len(feas)} of 1024 exponent classes mod 4 remain")
    print("Theorem B verified in the finite model")


def check_case_two():
    """Theorem C: three intermediate primes."""
    inter = [0, 1, 2]
    # (i) sign rule and orthogonality only, primes 0 and 1 are 5 mod 8
    # with the same exceptional corner.
    for third in (1, 5):
        cls = (5, 5, third)
        for corner in (0, 1):
            for slot2 in range(4):
                if third == 5 and slot2 >= 2:
                    continue
                slot = (corner, corner, slot2)
                seen = False
                for gpar, quart2, leg, rows in configurations(inter, cls, slot):
                    seen = True
                    assert slot2 != corner
                    assert gpar[2] == 1
                    assert leg[(0, 2)] == -leg[(1, 2)]
                    if third == 1:
                        assert not (gpar[0] and gpar[1])
                if slot2 == corner:
                    assert not seen
                elif third == 1:
                    assert seen, (cls, slot)
    print("Theorem C(i) verified in the finite model")
    # (ii) all three primes 5 mod 8
    cls = (5, 5, 5)
    for slot in itertools.product((0, 1), repeat=3):
        feas = dyadic_feasible(inter, cls, slot)
        if len(set(slot)) == 1:
            assert not feas
            continue
        single = [i for i in range(3) if slot.count(slot[i]) == 1][0]
        pair = [i for i in range(3) if i != single]
        for (a, gam) in feas:
            m = [(a[i] - gam[i]) % 2 for i in range(3)]
            assert gam[single] % 2 == 1
            assert m[single] == 0 and a[single] % 2 == 1
            assert m[pair[0]] == m[pair[1]]
        print(f"Case II classes {cls} slots {slot}: "
              f"{len(feas)} of 4096 exponent classes mod 4 remain")
    print("Theorem C(ii) verified in the finite model")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    check_case_one()
    check_case_two()
    print("all checks passed")
