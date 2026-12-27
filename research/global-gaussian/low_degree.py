"""Degree obstruction for the four remaining split-parity patterns."""

from collections import defaultdict
from math import comb, lcm
from pathlib import Path

from flint import fmpz_mat, fmpz_poly, nmod_mat
import numpy as np

from midpoint import MULT, require
from mixed import parse
from sections import N, ONES, terms
from split_sections import changes, group


P = 10007
PATTERNS = ('----/---+/--+-/-+-0', '----/---+/-+--/-+0+',
            '----/---+/-+--/-++0', '----/--0+/-+--/-+++')
MARK = (1,-1,1,1)


def radical(v,n):
    """Truncate the square root of 1+4*v*T^2, using T^2 as variable."""
    return fmpz_poly([1]+[2*(-1)**(k-1)*(comb(2*k-2,k-1)//k)*v**k
                         for k in range(1,n+1)])


def rows(omitted,d,include_zero=False):
    """Negative coefficients, clearing a common denominator in each equation."""
    grouped = defaultdict(list)
    for i,(J,a,b) in enumerate(terms(d)):
        grouped[J].append((i,a,b))
    n = d//2
    samples = range(2,2*d+6) if omitted is None else range(n+1)
    for t in samples:
        if omitted is None:
            L,E = (1,t,t+1,1-t),(0,)*4
        else:
            L,E = MULT[omitted],tuple(x*t for x in N[omitted])
        B = lcm(*(abs(x) for x in L if x))
        C = 4*B
        pows = [C**j for j in range(n+1)]
        axes = [[fmpz_poly([L[j],C*E[j]])**k for k in range(n+1)] for j in (0,1)]
        base = {}
        for j in range(4):
            if j == omitted:
                continue
            u = radical((E[j]+1)*B//L[j],n)
            v = radical((E[j]-1)*B//L[j],n)
            base[j] = [fmpz_poly([1]),u,v,u*v*L[j]]
        eqs = defaultdict(dict)
        for J,inds in grouped.items():
            f = fmpz_poly([1])
            mask = 0 if omitted is None else J[omitted]
            ip = twos = w = 0
            for j,k in enumerate(J):
                if j == omitted or not k:
                    continue
                f *= base[j][k]
                w += k.bit_count()
                if k in (1,2):
                    if omitted is None:
                        mask |= 1 << j
                    else:
                        ip += int(L[j] < 0)
                        twos += int(abs(L[j]) == 2)
                ip += k >> 1
            f *= (-1)**(ip//2)*2**(twos//2)
            for i,a,b in inds:
                m = w+2*(a+b)
                if not m and not include_zero:
                    continue
                g = f*axes[0][a]*axes[1][b]*pows[(d-m)//2]
                for h in range(min((m+1+int(include_zero))//2,len(g))):
                    if g[h]:
                        eqs[mask,twos%2,ip%2,2*h-m][i] = int(g[h])
        if include_zero:
            eqs[0,0,0,0][-1] = pows[n]
            yield from ((key[-1],eq) for key,eq in eqs.items())
        else:
            yield from eqs.values()


def full_kernels(d,configs):
    """Separate the full conditions into independent blocks, modulo P."""
    indices = defaultdict(list)
    for i,(J,r,s) in enumerate(terms(d)):
        indices[group(J)].append(i)
    ix = {i:k for inds in indices.values() for k,i in enumerate(inds)}
    keys = {i:key for key,inds in indices.items() for i in inds}
    eqs = defaultdict(list)
    for eq in rows(None,d):
        key = keys[next(iter(eq))]
        require(all(keys[i] == key for i in eq))
        v = np.zeros(len(indices[key]),dtype=np.int16)
        for i,x in eq.items():
            v[ix[i]] = x%P
        eqs[key].append(v)
    for config in configs:
        signs = np.array([changes(r,ONES,d) for r in config],dtype=np.int32)
        blocks = []
        for key,inds in indices.items():
            B = np.array(eqs[key],dtype=np.int16)
            A = (B[None,:,:]*signs[:,None,inds])%P
            A = nmod_mat(A.reshape(-1,len(inds)).tolist(),P)
            U,h = A.nullspace()
            if h:
                span = np.array([[int(t) for t in row[:h]] for row in U.tolist()],
                                dtype=np.uint64)
                blocks.append((inds,span))
        n = sum(U.shape[1] for _,U in blocks)
        K = np.zeros((len(terms(d)),n),dtype=np.uint64)
        start = 0
        for inds,U in blocks:
            K[inds,start:start+U.shape[1]] = U
            start += U.shape[1]
        yield config,K


def bounds(d,patterns):
    combos = defaultdict(list)
    for pattern in patterns:
        m = parse(pattern)
        combos[tuple(r for r in m if 0 not in r)].append(pattern)
    require(len(terms(d))*(P-1)**2 < 2**64)
    for config,K in full_kernels(d,combos):
        for pattern in combos[config]:
            row = next(r for r in parse(pattern) if 0 in r)
            signs = changes(row,MARK,d)
            equations = []
            for eq in rows(row.index(0),d):
                vals = np.array([(signs[j]*x)%P for j,x in eq.items()],dtype=np.uint64)
                v = (vals@K[list(eq)]%P).tolist()
                if any(v):
                    equations.append(v)
            rank = nmod_mat(equations,P).rank()
            print(pattern,d,K.shape[1],rank,K.shape[1]-rank,flush=True)
            yield pattern,K.shape[1]-rank
            del equations


def verify_sections():
    """Check all six independent sections over Z and evaluate boundary restrictions."""
    vectors = defaultdict(list)
    for line in Path(__file__).with_name('degree24.txt').read_text().splitlines():
        name,*values = line.split()
        require(name in PATTERNS and len(values) == len(terms(24)))
        vectors[name].append(list(map(int,values)))
    for pattern,n in zip(PATTERNS,(0,1,1,4),strict=True):
        require(len(vectors[pattern]) == n)
        if n:
            require(fmpz_mat(vectors[pattern]).rank() == n)

    signed = defaultdict(list)
    for pattern,bank in vectors.items():
        if not bank:
            continue
        for row in parse(pattern):
            o = row.index(0) if 0 in row else None
            signs = changes(row,ONES if o is None else MARK,24)
            transformed = [[a*b for a,b in zip(v,signs,strict=True)] for v in bank]
            signed[o].append((pattern,transformed))
    restrictions = defaultdict(list)
    for o,blocks in signed.items():
        for power,eq in rows(o,24,include_zero=True):
            constant = eq.pop(-1,0)
            for pattern,bank in blocks:
                values = [sum(x*v[j] for j,x in eq.items()) for v in bank]
                if power < 0:
                    require(not any(values))
                elif constant or any(values):
                    restrictions[pattern].append([constant]+values)
    for pattern,conditions in restrictions.items():
        rank = fmpz_mat(conditions).rank()
        print('Rank on the boundary',pattern,rank,flush=True)
        require(rank == len(vectors[pattern])+1)


def positive_order():
    """Impose vanishing at the edge as well in degree 26 for the third pattern."""
    d = 26
    m = parse(PATTERNS[2])
    config = tuple(r for r in m if 0 not in r)
    _,K = next(full_kernels(d,[config]))
    require(K.shape == (10015,885))
    eqs = []
    r = next(r for r in m if 0 in r)
    signs = changes(r,MARK,d)
    for power,eq in rows(r.index(0),d,include_zero=True):
        c = eq.pop(-1,0)
        vals = np.array([(signs[j]*x)%P for j,x in eq.items()],dtype=np.uint64)
        v = (vals@K[list(eq)]%P).tolist()+[c%P]
        if any(v):
            eqs.append(v)
    _,h = nmod_mat(eqs,P).nullspace()
    print('Edge nullity through order zero',h,flush=True)
    require(h == 0)


if __name__ == '__main__':
    require(all(P % q for q in range(2,101)))
    for d,expected in [(22,(0,0,0)),(23,(0,0,0,0)),(24,(0,1,1,4)),
                       (25,(0,0,0,0)),(26,(0,1,5,4))]:
        cases = PATTERNS[1:] if d == 22 else PATTERNS
        require(dict(bounds(d,cases)) == dict(zip(cases,expected,strict=True)))
    verify_sections()
    positive_order()
