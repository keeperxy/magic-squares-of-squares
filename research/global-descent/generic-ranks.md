# The generic slope has rational rank 196

**2026-12-27. Proposed deduction from recent geometric results,
unrefereed.** Here $s$ is transcendental. The principal inputs are
[Bąk, Theorem E(v) and Table 11][B] for the resolved nine-root
surface, also treated by [Mynka, Theorem 3 and Table 1][M], and the slope
fibration used in [Long's work on genus-two factors][L6].
We take the Picard calculation as an input and do not certify its
finite computations here. No finiteness theorem for magic squares
is needed.

## Result

Let $J_s$ be the Jacobian of the [genus-321 slope curve](slope-rank.md)
with step labels $s,1$. Then

$$
 \operatorname{rank}J_s(\mathbb Q(s))=196,\qquad
 \operatorname{rank}J_s(\overline{\mathbb Q}(s))=256 .
$$

The second field extends just the constants. The following table
gives the **rational** generic rank of every sign factor. Use the
monic model $y^2=\prod_{(i,j)\in I}(x-is-j)$ for even subsets $I$
of the nine labels, adding the zero label on passing from odd
subsets of the eight nonzero labels to reciprocal coordinates.
The columns give the number of factors of each rank.

| Number of labels | Genus | Rank 0 | Rank 1 | Rank 2 |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 1 | 22 | 104 | 0 |
| 6 | 2 | 2 | 82 | 0 |
| 8 | 3 | 0 | 8 | 1 |

The zero-rank quartets are the parallelograms. The two zero-rank
sextets omit the center and two opposite corners. The rank-two
octic omits the center. Its entire generic rational rank is on
the elliptic quotient $z=x^2$, so its other genus-two quotient
has rational generic rank zero.

Consequently any proper square forces an increase from 196 to at
least [384](all-heights.md) at every height, a jump of at least 188.
In particular **all 84 genus-two sign
factors must gain rank at once**. So must the 22 parallelogram
factors, at least six noncentral octics and the central octic.
This is a numerical comparison of ranks. It needs no assertion that
all individual generic points specialize injectively at the slope
in question.

Long [computed geometric ranks for the quartets][L4] and [proved
rank one for four sextets and studied torsion for all 84][L6].
The arithmetic ranks here also account for classes that only appear
after changing the constant field.

## 1. Restricting the Picard group of the full surface

Project the [root surface $V$](progression-cover.md) by the pencil
$[A:B]$ on the entries $E+iA+jB$. Resolve the 256 nodes and blow
up the 256 points over $[E:A:B]=[1:0:0]$. These latter points are
rational sign choices in the unramified locus and give sections.
The generic fiber is the slope curve. The smooth surface has
irregularity zero by the complete intersection calculation,
rationality of the singularities and blowup invariance.

We recall the rank formula used below. On a smooth fibered surface
of irregularity zero over the projective line, with a section,
restriction to the generic curve gives the rank of the generic
Jacobian as

$$
 \rho-2-\sum_b(m_b-1) . \tag{1}
$$

Here $\rho$ is the geometric Picard number and $m_b$ is the number
of geometric components of the fiber. Indeed each divisor on the
generic curve extends by closure, and the section provides degree
one. The kernel consists of vertical classes, since one can subtract
a principal divisor agreeing with any given generically principal
restriction. The intersection matrix of each fiber has kernel
spanned by the fiber with its multiplicities. All complete fibers
are linearly equivalent, giving one common class. The same proof
over $\mathbb Q$ counts Galois orbits of components for rational
fiber parameters and uses the invariant Picard rank. Equivalently
one takes invariants after tensoring by $\mathbb Q$, where finite
group averaging is exact. The section allows descent of rational
degree-zero classes. See also [Shioda][Sh].

At a slope with $r$ distinct projected labels, the preimage of
its line in $V$ has $2^{9-r}$ irreducible components, all defined
over $\mathbb Q$ at the collision slopes. Indeed repeated labels
give free relative signs and the remaining square roots give a
geometrically integral component by the distinct simple zeros.
The only collisions are as follows.

| Directions $[A:B]$ | Number | $r$ | Extra strict components per fiber |
| --- | ---: | ---: | ---: |
| Axes | 2 | 3 | 63 |
| $A=\pm B$ | 2 | 5 | 15 |
| $A=\pm2B$ or $B=\pm2A$ | 4 | 7 | 3 |

This contributes $168$. In addition the 256 node curves are all
vertical. Their orbit count over $\mathbb Q$ is $112$.

* At the four outer row or column triples the remaining six
  squared coordinates have ratio classes $1,2$ after rescaling.
  There are $32/2=16$ orbits per triple.
* At the central row and column the classes are $1,-1$, again
  giving 16 orbits each.
* At the two diagonals the classes generate $-1,2$, giving
  $32/4=8$ orbits each.

These counts use projective root signs. Fix one nonzero root to
one, then the remaining ones generate the indicated field.
The exceptional curve is geometrically irreducible over the field
of its node. Using the cited ranks 426 and 222 before the base
blowups, (1) now gives

$$
 426+256-2-168-256=256,\qquad
 222+256-2-168-112=196 .
$$

More precisely the Galois characters on
$J_s(\overline{\mathbb Q}(s))\otimes\mathbb Q$ have the following
multiplicities. Here $\psi_d$ is the quadratic character of $d$,
with $\psi_1$ trivial.

| $d$ | $-6$ | $-3$ | $-2$ | $-1$ | $1$ | $2$ | $3$ | $6$ |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Resolved surface, [Bąk, Table 11][B] | 0 | 8 | 28 | 57 | 222 | 84 | 19 | 8 |
| Node curves | 0 | 0 | 16 | 48 | 112 | 80 | 0 | 0 |
| Generic Jacobian | 0 | 8 | 12 | 9 | 196 | 4 | 19 | 8 |

Each node orbit contributes the regular representation of its
field's Galois group. Subtract the node row and add
$256-2-168=86$ trivial characters.

## 2. The individual rational ranks by sections

For an even subset of size $n=4,6,8$, resolve the double plane
branched along its $n$ lines. The singularities at double and
triple crossings are rational double points of types $A_1,D_4$
respectively. Blow up the two points over the pencil center
$[1:0:0]$, giving the sections $\infty_\pm$. The surface has
irregularity zero by the splitting
$\mathcal O\oplus\mathcal O(-n/2)$ on the plane. Write
$D=\infty_+-\infty_-$ for the difference of the two sections, so
$D^2=-2$.

Let $k$ count the directions in which **all** the selected labels
pair, with exactly two on each projected value. Only in these
directions does the pencil line split on the double plane.
Besides the exceptional components, such a fiber has two strict
components $C_+,C_-$, indexed by which section meets them. They
are disjoint after resolution. Indeed at each of the $n/2$
double crossings the two branches meet the exceptional $(-2)$
curve at distinct points, each transversely once. The fiber there
has both strict components and the exceptional with multiplicity
one (the pencil parameter has order one on blowing up the node).
Thus $C_\pm^2=-n/2$ by intersection with the fiber. For
$B=C_+-C_-$ we have $B^2=-n$, $D\cdot B=2$ and $B$ is orthogonal
to the exceptional components.

It follows that
$$
 D'=D+\frac2n\sum_{\text{paired fibers}} B,\qquad
 (D')^2=-2+4k/n .
$$
This class is orthogonal to every vertical component. For an
unsplit fiber the sections meet the same strict component, away
from the resolution. For a split fiber the correction cancels
the two intersections. If $D$ were generically torsion then $D'$
would be vertical over $\mathbb Q$, hence of square zero by this
orthogonality. Therefore **$k<n/2$ gives a rational nontorsion
class**.

Here is the finite count. A pairing direction must annihilate the
difference of two grid labels. Up to proportionality these are the
eight directions used in §1.

| $n$ | $k=0$ | $k=1$ | $k=2$ | $k=3$ |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 76 | 28 | 22 | 0 |
| 6 | 32 | 46 | 4 | 2 |
| 8 | 9 | 0 | 0 | 0 |

~~~python
from collections import Counter
from itertools import combinations, product

grid = list(product((-1, 0, 1), repeat=2))
directions = [(0, 1), (1, 0), (1, 1), (1, -1),
              (1, 2), (1, -2), (2, 1), (2, -1)]
for n in (4, 6, 8):
    counts = Counter()
    for I in combinations(grid, n):
        k = sum(all(m == 2 for m in Counter(a*i+b*j for i, j in I).values())
                for a, b in directions)
        counts[k] += 1
        if n == 6 and k == 3:
            print(sorted(set(grid) - set(I)))
    print(n, counts)
~~~

For four labels two such directions give the two pairs of parallel
opposite sides of a parallelogram. For six labels the two omissions
are the central diagonal triples. This accounts for
$104+82+9=195$ rational ranks.

For the central omission the line $x=0$ splits as well, since
its restricted polynomial is $[s(1+s)(1-s)]^2$ in the affine
chart. Its two lifts are sections and are disjoint after resolving
the four double crossings on that line. Their difference $D_0$
is orthogonal to $D$ and to the vertical components. In fact both
meet the same exceptional at each of those four crossings and
there are no split pencil fibers. Each lift is rational, has
canonical degree one by the double-plane formula
$K=\pi^*\mathcal O(1)$ before the two base blowups, and misses
those blowups. It therefore has square $-3$ by adjunction.
So $D_0^2=-6$, and the two differences are independent modulo
vertical classes. Both are fixed by $x\mapsto-x$, hence belong
up to isogeny to the elliptic factor.

This supplies the 196th rational rank. Distinct sign factors inject
up to isogeny as in [the slope calculation](slope-rank.md).
The total from §1 is already exhausted, proving every entry of
the rational rank table. In particular the 195 infinity differences
and this one extra class span after tensoring with $\mathbb Q$.
The lower bounds from the sections themselves do not require the
Picard computation. Its role is to show that they are sharp.

[B]: https://aixiv.online/pdf/2612.01669#page=29
[M]: https://aixiv.online/pdf/2612.04758#page=3
[L4]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/generic-slope-ranks.md
[L6]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/generic-genus-two-ranks.md
[Sh]: https://www.cambridge.org/core/books/abs/new-trends-in-algebraic-geometry/mordellweil-lattices-for-higher-genus-fibration-over-a-curve/16278AF2D8905D23922C9F9B35F00340
