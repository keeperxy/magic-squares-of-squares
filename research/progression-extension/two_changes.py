"""Additional rectangles for the two-change case, up to 39 in both slopes."""

import json
from itertools import product
from pathlib import Path

from two_sides import BOUND, bar, check, finite, mod, mul, power


def common_branch(m, z, delta, L):
    """Coefficients of the common square root after X=4T, Z=4zT^m."""
    h = [0] * L
    h[0] = 1
    for d, c in [(m + 1, 96 * z), (2 * m + 2, 256 * z * z)]:
        if d < L:
            h[d] = c
    for i in range(2, L):
        h[i] -= 16 * h[i - 2]
    h[m] += 8 * delta * z
    root = [1]
    for i in range(1, L):
        c = h[i] - sum(root[t] * root[i - t] for t in range(1, i))
        assert not c % 2
        root.append(c // 2)
    return root


def columns():
    for j in range(2):
        for r in range(28):
            for l in range(j - 1, 2):
                if not r and 2 * l < j:
                    continue
                yield r, l, j


def terms(r, l, j, delta):
    yield r, l, 1
    if r or l or j:
        yield -r, j - l, delta**j


def residues(delta):
    units = list(product([-1, 1], repeat=2))
    pts = set()
    for u, v, w in product(units, repeat=3):
        t = mul(v, (-u[0], u[1]))
        Y = mul(mul(w, w), bar(t))
        H = mul((v[0] - delta * u[0], v[1] + delta * u[1]), (-w[0], w[1]))
        pts.add(tuple(map(mod, [t, Y, H])))
    return sorted(pts)


def value(r, l, j, delta, t, Y, H):
    a = b = 0
    for u, v, sg in terms(r, l, j, delta):
        z = mul(power(t, u), power(Y, v))
        if j:
            z = mul(z, H)
        a += sg * z[0]
        b += sg * z[1]
    assert b % 3 == 0
    return a % 3


def common(vec, delta):
    cols = list(columns())
    assert all(len(v) == len(cols) and all(type(c) is int for c in v) for v in vec)
    for m in (23, 39):
        L = 9 + 27 + m
        for z in range(1, (L - 1) // m + 2):
            h = common_branch(m, z, delta, L)
            for v in vec:
                series = [0] * L
                for coeff, (r, l, j) in zip(v, cols):
                    if not coeff:
                        continue
                    for a, b, sg in terms(r, l, j, delta):
                        d = 27 - a + (1 - b) * m
                        assert d >= 0
                        if d >= L:
                            continue
                        c = sg * coeff * 4 ** (27 - a) * (4 * z) ** (1 - b)
                        if j:
                            for i, x in enumerate(h[: L - d]):
                                series[d + i] += c * x
                        else:
                            series[d] += c
                assert not any(series)
    costs = [
        sum(
            6 ** abs(u - v) * 3 ** abs(2 * v - j) * 7**j
            for u, v, _ in terms(r, l, j, delta)
        )
        for r, l, j in cols
    ]
    height = max(sum(abs(a) * b for a, b in zip(v, costs)) for v in vec)
    assert 0 < height < BOUND**9
    pts = residues(delta)
    for point in pts:
        vals = [value(*c, delta, *point) for c in cols]
        assert any(sum(x * y for x, y in zip(v, vals)) % 3 for v in vec)
    print(
        "common", delta, len(cols), len(vec), height.bit_length(), len(pts), flush=True
    )


def main():
    if not __debug__:
        raise SystemExit("Run without -O.")
    A, B = json.loads(Path(__file__).with_suffix(".json").read_text())
    cases = [
        [l, h, 23, 39, x, y]
        for l, h in [(2, 4), (4, 8), (8, 15), (15, 23)]
        for x, y in product([-1, 1], repeat=2)
    ]
    assert [r[:6] for r in A] == cases
    assert all(r[6] >= 1 and r[7] >= 1 and r[8] in (0, 1) and r[9] >= 1 for r in A)
    for i in range(0, len(A), 4):
        results = [check(row) for row in A[i : i + 4]]
        print(
            *cases[i][:4],
            sum(n for n, _, _ in results),
            " ".join(f"{h}/{g}" for _, h, g in results),
            flush=True,
        )
    assert len(B) == 2
    for vec, delta in zip(B, (-1, 1)):
        common(vec, delta)
    finite(BOUND, 39)


if __name__ == "__main__":
    main()
