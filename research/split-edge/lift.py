"""Dyadic exclusion for independently verified half-angle sections.

AI-generated, unrefereed. Reuse the dyadic enumeration and the exact
diagonal expansions in ../global-gaussian. See README.md.
"""

from collections import Counter, defaultdict
from functools import cache
from itertools import combinations, product

from flint import fmpz_mat
import numpy as np

import dyadic_sections as D
import half_diagonals as diagonal
import half_lift as H
from dyadic_charts import low_reduction, noncentral, translated
from midpoint import SIGNS, require


@cache
def jet(mask, sign, kind):
    """Use Re(P0), Im(P0), while the imported series use twice those."""
    if not kind:
        return H.root_jet(mask)
    return [H.half(f) for f in H.mask_jet(mask, kind, -sign)]


def table(tab, sign, z):
    values = np.zeros((len(tab), len(D.EXP)), dtype=np.uint64)
    for i, (kind, mask, a, b) in enumerate(tab):
        if kind and z:
            kind = 3 - kind
        if 4*(a+b) >= D.N:
            continue
        f = jet(mask, sign, kind)
        stop = (D.N-1-4*(a+b)) // (1 if kind else 2)
        for k in range(stop+1):
            t = k+a+b
            start = t*(t+1)//2 + a
            v = f[k] * 16**(a+b)
            require(len(v) <= k+1)
            values[i, start:start+len(v)] = [int(x) & H.MASK for x in v.coeffs()]
    return values


def branches(tab, matrix, sign, z):
    """z negates both b roots and multiplies P by i when set."""
    groups = defaultdict(list)
    signs = []
    for i, (kind, mask, _, _) in enumerate(tab):
        groups[int(kind > 0), mask[2] >> 1, mask[3] >> 1].append(i)
        s = sign**(mask[1] >> 1) * (-1)**(z * (mask[1].bit_count() + int(kind == 1)))
        signs.append(s & H.MASK)
    low = H.low(matrix) * np.asarray(signs, dtype=np.uint64)
    blocks = {}
    for key, indices in groups.items():
        data = table([tab[i] for i in indices], sign, z)
        blocks[key] = np.ascontiguousarray(low[:, indices]) @ data
    for v, w, eta in product(SIGNS, repeat=3):
        J = np.zeros((matrix.nrows(), len(D.EXP)), dtype=np.uint64)
        for (f, l, p), data in blocks.items():
            if eta**f * v**l * w**p == 1:
                J += data
            else:
                J -= data
        yield (sign, z, v, w, eta), J & H.MASK


def physical(term, choice):
    """The same signs as in branches, for the exact multiplicity checks."""
    s, z, v, w, eta = choice
    kind, mask, a, b = term
    factor = s**(mask[1] >> 1) * v**(mask[2] >> 1) * w**(mask[3] >> 1)
    factor *= (-1)**(z * mask[1].bit_count())
    if kind:
        factor *= eta
        if z:
            if kind == 1:
                factor = -factor
            kind = 3 - kind
    return factor, kind, mask, a, b


def axis(tab, row, center, choice, swap):
    """On an axis require G-center, H and K to vanish separately."""
    sums = defaultdict(lambda: [0]*diagonal.ORDER)
    sums[0, 0][0] = -center
    for term, x in zip(tab, row, strict=True):
        if not x:
            continue
        f, k, mask, a, b = physical(term, choice)
        if swap:
            mask = (mask[1], mask[0], mask[2], (0, 2, 1, 3)[mask[3]])
            a, b = b, a
        radical, values = diagonal.monomial((mask, a, b), 0)
        vec = sums[k, radical]
        for j, y in enumerate(values):
            if y:
                vec[j] += x*f*y
    for n in range(diagonal.ORDER):
        if any(v[n] for v in sums.values()):
            return n
    return diagonal.ORDER


def multiplicity(tab, row, center, choice, line):
    a, b = line
    if not a or not b:
        return axis(tab, row, center, choice, not a)
    # The imported convention has P0^2=z_a z_b^s, with s also used for
    # y_b. Reverse s there and compensate y_b. Multiply the section by 2.
    s, z, v, w, eta = choice
    terms = [((mask, x, y), k) for k, mask, x, y in tab]
    co = [x * (-1)**(mask[1] >> 1) * (1 if k else 2)
          for x, (k, mask, _, _) in zip(row, tab, strict=True)]
    return diagonal.multiplicity(terms, co, 2*center, (-s, z, v, w, eta), a*b)


@cache
def slope(k, mask, n, s):
    if n < 0:
        return 0
    return int(jet(mask, s, k)[n](2))


def zero_constant(tab, row, choice, n):
    """Coefficient of t^n on (U,V)=(2t,t), using exact unnormalized jets."""
    require(0 < n <= D.N)
    total = 0
    for term, x in zip(tab, row, strict=True):
        if x:
            f, k, mask, a, b = physical(term, choice)
            total += x*f*slope(k, mask, n-a-b, choice[0]) * 32**a * 16**b
    return total == 0


def possible(f, line):
    """Quick necessary condition for a line factor modulo the working power."""
    a, b = line
    r = Counter()
    for (p, t), x in f.items():
        r[p+t] += x*a**p*b**t
    return bool(f) and not any(y & D.MASK for y in r.values())


def score(record, lines):
    """Prefer quotients with small degrees. Recheck every factor exactly."""
    bound, f, _, _ = record
    q = {k: z for k, z in f.items() if z and k != (0, 0)}
    n = 0
    for line in lines:
        for _ in range(diagonal.ORDER):
            if not possible(q, line):
                break
            q = D.quotient(q, line)
            n += 1
    if not n or not q:
        return 10000
    return min(12*(a+t) + D.valuation(x) for (a, t), x in q.items())*2 + bound.bit_length()


def minor(linear):
    return min((D.valuation(a*v-b*u) for (a, b), (u, v) in combinations(linear, 2)),
               default=D.DEPTH)


def linear(f):
    return f.get((1, 0), 0), f.get((0, 1), 0)


def with_factors(tab, matrix, choice, transform, records, point, centers):
    """Recenter at the exact constant on a line and remove verified powers."""
    u, v = point
    lines = [(a, b) for a, b in D.FORMS if a*v == b*u]
    jac = [] if u or v else [linear(f) for _, f, _, _ in records]
    updated = list(records)
    divisors = {}
    constants = transform * centers
    for i, (bound, f, idx, c) in sorted(enumerate(records), key=lambda t: score(t[1], lines)):
        if len(divisors) == 5 or not lines:
            break
        c0 = int(constants[idx, 0])
        delta, rem = divmod(c0-c, 1 << D.SHIFT)
        if rem or f.get((0, 0), 0) != (delta & D.MASK):
            continue
        shifted = {k: z for k, z in f.items() if z and k != (0, 0)}
        q = shifted
        n = 0
        row = None
        for line in lines:
            if not possible(q, line):
                continue
            if row is None:
                exact = fmpz_mat([transform.tolist()[idx]]) * matrix
                row = list(map(int, exact.tolist()[0]))
            order = multiplicity(tab, row, c0, choice, line)
            for _ in range(order):
                q = D.quotient(q, line)
            n += order
        if n:
            updated[i] = bound + abs(delta), shifted, idx, c0
            divisors[i] = q
            if not (u or v) and not q.get((0, 0), 0) and zero_constant(tab, row, choice, n):
                jac.append(linear(q))
    if not (u or v):
        require(all(r[0] <= updated[-1][0] for r in updated))
    return D.lift(updated, minor(jac), divisors, limit=12000)


def certify(tab, vectors, sign, shift, power, extra):
    """Cover both root marks, both edge switches and both signs of P0."""
    H.precision(shift, 63-shift)
    jet.cache_clear()
    slope.cache_clear()
    # The signed roots and the lift at zero have absolute values at most one.
    require(all(sum(map(abs, row)) < 1 << (D.N-1) for row in vectors))
    matrix = fmpz_mat(vectors)
    weights = [D.real_weight((mask, a, b)) for _, mask, a, b in tab]
    weighted = fmpz_mat([[x*w for w, x in zip(weights, row)] for row in vectors])
    gram = weighted * weighted.transpose()
    total = Counter()
    deepest = 0

    def chart(h, u, v, original, choice, centers):
        nonlocal deepest
        # A negative representative can put a diagonal through the center.
        if u + v == 1 << h and (u != v or sign == 1):
            v -= 1 << h
        data = translated(original, u, v, h) if h else original
        if u or v:
            T, records = noncentral(weighted, gram, data, transform=True, reduction=low_reduction)
            records = records[:20]
            order = D.DEPTH
        else:
            T, records = H.bounded(weighted, gram, data, reduction=low_reduction)
            order = minor([linear(f) for _, f, _, _ in records])
        outcome = D.lift(records, order, {}, limit=80000 if extra else 2500)
        if not outcome and not extra:
            outcome = with_factors(tab, matrix, choice, T, records, (u, v), centers)
        if not outcome and extra and h == power:
            for i, j in product(range(2), repeat=2):
                chart(h+1, u+(i << h), v+(j << h), original, choice, centers)
            return
        if not outcome:
            raise ArithmeticError(f"Unresolved branch {choice} in chart {(h, u, v)}")
        depth, result = outcome
        require(result == "empty" or (result == "isolated" and u == v == 0))
        total[h, result] += 1
        deepest = max(deepest, depth)

    for z in range(2):
        for choice, original in branches(tab, matrix, sign, z):
            midpoint = 1 << (D.N-1)
            centers = fmpz_mat([[((int(x)+midpoint) & H.MASK) - midpoint]
                                for x in original[:, 0]])
            for u, v in product(range(1 << power), repeat=2):
                chart(power, u, v, original, choice, centers)
    require(sum(count * 4**(power+1-h) for (h, _), count in total.items()) == 16*4**(power+1))
    return dict(sorted(total.items())), deepest
