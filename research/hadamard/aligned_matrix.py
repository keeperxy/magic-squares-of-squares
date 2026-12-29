"""Binary matrix of aligned quartic twists. See aligned-matrix.md."""

from math import gcd

from common_parts import require


def factors(value):
    """Trial division is intended for small triples."""
    value = abs(value)
    require(value > 0 and value % 2 == 1)
    result = {}
    p = 3
    while p * p <= value:
        while value % p == 0:
            value //= p
            result[p] = result.get(p, 0) + 1
        p += 2
    if value != 1:
        result[value] = 1
    return result


def unit(value, p):
    require(value != 0)
    while value % p == 0:
        value //= p
    return value


def character(value, p):
    result = pow(value, (p - 1) // 2, p)
    require(result in (1, p - 1))
    return int(result == p - 1)


def discriminant_block(d):
    return [
        p for p, k in factors(d).items()
        if k % 2 or (k % 4 == 2 and not character(unit(d, p), p))
    ]


def dimension(rows):
    columns = len(rows[0])
    basis = {}
    for row in rows:
        require(len(row) == columns)
        x = sum(c << j for j, c in enumerate(row))
        while x:
            k = x.bit_length() - 1
            if k not in basis:
                basis[k] = x
                break
            x ^= basis[k]
    return columns - len(basis)


def matrix(A, B, n):
    require(n > 1 and gcd(A, B) == 1 and A % 2 == 1 and A*A + B*B == n*n)
    J = B*B - A*A
    ds = [5*n*n - 8*sign*A*B for sign in (1, -1)]
    base = [p for p, k in factors(n*J).items() if k % 2]
    pair = [discriminant_block(d) for d in ds]
    width = len(base) + sum(map(len, pair))
    rows = [[0] * width for _ in range(width)]
    for i, p in enumerate(base):
        rows[i][i] = character(2 if n % p == 0 else 3, p)
    start = len(base)
    for d, block in zip(ds, pair):
        orders = factors(d)
        for i, p in enumerate(block, start):
            require(p % 4 == 1)
            for j, q in enumerate(base):
                rows[i][j] = rows[j][i] = character(q, p)
            for j, q in enumerate(block, start):
                if i != j:
                    rows[i][j] = character(q, p)
            a = unit(d, p)
            if orders[p] % 2:
                rows[i][i] = character(a, p)
            else:
                # The characters of i and 2 coincide. Euler's criterion
                # on a square root of a is the quarter-power test on a.
                value = pow(a, (p - 1) // 4, p)
                require(value in (1, p - 1))
                rows[i][i] = character(2*J*n, p) ^ int(value == p - 1)
        start += len(block)
    require(rows == list(map(list, zip(*rows))))

    for i, p in enumerate(base):
        if p % 4 == 1:
            row = [0] * width
            for j, q in enumerate(base + pair[0]):
                if i != j:
                    row[j] = character(q, p)
            if n % p == 0:
                imag = -A * pow(B, -1, p) % p
                row[i] = character(unit(n, p)*B*(1 - imag), p)
            else:
                row[i] = character(2*unit(J, p)*(n*n - 4*A*B), p)
            rows.append(row)
    return (base, *pair), rows


if __name__ == "__main__":
    for n, A, B, expected in (
        (5, -3, 4, 3),
        (13, 5, 12, 3),
        (17, -15, 8, 4),
        (25, -7, 24, 3),
        (29, 21, 20, 3),
        (37, -35, 12, 3),
        (41, 9, 40, 3),
        (53, 45, 28, 4),
        (61, -11, 60, 3),
    ):
        blocks, rows = matrix(A, B, n)
        k = dimension(rows)
        require(k == expected)
        print(f"n={n}, blocks={blocks}, nullity={k}")
        if n == 17:
            axis = [0] * len(rows[0])
            axis[blocks[0].index(7)] = axis[blocks[0].index(23)] = 1
            require(dimension(rows + [axis]) == 3)
            print("  With the additional grid row the nullity is three.")
