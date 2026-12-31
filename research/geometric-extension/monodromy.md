# The fixed part of the slope Jacobians

**2026-12-31. AI-generated proposed proof, unrefereed.**
The [relative height argument](relative.md) needs to know which
quotients become constant on a finite base change.

Let $\rho$ vary on the slope line with the collisions of the
nine labels
$$
 b_{ij}=-i-j\rho,\qquad -1\le i,j\le1
$$
removed, including the slope at infinity. Write $S$ for this
open base and $T$ for the coordinate on a second projective line.
We consider two families of smooth complete curves, specified
by their function fields over $\mathbf C(\rho)$,
$$
 C:\quad \mathbf C(\rho,T)
   \left(\sqrt{(T-b_{ij})/T}:(i,j)\ne(0,0)\right),\qquad
 C^+:\quad \mathbf C(\rho,T)
   \left(\sqrt{T-b_{ij}}:i,j=-1,0,1\right).
$$
The first is the [slope curve](../global-descent/slope-rank.md)
after a change of coordinate. The second adds $\sqrt T$.
Their genera are $321$ and $769$, respectively, by
Riemann–Hurwitz. The first cover has degree $256$ and nine
inertia groups of order two. The second has degree $512$
and ten such groups, including the one at infinity.

**Proposition.** The Jacobian of $C$ has no nonzero constant
quotient even after finite base change. For $C^+$ the full
part becoming constant is isogenous to $\mathcal E^8$,
where $\mathcal E:y^2=x^3-x$. The eight factors are precisely
the eight collinear triples in the coefficient grid.

## 1. Character factors

For a subset $I$ of $m\ge3$ labels use the curve
$$
 D_I:\quad y^2=\prod_{a\in I}(T-b_a),\qquad
 g_I=\lfloor(m-1)/2\rfloor .
$$
Over the slope field,
$$
 \operatorname{Jac}(C^+)\sim\prod_{|I|\ge3}\operatorname{Jac}(D_I),
 \qquad
 \operatorname{Jac}(C)\sim
    \prod_{\substack{|I|\ge4\\ |I|\ {\rm even}}}\operatorname{Jac}(D_I).
$$
Indeed the pullbacks of the differential spaces have different
sign characters, and their dimensions add to the indicated genera.
Each pullback on Jacobians has finite kernel by pushforward.
The even subsets are exactly the characters invariant under
simultaneous negation. In particular the product of the quotient
maps to these Jacobians, taking a branch point for each origin,
generates the whole product by differences of points on a
generic fiber.

For a collinear triple the three branch values form an arithmetic
progression. Translation and scaling of $T$, adjoining a square
root of the step if necessary, give $\mathcal E$.
We rule out constant factors for all other $I$.

## 2. Ordinary pairs and local monodromy

Form a graph on $I$ by joining two cells when their joining
line contains no third cell of $I$. For each such pair, at
the unique slope where their values coincide, they make a
cluster of exactly two branch points. All other clusters at
that slope have size at most three. At infinity use
$T'=T/\rho$ and slope coordinate $1/\rho$. The only possible
extra monodromy from rescaling $y$ is the hyperelliptic
involution, and the extra branch at infinity for odd $m$
remains apart from the finite clusters.

For an ordinary pair transport the lift of its short joining
arc back to a common smooth fiber along a chosen path, obtaining
a homology class $v_e$. At any fixed collision slope choose
a common transport path for all its clusters. We claim that
every rational homology class fixed after a finite base change
is orthogonal to all the $v_e$ in the intersection pairing.

Here are details for simultaneous clusters. A small positive
loop of the slope gives a positive full twist on each cluster
in its own disjoint disk. Indeed the labels vary linearly and
the differences are simple at the collision. A full twist is
the twist along the boundary of that disk. For a pair, the
lift is two positive Dehn twists on parallel circles in the
covering annulus, with common class up to sign $v_e$.
Equivalently a [half twist lifts to one Dehn twist](https://msp.org/gt/2006/10-4/gt-v10-n4-p04-s.pdf#page=8).
For a triple the boundary has connected preimage. After two
turns the annular twist lifts to a twist along this preimage,
which separates and acts trivially on homology. To see the
power directly, take the twist supported on a boundary annulus
and lift it using the identity outside. On a connected double
cover of the annulus two full turns downstairs give one
upstairs, extending by the identity across the inside.
An overall deck sign is killed by the same even power.

Consequently some positive even power has action
$$
 x\longmapsto x+c\sum_{e}\langle x,v_e\rangle v_e
$$
with one nonzero coefficient $c$ for the pairs at that slope.
Indeed a twist adds one copy of its oriented core for each
signed crossing. The pair cycles are disjoint and the cross
terms vanish. Any further finite base change keeps a positive
power of this loop. If $x$ is fixed, pairing the displayed
difference with $x$ shows that a sum of squares of rational
intersection numbers is zero. This proves the claim even when
some pair cycles are homologous.

## 3. Rank of the vanishing cycles

Use $N=m$ branch labels when $m$ is even and $N=m+1$ labels
including infinity when $m$ is odd. Associate to each ordinary
pair the vector in $\mathbf F_2^N$ with ones at its two ends.
The rational span of the $v_e$ has dimension at least the
rank of these vectors modulo the all-ones vector.

Indeed any mod-two relation of the cycles can be paired with
the lift of an arc joining any two branch points. The mod-two
intersection is the parity of the common endpoints. Interior
crossings lift twice, and an endpoint shared transversely by
the two arcs contributes a single crossing in the double
cover. Perturb the arcs before counting. Thus the endpoint
vector of a relation is orthogonal to all pairs and is zero
or all ones. The integral homology of the curve is free, so
a lower bound modulo two is also a rational rank lower bound.

For a graph with $c$ components the ordinary-pair vectors span
a space of dimension $m-c$ before quotienting, as follows
by taking a spanning tree in each component. The graph counts
for this grid are as follows. The entries give the sizes of
components followed by the number of subsets.

| $m$ | Connected | Disconnected |
| --- | ---: | --- |
| 3 | 76 | $(1,1,1)$ on 8 |
| 4 | 126 | |
| 5 | 104 | $(1,4)$ on 22 |
| 6 | 84 | |
| 7 | 28 | $(1,6)$ on 8 |
| 8 | 9 | |
| 9 | 0 | $(1,8)$ on 1 |

The finite incidence count can be reproduced directly.

~~~python
from collections import Counter
from itertools import combinations, product

grid = list(product((-1, 0, 1), repeat=2))
for size in range(3, 10):
    counts = Counter()
    for cells in combinations(grid, size):
        parts = [{cell} for cell in cells]
        for a, b in combinations(cells, 2):
            if any((c[0]-a[0])*(b[1]-a[1]) == (c[1]-a[1])*(b[0]-a[0])
                   for c in cells if c != a and c != b):
                continue
            first, second = [next(p for p in parts if v in p) for v in (a, b)]
            if first != second:
                first.update(second)
                parts.remove(second)
        counts[tuple(sorted(map(len, parts)))] += 1
    print(size, counts)
~~~

Thus for even $m$ the cycles span at least $m-2=2g_I$
dimensions. For odd $m$ the endpoint span has zero coordinate
at infinity, so quotienting by the all-ones vector costs
nothing. Outside the eight collinear triples the rank is
at least $m-2=2g_I-1$. By §2 the fixed homology after any
finite base change has dimension at most one. The same
bound holds for cohomology by the intersection pairing.
A nonzero quotient becoming constant would inject at least
two dimensions of constant rational cohomology, impossible.
Since a map from a product is the sum of its restrictions
to the factors, this proves the proposition.
