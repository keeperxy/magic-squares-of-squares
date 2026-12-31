"""Finite checks for the coherent axial sign at a balanced edge with edge index.

Run with assertions enabled using the Python standard library:

    python3 -B research/four-prime-extension/verify.py
"""
import json
from fractions import Fraction
from math import isqrt
from pathlib import Path

IMIN = (0, 6, 8, 4)      # least exponent of lambda for B_m = 1, Y, S, V
JMIN = (0, 8, 10, 6)     # least exponent of rho
WEIGHT = (1, 4, 4, 7)    # bounds for |B_m| on the unit circle


# ---------------------------------------------------------------------------
# Laurent polynomials in u, z (z = 1/x), as dicts {(i, j): Fraction}.

def lp(*terms):
    out = {}
    for c, i, j in terms:
        out[i, j] = out.get((i, j), 0) + Fraction(c)
    return {k: v for k, v in out.items() if v}


def lp_mul(f, g):
    out = {}
    for (a, b), c in f.items():
        for (p, q), d in g.items():
            out[a+p, b+q] = out.get((a+p, b+q), 0) + c*d
    return {k: v for k, v in out.items() if v}


def lp_add(f, g, s=1):
    out = dict(f)
    for k, v in g.items():
        out[k] = out.get(k, 0) + s*v
    return {k: v for k, v in out.items() if v}


# Original polynomials in u, x (as dicts {(i, j): c} for u^i x^j).
L_UX = {(2, 5): 2, (3, 4): 2, (0, 3): -1, (1, 2): 5, (2, 1): -1, (3, 0): 1}
D_UX = {(4, 4): 4, (0, 4): 1, (2, 2): 6, (4, 0): 1, (0, 0): 4}


def times_z(poly, n):
    """Multiply a polynomial in u, x by z^n = x^-n, as a Laurent poly in u, z."""
    return {(i, n-j): Fraction(c) for (i, j), c in poly.items()}


F_Y = times_z(D_UX, 4)                       # Y^2 = D/x^4
ONE_MINUS_UZ = lp((1, 0, 0), (-1, 1, 1))
INV2U2 = lp((Fraction(1, 2), -2, 0))
G0 = lp_mul(times_z(L_UX, 5), INV2U2)         # S^2 = G0 + G1*Y
G1 = lp_mul(lp_mul(ONE_MINUS_UZ, lp((-1, 0, 2))), INV2U2)
DEN_V = lp((1, 0, 0), (1, -1, 3))             # 1 + z^3/u = 1 + 1/(u x^3)
# The displayed forms used in the note:
assert F_Y == lp((4, 4, 0), (1, 0, 0), (6, 2, 2), (1, 4, 4), (4, 0, 4))
assert G0 == lp((1, 0, 0), (1, 1, 1), (Fraction(-1, 2), -2, 2), (Fraction(5, 2), -1, 3),
                (Fraction(-1, 2), 0, 4), (Fraction(1, 2), 1, 5))


# ---------------------------------------------------------------------------
# Truncated power series in a local parameter t with Laurent coefficients in a
# unit variable q and an optional formal generator Y (h = 0, 1) with Y^2 = rel.

class Series:
    def __init__(self, cap, d=None, rel=None):
        self.cap, self.rel = cap, rel
        self.d = {k: v for k, v in (d or {}).items() if v and k[0] <= cap}

    def new(self, d):
        return Series(self.cap, d, self.rel)

    def const(self, c):
        return self.new({(0, 0, 0): Fraction(c)})

    def __add__(self, o):
        o = o if isinstance(o, Series) else self.const(o)
        out = dict(self.d)
        for k, v in o.d.items():
            out[k] = out.get(k, 0) + v
        return self.new(out)

    __radd__ = __add__

    def __neg__(self):
        return self.new({k: -v for k, v in self.d.items()})

    def __sub__(self, o):
        return self + (-(o if isinstance(o, Series) else self.const(o)))

    def __mul__(self, o):
        if not isinstance(o, Series):
            return self.new({k: v*o for k, v in self.d.items()})
        out = {}
        for (e1, q1, h1), v1 in self.d.items():
            for (e2, q2, h2), v2 in o.d.items():
                e = e1 + e2
                if e > self.cap:
                    continue
                if h1 + h2 < 2:
                    k = (e, q1+q2, h1+h2)
                    out[k] = out.get(k, 0) + v1*v2
                else:
                    for (e3, q3, h3), v3 in self.rel.d.items():
                        if e + e3 <= self.cap:
                            k = (e+e3, q1+q2+q3, h3)
                            out[k] = out.get(k, 0) + v1*v2*v3
        return self.new(out)

    __rmul__ = __mul__

    def _unit_tail(self):
        t = self - 1
        assert all(k[0] > 0 for k in t.d), "constant term must be exactly one"
        return t

    def sqrt(self):
        """Square root with constant term one (binomial series)."""
        t, out, term = self._unit_tail(), self.const(1), self.const(1)
        for j in range(1, self.cap + 1):
            term = term*t*Fraction(Fraction(3, 2) - j, j)
            out = out + term
        return out

    def inv(self):
        t, out, term = self._unit_tail(), self.const(1), self.const(1)
        for _ in range(self.cap):
            term = -(term*t)
            out = out + term
        return out


def subst(f, cap, shift, eu, ezt, ezq, rel=None):
    """t^shift * f(u, z) with u = t^eu, z = t^ezt q^ezq times a unit coefficient.

    At the pole of lambda: t = 1/lambda, u = t^-1, z = t^3 rho^-4 (q = rho).
    At the pole of rho: t = 1/rho, u = q (order 0), z = t^4 q^-3 (q = lambda).
    """
    out = {}
    for (i, j), c in f.items():
        if eu is None:                       # u is the unit variable q
            e, qq = shift + j*ezt, i + j*ezq
        else:
            e, qq = shift + i*eu + j*ezt, j*ezq
        assert e >= 0, "negative order after the stated normalization"
        out[e, qq, 0] = out.get((e, qq, 0), 0) + c
    return Series(cap, out, rel)


def basis_pole_lambda(cap, xi):
    """B_m = t^shift_m * series at t = 1/lambda with Y ~ 2 xi lambda^2 and S ~ 1."""
    args = dict(eu=-1, ezt=3, ezq=-4)
    yhat2 = subst(F_Y, cap, 4, **args)*Fraction(1, 4)
    Yh = yhat2.sqrt()*(2*xi)                                  # Y = t^-2 Yh
    S2 = subst(G0, cap, 0, **args) + subst(G1, cap, -2, **args)*Yh
    S = S2.sqrt()                                             # sigma = +1
    Vh = (Yh - subst(lp_mul(ONE_MINUS_UZ, ONE_MINUS_UZ), cap, 2, **args)) \
        * S * subst(DEN_V, cap, 0, **args).inv()              # V = t^-2 Vh
    return [(0, Yh.const(1)), (-2, Yh), (0, S), (-2, Vh)]


def basis_pole_rho(cap):
    """B_m at t = 1/rho with formal Y and S ~ 1."""
    args = dict(eu=None, ezt=4, ezq=-3)
    rel = subst(F_Y, cap, 0, **args)
    one = Series(cap, {(0, 0, 0): Fraction(1)}, rel)
    Y = Series(cap, {(0, 0, 1): Fraction(1)}, rel)
    S2 = subst(G0, cap, 0, rel=rel, **args) + subst(G1, cap, 0, rel=rel, **args)*Y
    S = S2.sqrt()
    V = (Y - subst(lp_mul(ONE_MINUS_UZ, ONE_MINUS_UZ), cap, 0, rel=rel, **args)) \
        * S * subst(DEN_V, cap, 0, rel=rel, **args).inv()
    return [one, Y, S, V]


def check(rows, xi, order):
    imax = max(r[0] for r in rows)
    jmax = max(r[1] for r in rows)
    for i, j, m, c in rows:
        assert i >= IMIN[m] and j >= JMIN[m] and isinstance(c, int) and c
        assert i % 2 == 0 and j % 4 == 0     # polynomial in u^2 and x/u^3
    # pole of lambda: monomial lambda^i rho^j = t^-i q^j
    total = {}
    basis = basis_pole_lambda(order + 1 + imax, xi)
    for i, j, m, c in rows:
        sh, ser = basis[m]
        for (e, q, h), v in ser.d.items():
            if e + sh - i < order:
                k = (e + sh - i, q + j)
                total[k] = total.get(k, 0) + c*v
    assert not any(total.values()), "no vanishing at the pole of lambda"
    # pole of rho: lambda^i rho^j = q^i t^-j; need order >= 0
    basis = basis_pole_rho(jmax)
    total = {}
    for i, j, m, c in rows:
        for (e, q, h), v in basis[m].d.items():
            if e - j < 0:
                k = (e - j, q + i, h)
                total[k] = total.get(k, 0) + c*v
    assert not any(total.values()), "pole at the pole of rho"
    parity = sum(c for i, j, m, c in rows if m == 0) % 2
    assert parity == 1
    return sum(abs(c)*WEIGHT[m] for i, j, m, c in rows)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O.")
    data = json.loads(Path(__file__).with_name("certificate.json").read_text())
    order = data["order_at_pole_of_lambda"]
    for key, rows in sorted(data["certificates"].items()):
        xi = int(key)
        bound = check(rows, xi, order)
        root = isqrt(bound)
        print(f"xi={xi:+d} terms={len(rows)} bound={bound} P<={root}")
        assert root < 73**2
