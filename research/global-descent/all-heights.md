# A rank bound of 384 for the slope Jacobian

**Proposed computer-assisted proof, 2026-12-29. AI-generated and unrefereed.**
No hypothesis on the slope, height, prime support or Gaussian rank
is needed. The bound concerns existence of even one proper square.

**Theorem.** For primitive roots $x_{ij}$ with $x_{ij}^2=E+iA+jB$
distinct and positive, $i,j\in\{-1,0,1\}$, the Jacobian $J$ of
[the slope curve](README.md#rank-obstruction-at-every-height) satisfies
$$
                      \boxed{\operatorname{rank}J(\mathbf Q)\ge384.}
$$
With $C=A+B$, $D=A-B$, $E=e^2$, put
$\Delta=E/\gcd(E,ABCD)$. We obtain **392** if $\Delta\ge E^{0.21}$
and **400** if $\Delta\ge E^{0.7}$. These are necessary conditions.
We have no matching upper bound excluding all slopes.

Use the [central test and notation](central-branches.md).
Write $x,y,u,v,r$ for $\rho_A,\rho_B,\rho_D,\rho_C,\delta$ respectively.
In particular $r=\log\Delta/\log E$. Interchanging the axes and
changing signs lets us take $x\ge y$ and $u\ge v$.
The five shares are nonnegative and sum to one.

## 1. Counting the factors

Each four-cell subset contributes its elliptic rank separately,
including isomorphic copies. Call a family **increased** if its
rank is at least two. The [earlier count](README.md#proof-and-independent-weaker-bounds)
gives the following starting contributions, on separate factors.

| Source | Ranks |
| --- | ---: |
| [One per quartet and two per sextet and octic](slope-rank.md#1-the-known-classes-now-at-3) | 312 |
| [Five boxes](five-boxes.md) | 5 |
| [Central elliptic quotient](central-elliptic.md) | 1 |
| [Noncentral octics](slope-rank.md) | 6 |
| [Both T quotients](../slope-obstruction/), each with four copies of rank at least two | 8 |
| **Total** | **332** |

The T quotient result includes $\Delta=1$. We do not use the
near-progression supplement from the earlier proof. We can now add
all of the following.

* Four per increased family in the [edge table](edge-quartets.md#1-four-shapes-and-their-transposes)
  and its transpose, referred to here as the $B$ and $A$ families
  respectively. At least four of the eight families increase.
* Two per increased [shear or rectangle](center-quartets.md#1-six-parallelogram-families).
  All four shears increase for $r>0$.
* Two per increased reflected pair with both coordinate widths two.
  Use only pairs of **distinct** subsets. Such a subset overlaps none
  of the preceding counts. Indeed of the boxes only the four corners
  have these widths, and that subset equals its reflection. These
  are the [32 pairs](quartet-classes.md#3-counting-forced-ranks).

Here is the complete list of those reflected pairs containing the
center, grouped by the offsets absent from the subset. Use
[indices 0 through 8](reflected-progressions.md), with 4 at the center,
and reflect by $j\mapsto8-j$ to get the second member.

| Absent | Representatives | Absent | Representatives |
| --- | --- | --- | --- |
| $A$ | $0456$ | $B$ | $0247$ |
| $C$ | $1456$ | $D$ | $0457$ |
| $A,C$ | $2346$ | $B,C$ | $1246$ |
| $A,D$ | $0348$ | $B,D$ | $0148$ |
| $A,B$ | $0246,0248$ | | |

In particular if $r+x\ge0.21$, all five pairs missing $A$
increase by [the central test](central-branches.md), giving ten
ranks. Also all four $B$ families increase. Indeed they have copies
$2345,0345,0245,0234$, respectively, containing 4 and missing $A$.
The same applies with the axes exchanged. With **both** conditions
the table gives eight pairs, as two occur in both lists.

If $r\ge0.21$, we have all ten pairs, eight edge families and
four shears, so $332+20+32+8=392$. For $r\ge0.7$ add eight more
since [both T quotients have rank at least three](../slope-obstruction/two.md).

## 2. Further contributions

If $u>0$ then some center prime has $A\equiv B\not\equiv0$.
This has three consequences.

1. The first two [edge families in both orientations](shared-axes.md#four-edge-families-already-forced-by-the-diagonal-prime)
   increase. If at **any** prime of $d_D$ we have
   $v_p(D)\le v_p(E)$ then [all eight increase](edge-sharing.md#3-two-clusters-at-a-diagonal).
2. [Both rectangles and two shears](center-quartets.md#1-six-parallelogram-families)
   increase, giving eight ranks. If also $v>0$ or $r>0$ all four
   shears increase, giving twelve together with the rectangles.
3. [Four reflected pairs](reflected-progressions.md#2-two-applications)
   **without** the center increase, giving eight ranks.
   If also $v>0$ this becomes six pairs, giving twelve.

If $x>1/2$, the three comparisons at primes of $d_A$ in the
[axis proof](shared-axes.md#1-only-the-two-axes) give six ranks,
two on a rectangle and four on reflected pairs without the center.
Indeed [the sign bounds](balanced-directions.md#3-pairing-the-bounds)
show that at least three sign labels occur since the product of
any two corresponding parts of $d_A$ is below $\sqrt E$.
For primes with $v_p(A)<v_p(E)$ the divisibility used there
still holds for the common powers. The product identity gives
valuation $2v_p(E)+2v_p(A)\ge4v_p(d_A)$ at the matching factor.
The [disagreement calculation](center-quartets.md#2-three-sign-comparisons-at-a-fully-shared-axis)
is local and uses just $p\mid\gcd(E,A)$. The two reflected
pairs used here are distinct from the ones in item 3 since they
omit the middle column and use two cells per outer column.

Finally when $E\mid AB$ we have $x>1/2$ by coprimality. The T
quotient with labels $0,B,\pm A$ has rank at least three, giving
four more ranks. Indeed rank two would give
$xH\le\log(20000)+6\log(1/x)<15$ by the
[axis estimate](../slope-obstruction/paired.md#1-the-axis-bound),
contrary to $H>40$.

## 3. At least one large sum with an axis

Assume $r+x\ge0.21$. If $r+y\ge0.21$ too, we have
$332+32+16=380$. If $r>0$ add eight for the shears. If $r=0$
and $u>0$ add eight for the rectangles and two shears. If $r=u=0$
then $E\mid AB$, giving six for the axis comparisons.

Suppose $r+y<0.21$. The four $B$ families and five centered
pairs give $332+16+10=358$.

* For $u>0$ add eight for the first two $A$ families, eight for
  the rectangles and two shears, and eight for four pairs without
  the center, reaching 382. If $r>0$ or $v>0$ the two remaining
  shears suffice. In the remaining case $r=v=0$, if $u\ge0.21$
  use $0457$, which misses
  $D$ and contains $A$ up to sign. If $u<0.21$ we have $x>0.58$,
  so the two nonrectangle axis comparisons suffice.
* For $u=0$ we have $x>0.79$. If some $p\mid d_A$ has
  $v_p(A)\le v_p(E)$ then [all four $A$ families increase](edge-sharing.md).
  Use §1 of that note for rows 3 and 4 and §2 for rows 1 and 2,
  since $d_A>\exp(0.79\cdot40)$. Add sixteen for these families,
  six for the axis comparisons and either eight for the shears
  if $r>0$ or four for the T quotient if $E\mid AB$. This gives
  at least 384.
  Otherwise [the high-valuation test](central-branches.md#3-away-from-the-center-with-high-offset-valuations)
  increases all fourteen noncentral reflected pairs containing
  exactly one of $\pm A$. Their representatives are
  $0126,0128,0138,0156,0158,0168,0237,$
  $0257,0267,0357,0567,1236,1256,1356$.
  Thus $358+28=386$ without counting any axis comparisons.

## 4. Both sums with an axis small

Let $r+y\le r+x<0.21$. Thus $u+v>0.58+r$ and $u>0.29$.
If $v+r\ge0.21$ we get the six centered pairs missing $C$ or
$D$, at least four edge families, both rectangles, four shears
and six noncentral reflected pairs. The total is
$332+12+16+12+12=384$.

Otherwise $v+r<0.21$, so $u>0.37$. There are at least three
centered pairs, those missing $D$. If $v_p(D)\le v_p(E)$ for
any prime of $d_D$, all eight edge families increase by §2.
Thus $332+6+32+8+8=386$ using just two shears, both rectangles
and four noncentral pairs. Otherwise we may use the
[high-valuation diagonal test](central-branches.md#3-away-from-the-center-with-high-offset-valuations).

* If $u\ge0.50$, all twelve noncentral pairs containing just one
  of $\pm D$ increase. They are represented by
  $0127,0128,0156,0168,0237,0238,0257,0258,0356,0567,1237,1356$.
  Thus $332+6+16+8+24=386$, counting no other noncentral pairs.
* If $u<0.50$, then $v>0$ and $v+r+y=1-u-x>0.29$.
  Therefore the two centered pairs missing $B,C$ or $A,C$
  also increase. Together with the six noncentral pairs in §2
  and all shears and rectangles this gives
  $332+10+16+12+12=382$. The last part of the diagonal test
  adds $0128$, which occurs in neither sign list of §2. This
  reaches 384.

This completes the proof.
