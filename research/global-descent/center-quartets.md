# Eight additional ranks from the center and the two axes

**2026-12-27. Proposed proof, unrefereed.** Use the notation of
[the edge quartets](edge-quartets.md), with
$x_{ij}^2=E+iA+jB$ primitive and all nine entries distinct positive
squares. Take the root signs individually $1\bmod4$, including
$e=x_{00}$. Put $h=\gcd(A,B)>0$. We count extra ranks of the
[slope Jacobian](README.md) beyond one per quartic factor.

**Theorem.** In addition to the five extra ranks of the
[five boxes](five-boxes.md) and sixteen of the
[eight edge families](edge-quartets.md), there are at least
**eight** further quartic ranks. There are **sixteen** further
ranks if $E\nmid AB(A-B)(A+B)$. The extra factors here are
disjoint from the last two rows of
[the near-progression table](near-progression.md#2-three-incompatible-rank-one-conditions).
In the sixteen-rank case the count includes, just once, the
two T shapes of [§5 of the edge proof](edge-quartets.md#5-two-further-families-at-an-incompletely-shared-central-prime).

Call a family increased when its rank is at least two. We will
use repeatedly the following consequence of
[§2 of the edge proof](edge-quartets.md#2-three-branch-positions).
For translates and reflections of a quartic shape take all
corresponding square points $Q_X$ on one monic model and the
positive infinity $R$. Take ordinates given by the products of
the chosen roots. The abscissas $X$ are $\pm E$ plus multiples
of $h$. If the rank is one, then
$$
 Q_X-R=m_XG,\qquad
 m_X\text{ odd},\qquad m_X/m_{X'}\equiv X'/X\bmod4 . \tag{1}
$$
This uses the generator of the subgroup of the displayed points.
The cited formal calculation does not depend on the shape or
the number of copies. It also proves positive rank.

## 1. Six parallelogram families

Here are three shapes, with two copies of each. The notation
$ij$ stands for $(i,j)$, initially on $\{0,1,2\}^2$. The
common cells are specified after translating to the usual grid
$\{-1,0,1\}^2$.

| Shape | Placements | Common cells |
| --- | --- | --- |
| $00,01,11,12$ | $I-(1,1),I-(0,1)$ | $(0,0)$ |
| $01,02,10,11$ | $I-(1,1),I-(0,1)$ | $(0,0)$ |
| $00,02,10,12$ | $I-(1,1),I-(0,1)$ | $(0,\pm1)$ |

Include the three transposes. All twelve subsets are different.
Call the first two shapes and their transposes shears, and the
last and its transpose rectangles. Unlike the edge shapes these
are parallelograms. They are distinct from the unit and outer
boxes by their widths.

If at an odd prime the two translated points on one shape are
congruent to distinct branch points modulo a common formal
subgroup, the family is increased. In fact (1) gives equal
coefficients modulo four since we used translations. Every
branch point minus $R$ has order four. To see this, translate
the labels of the parallelogram to $\pm c,\pm d$ and use the
[box model](five-boxes.md#1-cyclicity-would-distinguish-the-four-points-from-the-fifth)
with parameters $(c+d)/2,(c-d)/2$. The two infinities differ
by nonzero two-torsion, and the involution negating the ordinate
sends a point to the other infinity minus that point. All these
orders survive modulo a formal subgroup at an odd prime. Thus
the image of $G$ would have order four times an odd number.
The difference of the two multiples in (1) would have odd order,
contrary to distinct branch points differing by order two.

We record two applications. All primes of entries are at least
five since all roots are units at 2 and 3.

* If $w=v_p(E)>\max_{c=A,B,A\pm B} v_p(c)$, **all four shears**
  increase. For the first shape use labels $0,B,A+B,A+2B$.
  The two copies have the center at labels $B,A+B$. The
  differences from each of these labels involve only $A,B,A+B$
  up to sign. At most one is a nonunit by primitivity, so
  [the branch criterion (1)](edge-quartets.md#2-three-branch-positions)
  applies at both. Replacing $B$ by $-B$ gives the other shear,
  and transposing proves the claim. The hypothesis occurs
  whenever $E\nmid AB(A-B)(A+B)$, so together with both T
  shapes this gives the sixteen-rank result.
* If $A,B$ are units and $A\equiv B\pmod p$, then both rectangles
  and the first shear and its transpose have four distinct labels
  modulo $p$. Their two square points are above
  $A+B-E,B-E$, or $A+B-E,A-E$ for a transpose. For the first
  shear and the rectangles in the indicated orientation, after
  division by $B$ the label set is $\{0,1,2,3\}$. If
  $E\equiv0$ or $E\equiv B\bmod p$ both abscissas therefore hit
  different labels. This gives eight ranks. Signs of the axes
  can be chosen to arrange the same argument for
  $A\equiv\pm B$ and $E\equiv0,\pm B$.

Thus if $E\nmid AB$ we are done. Choose $p$ with
$v_p(E)>v_p(A)+v_p(B)$. Either the first application holds,
or $p$ divides $A+B$ or $A-B$ and the second applies.

## 2. Three sign comparisons at a fully shared axis

Suppose now that $E\mid AB$. Set
$$
 D_A=\gcd(E,A),\quad D_B=\gcd(E,B),\qquad D_A D_B=E,
 \qquad \gcd(D_A,D_B)=1
$$
by primitivity. Define the signed products
$$
 P_i=x_{i,+}x_{-i,-}\quad(i=-1,0,1),\qquad
 P=P_+,\quad Q=P_-,\quad R_B=P_0,\quad R_A=x_{+,0}x_{-,0}.
$$
We will not use $P,Q$ as elliptic points in the rest of the proof.
For $p\mid D_A$ all three products are units and have the same
square modulo $p$, namely $-B^2$. Call this a disagreement at
the $A$ axis if they do not all agree modulo $p$. Interchanging
axes uses $P,Q,R_A$ for the $B$ axis.

For each unordered pair $i\ne j$ of indices, take the quartet
$I_{ij}$ comprising the four cells
$$
 (k,+1)\ (k\ne i),\qquad (-k,-1)\ (k\ne j),
 \qquad k\in\{-1,0,1\}.
$$
Its second copy is $I_{ji}=-I_{ij}$. The pair of opposite
indices gives the rectangle using the $B$ edges from §1.
The other two pairs have widths $(2,2)$ and are not centrally
symmetric. All six quartets are contained in the two outer
columns, and the six transposed quartets in the two outer rows.
None belongs to both lists since that would require all four
corners. None belongs to the last two rows of the near-progression
table, since those quartets use both a middle-row and a
middle-column cell.

We claim that **$P_i\not\equiv P_j\bmod p$ increases this
two-copy family**. Thus any disagreement supplies at least four
ranks, since among three signs not all equal two pairs disagree.

### Proof of the claim

Use labels $\alpha,\beta$ from the negative column and
$\gamma,\delta$ from the positive column, ordering within each
column by increasing first coordinate. Put
$$
 d=\beta-\alpha,\quad l=\gamma-\alpha,\quad r=\delta-\alpha,
 \quad M=l(r-d),\quad N=d(r-l),\quad n=v_p(A)>0.
$$
Both $d$ and $r-l$ belong to $\{A,2A\}$ and $l,r\equiv2B\bmod p$.
Write $T=(0,0)$ on the cubic
$$
 y^2=x(x+M)(x+N)
$$
of [the quartet calculation](near-progression.md#1-a-local-condition-on-a-rank-one-quartet).
Its reduction has one node $(0,0)$, since $M$ is a unit and
$v_p(N)=2n$. Let $W^0$ denote the subgroup of points of
nonsingular reduction, including the formal subgroup.
Here and below we use the elementary reduction homomorphism
for a minimal Weierstrass model, as in [Silverman, VII.2, Proposition 2.1][Si].
These nodal models are minimal since $c_4$ is a unit.

At $X=-E,E$ let $Y$ be the respective product of chosen roots
in $I_{ij},I_{ji}$. The ratio of the two products is
$x_{j,+}x_{-i,-}/(x_{i,+}x_{-j,-})$, congruent to
$P_j/P_i$ modulo $p$ since the roots in each column have
congruent squares. Thus the ordinates have opposite reductions
$\pm B^2$ under the claimed hypothesis.

For $t=X-\alpha$ the chord formula in that calculation gives
the abscissa of $Q_X-R$ as
$$
 z(Y)=t(t-r)+(t-d)(t-l)+2Y,\qquad
 z(Y)z(-Y)=\big(t(d+l-r)-dl\big)^2 . \tag{2}
$$
Here $t\equiv B\bmod p$. The first two terms sum to $-2B^2$
modulo $p$. The expression being squared on the right is
$-B(d+r-l)$ modulo $p^{n+1}$, of exact valuation $n$
since $d+r-l$ is $2A,3A$ or $4A$ and $p\ge5$.
Thus one of the two points has unit abscissa and the other
has abscissa of valuation $2n$. The former lies in $W^0$ and
the latter in $T+W^0$ since translation by $T$ replaces $z$
by $MN/z$. These cosets differ by nonzero two-torsion.
But in (1) the two coefficients are odd. An odd multiple of
an element of an abelian group cannot vanish while another
odd multiple has order two. This proves the claim.

## 3. If one axis has no disagreement

If both axes have a disagreement, §2 supplies the required eight
ranks. Otherwise interchange axes to assume that the $B$ axis
has none. Thus $P,Q,R_A$ agree modulo every prime of $D_B$.
We need the two consequences
$$
 D_B<|e|,\qquad P\not\equiv Q\bmod p
       \quad\text{for some }p\mid D_A . \tag{3}
$$

For the first, the exact identity
$$
 \big((P+Q)^2-4R_A^2\big)\big((P-Q)^2-4R_A^2\big)=16E^2B^2
$$
follows by substitution. At a prime of $D_B$, the second factor
and $P+Q+2R_A$ are units. Therefore $D_B^4\mid P+Q-2R_A$.
This last integer is nonzero since
$(P+Q)^2\le2(P^2+Q^2)=4R_A^2-4B^2$. Its absolute value is
less than $4E$, giving $D_B<\sqrt E$ since $E>4$.
For the second, if $P,Q$ agreed at every prime of $D_A$ too,
then $E\mid P-Q$ because $(P-Q)(P+Q)=-4AB$ and the sum
would be a unit at every prime of $E$. The difference is even
and $E$ odd, so $2E\mid P-Q$, impossible as $0<|P-Q|<2E$.

The inequality on $D_B$ ensures an edge prime $\ell$ with
$$
 v_\ell(E\pm B)>\max(v_\ell(A),v_\ell(B)).
$$
Otherwise the factorization of [§4 of the edge proof](edge-quartets.md#4-product-contradiction)
at the $B$ edges alone gives
$|R_B|=g_B^2 H_B$ with $g_B^2\mid D_B$ and $H_B^2\mid A$.
This would imply $R_B^2<E|A|$, whereas $E>|A|+|B|$ gives
$R_B^2=E^2-B^2>E|A|$.

By [§3 of that proof](edge-quartets.md#3-prime-support-at-an-edge)
this prime increases **all four** original $B$-edge families
except possibly for $A\equiv\pm B,\pm 2B\bmod\ell$ with both
steps units. In the first exception §1 gives eight ranks.
In the second exception choose signs so
$E\equiv B,\ A\equiv2B\bmod\ell$. Both T shapes increase.
Indeed after dividing by $B$ their labels and abscissas modulo
$\ell$ are
$$
 \{0,1,-1,2\},\quad (1,-1,3,1)
 \qquad\text{and}\qquad
 \{0,2,-2,1\},\quad (1,-1,2,0).
$$
In the second case there are three different branch reductions.
In the first case the two hits on label 1 have opposite
coefficients modulo four by (1), so twice an odd multiple of
the image of $G$ is zero modulo the formal subgroup. Differences
of odd multiples then have odd order, contrary to the distinct
branch hit at $-1$. Thus these exceptions are settled.

We can now assume that all four $B$-edge families increase.
At the prime $p$ of (3) we already get four ranks by §2.
For the remaining four it is enough to increase **one transposed
edge family**, over and above those four original families.

## 4. Two clusters at the center prime

Use the prime $p\mid D_A$ from (3). Write $v=v_p$,
$n=v(A)\ge w=v(E)>0$ with $B$ a unit. The third and fourth
transposed edge families have the following labels in order
and the same four abscissas:
$$
 \begin{array}{c|c}
  (\alpha,\beta,\gamma,\delta)& X\\ \hline
  (0,A,B,B+2A)&A\pm E,\ A+B\pm E\\
  (0,2A,B,B+A)&A\pm E,\ A+B\pm E .
 \end{array}
$$
In each case use the cubic of §2 with
$d=\beta,\ l=B,\ r=\delta$. Again $v(M)=0$, $v(N)=2n$,
and $T=(0,0)$ gives a nonzero class of order two modulo $W^0$.
This time use the abscissas of $Q_X$ themselves with the
branch origin, before subtracting $R$:
$$
 x(Q_X)=dl(X-r)/X,\qquad y(Q_X)=-dlrY_X/X^2 .
$$
We also have $2R\equiv T\bmod W^0$. Indeed
$x(2R)=(d+l-r)^2/4$ has valuation $2n$, so translation by $T$
gives a unit abscissa.

If $w=n$, the points at $X=A\pm E$ have abscissas of valuation
at most zero. They reduce nonsingularly. Those at $X=A+B\pm E$
have abscissas of valuation at least $2n$ and hence belong to
$T+W^0$. The first two points give equal images for $Q_X-R$
modulo $W^0$, with coefficients opposite modulo four under the
rank-one hypothesis (1). As before, differences of odd multiples
would have odd order, whereas the two clusters differ by $T$.

Suppose $w<n$. The abscissa valuations in the two clusters are
$n-w$ and $n+w$, respectively. Both lie strictly between zero
and $2n$. At any of these points $y/x$ reduces to $B$ or $-B$.
For two points of the same abscissa valuation in this range
their classes modulo $W^0$ are equal if those signs agree,
and negatives if the signs differ. To see the first assertion,
write the two abscissas as $p^j u,p^j v'$ for units $u,v'$.
If $u\equiv v'\bmod p$ the slope for subtraction has negative
valuation or the points coincide. Otherwise the abscissa of the
difference reduces to
$$
 B^2\left(\frac{u+v'}{u-v'}\right)^2-B^2
 =4B^2uv'/(u-v')^2\ne0 .
$$
This suffices, and negating one point proves the other assertion.

In rank one the two clusters **must have the same pattern**
of agreement or disagreement of these signs. Indeed agreement
in one cluster makes $m_+-m_-$ kill the class of $G$, with
$v_2(m_+-m_-)=1$ by (1). Disagreement in one cluster makes
$(m_++m_-)G\equiv-2R\equiv T$, where $4\mid m_++m_-$.
These are incompatible for the same $G$. Here $m_+,m_-$ refer
to the two choices of $\pm E$ within the cluster.

In each cluster the quotient
$$
 y(Q_X)/x(Q_X)=-rY_X/(X(X-r))
$$
reduces to $Y_X/(\pm E)$ in the first cluster and
$-Y_X/(\pm E)$ in the second, taking residues of unit ratios.
Consequently agreement of the two patterns implies
$$
 \prod_X Y_X\,/\,(B^4 E^4)\equiv1\bmod p .
$$
But multiplying the four signed root products gives respectively
$$
 e^2 R_A^3 P^2 Q R_B,\qquad e^2 R_A^3 P Q^2 R_B .
$$
For example in the first row the four products use the cell lists
$$
 (+0,00,+-,--),\quad(-0,00,-+,++),\quad
 (++ ,0+,+0,-0),\quad(--,0-,-0,+0).
$$
Their total in the second row is obtained by interchanging the
multiplicities of the two opposite corner pairs. The ratio of
the totals is $P/Q$, which is $-1\bmod p$ by (3). Hence the two
families cannot both have rank one. This supplies the remaining
four ranks and proves the theorem.

[Si]: https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf
