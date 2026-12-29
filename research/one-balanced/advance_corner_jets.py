"""One balanced corner. Run beside advance_jets.py with python-flint 0.9.0."""

from functools import cache
from itertools import product

from flint import nmod_poly

from advance_jets import ONE, ZERO, Z, append_inverse, append_root, convolution, half, verify

# Pattern, alignment (3, 0 for z=a, 1 for z=c), N, depth, order, bit bound.
CASES = (
    ("mixed", 3, 8, 14, 36, 928),
    ("equal", 3, 8, 14, 36, 240),
    ("plain", 3, 4, 5, 20, 52),
    ("mixed", 3, 6, 8, 24, 162),
    ("equal", 3, 6, 6, 24, 66),
    ("mixed", 1, 4, 8, 32, 864),
    ("equal", 1, 4, 8, 32, 360),
    ("reverse", 1, 4, 8, 32, 664),
    ("mixed", 0, 4, 8, 32, 552),
    ("equal", 0, 4, 8, 32, 304),
    ("plain", 1, 4, 8, 32, 864),
    ("plain", 0, 4, 8, 32, 864),
    ("mixed", 1, 4, 5, 22, 88),
    ("equal", 1, 4, 5, 22, 88),
    ("reverse", 1, 4, 5, 22, 88),
    ("mixed", 0, 4, 5, 22, 88),
    ("equal", 0, 4, 5, 22, 88),
    ("plain", 1, 4, 3, 22, 168),
    ("plain", 0, 4, 3, 22, 168),
)


def expand(case, alignment, length):
    """Expand at t = 16 q, with a shift by w^j at order j if alignment is 3."""
    y, yi, h, hi, aux = ([ONE] for _ in range(5))
    sigma = 1 if case in ("equal", "plain") else -1
    for j in range(1, length):
        total = -convolution(y, yi, j, True)
        if alignment == 3:
            delta = 32 * (sigma*Z**3*hi[j-1] - h[j-1])
            value = half(total)
            if j >= 2:
                delta -= sigma*256*Z**3*(y[j-2] - yi[j-2])
                value -= sigma*128*Z**3*(y[j-2] + yi[j-2] - 2*hi[j-2])
        elif alignment == 0:
            delta = 32 * (hi[j-1] - Z*h[j-1])
            value = half(total)
            if j >= 2:
                delta -= 256*Z*(y[j-2] - yi[j-2])
                value -= 128*Z*(y[j-2] + yi[j-2] - 2*hi[j-2])
        else:
            # aux = H/Y^2.
            delta = 32*(aux[j-1] - Z*y[j-1])
            value = half(total)
            if j >= 2:
                delta -= 256*Z*(h[j-2] - aux[j-2])
                value -= 128*Z*(h[j-2] + aux[j-2] - 2*yi[j-2])
        y.append(half(total + delta))
        yi.append(half(total - delta))
        h.append(value)
        append_inverse(h, hi, j)
        if alignment == 1:
            aux.append(sum((h[i]*convolution(yi, yi, j-i) for i in range(j+1)), ZERO))

    def root(a):
        s = [ONE]
        for j in range(1, length):
            append_root(a, s, j)
        return s

    def inverse(a):
        s = [ONE]
        for j in range(1, length):
            append_inverse(a, s, j)
        return s

    if case == "equal":
        a, b = root(y), root(hi)
    else:
        a = root([convolution(y, hi, j) for j in range(length)])
        b = root([convolution(yi, hi, j) for j in range(length)])
        if case != "reverse":
            b = root(b)
        if case != "mixed":
            a = root(a)
    return {(0, 0): [ONE] + [ZERO]*(length-1), (1, 0): a, (-1, 0): inverse(a),
            (0, 1): b, (0, -1): inverse(b)}


def exponents(case, m, n):
    if case == "mixed":
        return 2*m, n
    if case == "reverse":
        return m, 2*n
    if case == "plain":
        return m, n
    return m+n, n-m


def columns(case, alignment, bound, depth):
    for n in range(bound+1):
        for m in range(-2*bound, 2*bound+1):
            u, v = exponents(case, m, n)
            for l in range(-bound, bound+1):
                if alignment == 3:
                    weights = (u, v, 4*l-u-v)
                elif alignment == 0:
                    weights = (u, v, 4*l)
                else:
                    weights = (-u-v, v, 4*l)
                if max(map(abs, weights)) > bound:
                    continue
                for h in range(-depth, depth+1):
                    if alignment == 3 and (l+h) % 3:
                        continue
                    if (n, m, l, h) >= (0, 0, 0, 0):
                        yield n, m, l, h


def residues(case, alignment, field):
    units = [nmod_poly([x, y], 11) for x in range(11) for y in range(11)
             if (x*x + y*y) % 11 == 1]
    squares = [x for x in units if pow(x, 6, field) == 1]
    nonsquares = [x for x in units if x not in squares]
    sigma = 1 if case in ("equal", "plain") else -1
    sign = 1 if alignment == 3 or case in ("mixed", "plain") else -1
    if alignment == 0:
        sign = sigma
    ws = [x for x in units if pow(sign*x, 3, field) == 1]
    aa = nonsquares if case == "mixed" else units
    bb = nonsquares if case == "reverse" else units

    def inv(x):
        return pow(x, 11, field)

    for t, a, w, b in product(squares, aa, ws, bb):
        if case == "equal":
            if pow(a*b, 6, field) == 1:
                continue
            y, h = a*a, inv(b*b)
        elif case == "plain":
            y, h = a*a*inv(b*b), inv(a*a*b*b)
        elif case == "mixed":
            y, h = a*inv(b)**2, inv(a*b*b)
        else:
            y, h = a*a*inv(b), inv(a*a*b)
        total, delta = y + inv(y), y - inv(y)
        if alignment == 3:
            if (total*(1-sigma*t*t*w)-2*(h-sigma*t*t*w*inv(h))) % field:
                continue
            if (delta*(1+sigma*t*t*w)-2*t*(sigma*w*w*inv(h)-h*inv(w))) % field:
                continue
        elif alignment == 0:
            if (total*(1-t*t*w)-2*(h-t*t*w*inv(h))) % field:
                continue
            if (delta*(1+t*t*w)-2*t*(inv(h)-h*w)) % field:
                continue
        else:
            if (total*(1-t*t*w*h*inv(y))-2*h+2*t*t*w*inv(y)) % field:
                continue
            if (delta*(1+t*t*w*h*inv(y))-2*t*(h*inv(y)**2-w*y)) % field:
                continue
        yield t, a, w, b


def mul(x, y):
    """Truncated product in u, each entry an integer polynomial in t."""
    return [convolution(x, y, j) for j in range(len(x))]


def local_branch(alignment, order):
    """At the plain residues lift A=1+(24t(1+t^2))^2 u, keeping t fixed."""
    t = Z
    scale = 24*t*(1+t*t)
    a = [ONE, scale**2] + [ZERO]*(order-1)
    b = [ONE] + [ZERO]*order
    w = [ONE] + [ZERO]*order
    one = [ONE] + [ZERO]*order
    a4 = mul(mul(a, a), mul(a, a))
    for j in range(1, order+1):
        b4 = mul(mul(b, b), mul(b, b))
        ab4 = mul(a4, b4)
        total = [x+y for x, y in zip(a4, b4)]
        delta = [x-y for x, y in zip(a4, b4)]
        m = a4 if alignment == 1 else one
        f = mul(total, m)[j] - t**2*mul(total, w)[j] - 2*m[j] + 2*t**2*mul(ab4, w)[j]
        if alignment == 3:
            h = mul(w, delta)
            g = h[j] + t**2*mul(h, w)[j] - 2*t*mul(mul(w, w), mul(w, ab4))[j]
        else:
            diff = (b4[j] - mul(mul(a4, a4), w)[j]) if alignment == 1 else ab4[j] - w[j]
            g = mul(delta, m)[j] + t**2*mul(delta, w)[j] - 2*t*diff
        b[j], rem = divmod(-f, 4*(1+t*t))
        assert not rem
        w[j], rem = divmod(-g + 4*(1+t)**2*b[j], (-6 if alignment == 3 else 2)*t)
        assert not rem
    return a, b, w


def special(alignment, order, cols, good, missing, field):
    for t, a, w, b in missing:
        assert a == b == 1
        assert pow(w, 3 if alignment == 3 else 1, field) == 1
    a, b, w = local_branch(alignment, order)

    @cache
    def power(i, k):
        assert k >= 0
        if not k:
            return [ONE] + [ZERO]*order
        if k == 1:
            return (a, b, w)[i]
        return mul(power(i, k//2), power(i, k-k//2))

    @cache
    def monomial(j, n, l):
        return mul(mul(power(0, j), power(1, n)), power(2, l))

    nmax, jmax, lmax, hmax = (max(map(abs, v)) for v in zip(*cols))
    # A nonzero leading coefficient at each of the six possible t values.
    needed = nmod_poly([-1, 0, 0, 0, 0, 0, 1], 11)
    for coeff in reversed(good):
        f = [ZERO]*(order+1)
        for (n, j, l, h), c in zip(cols, coeff):
            if not c:
                continue
            for sign in (-1, 1):
                terms = monomial(jmax+sign*j, nmax+sign*n, lmax+sign*l)
                for k, p in enumerate(terms):
                    f[k] = f[k] + c*p.left_shift(hmax+sign*h)
        for poly in f:
            if poly:
                needed = needed.gcd(nmod_poly([int(x % 11) for x in poly.coeffs()], 11))
                break
        if needed.degree() == 0:
            return
    assert needed.degree() == 0, needed


def check(case, alignment, nmax, depth, order, limit):
    cols = list(columns(case, alignment, nmax, depth))
    cap = None
    if alignment != 3:
        cap = 12 if case == "plain" else (10 if order == 32 else 40)

    def lift(*args):
        degree = 14 if alignment == 3 else (22 if order == 32 else 16)
        special(alignment, degree, *args)

    label = f"{case} {alignment} {order}"
    verify(label, expand(case, alignment, depth+order), cols,
           lambda field: residues(case, alignment, field),
           alignment == 3, False, depth, order, limit,
           lift if case == "plain" else None, cap)


if __name__ == "__main__":
    for parameters in CASES:
        check(*parameters)
