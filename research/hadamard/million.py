"""Outer characters below one million. Python 3 and PARI/GP with proven factors."""

from argparse import ArgumentParser
from concurrent.futures import ProcessPoolExecutor
from itertools import product
import json
from math import gcd, isqrt, prod
import subprocess

from common_parts import ROWS, chi, mul, power, require, signed
from million_residual import RESIDUAL, tuples, verify as verify_residual
from outer_classes import at_center, characters, off_center, signatures

LIMIT = 10**6
SMALL = (5, 13, 17, 41, 73, 89, 97)


def prime(p):
    return p >= 2 and all(p % j for j in range(2, isqrt(p)+1))


def parameters(limit=LIMIT):
    """Positive representatives up to conjugation, subject to necessary conditions."""
    for p in SMALL:
        require(prime(p))
        d = 4 if p % 8 == 1 else 2
        roots = {pow(z, d, p) for z in range(1, p)}
        require(not any((1+t) % p in roots and (1-t) % p in roots for t in roots))
    for x in range(1, isqrt(limit-1)+1, 2):
        for y in range(8, isqrt(limit-1-x*x)+1, 8):
            b = x*x+y*y
            if gcd(x, y) == 1 and all(b % p for p in SMALL):
                yield b, x, y


def factor_numbers(numbers):
    """Use GP to prove every prime base and check each product in Python."""
    commands = [
        "default(nbthreads,1);",
        "default(factor_proven,1);",
        "proof(n)={my(f=factor(n));for(j=1,matsize(f)[1],"
        "if(!isprime(f[j,1]),quit(1)));print([Vec(f[,1]),Vec(f[,2])])};",
    ]
    for n in numbers:
        require(type(n) is int and n > 0)
        commands.append(f"proof({n});")
    commands.append("quit(0);")
    result = subprocess.run(["gp", "-fq"], input="\n".join(commands)+"\n",
                            text=True, capture_output=True, check=True)
    if result.stderr:
        raise ArithmeticError(result.stderr)
    lines = result.stdout.splitlines()
    require(len(lines) == len(numbers))
    results = []
    for n, line in zip(numbers, lines):
        qs, es = json.loads(line)
        require(len(qs) == len(es) and all(q > 2 for q in qs) and all(e > 0 for e in es))
        require(prod(q**e for q, e in zip(qs, es)) == n)
        results.append(tuple(zip(qs, es)))
    return results


def factor_batch(batch):
    """Factor |Re(alpha^16)| in two coprime parts."""
    numbers = []
    for _, x, y in batch:
        a, b = power((x, y), 8)
        numbers.extend((abs(a+b), abs(a-b)))
    parts = factor_numbers(numbers)
    for k, (b, x, y) in enumerate(batch):
        primes = tuple(q for q, _ in parts[2*k]+parts[2*k+1])
        require(numbers[2*k]*numbers[2*k+1] == abs(power((x, y), 16)[0]))
        require(len(set(primes)) == len(primes))
        batch[k] = (b, x, y, primes)
    return batch


def code(signs):
    require(set(signs) <= {-1, 1})
    return sum(1 << j for j, s in enumerate(signs) if s == -1)


def local_table(p):
    """Cache by x/y, with index p for y = 0. Skip primes dividing B or K."""
    results = []
    for r in range(p+1):
        x, y = (r, 1) if r < p else (1, 0)
        b = x*x+y*y
        if b*power((x, y), 16)[0] % p == 0:
            results.append(None)
            continue
        data = signatures(p, (b, x, y, ()))
        results.append(tuple(sum(1 << code(t) for t in data[row]) for row in ROWS))
    off_center.cache_clear()
    at_center.cache_clear()
    inverses = [0]+[pow(i, -1, p) for i in range(1, p)]
    negative = [chi(i, p) == -1 for i in range(p)]
    return p, inverses, negative, results


def order_columns(factors, rules):
    """Permute columns, prioritizing rules with few unplaced factors."""
    n = len(factors)
    chosen = 0
    order = []
    for _ in factors:
        score = [0]*n
        for mask, allowed in rules.items():
            todo = mask & ~chosen
            weight = (16-allowed.bit_count()) * 4**(n-todo.bit_count())
            while todo:
                j = todo.bit_length()-1
                score[j] += weight
                todo ^= 1 << j
        j = max((k for k in range(n) if not (chosen >> k) & 1), key=score.__getitem__)
        order.append(j)
        chosen |= 1 << j
    new_rules = {sum(((mask >> j) & 1) << i for i, j in enumerate(order)): v
                 for mask, v in rules.items()}
    return tuple(factors[j] for j in order), new_rules


def assignments(factors, rules):
    """XOR the line bits. Apply a rule once its last participating factor is placed."""
    n = len(factors)
    if n < 2 or any(v == 0 for v in rules.values()) or not (rules.get(0, 1) & 1):
        return
    if n >= 9:
        factors, rules = order_columns(factors, rules)
    by_last = [[] for _ in factors]
    columns = [0]*n
    for bit, (mask, allowed) in enumerate(rules.items()):
        if mask == 0:
            continue
        by_last[mask.bit_length()-1].append((4*bit, allowed))
        for j in range(n):
            if mask & (1 << j):
                columns[j] |= 1 << (4*bit)

    def visit(j, state, axes):
        if j == n:
            if axes == 3:
                yield tuple(g)
            return
        for line in range(5):
            # The fifth choice omits the factor from all four square classes.
            updated = state ^ (columns[j] << line) if line < 4 else state
            for shift, allowed in by_last[j]:
                if not (allowed & (1 << ((updated >> shift) & 15))):
                    break
            else:
                if line == 4:
                    yield from visit(j+1, updated, axes)
                else:
                    g[line] *= factors[j]
                    yield from visit(j+1, updated, axes | (1 << (line//2)))
                    g[line] //= factors[j]

    g = [1]*4
    yield from visit(0, 0, 0)


def at_gcd(block, row, g, q):
    """The assigned line vanishes, and all other lines still give characters."""
    b, x, y, _ = block
    r, t = (v*pow(b, -4, q) % q for v in power((x, y), 8))
    root = 2*r % q
    require((q-chi(-1, q)) % 32 == 0 and root*root % q == 2)
    line, = (j for j in range(4) if g[j] % q == 0)
    a, b0 = ((-1, 0), (1, 0), (0, -1), (0, 1))[line]
    slots = {0: list(product((1, -1), repeat=2)),
             1: [(root, 0), (-root, 0)], -1: [(0, root), (0, -root)]}
    target = tuple(chi(z, q) for z in g)
    for pairs in product(*(slots[k] for k in (a, b0, a+b0, a-b0))):
        xs, ys = zip(*pairs)
        if characters(xs, ys, 1, q) != target:
            continue
        u = (1, 0)
        for (i, j), s in zip(pairs, row):
            u = mul(u, (i+j, s*(i-j)))
        if (u[0]-16*r) % q == (u[1]-16*t) % q == 0:
            return True
    return False


def check_block(block, tables):
    _, x, y, primes = block
    factors = tuple(signed(q) for q in primes)
    conditions = [{} for _ in ROWS]
    for p, inv, negative, data in tables:
        j = inv[y % p]
        allowed = data[x*j % p if j else p]
        if allowed is None or min(allowed) == 65535:
            continue
        mask = sum(1 << k for k, q in enumerate(factors) if negative[q % p])
        for rules, bits in zip(conditions, allowed):
            if bits != 65535:
                rules[mask] = bits & rules.get(mask, 65535)
    before = 0
    survivors = set()
    for row, rules in zip(ROWS, conditions):
        for g in assignments(factors, rules):
            before += 1
            if all(at_gcd(block, row, g, q) for q in primes if prod(g) % q == 0):
                survivors.add((row, g))
    return before, tuple(sorted(survivors))


def batch_counts(batch):
    return [check_block(block, TABLES) for block in factor_batch(batch)]


def set_tables(tables):
    global TABLES
    TABLES = tables


def scan(jobs, limit, expected):
    candidates = sorted(parameters(limit))
    require(len(candidates) == expected[0])
    aux = [p for p in range(3, 602) if prime(p)]
    with ProcessPoolExecutor(jobs) as pool:
        tables = list(pool.map(local_table, aux))
    print("Auxiliary primes:", len(tables), flush=True)
    batches = [candidates[j:j+128] for j in range(0, len(candidates), 128)]
    with ProcessPoolExecutor(jobs, initializer=set_tables, initargs=(tables,)) as pool:
        counts = [v for chunk in pool.map(batch_counts, batches) for v in chunk]
    require(len(counts) == len(candidates))
    left = {b: cases for b, (_, cases) in zip(candidates, counts) if cases}
    print("Parameters:", len(candidates))
    first = sum(n > 0 for n, _ in counts), sum(n for n, _ in counts)
    second = len(left), sum(len(cases) for cases in left.values())
    for stage, (size, cases) in zip(("Auxiliary primes", "Assigned factors"), (first, second)):
        print(stage, size, "parameters,", cases, "assignments")
    require((first, second) == expected[1:])
    return left


def verify(jobs):
    left = scan(jobs, LIMIT, (17870, (101, 396), (3, 12)))
    require(tuple(left) == RESIDUAL)
    for (_, x, y), cases in left.items():
        require(set(cases) == tuples(x, y))
    verify_residual()
    print("All parameters below one million excluded on two nonsquare axes.")


if __name__ == "__main__":
    parser = ArgumentParser()
    parser.add_argument("--jobs", type=int, default=1, help="parallel worker count")
    verify(parser.parse_args().jobs)
