"""Rigorous dyadic translations to smaller residue classes."""

from functools import cache
from math import comb

import numpy as np
from flint import fmpz_mat

import dyadic_sections as D
import half_lift as H
from midpoint import require


@cache
def substitution(offset, power, degree):
    """Row k contains the coefficients of (offset+2^power X)^k."""
    return np.array([[(comb(k,j)*offset**(k-j) << (power*j)) & H.MASK
                      if j <= k else 0 for j in range(degree+1)]
                     for k in range(degree+1)], dtype=np.uint64)


def translated(jets, u, v, power):
    """Re-expand the full jet on a residue class by binomial convolution."""
    if not u and not v:
        powers = np.array([power*(x+y) for x,y in D.EXP], dtype=np.uint64)
        return jets << powers & H.MASK
    left = substitution(u, power, D.N)
    right = substitution(v, power, D.N)
    x,y = np.array(D.EXP).T
    values = np.zeros((len(jets),D.N+1,D.N+1), dtype=np.uint64)
    values[:,x,y] = jets
    product = np.ascontiguousarray(left.T)@values@right
    return product[:,x,y] & H.MASK


def low_reduction(jets):
    """Same pivot order as combinations_at_two, with unsigned low arithmetic."""
    h = np.array(jets,dtype=np.uint64)
    r = len(h)
    C = [[int(i == j) for j in range(r)] for i in range(r)]
    for _ in range(D.SHIFT):
        pivots = {}
        for i in range(r):
            while True:
                k = int(np.argmax(h[i] & 1))
                if not h[i,k] & 1:
                    break
                if k not in pivots:
                    pivots[k] = i
                    break
                ref = pivots[k]
                h[i] -= h[ref]
                C[i] = [x-y for x,y in zip(C[i],C[ref],strict=True)]
        for i in range(r):
            if i in pivots.values():
                C[i] = [2*x for x in C[i]]
            else:
                h[i] >>= 1
    return fmpz_mat(C)


def noncentral(W, gram, jets, transform=False, reduction=D.combinations_at_two):
    """Subtract a small residue at the center of a translated chart."""
    C = reduction(jets[:,1:D.SHIFT*(D.SHIFT+1)//2].tolist())
    _, T = (C*gram*C.transpose()).lll(rep='gram', gram='exact', transform=True)
    Q = T*C
    rows = (Q*W).tolist()
    values = H.low(Q)@jets & H.MASK
    records = []
    middle = 1 << (D.SHIFT-1)
    for i, (row, jet) in enumerate(zip(rows,values,strict=True)):
        c = (int(jet[0])+middle) % (2*middle)-middle
        bound = (sum(abs(int(x)) for x in row)+100*abs(c))//(100 << D.SHIFT)
        require(not np.any(jet[1:] & ((1 << D.SHIFT)-1)))
        f = {e: int(x) >> D.SHIFT for e,x in zip(D.EXP[1:],jet[1:]) if x}
        f[0,0] = ((int(jet[0])-c) >> D.SHIFT) & D.MASK
        records.append((bound, f, i, c))
    result = sorted(records, key=lambda a: a[0])
    return (Q,result) if transform else result
