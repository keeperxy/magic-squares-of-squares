"""Verify the three certificates in mod-three.md with Python 3."""
from pathlib import Path


def add(*polys):
    result = {}
    for poly in polys:
        for key, value in poly.items():
            result[key] = (result.get(key, 0) + value) % 3
    return {key: value for key, value in result.items() if value}


def neg(poly):
    return {key: -value % 3 for key, value in poly.items()}


def mul(*polys, truncate=False):
    result = {(0, 0): 1}
    for poly in polys:
        product = {}
        for (i, j), c in result.items():
            for (p, q), d in poly.items():
                if truncate and i + j + p + q > 2:
                    continue
                key = (i + p, j + q)
                product[key] = product.get(key, 0) + c * d
        result = add(product)
    return result


def power(poly, n, truncate=False):
    return mul(*([poly] * n), truncate=truncate)


def certificates():
    out = [{}, {}, {}]
    for line in Path(__file__).with_name("coefficients.txt").read_text().splitlines():
        es, ls, js, word = line.split()
        e, l, j = map(int, (es, ls, js))
        assert e in (0, 1) and 0 <= l <= 16 - e and j >= 0
        for pos, letter in enumerate(word):
            i = (j + e) % 2 + 2 * pos
            code = "abcdefghijklmnopqrstuvwxyz0".index(letter)
            for poly in out:
                if code % 3:
                    assert (e, l, i, j) not in poly
                    poly[e, l, i, j] = code % 3
                code //= 3
    return out


one, u, v = {(0, 0): 1}, {(1, 0): 1}, {(0, 1): 1}
h = mul(u, v)
r = add(one, h)
J = mul(h, add(one, neg(h)))
M = power(add(u, v), 2)
N = mul(M, add(one, neg(M)))
U2 = add(mul(u, u), mul(v, v), neg(one))
F = mul(U2, N, add(mul(J, J), mul(r, r, N)))
frames = {(e, l): mul(power(N, l), power(J, 16 - e - l))
          for e in (0, 1) for l in range(17 - e)}


def leading(poly, sign):
    degree = max(sign * i + j for i, j in poly)
    return degree, {(i, j): c for (i, j), c in poly.items() if sign * i + j == degree}


def check_orders(poly):
    p, q = (add(*(mul({(i, j): c}, frames[e, l])
                  for (e, l, i, j), c in poly.items() if e == bit))
            for bit in (0, 1))
    norm = add(mul(p, p), neg(mul(F, q, q)))
    gx = mul(h, M, add(u, neg(v)), add(mul(u, u), mul(v, v)))
    gy = mul(r, power(v, 5))
    for sign, g in [(1, gx), (-1, gy)]:
        assert leading(F, sign)[1] == mul(g, g)
        deg, top = leading(p, sign)
        assert leading(mul(q, g), sign) == (deg, neg(top))
        limit = deg + 16 * leading(J, sign)[0]
        actual = leading(norm, sign)[0]
        assert actual <= limit
        print(f"Weight ({sign},1) gives numerator {deg} and norm {actual} <= {limit}")


def jet(poly, coords):
    powers = [[power(t, i, truncate=True) for i in range(1 + max(k[n] for k in poly))]
              for n, t in enumerate(coords)]
    value = add(*(mul({(0, 0): c}, *(p[i] for p, i in zip(powers, key)), truncate=True)
                  for key, c in poly.items()))
    return [value.get(k, 0) for k in [(2, 0), (1, 1), (0, 2)]]


def check_jets(polys):
    a2, ab, b2 = {(2, 0): 1}, {(1, 1): 1}, {(0, 2): 1}
    A = add(one, a2)
    W = add(one, neg(b2))
    for V, sigma in [(add(one, neg(a2)), ab), (ab, add(neg(one), a2, b2))]:
        for change in (False, True):
            if change:
                V, sigma = neg(V), neg(sigma)
            coords = sigma, W, add(A, V), add(A, neg(V))
            rows = [jet(poly, coords) for poly in polys]
            (a, b, c), (d, e, f), (g, h, i) = rows
            det = (a*(e*i-f*h) - b*(d*i-f*g) + c*(d*h-e*g)) % 3
            assert det
            print(f"Quadratic jets {rows} have determinant {det}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    functions = certificates()
    for function in functions:
        check_orders(function)
    check_jets(functions)

    # At A = 0 the remaining possible residues have V = 1 or -1.
    # Check the three derivatives in A, V, sigma, at W = sigma = 0.
    derivatives = []
    for poly in functions:
        dA = dV = ds = 0
        for (e, l, i, j), c in poly.items():
            if l:
                continue
            t = c * (-1)**j
            if e:
                ds += t
            else:
                dA += t*(i-j)
                dV += t*(i+j)
        derivatives.append((dA % 3, dV % 3, ds % 3))
    assert derivatives == [(0, 1, 2), (2, 1, 1), (2, 0, 0)]
    print(f"Additional derivatives at V = 1 are {derivatives}")
