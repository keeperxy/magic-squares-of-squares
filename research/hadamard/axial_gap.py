"""Exact exclusion of X/Y <= 10000 in the square-axis case."""

from itertools import product

from common_parts import check_auxiliary, chi, power, require


PRIMES = (
    3, 5, 7, 11, 13, 17, 19, 23, 31, 41, 43, 47, 59, 67, 71, 73, 79, 83, 89,
    97, 103, 107, 127, 131, 139, 151, 163, 167, 179, 191, 199, 211, 223, 227, 233,
)


def residues(q):
    """For each character of h, return a superset of possible g modulo q."""
    check_auxiliary(q)
    half = pow(2, -1, q)
    roots = {x*x % q: x for x in range(q)}
    order = q - chi(-1, q)
    classes = {}
    for r, t in product(range(q), repeat=2):
        if (r*r + t*t) % q != 1:
            continue
        j = 2*r*t % q
        e = 1 if power((r, t), order // 2)[0] % q == 1 else -1
        classes.setdefault(e, {}).setdefault(j, set()).add(((r*r-t*t) % q, r))
    table = {1: set(), -1: set()}
    for e, slots in classes.items():
        for a, b in product(slots, repeat=2):
            c, d = (a+b) % q, (a-b) % q
            if c not in slots or d not in slots:
                continue
            for (ra, A), rc, rd in product(slots[a], {x for x, _ in slots[c]},
                                          {x for x, _ in slots[d]}):
                D = (rc-rd)*half % q
                if (ra+D) % q not in roots or (ra-D) % q not in roots:
                    continue
                for i, j in product((-1, 1), repeat=2):
                    V = (i*roots[(ra+D) % q]+j*roots[(ra-D) % q])*half % q
                    T = (A+V) % q
                    if T == 0:
                        continue
                    H = (A*A-V*V) % q
                    if H not in roots or (1-H) % q not in roots:
                        continue
                    g = (4-T*T)*pow(H, -1, q) if H else 2+(rc+rd)**2
                    table[chi(T, q)*e].add(g % q)
    return table


def dyadic_classes(h):
    """Pairs (residue, modulus) for d = h^2 g."""
    w = (h & -h).bit_length()-1
    if w == 0 and h % 8 in (1, 7):
        yield 3*h*h, 4096
    if w == 1 and h % 16 in (2, 14):
        yield 6*h*h, 1 << 16
        for m in (10, 12, 14):
            yield 6*h*h+(1 << m), 1 << min(16, m+3)
    if w >= 9 and w % 2:
        yield 6*h*h+(1 << (w+1)), 1 << (w+4)


def check(bound):
    tables = [(q, residues(q)) for q in PRIMES]
    count = 0
    for h in range(1, 2*bound):
        choices = list(dyadic_classes(h))
        if not choices:
            continue
        low = 2*h*h+1
        high = min(5*h*h+2*h*bound, 6*h*h+bound**2)
        tests = [(q, {g*h*h % q for g in table[chi(h, q)]})
                 for q, table in tables if h % q]
        tests.sort(key=lambda t: len(t[1])/t[0])
        for residue, step in choices:
            starts = [low+(residue-low) % step]
            for index, (q, allowed) in enumerate(tests):
                if not starts:
                    break
                if step*q > high-low:
                    for start in starts:
                        for d in range(start, high, step):
                            if d % q not in allowed or d in (3*h*h, 6*h*h):
                                continue
                            if all(d % p in s for p, s in tests[index+1:]):
                                raise ArithmeticError(f"surviving h={h}, d={d}")
                    break
                inv = pow(step, -1, q)
                starts = [v+step*((a-v)*inv % q) for a in allowed for v in starts]
                step *= q
            else:
                raise ArithmeticError("insufficient moduli for the interval")
        count += 1
    require(count > 0)
    print(f"Checked {count} dyadically admissible h for X/Y <= {bound}.")
    print("No level outside 3 and 6 survived.")


if __name__ == "__main__":
    check(10000)
