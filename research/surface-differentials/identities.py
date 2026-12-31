"""Symbolic identities used in research/surface-differentials/README.md.

Curve: E: y^2 = x^3 - x, with [i](x, y) = (-x, i*y) and 2-torsion
roots e in {-1, 0, 1}. For j in {-1, 0, 1} put e_j = -j and
    s_j(P) = ((x - e_j)^2 - (e_j - e')(e_j - e'')) / (2y),
where e', e'' are the other two roots. The script checks
    s_j^2 = x(2P) + j,  y(2P) = s_{-1} s_0 s_1,
    x(2[i]P) = -x(2P),  x(2(P + T)) = x(2P) for T = (0, 0).
Translation invariance for the other 2-torsion points follows by
the same computation, or from x(2(P+T)) = x(2P + 2T) = x(2P).
Run: python3 -I identities.py   (prints six lines ending in True)
"""
from sympy import I, Poly, expand, fraction, simplify, symbols, together

x, y = symbols('x y')
F = x**3 - x


def reduce_y(e):
    """Rewrite a rational function of x, y using y^2 = F."""
    n, d = fraction(together(e))

    def rr(p):
        q = 0
        for (k,), c in Poly(expand(p), y).terms():
            q += c * F**(k // 2) * y**(k % 2)
        return expand(q)

    return rr(n) / rr(d)


lam = (3 * x**2 - 1) / (2 * y)
x2 = lam**2 - 2 * x
y2 = lam * (x - x2) - y

roots = {-1: 1, 0: 0, 1: -1}  # j -> e_j = -j
s = {}
for j, e in roots.items():
    o = [v for v in roots.values() if v != e]
    s[j] = ((x - e)**2 - (e - o[0]) * (e - o[1])) / (2 * y)
    print(f's_{j}^2 = x(2P) + {j}:', simplify(reduce_y(s[j]**2 - (x2 + j))) == 0)

print('y(2P) = s_-1 s_0 s_1:', simplify(reduce_y(y2 - s[-1] * s[0] * s[1])) == 0)

xi2 = x2.subs({x: -x, y: I * y}, simultaneous=True)
print('x(2[i]P) = -x(2P):', simplify(reduce_y(xi2 + x2)) == 0)

lt = y / x
xt = lt**2 - x
yt = lt * (x - xt) - y
x2t = x2.subs({x: xt, y: yt}, simultaneous=True)
print('x(2(P+T)) = x(2P):', simplify(reduce_y(x2t - x2)) == 0)
