# Mixed balanced exceptions on four Gaussian directions

**2026-12-27. Proposed proofs, unrefereed.** Here $E=e^2$ is the
primitive center and $A,B,C=A+B,D=A-B$ are the four slots.
Assume $E\mid ABCD$ and exactly four Gaussian row directions up
to simultaneous negation, with both kinds of omission present.
No restriction on prime count or height is imposed. Write $r$
for the number of directions omitting a corner $A$ or $B$.
Use the block of each direction, the product of the full
prime powers of $e$ in it. The signs in this note are the
physical ones, prior to arbitrary column switches.

**Theorem.** The following bounds hold regardless of rank. In
particular they apply to four independent directions at Gaussian
rank four.

* For $r=3$ write $L$ for the only edge block and $G$ for
  **any** of the three corner blocks. Then
  $L^3<e<\sqrt2 L^4$ and $e<2^{3/2}G^6$.
  There are at least **six distinct center primes**. At least
  two divide $L$ and at least four divide the corner product.
* For $r=2$ the two edge directions have opposite relative
  signs on $A,B$. For **either** edge block $R$ we have
  $e<2^{3/2}R^8$. If the edge directions omit the same slot,
  also $e<2^{3/2}G^{12}/81$ for either corner block $G$.
* For $r=1$ the edge directions split two to one according to
  the relative sign on $A,B$. For the singleton block $U$
  and the product $V$ of the other two,
  $e<2^{-3/2}U^6$ and $e<2^{3/10}V^{16/5}$.

None of these conclusions assumes a finiteness theorem. They
bound the search effectively when one of the indicated products
is specified. They do not bound a free choice of all products.

## 1. Two comparisons for arbitrary blocks

Write $P$ for the product of the $r$ corner blocks, $L=e/P$
for the edge product. The [corner bound](balanced-directions.md#2-divisibility)
gives $G^8<2e^2$ for every corner block $G$. For two on the
same axis their product is less than $\sqrt e$ by
[the pairing inequality](balanced-directions.md#3-pairing-the-bounds).

We recall [the linear comparison](../global-gaussian/midpoint.md#a-linear-factor-with-an-integer-quotient)
with one change in grouping. For two ordinary slots $j,k$ with
equal absolute multipliers at an omitted slot, let $\sigma$ be
the product of their physical signs at the direction in question.
If the rows are $v_i$ with blocks $T_i$, define
$$
 d_i=|v_{ij}-\sigma v_{ik}|,\qquad
 N=\prod_i T_i^{d_i}.
$$
The phase ratio $W_j/W_k^\sigma$ equals
$(\gamma/\bar\gamma)^2$, where $\gamma=x+\mathrm i y$ has norm
$N$ and disjoint support from its conjugate. For clarity,
$W_j=(x_j x_{-j}+\mathrm i j)/E$ with signed roots $1\bmod4$
when $j$ denotes the signed offset. The ratio reduces to
$\lambda=\pm1$ to order $2m$ above $p$ for $p^m\parallel e$
in the direction, with $\lambda$ determined by $\sigma$ and
the omitted slot. This follows by comparing the leading terms
of $W-W^{-1}$ as in the cited proof. In particular $p^{2m}$
divides one of $x,y,x-y,x+y$, all nonzero by distinctness.
For a block $T$ with just one prime this gives $T^4<2N$.

More generally if $T$ is the product of **all** blocks with this
omitted slot and $\sigma$, then
$$
 T^2\mid xy\quad\text{or}\quad T^2\mid x^2-y^2,
 \qquad T^2<N . \tag{1}
$$
Indeed the two choices of linear factor for the given $\lambda$
have the indicated product. There is no need to specify which
factor at each prime. If two different omitted slots use the
same comparison and $\sigma$, the combined product $T$ satisfies
$$
 T^2\mid xy(x^2-y^2),\qquad T\le N/2 , \tag{2}
$$
by $4|xy(x^2-y^2)|\le(x^2+y^2)^2$. This weaker bound also
holds for just one omitted slot by the divisibility itself.

For the comparison $A,B$ at edge omissions, $N=P S^2$ with
$S$ the product of the edge blocks of **opposite** relative
sign. In particular if there is only one relative sign,
$2L\le P$.

## 2. Bounds by the number of corner directions

If $r=3$ then two corner directions are on the same axis.
Consequently $P<2^{1/8}e^{3/4}$, whereas $L^2<P$ by (1).
These give the two bounds involving $L$. For $G$ any corner
block, the other two each satisfy the individual corner bound,
so $e^{2/3}<P<2^{1/4}\sqrt e\,G$. If $L$ had only one prime
then $e/\sqrt2<L^4<2P=2e/L$, impossible since $L\ge17$.

If $r=2$ then $P<2^{1/4}\sqrt e$ and in particular
$P<\sqrt2 L$, excluding a common relative sign. Write $R,S$
for the edge blocks. By (1), $S^2<PR^2$, so
$e<P^{3/2}R^2<2^{3/8}e^{3/4}R^2$. If both omit the same slot,
the sign of the other edge relative to one corner is constant
on them, since the signs relative to the two corners have
opposite products between the rows. Apply the
[edge inequality](../prime-support/edge-norm.md#1-the-two-comparisons)
to this comparison. Its proof groups these two blocks unchanged,
as the residue $\pm2$ for the oriented ratio is fixed on both.
Thus $3L<(\sqrt{97}/3)L<P^2$, since the remaining exponent
differences are at most two. Hence $3e<P^3$, and
$P<2^{1/8}e^{1/4}G$ gives the asserted bound.

If $r=1$ then $P<2^{1/8}e^{1/4}$, again excluding $2L\le P$.
In the notation of the statement, (1) and (2) give $U^2<PV^2$
and $V\le PU^2/2$. Consequently
$$
 e<P^{3/2}V^2<2^{3/16} e^{3/8}V^2,\qquad
 e\le P^2U^3/2<2^{-3/4}e^{1/2}U^3 .
$$
This gives both bounds.

## 3. Three corner blocks cannot all be prime powers

For $r=3$, suppose each corner block has just one prime. The
last edge block remains arbitrary. With variables the base-two
logarithms of the four blocks in that order, the following
calculation uses strict linear inequalities. It assumes only
that the variables exceed $2,2,2,4$ respectively, true since all
primes split and edge primes are $1\bmod8$.

Interchange the two edges by negating $B$ if needed. Switch
columns so the last row is $(1,1,1,0)$ and orient each corner
row by its ordinary corner. These switches preserve every $d_i$,
the grouping in (1), and the corner bound. Choose three distinct
corner rows from eight. For each of three ordinary comparisons
in each row use $T_i^4<2N$ and the grouped $T^2<N$ of (1).
Also use $T_i^8<2e^2$ and $L^2<P$. These are exactly the rows
below, each ending in its strict upper bound. The elimination
takes positive combinations to cancel the first variable,
keeping inequalities that omit it. Any nonnegative combination
of the remaining variables is bounded below using their stated
lower bounds. No sufficiency of this procedure is needed.

~~~python
from itertools import combinations, product
from math import gcd

axes = [(1-u, u, r, s) for u in range(2) for r, s in product((1, -1), repeat=2)]


def systems():
    for V in combinations(axes, 3):
        V = V + ((1, 1, 1, 0),)
        cols = list(zip(*V))
        if any(a == b or a == tuple(-k for k in b) for a, b in combinations(cols, 2)):
            continue
        yield V


def constraints(V):
    for i in range(3):
        for t, u in combinations([a for a in range(4) if V[i][a]], 2):
            sig = V[i][t] * V[i][u]
            d = [abs(v[t] - sig*v[u]) for v in V]
            yield tuple(4*int(i == j) - d[j] for j in range(4)) + (1,)
            slot = V[i].index(0)
            yield tuple(
                2*int(d[j] == 0 and v[slot] == 0) - d[j] for j, v in enumerate(V)
            ) + (0,)
        yield tuple(8*int(i == j) - 2 for j in range(4)) + (1,)
    yield (-1, -1, -1, 2, 0)
    for i in range(4):
        yield tuple(-int(i == j) for j in range(4)) + (-4 if i == 3 else -2,)


def reduce_rows(rows):
    pos = [r for r in rows if r[0] > 0]
    neg = [r for r in rows if r[0] < 0]
    out = {r[1:] for r in rows if not r[0]}
    for a, b in product(pos, neg):
        q = tuple(a[0]*y - b[0]*x for x, y in zip(a[1:], b[1:]))
        g = gcd(*q)
        if g:
            out.add(tuple(x//g for x in q))
    return out


def excluded(V):
    rows = set(constraints(V))
    for i in range(4):
        if any(
            min(r[:-1]) >= 0 and 2*sum(r[:-1]) + 2*r[-2] >= r[-1] and any(r)
            for r in rows
        ):
            return i
        if i < 3:
            rows = reduce_rows(rows)
    return None


from collections import Counter
print(Counter(excluded(V) for V in systems()))
~~~

The returned counts are 4, 31 and 21 contradictions after one,
two and three eliminations respectively, covering all 56 choices.
This proves the last claim. The proof also allows several primes
per corner block if in each of its three comparisons they put
their square powers into a single common linear factor. Compare
[the marked-orbit proof](../global-gaussian/orbit-support.md),
which handles at most four marked orbits in total. Here the
one edge block has no marking restriction at all.
