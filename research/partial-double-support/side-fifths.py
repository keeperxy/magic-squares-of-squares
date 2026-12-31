"""Check the 16 integer sextics in side-fifths.txt using Python 3.8+."""

from itertools import product
from math import comb
from pathlib import Path
import re


# Keys are powers of u, v, where x^2/t^2 = 4u and t^2/e^2 = 16v.
# A downward closed set of exponents suffices for every product.
LIMITS = (17, 13, 9, 5, 4)


def multiply(a, b):
    result = {}
    for (i, j), x in a.items():
        for (k, l), y in b.items():
            if i + k < len(LIMITS) and j + l < LIMITS[i + k]:
                key = (i + k, j + l)
                result[key] = result.get(key, 0) + x * y
    return result


def radical(w):
    # sqrt(1+4w) by the binomial theorem. Every w has zero constant.
    power = {(0, 0): 1}
    result = power.copy()
    for k in range(1, len(LIMITS) + max(LIMITS)):
        power = multiply(power, w)
        if not power:
            break
        c = (-1)**(k - 1) * comb(2*k, k) // (2*k - 1)
        for key, value in power.items():
            result[key] = result.get(key, 0) + c * value
    return result


# Strip a factor rho = sqrt(2) from each of d, a, f, y.
SERIES = {
    'x': {(1, 1): 64},
    't': {(0, 1): 16},
    'y': multiply({(0, 1): 8}, radical({(1, 0): 1})),
    'b': radical({(0, 1): -2, (1, 1): 8}),
    'c': radical({(0, 1): 2, (1, 1): -8}),
    'd': radical({(1, 1): -8}),
    'a': radical({(0, 1): -2}),
    'f': radical({(0, 1): -1, (1, 1): -4}),
}


def check(terms, signs):
    # Accumulate the two rational coordinates separately.
    sums = [{}, {}]
    for coefficient, word in terms:
        power = {(0, 0): coefficient}
        count = 0
        for letter in word:
            power = multiply(power, SERIES[letter])
            if letter in 'dafy':
                count += 1
        row = sums[count % 2]
        scale = (-1)**sum(signs.get(c) == '-' for c in word) * 2**(count // 2)
        for key, value in power.items():
            row[key] = row.get(key, 0) + value * scale
    if any(value for row in sums for value in row.values()):
        raise ValueError('A required coefficient is nonzero')


def main():
    labels = set()
    largest = 0
    data = Path(__file__).with_suffix('.txt').read_text(encoding='ascii')
    for block in data.strip().split('\n\n'):
        label, *tokens = block.split()
        if label in labels:
            raise ValueError('Duplicate label')
        labels.add(label)
        b, c, f, y = label
        terms = []
        for token in tokens:
            match = re.fullmatch(r'([+-][0-9]+)([xtybcadf]*)', token)
            if not match:
                raise ValueError(token)
            coefficient, word = match.groups()
            if sum(2 if letter in 'xty' else 1 for letter in word) > 6:
                raise ValueError('Degree exceeds six')
            terms.append((int(coefficient), word))
        if sum(z for z, _ in terms) % 2 != 1:
            raise ValueError('Expected odd coefficient sum')
        largest = max(largest, sum(abs(z) for z, _ in terms))
        check(terms, {})
        check(terms, dict(b=b, c=c, f=f, a='-' if b == '+' else '+', y=y))
    if labels != {''.join(s) for s in product('+-', repeat=4)}:
        raise ValueError('Missing or invalid label')
    if largest >= 15_000_000 or 8 * largest >= (7 * 17)**4:
        raise ValueError('Insufficient size bound')
    print('Verified sextics:', len(labels))
    print('Largest absolute coefficient sum:', largest)


if __name__ == '__main__':
    main()
