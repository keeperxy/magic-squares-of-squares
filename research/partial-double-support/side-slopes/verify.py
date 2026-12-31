"""Verify the auxiliary forms for the common side. Python 3.8+, standard library."""

from functools import lru_cache
from itertools import product
from math import comb, gcd, isqrt
from pathlib import Path


M, B = 6, 3
# The entries are (2c, b) in Y^2 = 1 + z(c + bv + cv^2) + z^2 v^2.
CASES = {
    'D': [(-2, 4), (-2, 8), (-1, 1), (2, -4)],
    'S': [(2, -8), (2, -4), (1, -5), (4, -10)],
}
SIGNS = [s for s in product((1, -1), repeat=4) if s[0] != s[1]]
# Keep a rectangle sufficient for the two different series tests.
P_LIMIT = 2*M + 4*(B-1)
IMAX = max(P_LIMIT, M+8+4*B-1)
JMAX = 2*B + 2*(M+1) - 2


def multiply(x, y):
    result = {}
    for (i, j), a in x.items():
        for (k, l), b in y.items():
            if i+k <= IMAX and j+l <= JMAX:
                key = i+k, j+l
                result[key] = result.get(key, 0) + a*b
    return result


@lru_cache(maxsize=None)
def expand(case, word):
    """Use z = 8u. Each radical is sqrt(1+4W), with W divisible by u."""
    if not word:
        return {(0, 0): 1}
    if len(word) > 1:
        return multiply(expand(case, word[0]), expand(case, word[1:]))
    c, b = CASES[case][int(word)-1]
    w = {(1, 0): c, (1, 1): 2*b, (1, 2): c, (2, 2): 16}
    power = {(0, 0): 1}
    result = power.copy()
    for i in range(1, IMAX+1):
        power = multiply(power, w)
        factor = (-1)**(i-1) * comb(2*i, i) // (2*i-1)
        for key, a in power.items():
            result[key] = result.get(key, 0) + factor*a
    return result


def terms(rows):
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
            k, l = 2*M-h-i, 2*B-h-j
            if min(i, j, k, l) < 0 or (i, j) > (k, l):
                raise ValueError("invalid reflection")
            yield word, i, j, x
            if (i, j) != (k, l):
                yield word, k, l, eps*x
            elif eps < 0:
                raise ValueError("negative fixed sign")


def verify(case, rows):
    first, second = {}, {}
    leading = [0] * len(SIGNS)
    bound = 0
    for word, i, j, x in terms(rows):
        h = len(word)
        a, b = 2*(i-M)+h, 2*(j-B)+h
        bound += abs(x)*4**h*(1 + isqrt(10**(abs(a)+abs(a-b))-1))
        if (i, j) == (0, B):
            for r, signs in enumerate(SIGNS):
                parity = sum(signs[int(t)-1] < 0 for t in word)
                leading[r] += (-1)**parity * x

        # At p take signs (+,-,+,+) and separate the three parity bits.
        key = ('1' in word) ^ ('2' in word), '3' in word, '4' in word
        sign = -1 if '2' in word else 1
        for (k, l), y in expand(case, word).items():
            u, v = i+k, j+l
            c = x * 8**i * y
            if u <= P_LIMIT and v < B:
                first[key, u, v] = first.get((key, u, v), 0) + sign*c
            if v <= JMAX and u < max(M+1, M+6+B-v, M+8+4*(B-v)):
                second[u, v] = second.get((u, v), 0) + c

    if any(first.values()) or any(second.values()):
        raise ArithmeticError("nonzero series coefficient")
    if bound >= 10**24:
        raise ArithmeticError("excessive height")
    print(case, "height", bound, "leading coefficients", leading)
    return leading


def main():
    data = Path(__file__).with_name('forms.txt').read_text(encoding='ascii')
    leading = {case: [] for case in CASES}
    for block in data.strip().split('\n\n'):
        case, *rows = block.splitlines()
        leading[case].append(verify(case, rows))
    for case, values in leading.items():
        if len(values) != 2:
            raise ArithmeticError("incomplete coverage")
        divisors = [gcd(a, b) for a, b in zip(*values)]
        for d in divisors:
            if not d:
                raise ArithmeticError("both coefficients vanish")
            for prime in (2, 3, 5):
                while d % prime == 0:
                    d //= prime
            if d != 1:
                raise ArithmeticError("uncovered prime")
        print(case, "leading coefficient gcds", divisors)


if __name__ == '__main__':
    main()
