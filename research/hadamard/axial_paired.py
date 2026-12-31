"""Conjugate-paired Laurent certificate for four full directions."""
import json
from pathlib import Path
from split_y_13 import HALF, ring


def check_pole(coeff, depth, order):
    # z=1/r, u=t^2, x=r^2. Keep the two branches of Y together.
    mon, rel = ring(depth+order+4)
    z, t, ti = mon(1), mon(0, 1), mon(0, -1)
    y = mon(0, 0, 1)
    h = (t*z)**2
    rel.update(1+4*t**8+6*h**2+h**4+4*z**8)
    s = (1+h+HALF*(ti*z)**4*((h-1)*y+h**3-h**2+5*h-1))**HALF
    tau = (y-(1-h)**2)*(1+ti**2*z**6)**(-1)
    v = tau*s
    # In the second piece factor out conjugate(S), with pole order at most 5.
    mixed = [s, v*ti**3*z, v*tau*ti**6*z**2]
    basis = [[mon(), y, s, v, *mixed],
             [mon(), y*ti**4, mon(), tau*ti**6*z**2, *mixed]]
    pieces = [mon(c=0), mon(c=0)]
    for (i, j, m), c in coeff.items():
        for b, sign in ((0, 1), (1, -1)):
            block = int(m >= 4 or (b and m in (2, 3)))
            shift = 4 if b and m == 1 else 0
            pieces[block] += mon(depth-j*sign-shift, i*sign, c=c)*basis[b][m]
    assert all(n >= depth+order for n, _, _ in pieces[0])
    assert not pieces[1]


def verify(data, depth, order, height):
    coeff = {}
    for i, j, m, values in data:
        assert all(type(v) is int for v in (i, j, m, *values))
        assert 0 <= m <= 6
        for offset, c in enumerate(values):
            if c:
                key = (i, j+offset, m)
                assert key not in coeff
                coeff[key] = c
    for i, j, m in coeff:
        assert max((0, 0, 2, 0, 3, 4, 5)[m]-i,
                   (0, 4, 1, 5, 3, 4, 5)[m]+i) <= height
        assert max((0, 4, 5, 3, 5, 4, 3)[m]-j,
                   (0, 0, 0, 0, 5, 4, 3)[m]+j) <= depth
    check_pole(coeff, depth, order)
    total = sum(c for (_, _, m), c in coeff.items() if not m)
    assert total % 2 == 1
    weights = (1, 4, 4, 7, 16, 28, 49)
    bound = sum(abs(c)*weights[m] for (_, _, m), c in coeff.items())
    assert bound < 325**order
    assert 325**7 < 91**7*7529
    assert 95 > 91 and 1494 > 16*91
    assert 25*91**5 < 4*200801**2 and 325**5 < 100*200801**2
    print(len(coeff), total, bound)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    verify(json.loads(Path(__file__).with_suffix(".json").read_text()), 56, 14, 27)
