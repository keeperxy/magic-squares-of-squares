"""Finite residue checks for the second-axis polynomials."""
import json
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import isqrt
from pathlib import Path

from flint import nmod_mat

import intermediate_other as previous
from intermediate_other import indices, real_weight, verify


def prime(n):
    return n >= 2 and all(n % t for t in range(2, isqrt(n)+1))


def multiply(z, w, q):
    a, b = z
    x, y = w
    return (a*x-b*y) % q, (a*y+b*x) % q


def power(z, n, q):
    acc = (1, 0)
    while n:
        if n & 1:
            acc = multiply(acc, z, q)
        n //= 2
        z = multiply(z, z, q)
    return acc


def orient(z, s, q):
    return z[0], s*z[1] % q


@lru_cache(None)
def gaussian_prime(p):
    for x in range(1, isqrt(p)+1, 2):
        y = isqrt(p-x*x)
        if x*x+y*y == p:
            return x, y
    raise AssertionError('no parameter of odd real part')


def target(p, k, m, q):
    z = gaussian_prime(p)
    u, v = multiply(z, z, q)
    t = pow(p, -1, q)
    return power((u*t % q, v*t % q), 2*(3*k+m), q)


def phases(q):
    """For each W=Z^2 retain Re Z up to sign and the parity class of Z."""
    real, bit = {}, {}
    for z in product(range(q), repeat=2):
        if (z[0]**2+z[1]**2) % q != 1:
            continue
        w = multiply(z, z, q)
        real[w] = z[0]
        bit[w] = power(z, (q+1)//2, q)
    assert len(real) == (q+1)//2
    roots, offsets = defaultdict(list), defaultdict(list)
    for x in range(q):
        roots[x*x % q].append(x)
    for w in real:
        offsets[w[1]].append(w)
    return real, bit, roots, offsets


def tuples(q):
    real, bit, roots, offsets = phases(q)
    inv = pow(2, -1, q)
    for A, B in product(real, repeat=2):
        if bit[A] != bit[B]:
            continue
        a, b = A[1], B[1]
        for C in offsets[(a+b) % q]:
            if bit[C] != bit[A]:
                continue
            for D in offsets[(a-b) % q]:
                delta = (C[0]-D[0])*inv
                up = roots[(A[0]+delta) % q]
                down = roots[(A[0]-delta) % q]
                if not up or not down:
                    continue
                CD = multiply(C, D, q)
                for e, h in product((-1, 1), repeat=2):
                    P = multiply(A, orient(B,e,q), q)
                    P = multiply(P, orient(CD,h,q), q)
                    labels = A[0], e*B[0], h*C[0], h*D[0]
                    upper, lower = (up, down) if h == 1 else (down, up)
                    yield (P,e,h), (a,b), labels, real[A], upper, lower


def residues(n, coeff, q):
    """Collect all possible values modulo q by target and orientation."""
    uu = list(tuples(q))
    pairs = sorted({row[1] for row in uu})
    pos = {p:j for j,p in enumerate(pairs)}
    powers = [(i,j) for i in range(n+1) for j in range(n+1-i) if (i+j)%2 == 0]
    cols = {p:j for j,p in enumerate(powers)}
    # Evaluate each polynomial in x,y for the 64 remaining basis elements.
    M = nmod_mat(64, len(powers), q)
    for c, (g,r,s,u,v,i,j,_) in zip(coeff, indices(n), strict=True):
        M[16*g+8*r+4*s+2*u+v, cols[i,j]] = c*(-1)**((i+j)//2) % q
    values = M*nmod_mat([[pow(a,i,q)*pow(b,j,q) % q for a,b in pairs]
                         for i,j in powers], q)
    rows = [[int(x) for x in row] for row in values.transpose().tolist()]
    output = defaultdict(set)
    for key, pair, labels, real, up, down in uu:
        vals = rows[pos[pair]]
        for x in reversed(labels):
            vals = [(r+x*s)%q for r,s in zip(vals[::2],vals[1::2])]
        A, B, C, D = vals
        for i,j in product(up, down):
            output[key].add((A+2*real*(B*i+C*j)+D*i*j)%q)
    return output


def eliminate(lim, filters):
    """Exhaust the interval using a subset of the pairwise coprime moduli."""
    order = sorted(filters, key=lambda q: Fraction(len(filters[q]), q))
    if not filters[order[0]]:
        return 0
    use, check = [], []
    M = 1
    for q in order:
        if M*q <= 2*lim+1:
            use.append(q)
            M *= q
        else:
            check.append(q)
    parts = []
    for q in use:
        unit = (M//q)*pow(M//q, -1, q)
        parts.append([x*unit % M for x in filters[q]])
    count = 0
    for vector in product(*parts):
        start = (sum(vector)+lim)%M-lim
        for J in range(start, lim+1, M):
            count += 1
            if not J:
                continue
            for q in check:
                if J % q not in filters[q]:
                    break
            else:
                raise AssertionError('surviving residual')
    return count


def candidates(g, bound, odd):
    p = 73
    while p**g <= bound:
        if pow(2,(p-1)//4,p) == 1 and prime(p):
            if not odd or (p%3 == 1 and all(pow(p,(q-1)//2,q)==1 for q in (7,17,31,47))):
                yield p
        p += 8


def residual(n, coeff, pairs):
    terms = list(zip(coeff, indices(n), strict=True))
    bound = int(sum(abs(c)*real_weight(key) for c,key in terms))
    aux = {q:residues(n, coeff, q) for q in range(3,252,4) if prime(q)}
    for k,m,g in pairs:
        ps = list(candidates(g, bound, (k-m)%2))
        examined = 0
        for p in ps:
            lim = bound//p**g
            for e,h in product((-1,1), repeat=2):
                filters = {}
                for q, table in aux.items():
                    key = target(p,k,m,q), e,h
                    inv = pow(p,-g,q)
                    filters[q] = {x*inv % q for x in table[key]}
                examined += eliminate(lim, filters)
        print(k,m,g,len(ps),bound//ps[0]**g if ps else 0,examined,flush=True)


def main():
    old = json.loads(Path(previous.__file__).with_suffix('.json').read_text())
    verify('D', old['D'], 13, -1, [(3,1,4)], 0, 2**59)
    residual(13, old['D'], [(2,1,4), (4,2,8)])
    coeff = json.loads(Path(__file__).with_suffix('.json').read_text())
    verify('E', coeff, 18, 1, [(3,1,6)], 0, 2**111)
    residual(18, coeff, [(2,1,6), (4,2,12)])


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    main()
