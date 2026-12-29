# Rank jumps from an intermediate row of large norm

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [aligned curves and marked subgroups](README.md) with
$H=\log e$, where $e^2$ is the primitive center. All logarithms
are natural. This argument uses no upper bound for $e$.

**Theorem.** Suppose a nonempty group of primes of $e$ contributes
a factor $P^k$ to $e$. Its Gaussian rows have the same indices up
to reversal and scaling, with magnitudes $k,k,k,k-n$ in some order.
More precisely, at $p^u\parallel P$ the whole row is multiplied by
$u$ up to reversal and $p^{uk}\parallel e$. Suppose
$$
                 k>3n>0,\qquad H\le14k\log P .                \tag{1}
$$
Call the slots for $a,b$ corners and those for $a+b,a-b$ edges.
For $q=q_\pm$ write $D$ for its denominator and call the sign
active if the two signed corner indices in $q$ have the same sign
after the inversion in $q_-$, so their magnitudes add. One sign is
active and the other inactive.

* An active sign has marked rank at least three on $E_X$.
* A corner exception gives marked rank two on $F_X$ for **both**
  signs.
* An edge exception gives marked ranks at least three on $E_X$
  and exactly two on $F_X$ for the **inactive** sign.

These are restrictions from one group. There is no assumption on
the directions, number or widths of the other prime rows.

**Application to [three center primes](../three-prime-bound/).**
Both aligned Jacobians have rational rank at least seven, and at
least one has rank at least eight. In fact **both have rank at least
eight** unless the full row is present and the two intermediate rows
have edge exceptions with the same active sign. These assertions also
apply to the two surviving grouped cases of that note.

## 1. Sizes of the intermediate groups

We first verify the application given the theorem. With three
intermediate groups we have $k>3n$ at each by
[the slope inequalities](../hadamard-intermediate/), and
$H<14k\log P$ by the
[block comparison](../three-near-full/README.md#4-explicit-block-bounds).

With two intermediate groups write $e=P^k Q^\ell R$ and use the
[width inequalities](../two-intermediate-full/), giving $k>4n$ and
$\ell>4r$ for the two gaps $n,r$. Write $x=k\log P,\ y=\ell\log Q$.
The [projection bound (2)](../near-full/README.md#1-projecting-the-full-phase)
in the other order gives $3y<8x+\log25$. Also
$H\le2(x+y)+\frac12\log3$ by
[bounding the full group](../two-intermediate-full/height.md#7-recovering-the-center).
Thus $H<8x$, using $x\ge5\log 5$. The same holds for $y$.

Of the three mutually orthogonal sign rows at least one activates
each sign. Indeed only two directions of fixed four-sign product
have a prescribed product of their first two signs. With three
intermediate groups we get the $E_X$ bounds on both curves. A
single corner exception gives the $F_X$ bounds on both. If all
exceptions are edges then each sign is inactive at some group,
again giving both $F_X$ bounds.

With two intermediate groups, if their active signs differ both
$E_X$ bounds follow directly. If they agree and an exception is
an edge, use the third assertion of the theorem on the inactive
sign. The remaining possibility for $E_X$ is two corner exceptions
with the same active sign. On the inactive curve $D$ then contains
primes from an intermediate group and from the full group. Over the
intermediate group just one of $l_+,l_-$ has a pole and its order
is $2ku$ at $p^u\parallel P$. Over the full group it is the other
edge product that has a pole, since all three four-sign products
agree. Thus no edge denominator is coprime to $D$, excluding marked
rank two by [the odd index argument](heights.md#1-choosing-an-edge).
The assertions for $F_X$ now follow by considering whether there
is a corner exception and which signs are inactive. Apply
$\operatorname{rank}J(C_X)\ge 2r_E+r_F$.

## 2. A bound for the coefficients of a rank-one relation on F

Put $X=A/D^2,\ Y=B/D^2$ in lowest terms, as in
[the height argument](heights.md). For $D_0,D_+,D_-$ use
[the translated points (4)](README.md#2-quotients-and-the-edge-relation-on-f).
Write $T_F=(0,0)$. Scale the abscissa on $F_X$ by $D^4$ and the
ordinate by $D^6$, obtaining a monic cubic with roots
$0,D^4,4A^2$. The scaled abscissas are
$$
 x'(D_0)=D^8/B^2,\qquad
 x'(D_0+T_F)=4D^4X^2Y^2,\qquad
 x'(D_i+T_F)=4D^4 u_i^2 v_i^2                                \tag{2}
$$
where $u_i+iv_i$ denotes the corresponding edge product.

Here $\widehat h(D_j)<9H$ for all three points. Indeed before
translation back by torsion the three differences of the abscissa
from the roots have common-denominator numerators of magnitude at
most $4e^{16}$. Use the first expression for $D_0$, and the third
for the edges with denominator dividing the fourth power of the
edge denominator. All phase product denominators divide $e^2$.
The [duplication bound](../global-descent/pair-heights.md#1-height-comparison-on-an-integral-cubic)
therefore gives
$\widehat h\le\frac12\log(4e^{16})+\frac16\log9<9H$.
The Legendre formula with $r=D^4,\ s=4A^2$ gives
$$
 j=256(r^2-rs+s^2)^3/(r^2s^2(r-s)^2),\qquad h(j)\le48H+16 .
$$

At 3, $Y$ and $u_i v_i$ vanish since rational circle points
reduce to axes there, and $X$ is a unit. Thus $D_0,D_+,D_-$ are
formal of depth at least one on the scaled model by (4) of the
aligned note. This model has multiplicative reduction since the
two nonzero roots agree modulo 3 and the third is distinct.
For every nonzero $G$ of their subgroup and $N=\lceil16H\rceil$,
[the discrepancy inequality](../slope-obstruction/README.md#2-a-height-cost-for-a-common-formal-subgroup)
applied to the first $N$ multiples gives
$$
 \frac{N^2-1}{6}\widehat h(G)\ge
 \frac{(N-1)\log 3-4H-4.6-(\log N)/2}{N}>\frac12.
$$
Only the intersection estimate is used at 3. After unramified
splitting the formal parameter still has depth at least one.
The multiples are distinct by formality at 2 as in
[the rank test](README.md#3-a-rank-test-on-f).
For the numerical inequality use $H\ge4\log 5$ and
$16H\le N\le17H$.

If the marked rank is one, take a generator of this torsion-free
group. Each $D_j$ is a nonzero multiple $b_j$ of it, with
$$
                       |b_j|<30H^{3/2}.                         \tag{3}
$$
Indeed $|b_j|<N\sqrt{3H}$ by the two height estimates.

## 3. Different depths at the same prime

At $p^u\parallel P$ put $d=v_p(D)$ and let $m_i$ denote the exponent
in the denominator of $u_i+iv_i$. When $d>0$, $D_0+T_F$ is formal
of depth $2d$ by (2). Whenever $m_i>d$, $D_i+T_F$ is formal of
depth $2(m_i-d)$. Doubling removes the torsion and preserves each
of these depths, since $p\ge5$. Thus under the rank-one hypothesis
the differences of these depths are the differences of the
valuations of the corresponding $b_j$. This follows by applying
[the formal logarithm](../slope-obstruction/README.md#2-a-height-cost-for-a-common-formal-subgroup)
to the relation between the two doubled points.

For a corner exception $d=nu$ or $(2k-n)u$ and one edge has
$m_i=2ku$. The two depths just computed differ by $4(k-n)u$
in absolute value. For an edge exception and the inactive sign
we have $d=0$ and the two $m_i$ are $nu,(2k-n)u$. Now the two
edge depths differ by $4(k-n)u$. In either case the deeper point
is the same throughout the group since the indices agree up to
scaling and reversal. Its coefficient is divisible by $P^{4(k-n)}$,
contradicting (3). Indeed for $x=k\log P\ge4\log5$,
$$
               P^{4(k-n)}>\exp(8x/3)>30(14x)^{3/2}.
$$
This proves the claims about $F_X$ by the rank upper bound from
the edge relation.

## 4. The two independent directions at an edge

For the active sign we have $D\ge P^k$, so
$D^2\log D>2400H$ by (1) and $P^{2k}\ge5^8$. Thus
[the height bound for rank two](heights.md) proves the first
assertion about $E_X$.

Suppose the exception is an edge and take the inactive sign.
All $p\mid P$ are $1\bmod8$. Indeed modulo $p$ one of the
integer offsets $e^2(a\pm b)$ vanishes and the other is twice
the unit $e^2a$. Both nonzero offsets in this comparison are
squares, so 2 is a square at this split prime. In particular
$P\ge17$.

At each $p^u\parallel P$ we have $p\nmid D$. The imaginary
coordinate $Y$ of $q^2$ has valuation $2nu$. To see this,
write $q=H_1+iS_1$ and the other corner product as $K_1+iL_1$.
Both $K_1,L_1$ have valuation $-2ku$. The offsets $a+b,a-b$
are $2S_1K_1,2H_1 L_1$ in some order, of valuations
$-2ku,-2(k-n)u$. Thus $Y=2H_1 S_1$ has the asserted valuation
and $X$ is a unit.

Take the edge product with denominator exponent $m=(2k-n)u$
at all these primes and denote its coordinates by $z,t$.
On $E_X$ use the two edge images $U,V$ with abscissas $z^2,t^2$
and the automatic point $C=2R+T$ with abscissa $X^2/Y^2$.
They are formal of depths $m,m,2nu$ respectively. Each has
canonical height at most $5H$ by
[the scaled height calculation](heights.md#2-heights-and-a-small-index),
which uses only denominator bounds for its upper estimates.
Also $h(j)\le24H+\log2048$ there.

Put $\Gamma=\langle U,V,C\rangle$. It is torsion-free. For every
nonzero $G\in\Gamma$, apply the same discrepancy bound as in §2
to $N=32k$ multiples at all primes of $P$. It gives
$$
 \frac{N^2-1}{6}\widehat h(G)\ge
 \frac{(N-1)2n\log P-2H-3.9-(\log N)/2}{N}>\log P .
$$
For the last inequality use (1), $n\ge1,\ k\ge4$ and $P\ge17$.
Write $\mu=6\log P/N^2$ for the resulting lower bound.

If $U,V$ generate a cyclic subgroup, their coefficients $a,b$
on its generator are coprime and $a^2+b^2\le10H/\mu<24000k^3$.
But $z^2+t^2=1$ makes the abscissa ratio $-1\bmod p^{2m}$,
so [reflection of the formal logarithms](../slope-obstruction/README.md#3-reflected-formal-points)
gives $P^{2(2k-n)}\mid a^2+b^2$, impossible for $P\ge17,\ k\ge4$.

If $\Gamma$ has rank two, let $I$ be the index of the subgroup
generated by $U,V$. The lattice area of $\Gamma$ is at least
$\sqrt3\,\mu/2$ by reduction of a shortest basis, hence
$$
                  I\le \frac{10H}{\sqrt3\,\mu}<14000k^3 .
$$
However $IC$ has depth at least $m$ at each such prime. The exact
depth of $C$ gives $P^{2k-3n}\mid I$. This contradicts
$P^{2k-3n}\ge17^{k+1}>14000k^3$ for $k\ge4$. Thus $\Gamma$
has rank three. This proves the remaining assertion.
