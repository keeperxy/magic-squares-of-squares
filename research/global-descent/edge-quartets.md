# Four families of edge quartets must gain rank

**2026-12-27. Proposed proof, unrefereed.** This is an all-height
result for a proper primitive square $x_{ij}^2=E+iA+jB$. We use
eight families of four isomorphic elliptic quotients of the
[slope Jacobian](slope-rank.md). **At least four of these families
have rank at least two**, supplying at least sixteen rational ranks
beyond one per elliptic quartet. They are disjoint from the
[five boxes](five-boxes.md).

## 1. Four shapes and their transposes

Below a pair $ij$ denotes the coordinate $(i,j)$, initially on
$\{0,1,2\}^2$. For a shape $I$ in the table, the four copies are
$$
 I-(1,1),\quad (0,1)-I,\quad I-(0,1),\quad (1,1)-I .
$$
Each is contained in the grid $\{-1,0,1\}^2$. They give isomorphic
monic quartics by translation or reflection of the branch labels.
Index the labels in each shape by $0,1,2,3$ in the order shown.
Each edge cell $(0,\pm1)$ occurs in three copies, in three distinct
branch positions. The table gives these positions as a set, the
same for the two edges, and lists the differences of labels up
to sign, multiplicity and factors of 2.

| Shape $I$ | Positions | Difference forms |
| --- | --- | --- |
| $00,01,02,10$ | $0,2,3$ | $A,B,A-B,A-2B$ |
| $00,01,02,12$ | $0,2,3$ | $A,B,A+B,A+2B$ |
| $00,01,10,12$ | $0,2,3$ | $A,B,A-B,A+B,A+2B$ |
| $00,02,10,11$ | $0,1,2$ | $A,B,A-B,A+B,A-2B$ |

These four families use the $B$ edges. Transpose the shapes for
four more using the $A$ edges. All 32 quartets are distinct. The
first four have coordinate widths $(1,2)$, their transposes
$(2,1)$. Within one orientation the shapes differ even up to
translation and simultaneous negation, and none is centrally
symmetric. All are nonparallelograms.

## 2. Three branch positions

Let $h=\gcd(A,B)>0$. The monic model of one such shape has four
integral roots $\lambda=iA+jB$ and positive infinity $R$.
For each copy its square point becomes a point $Q$ on this common
curve after the corresponding translation or reflection.
The four abscissas are $X=B\pm E,A+B\pm E$. The factors
$X-\lambda$ are the respective entries of the copy, all with
the same overall sign, so their product is a square. Choose the
ordinate $Y$ with $Y/X^2\equiv1\bmod4$.

The four points $Q-R$ generate a torsion-free subgroup. Indeed,
divide all labels and $X$ by $h$ and the ordinate by $h^2$.
The new inverse abscissa $h/X$ has valuation $v_2(h)\ge3$ since
the grid roots $x_{ij}$ are odd. The chord calculation of
[§1 of the near-progression proof](near-progression.md#1-a-local-condition-on-a-rank-one-quartet)
gives formal parameter valuation $v_2(h)-1\ge2$ for all four
differences in the same integral cubic. Thus they all lie in
a torsion-free formal disk and are nontorsion. In rank one their
group must be cyclic.

More precisely, in rank one write $Q-R=m_X G$ using a generator
of this subgroup. The formal logarithms all have valuation
$k-1=v_2(h)-1$, so all $m_X$ are odd. Moreover
$$
 m_X\equiv m_{X'}\bmod4\quad\text{if }X\equiv X'\bmod4,
 \qquad m_X\equiv-m_{X'}\bmod4\quad\text{otherwise}.
$$
To verify this, in the scaled cubic set $t=h/X$
and let $\lambda$ be the chord slope used to subtract $R$.
With $\alpha$ the scaled origin label the expression in
[the chord calculation](near-progression.md#1-a-local-condition-on-a-rank-one-quartet)
gives
$$
 t\lambda=(1-\alpha t)+Y'(t)/(1-\alpha t),\qquad
 Y'(t)^2=\prod_c(1-ct),\qquad Y'(t)\equiv1\bmod4 ,
$$
where $c$ runs over the scaled labels. Since
all $t$ have the same valuation $k=v_2(h)$, their differences
are divisible by 16. The values of $Y'(t)^2$ then agree modulo 16,
so the $Y'(t)$
agree modulo 8. Therefore $t\lambda/2$ is an odd unit with the
same residue modulo 4 for all four inputs. The formal parameter $\xi=-x/y$
of the difference satisfies $\xi\lambda\equiv1\bmod4$, since its
abscissa is $\lambda^2$ plus an integral term and the ordinate is
$-\lambda x$ plus a term of valuation at least $v_2(\lambda)$.
The formal logarithm divided by $\xi$ is also one modulo four,
as it is odd in $\xi$ and $v_2(\xi)\ge2$. Thus the logarithms
are congruent up to their indicated signs, after division by
$2^{k-1}$, since $t/2^k=(h/2^k)/X$. This proves the claim.

At an odd prime $p$ use the original integral labels. Write $v=v_p$.
Suppose an entry has valuation $w>0$,
and in one copy its branch position is $\beta$, so
$v(X-\beta)=w$. If
$$
 w>\sum_{\lambda\ne\beta}v(\beta-\lambda), \tag{1}
$$
then $Q$ is congruent in the elliptic group to the branch point
$W_\beta$ modulo the formal subgroup at $p$.

Here are details to include bad reduction. Choose any one common
branch origin $\alpha$ in the cubic transformation of
[the quartet calculation](near-progression.md). Write
$D=\prod_{\lambda\ne\alpha}(\alpha-\lambda)$, so the two
coordinates have the form $x=D/(X-\alpha)+c$ and
$y=DY/(X-\alpha)^2$ with integral $c$. If $\alpha=\beta$,
then $x$ has negative valuation by (1). Otherwise $x(Q)$ and
$x(W_\beta)$ are integral, since
$v(X-\alpha)=v(\beta-\alpha)$. The slope of their chord is
$$
 \frac{Y(\beta-\alpha)}{(X-\alpha)(\beta-X)} .
$$
Its valuation is $v(Y)-w<0$ since
$2v(Y)=w+\sum_{\lambda\ne\beta}v(\beta-\lambda)$.
So the difference again has negative abscissa valuation and
belongs to the formal subgroup. This proves the assertion.

If (1) holds at each of the three positions in the table, the
three images of $Q-R$ modulo that subgroup are the corresponding
$W_\beta-R$. Their pairwise differences generate all of the
two-torsion since the three branch points are distinct. These
differences remain distinct modulo the formal subgroup at an odd
prime. A cyclic group cannot contain this subgroup. Hence the
family has rank at least two.

## 3. Prime support at an edge

Call a family increased if its rank is at least two. Suppose
at most three of the eight families are increased. For a prime
dividing an edge entry we have $p\ge5$ since all nine roots are
units at 2 and 3. Also $p$ cannot divide both $A$ and $B$ by
primitivity. Interchange the axes if necessary to consider a $B$
edge, so that $E\equiv\pm B\bmod p$. Changing signs of the axes
permutes the four shapes up to translation and central reflection.

### Two unit steps

Suppose $p\nmid AB$. Take signs so $E\equiv B$ modulo $p$.
If none of $A\pm B,A\pm2B$ vanishes modulo $p$, all four rows
of the table satisfy (1) at all three positions. Change the sign
of $A$ to leave only the following cases.

* $A\equiv 2B\bmod p$. Rows 2 and 3 already give two increases.
  In the transposed table, scale by the unit $B$ so the four
  abscissas are $1,2,3,4$ modulo $p$ in some order. The first
  and fourth rows have labels $0,2,4,1$ and $0,4,1,3$ modulo $p$.
  Each thus supplies three distinct branch positions satisfying
  (1). This gives four increases.
* $A\equiv B\bmod p$. The second row and its transpose give two
  increases immediately. We prove that the first row and its
  transpose also increase, **despite two coincident labels**.

For the last assertion work at $p$ and divide the first row's
labels and abscissas by the unit $B$, scaling the ordinate by
$B^2$. The labels are $0,1,2,A/B$ with $A/B\equiv1$. The points
at $B+E$ and $A+B+E$ have scaled abscissas reducing to 2 and 3.
Denote them by $Q_2,Q_3$. In the cubic transformation of §2 use
origin $\alpha=2$, $c=D/2$, so that $W_0$ maps to $(0,0)$.
We have $D\equiv2$ and the reduction is
$$
 y^2=x(x+1)^2 .
$$
All the following reductions are nonsingular. The point $Q_2$
reduces to the identity by (1), $R$ to $(1,2)$ of order four,
and $Q_3$ to $(3,4d)$ with $d^2=3$. In fact $2\bar R=(0,0)$,
and the chord formulas give
$$
 2\bar Q_3=(1/3,4/(3d)),\qquad 3\bar Q_3=(0,0) .
$$
These calculations hold also modulo the formal subgroup on the
original cubic. For example all denominators in computing the
displayed multiples are units, and a nonsingular finite point
congruent to another agrees with it modulo that subgroup.

In rank one, the image of $m_{B+E}G=Q_2-R$ modulo the formal
subgroup has order four. As the coefficient is odd, the order
of the image of $G$ is four times an odd number. But
$m_{A+B+E}\equiv m_{B+E}\bmod4$ by §2. Thus $Q_3-Q_2$ must have
odd order in that quotient, whereas its triple is the nonzero
point of order two. This contradiction proves the increase.
Interchanging $A,B$ gives the same result for the transposed
family. In every case with both steps units we have contradicted
our assumption of at most three increases.

### One nonunit step

It follows that every edge prime divides one step. Let
$n=\max(v_p(A),v_p(B))>0$. We claim that the entry valuation
$w=v_p(E\pm B)$ at the edge cannot exceed $n$.

If $w>n$, the last two rows each increase by (1), since in
those shapes differences parallel to one fixed axis occur at most
once at each branch position. If $p\mid A$, the same argument
applies to the first two rows, giving four increases.

If $p\mid B$, the first two rows have three clustered labels
$0,B,2B$ and one unit label $\alpha=A$ or $A+2B$. Use the
latter as cubic origin in §2. The three finite cubic roots
have differences of valuation $n$ because $D$ and each
$\alpha-jB$ are units. Translate one cubic root to zero, divide
the abscissa by $B$ and the ordinate by $B^{3/2}$ over a local
quadratic extension. The new cubic has good reduction. If
$v_p(X-jB)=w>n$, then the new abscissa differs from the root
for $W_{jB}$ by an element of valuation $w-n>0$. If instead
$v_p(X-\alpha)=w>n$, its valuation is $-w-n<0$ and it reduces
to the origin. Hence again we obtain the three distinct branch
reductions of §2 in each row, and four increases in total.
This proves the claim. The same holds at the $A$ edges.

## 4. Product contradiction

For the $B$ edges separate the primes dividing $B$ from those
dividing $A$. At the former primes the two roots $x_{0,+}$ and
$x_{0,-}$ have the same valuation since their squares differ by
$2B$ and each entry valuation is at most $v_p(B)$. This common
power divides $e$ as well. At a prime dividing $A$ only one of
these two roots can vanish. Thus in absolute values
$$
 |x_{0,+}x_{0,-}|=g_B^2 H_B,\qquad
 g_B\mid e,\quad g_B^2\mid B,\quad H_B^2\mid A .
$$
Similarly $|x_{+,0}x_{-,0}|=g_A^2H_A$ with $A,B$ exchanged.
The integers $g_A,g_B$ are coprime by primitivity. Moreover
$g_A$ is coprime to $H_B$, since a common prime divides $E,A$
and one of $E\pm B$, and likewise for $g_B,H_A$. Therefore
$$
 (g_A H_B)^2\mid A,\qquad (g_B H_A)^2\mid B .
$$
Multiplying gives
$$
 \sqrt{(E^2-A^2)(E^2-B^2)}
 =(g_Ag_B)^2 H_A H_B
 \le g_Ag_B\sqrt{|AB|}\ \le\ |e|\sqrt{|AB|}.
$$
But $E>|A|+|B|$ by positivity, so $E^2-A^2>E|B|$ and
$E^2-B^2>E|A|$. The left side is greater than
$E\sqrt{|AB|}\ge |e|\sqrt{|AB|}$, a contradiction. Hence at
least four families are increased as claimed.

## 5. Two further families at an incompletely shared central prime

There are two more four-copy families, the T shapes
$00,01,02,11$ and its transpose, with the same four placements
as in §1. They are distinct from the eight families above.
**Both have rank at least two** if
$$
 E\nmid AB(A-B)(A+B) . \tag{2}
$$
This gives a further eight ranks under (2). In the Gaussian phase
description it applies whenever some prime of the center divides
none of the four offsets to the full central entry valuation.

For the first T shape take branch labels $0,\pm B,A$. The four
square points have abscissas $X=\pm E,A\pm E$. Their differences
from the positive infinity $R$ are again on a common torsion-free
formal disk at 2. In rank one they are odd multiples of the
generator of the group they generate, by the equal parameter
valuations $k-1$ where $k=v_2(h)$. In addition the coefficients
for $X=E,-E$ are negatives of one another modulo four by §2.

Choose a prime $p$ witnessing (2). Then
$w=v_p(E)>\max_{c=A,B,A\pm B} v_p(c)$ by primitivity. Both
points at $\pm E$ are congruent to $W_0$ modulo a common formal
subgroup at $p$ and both at $A\pm E$ to $W_A$. If $B$ is a
unit this follows directly from (1), since the three differences
out of $A$ include at most one nonunit and the two differences
$\pm B$ out of zero are units.

If $v_p(B)=n>0$, use branch origin $A$, which is a unit.
The unscaled cubic has pairwise root differences of valuation $n$
by the products of opposite branch differences. Translate the
root for $W_0$ to zero and divide its abscissa coordinate by $B$
and its ordinate by $B^{3/2}$ over a local quadratic extension.
The result is an integral cubic with good reduction. The points
at $\pm E$ have new abscissa of valuation $w-n>0$, since
$D=\prod_{\lambda\ne A}(A-\lambda)$ is a unit and
$D/(X-A)-D/(-A)$ has valuation $w$. They reduce to $W_0$.
Those at $A\pm E$ have new abscissa of valuation $-w-n<0$,
so reduce to the origin $W_A$. This proves both congruences
also in this case.

Consequently the difference of the two odd coefficients for
$X=\pm E$, of exact 2-valuation one, kills the image of the
generator modulo the formal subgroup. Any two odd multiples of
this image differ by a point of odd order. But $W_A-W_0$ has
order two even in that quotient. This contradiction proves the
claim, and exchanging axes proves it for the other T shape.
