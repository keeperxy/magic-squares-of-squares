"""Independent counts for least_scan.cpp and grid_scan.cpp using a prime-counting sieve."""
from bisect import bisect_right
from math import isqrt
import sys


def split_counts(bound):
    """Count odd primes == ±1 mod 8 up to each floor(bound / j)."""
    root = isqrt(bound)
    values = [bound // j for j in range(1, bound // (root + 1) + 1)]
    values.extend(range(root, 0, -1))
    # Count odd integers > 1 in the two classes of the character (2/n).
    plus = {n: (n + 7) // 8 + (n + 1) // 8 - 1 for n in values}
    minus = {n: (n + 5) // 8 + (n + 3) // 8 for n in values}
    primes = []
    for p in range(3, root + 1, 2):
        a, b = plus[p - 1], minus[p - 1]
        if plus[p] == a and minus[p] == b:
            continue
        if plus[p] > a:
            primes.append(p)
            keep, flip = plus, minus
        else:
            keep, flip = minus, plus
        # Delete p*m for m >= p surviving all earlier sieve steps.
        # Multiplication by a negative-character prime swaps classes.
        square = p * p
        for n in values:
            if n < square:
                break
            keep[n] -= plus[n // p] - a
            flip[n] -= minus[n // p] - b
    return primes, plus


def counts(bound):
    primes, pi = split_counts(bound)

    def visit(n, first):
        # Nonempty products of primes starting at index first, up to n.
        # Treat single primes in bulk, then fix the least prime power.
        roots = pi[n] - first
        seeds, cubes = 3 * roots, 27 * roots
        for j in range(first, bisect_right(primes, isqrt(n))):
            p = primes[j]
            m, weight = n // p, 3
            while m:
                if weight > 3:
                    roots += 1
                    seeds += weight
                    cubes += weight**3
                if m > p:
                    r, s, c = visit(m, j + 1)
                    roots += r
                    seeds += weight * s
                    cubes += weight**3 * c
                m //= p
                weight += 2
        return roots, seeds, cubes

    return pi[bound], *visit(bound, 0)


if __name__ == "__main__":
    if len(sys.argv) != 2 or not 2 <= int(sys.argv[1]) <= 10**12:
        sys.exit("Usage: python3 least_counts.py upper  (2 <= upper <= 10^12)")
    x = int(sys.argv[1])
    primes, roots, seeds, cubes = counts(x)
    print("Split primes through upper:", primes)
    print("Admissible x > 1:", roots)
    print("Seeds:", seeds)
    print("Sum of cubes of seed counts:", cubes)
    print("Congruence count upper bound:", (x - 1).bit_length()**2 * cubes // 2)
