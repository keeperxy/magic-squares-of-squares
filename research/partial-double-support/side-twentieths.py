"""Verify the shared-side Laurent forms using the Python 3.8+ standard library."""

from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path

# Coefficient pairs (2c, b) for Y^2 = 1 + z(c + bv + cv^2) + z^2 v^2.
CASES = {
    'D': [(-2, 4), (-2, 8), (-1, 1), (2, -4)],
    'S': [(2, -8), (2, -4), (1, -5), (4, -10)],
}
K = 20
BOUND = 20_000


@lru_cache(maxsize=None)
def series(case, word, limits):
    """Square the product of radicals with z = 8u, then take its formal square root."""
    poly = {(0, 0): 1}
    for letter in word:
        a, b = CASES[case][int(letter) - 1]
        factors = [(0, 0, 1), (1, 0, 4*a), (1, 1, 8*b), (1, 2, 4*a), (2, 2, 64)]
        out = {}
        for (i, j), x in poly.items():
            for p, q, y in factors:
                key = i+p, j+q
                out[key] = out.get(key, 0) + x*y
        poly = out
    # The coefficient of u^0 is identically one.
    root = {(0, 0): 1}
    for j, limit in enumerate(limits):
        for i in range(1, limit):
            value = poly.get((i, j), 0)
            for r in range(1, i):
                for t in range(j+1):
                    value -= root.get((r, t), 0) * root.get((i-r, j-t), 0)
            if value % 2:
                raise ArithmeticError('nonintegral scaled series')
            if value:
                root[i, j] = value // 2
    return root


def verify(case, signs, m, k, gain, lines):
    if min(m, k, gain) < 1:
        raise ValueError('invalid parameters')
    limits = tuple(max(m, m+gain+k-j, m+gain+(K-1)*(k-j))
                   for j in range(max(2*k+2*m-1, k+gain)))
    coeff, odd, size = {}, 0, 0
    for line in lines:
        word, index, *values = line.split()
        word = '' if word == '-' else word
        if word != ''.join(x for x in '1234' if x in word):
            raise ValueError('invalid radical product')
        if sum(signs[int(x)-1] == '-' for x in word) % 2:
            raise ValueError('negative product sign')
        s = len(word)
        eps = (-1)**sum(x in '13' for x in word)
        root = series(case, word, limits)
        i = int(index)
        for j, value in enumerate(map(int, values)):
            if not value:
                continue
            I, J = 2*m-s-i, 2*k-s-j
            if min(i, j, I, J) < 0 or (i, j) > (I, J):
                raise ValueError('invalid reflection')
            terms = [(i, j, value)]
            if (i, j) != (I, J):
                terms.append((I, J, eps*value))
            elif eps < 0:
                raise ValueError('anti-invariant fixed point')
            for p, q, x in terms:
                if not word:
                    odd += x
                a, b = 2*(p-m)+s, 2*(q-k)+s
                size += abs(x)*4**s*(1 + isqrt(10**(abs(a)+abs(a-b)) - 1))
                scale = x * 8**p
                for (r, t), y in root.items():
                    u, v = p+r, q+t
                    if v < len(limits) and u < limits[v]:
                        coeff[u, v] = coeff.get((u, v), 0) + scale*y
    if odd % 2 == 0 or any(coeff.values()):
        raise ArithmeticError('parity or series failure')
    if size >= BOUND**(2*gain):
        raise ArithmeticError(f'size failure for {case} {signs}: {size}')
    return size


def main():
    expected = {(case, ''.join(s)) for case in CASES for s in product('+-', repeat=4)
                if s[0] != s[1]}
    data = Path(__file__).with_suffix('.txt').read_text(encoding='ascii')
    for block in data.strip().split('\n\n'):
        header, *lines = block.splitlines()
        case, signs, m, k, gain = header.split()
        expected.remove((case, signs))
        size = verify(case, signs, int(m), int(k), int(gain), lines)
        print(header, size)
    if expected:
        raise ArithmeticError('incomplete sign coverage')


if __name__ == '__main__':
    main()
