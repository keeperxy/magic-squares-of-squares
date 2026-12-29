# Two ways an axis shared with the center increases edge ranks

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use primitive roots, $E=e^2$, $A=ha$, $B=hb$, $h=\gcd(A,B)>0$,
$M=\max(|a|,|b|)$ and $H=\log E$. Thus $24\mid h$, $M<E/24$
and [$H>24$](../slope-obstruction/README.md#5-the-contradiction-and-the-small-check).
Put
$$
 D_A=\gcd(E,A),\quad D_B=\gcd(E,B),\quad
 s_A=\log D_A,\quad s_B=\log D_B .
$$
Each $D$ here is a square. Indeed at a common prime the smaller
valuation is the valuation of $E$ or of an entry $E\pm A,E\pm B$.
All such primes are at least five.

Call the four rows of the [edge table](edge-quartets.md#1-four-shapes-and-their-transposes)
the $B$ families, and their transposes the $A$ families. A family
**increases** if its rank is at least two. This gives four ranks
beyond the initial one per subset. Exchanging either sign permutes
rows 1 and 2 as a set, and rows 3 and 4 as a set. We work with
the $A$ families. The results apply in both orientations.

## 1. Two clusters give rows 3 and 4

If **some** $p\mid D_A$ has $w=v_p(E)\ge n=v_p(A)$, both
$A$ families 3 and 4 increase.

Use the [two-cluster calculation](center-quartets.md#4-two-clusters-at-the-center-prime).
It treats equality and the following argument includes $w>n$.
For labels $0,d,B,r$ take $(d,r)=(A,B+2A)$ or $(2A,B+A)$.
On the integral cubic in that calculation $T=(0,0)$ has order
two modulo the subgroup $W^0$ of nonsingular reduction, with a
nonzero image. The abscissa at $X$ is $dB(X-r)/X$.
At $A\pm E$ its valuation is at most zero, hence the points
are in $W^0$. At $A+B\pm E$ it is at least $2n$, so translation
by $T$ puts them in $W^0$. If the rank were one, after subtracting
the same infinity $R$ all four points would be odd multiples
of a generator. The coefficients on the first two are opposite
modulo four by [the formal calculation](edge-quartets.md#2-three-branch-positions).
Their difference kills the image of the generator modulo $W^0$.
As that difference is twice an odd integer, all differences of
odd multiples have odd order there. This contradicts the difference
between clusters.

## 2. Three close labels give rows 1 and 2

Write $s'_A=\sum_{p\mid D_A}v_p(A)\log p\ge s_A$.
Each of the following conditions increases both $A$ families 1 and 2.

* $s'_A\ge H/10$ and $D_A\ge17^4$.
* $s'_A\ge0.18H$ and $D_A\ge41^2$.

Indeed these families have labels $0,A,2A,\alpha$ with
$\alpha=B$ or $B+2A$. Use the branch at $\alpha$ as origin.
Of the four points in the [edge table](edge-quartets.md)
take just $Q$ at $X=A+B+E$, together with the positive infinity
$R$. At each $p\mid D_A$ use $w=v_p(E)$ and $n=v_p(A)$ as above.
The three differences
$$
             l=-\alpha,\quad m=A-\alpha,\quad r=2A-\alpha
$$
are units there. In the [cubic formula](near-progression.md#1-a-local-condition-on-a-rank-one-quartet)
divide the abscissa by $Ah$ and the ordinate by $(Ah)^{3/2}$
over a quadratic extension if necessary. The roots become
$0,-2m/h,-l/h$ with pairwise differences units at $p$.
The new abscissas are
$$
          \frac{lm}{Ah}\,\frac{X-2A}{X-\alpha},\qquad
          \frac{lm}{Ah}
$$
respectively. Thus $R$ has formal depth $n/2$, and $Q$ has depth
$(n+v_p(E\pm A))/2$ with the appropriate sign. In particular
the excess is at least $\min(n,w)/2$. These depths are at least
one since $n\ge2$ by the entry valuations.

In rank one, $Q,R$ generate a torsion-free cyclic group on this
model. They are images of rational points on the original curve.
Write $Q=b_0G$ for a generator $G$. Comparing depths via the
[formal logarithm](../slope-obstruction/README.md#2-a-height-cost-for-a-common-formal-subgroup)
gives
$$
                         D_A\mid b_0^2.                       \tag{1}
$$
Write $u=2m/h$, $v=l/h$. The three root differences up to sign
are $u,v,u-v$, of absolute values at most $4M,3M,3M$, respectively.
Thus $u^2-uv+v^2=(u^2+v^2+(u-v)^2)/2\le17M^2$ and
$u^2v^2(u-v)^2\le1296M^6$. The Legendre formula gives
$h_{\rm Weil}(j)\le6\log M+\log(256\cdot27^3)$.
For $Q$ the three translated abscissas, using denominator
$(A/h)(X-\alpha)$, have numerators at most $18M^2 E$
in absolute value. They are products of two of $l/h,m/h,r/h$
times one of $X,X-A,X-2A$. Thus the
[duplication estimate](pair-heights.md#1-height-comparison-on-an-integral-cubic)
gives
$$
 2\widehat h(Q)\le\log(18M^2 E)+(\log9)/3 <3H.
$$

Apply [Baker–Petsche discrepancy in the pairwise form](../slope-obstruction/README.md#2-a-height-cost-for-a-common-formal-subgroup)
to $N$ consecutive multiples of $G$. Since $U\ge s'_A/2$ this gives
$$
 \widehat h(G)\ \ge\
 \frac{6}{N(N^2-1)}
 \left(\frac{N-1}{2}s'_A-\tfrac12\log M-4.5-\tfrac12\log N\right).
$$
For $s'_A\ge H/10$ take $N=24$. The parenthesis exceeds
$(1.15-0.688)H$ since $H>24$ and $M<E/24$.
For $s'_A\ge0.18H$ take $N=12$, giving more than
$(0.99-0.674)H$. The respective lower bounds on $\widehat h(G)$
are $0.0002H$ and $0.001H$. Thus $b_0^2<7500$ and $b_0^2<1500$
respectively, contradicting (1) in the stated cases.

## 3. Two clusters at a diagonal

Suppose $p\mid E$ has $A\equiv B\not\equiv0\bmod p$ and
$w=v_p(E)\ge n=v_p(A-B)$. Then **all eight** edge families
increase. Rows 1 and 2 in both orientations increase by
[the diagonal calculation](shared-axes.md#four-edge-families-already-forced-by-the-diagonal-prime),
which does not require the inequality between $w$ and $n$.

For $B$ rows 3 and 4 take labels $0,l,m,r$ given by
$$
      (l,m,r)=(A,A+2B,B),\qquad (2B,A,A+B),
$$
respectively. On the [branch model](near-progression.md#1-a-local-condition-on-a-rank-one-quartet)
with origin 0 the abscissa is $x=lm(X-r)/X$ and the other roots
are $-m(r-l),-l(r-m)$. Exactly one of these roots has valuation
$n$, the other being a unit. Thus $T=(0,0)$ is a nontrivial
two-torsion class modulo nonsingular reduction.

The two points over $X=r\pm E$ have abscissas of valuation $w$.
Translation by $T$ multiplies the reciprocal abscissa by the
product of the two nonzero roots. The translated points are
therefore nonsingular on reduction. At the two other abscissas,
respectively $A+B\pm E$ or $B\pm E$, we have $v_p(x)=0$, giving
nonsingular reduction directly. Now the two clusters contradict
rank one exactly as in §1. Transposing proves the same for the
$A$ families. A sign reversal gives the statement with $A+B$
in place of $A-B$.
