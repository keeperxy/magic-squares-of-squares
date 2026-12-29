"""One balanced edge. Run beside advance_jets.py with python-flint 0.9.0."""

from functools import cache
from itertools import product

from flint import fmpz_mpoly_ctx, nmod_poly

from advance_jets import ONE, ZERO, Z, append_inverse, append_root, convolution, half, verify

# Case, full exponent bound, depth, order, bit bound for the trace sum.
CASES = (
    ("three", 12, 20, 24, 324),
    ("corner", 4, 6, 14, 64),
    ("edge", 4, 6, 14, 64),
    ("positive", 4, 6, 14, 64),
    ("both", 4, 6, 14, 64),
)


def expand(case, length):
    """Expand at t = 16 q. In 'three', shift order j by z^j."""
    d, di, b, bi, y, yi, y2, y3 = ([ONE] for _ in range(8))
    for j in range(1, length):
        total = -convolution(y, yi, j, True)
        if case in ("corner", "both"):
            # Use the equation for Y^2, then the equation for B = D^2.
            value = 32 * convolution(b, y3, j-1)
            if j == 1:
                value += 16*Z
            if j >= 2:
                value += 512*Z*(convolution(b, y3, j-2) - convolution(b, y, j-2))
            y2.append(value)
            append_root(y2, y, j)
            append_inverse(y, yi, j)
            y3.append(convolution(y2, y, j))
            value = half(total)
            if j >= 2:
                value += 256*Z*(convolution(b, y2, j-2) + b[j-2]) - 128*Z*y[j-2]
        else:
            if case in ("three", "plus"):
                diff = 32*b[j-1] + 8*Z**3*bi[j-1]
                multiplier = Z**3
            else:
                diff = 32*Z*b[j-1] + 8*bi[j-1]
                multiplier = Z
            value = half(total)
            if j >= 2:
                diff += 256*multiplier*(y[j-2] - yi[j-2])
                value += 64*multiplier*(2*y[j-2] + 2*yi[j-2] - bi[j-2])
            y.append(half(total + diff))
            yi.append(half(total - diff))
        b.append(value)
        append_inverse(b, bi, j)
        append_root(b, d, j)
        append_inverse(d, di, j)
    if case in ("positive", "both", "plus"):
        root, inverse = [ONE], [ONE]
        for j in range(1, length):
            append_root(y, root, j)
            append_inverse(root, inverse, j)
        y, yi = root, inverse
    return {(0, 0): [ONE] + [ZERO]*(length-1), (1, 0): d, (-1, 0): di,
            (0, 1): y, (0, -1): yi}


def columns(case, nmax, depth):
    for n in range(nmax + 1):
        for m in range(-nmax, nmax + 1):
            if case in ("corner", "both"):
                if case == "both" and (abs(n-m) > nmax or m % 2):
                    continue
                if (case == "corner" and abs(2*n-m) > nmax) or abs(2*m) > nmax:
                    continue
            elif case == "positive":
                if n + abs(m) > nmax or m % 2:
                    continue
            elif 2*n + abs(m) > nmax:
                continue
            for l in range(-nmax, nmax + 1):
                if abs(4*l + (2*m if case == "three" else 0)) > nmax:
                    continue
                for h in range(-depth, depth + 1):
                    if case == "three" and (l + h) % 3:
                        continue
                    if (n, m, l, h) >= (0, 0, 0, 0):
                        yield n, m, l, h


def residues(case, field):
    def norm(n):
        return [nmod_poly([x, y], 11) for x in range(11) for y in range(11)
                if (x*x + y*y - n) % 11 == 0]

    units = norm(1)
    squares = [x for x in units if pow(x, 6, field) == 1]
    fourths = [x for x in units if pow(x, 3, field) == 1]
    ds = norm(-6 if case in ("positive", "both", "plus") else 6)
    ys = squares if case in ("positive", "both", "plus") else [x for x in units if x not in squares]
    for t, d, z, y in product(squares, ds, squares, ys):
        yi = pow(y, 11, field)
        b = d*d
        if case in ("corner", "both"):
            if pow((2 if case == "corner" else -2)*b*y*z, 3, field) != 1:
                continue
            if (2*b*(1-t*t*z*(y*y+1)) - (y+yi-t*t*z*y)) % field:
                continue
            if (y*y-1-t*(2*b*y**3+z)-2*t*t*z*b*(y**3-y)) % field:
                continue
        else:
            if (z if case not in ("positive", "plus") else -z) not in fourths:
                continue
            if (2*b*(1+t*t*z)*(y+yi) - 4*b*b - t*t*z) % field:
                continue
            if case in ("three", "plus"):
                if (2*z*b*(1-t*t*z)*(y-yi)-t*(z**3+4*b*b)) % field:
                    continue
            elif (2*b*(1-t*t*z)*(y-yi)-t*(1+4*b*b*z)) % field:
                continue
        if case in ("positive", "both", "plus"):
            for x in units:
                if pow(x, 2, field) == y:
                    yield t, d, z, x
        else:
            yield t, d, z, y


def divided_value(cols, coeff, degree):
    """Reduce mod (C-1)^(degree+1) and the quadratic for t, clearing denominators."""
    b, u = fmpz_mpoly_ctx.get(("b", "u")).gens()
    x = 1+u
    y = x**2
    den = b*(y*y+1) - y
    num = y*y+1 - b*y
    norm = b*y**4*den
    first = y*(y*y-1)*(den+b*num)
    m, q, s, d = (max(map(abs, v)) for v in zip(*cols))

    def cut(f):
        return f % (u**(degree+1))

    @cache
    def factor(n, j, l):
        return cut(2**(abs(j)//2)*x**(m+n)*b**((q+j)//2)
                   * (-num)**(s+l)*(y*den)**(s-l))

    zero = 0*u
    v = [zero]*(2*d+4*s+1)
    for (n, j, l, h), a in zip(cols, coeff):
        if not a:
            continue
        assert j % 2 == 0
        for sign in (-1, 1):
            k = d+2*s+sign*(h-2*l)
            v[k] = v[k] + factor(sign*n, sign*j, sign*l)*a
    p, q1, r = v[-1], zero, zero+1
    for a in v[-2::-1]:
        r = cut(r*norm)
        p, q1 = cut(r*a+q1*num), cut(norm*p+q1*first)
    if p % (u**degree) or q1 % (u**degree):
        return False
    return all(int((p+q1*t)(b0, 1)) % 11 for b0, t in product((1, -1), repeat=2))


def special(cols, good, missing, field):
    for t, d, w, c in missing:
        b = (2*d*d) % field
        assert c == 1 and t*t % field == 1 and b*b % field == 1 and w == -b
    assert any(divided_value(cols, coeff, 6) for coeff in reversed(good))


def check(case, nmax, depth, order, limit):
    cols = list(columns(case, nmax, depth))
    verify(case, expand(case, depth+order), cols, lambda field: residues(case, field),
           case == "three", True, depth, order, limit, special if case == "both" else None)


if __name__ == "__main__":
    for parameters in CASES:
        check(*parameters)
