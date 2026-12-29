"""Outer characters and a rational half for each block below one hundred million."""

from argparse import ArgumentParser
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from common_parts import require
from million import scan
from ten_million import WITNESSES, exclude


def tests():
    """Each norm selects a direct test (zero if absent) and half tests."""
    result = {b: (617 if b == 4884673 else 0, qs) for b, qs in WITNESSES.items()}
    for line in Path(__file__).with_name("hundred-witnesses.txt").read_text().splitlines():
        size, direct, *primes = map(int, line.split())
        require(10**7 < size < 10**8 and size not in result)
        require(primes and max(primes) <= 1381 and direct in (0, *primes))
        result[size] = direct, tuple(primes)
    return result


def check(item):
    block, cases, direct, primes = item
    count, removed = exclude(block, cases, primes, direct)
    return count, removed, len(cases)-removed


def verify_remaining(remaining, jobs):
    lookup = tests()
    require(tuple(b for b, _, _ in remaining) == tuple(lookup))
    tasks = [(block, cases, *lookup[block[0]]) for block, cases in remaining.items()]
    counts = Counter()
    ordinary = 0
    with ProcessPoolExecutor(jobs) as pool:
        for count, removed, mixed in pool.map(check, tasks):
            if mixed:
                counts[count] += mixed
            ordinary += removed
    print("Direct exclusions:", ordinary)
    print("Initial classes and assignment counts:", sorted(counts.items()))
    require(ordinary == 28)
    require(counts == {8: 210, 16: 498, 32: 356, 64: 98, 128: 22, 256: 2})
    require(sum(k*v for k, v in counts.items()) == 30640)
    print("All blocks below one hundred million excluded on two nonsquare axes.")


def verify(jobs):
    remaining = scan(jobs, 10**8, (1793702, (10119, 40374), (323, 1214)))
    verify_remaining(remaining, jobs)


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--jobs", type=int, default=1, help="parallel worker count")
    verify(parser.parse_args().jobs)
