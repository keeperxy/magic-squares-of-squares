"""Verify the common side forms for slopes from 4 through 19. Python 3.8+."""

from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path

# Each pair gives (2c, b) in Y^2 = 1 + z(c + bv + cv^2) + z^2 v^2.
CASES = {
    'D': [(-2, 4), (-2, 8), (-1, 1), (2, -4)],
    'S': [(2, -8), (2, -4), (1, -5), (4, -10)],
}


@lru_cache(maxsize=None)
def expansion(case, word, imax, jmax):
    """Take the product of radicands and then its formal square root, z = 8u."""
    poly = {(0, 0): 1}
    for letter in word:
        a, b = CASES[case][int(letter)-1]
        out = {}
        for (i, j), x in poly.items():
            for p, q, y in [(0, 0, 1), (1, 0, 4*a), (1, 1, 8*b), (1, 2, 4*a), (2, 2, 64)]:
                key = i+p, j+q
                out[key] = out.get(key, 0) + x*y
        poly = out
    # The constant in u is identically 1.
    root = {(0, 0): 1}
    for i in range(1, imax+1):
        for j in range(jmax+1):
            value = poly.get((i, j), 0)
            for r in range(1, i):
                for t in range(j+1):
                    value -= root.get((r, t), 0) * root.get((i-r, j-t), 0)
            if value % 2:
                raise ArithmeticError("nonintegral scaled coefficient")
            if value:
                root[i, j] = value // 2
    return root


def terms(rows, m, b):
    for row in rows:
        word, index, *coefficients = row.split()
        word = '' if word == '-' else word
        if word != ''.join(a for a in '1234' if a in word):
            raise ValueError("invalid product")
        i, h = int(index), len(word)
        eps = (-1)**sum(a in '13' for a in word)
        for j, x in enumerate(map(int, coefficients)):
            if not x:
                continue
            k, l = 2*m-h-i, 2*b-h-j
            if min(i, j, k, l) < 0 or (i, j) > (k, l):
                raise ValueError("invalid reflection")
            yield word, i, j, x
            if (i, j) != (k, l):
                yield word, k, l, eps*x
            elif eps < 0:
                raise ValueError("negative fixed sign")


def verify(case, signs, m, b, gain, rows):
    if min(m, b, gain) <= 0 or m+gain > 19:
        raise ValueError("invalid parameters")
    first, middle, second = {}, {}, {}
    bound, parity = 0, 0
    pmax = 2*m + 4*(b-1)
    imax = max(pmax, m+gain+19*b-1)
    jmax = b + (m+gain-1)//4
    for word, i, j, x in terms(rows, m, b):
        h = len(word)
        u, r = 2*(i-m)+h, 2*(j-b)+h
        bound += abs(x)*4**h*(1 + isqrt(10**(abs(u)+abs(u-r))-1))
        if not word:
            parity += x
        bits = ('1' in word) ^ ('2' in word), '3' in word, '4' in word
        sign = (-1)**sum(signs[int(t)-1] == '-' for t in word)
        scale = x * 8**i
        for (a, c), y in expansion(case, word, imax, jmax).items():
            k, l = i+a, j+c
            value = scale*y
            if l < b and k <= pmax:
                first[bits, k, l] = first.get((bits, k, l), 0) + value
            if l == b and k < m+gain:
                middle[k] = middle.get(k, 0) + value
            if k < m+gain + max(4*(b-l), 19*(b-l)):
                second[k, l] = second.get((k, l), 0) + sign*value
    if any(first.values()) or any(middle.values()) or any(second.values()):
        raise ArithmeticError("nonzero series coefficient")
    if parity % 2 == 0 or bound >= 20_000**(2*gain):
        raise ArithmeticError("parity or height failure")
    print(case, signs, m, b, gain, bound)


def main():
    expected = {(case, ''.join(s)) for case in CASES for s in product('+-', repeat=4)
                if s[0] != s[1]}
    data = Path(__file__).with_name("high.txt").read_text(encoding="ascii")
    for block in data.strip().split('\n\n'):
        header, *rows = block.splitlines()
        case, signs, m, b, gain = header.split()
        expected.remove((case, signs))
        verify(case, signs, int(m), int(b), int(gain), rows)
    if expected:
        raise ArithmeticError("incomplete coverage")


if __name__ == '__main__':
    main()
