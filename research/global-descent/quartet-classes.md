# A rank alternative involving strong Diophantine quadruples

**2026-12-27. Proposed proof with an exact binary calculation,
unrefereed.** This is an all-height result. Its square classes
come from **halves of elliptic points** on reflected quartets.
The argument neither assumes nor proves that strong rational
Diophantine quadruples are impossible.

Write $x_i^2=E+c_i$ with the nine coordinates indexed from zero
in the following order.
$$
 \begin{pmatrix}
 -A-B&-A&-A+B\\
 -B&0&B\\
 A-B&A&A+B
 \end{pmatrix}
$$
Use primitive integer roots, choosing each $x_i\equiv1\bmod4$,
and put $e=x_4$, $E=e^2$, $h=\gcd(A,B)>0$. For $0\le i<4$ write
$$
 S_i=(x_i+x_{8-i})/2,\qquad D_i=(x_i-x_{8-i})/2,\qquad
 b_i=D_i/S_i .
$$
Thus $S_i^2+D_i^2=E$, $2S_iD_i=c_i$ and $1+b_i^2=(e/S_i)^2$.
All are nonzero and the $|b_i|$ are distinct since
$c_i/E=2b_i/(1+b_i^2)$ and the $|c_i|$ are distinct.
For the same reason $b_i b_j\ne\pm1$ for $i\ne j$.

Let $d$ be the dimension over $\mathbb F_2$ of the span of the
twelve square classes
$$
 [1\pm b_i b_j]\in\mathbb Q^\times/\mathbb Q^{\times2},
 \qquad 0\le i<j<4 . \tag{1}
$$
This is distinct from Gaussian phase rank.

## Theorem

For a proper square put $r=\operatorname{rank}J(\mathbb Q)$
on [the slope Jacobian](README.md). Then
$$
 r\ge350+2N_d,\qquad
 E\nmid AB(A-B)(A+B)\quad\Longrightarrow\quad r\ge356+2M_d
$$
with the following table.

| $d$ | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $N_d$ | 0 | 5 | 8 | 10 | 10 | 17 | 20 | 22 | 24 | 24 | 26 | 28 | 28 |
| $M_d$ | 0 | 5 | 8 | 10 | 10 | 18 | 22 | 25 | 27 | 27 | 30 | 32 | 32 |

The two displayed bounds here increase by two whenever all eight
noncentral octic ranks are obtained locally. The separate
[bound of 384](all-heights.md) rules out the low-rank alternative
below. Take the maximum of the bounds because the counts overlap.

* If any prime $p\equiv5\bmod8$ divides $e$, both $N_d,M_d$ in
  the inequalities can be replaced by their maxima with 8. This
  gives **366**, or **372** under the extra nondivisibility.
* A square with **$r<360$** would give $d=0$. Thus the four
  positive rationals $|b_i|$ form a **strong Diophantine quadruple**,
  meaning all products, including self-products, plus one are
  squares. In fact **every choice of signs** gives such a quadruple
  over $\mathbb Q$. This is a more restrictive condition than a
  single strong quadruple. See [Dujella and Petričević on strong
  triples][DP] for the definitions and
  the two-element condition involving both signs. The threshold
  is **366** under the extra nondivisibility.
* For $d=0$ all six numbers $|c_i c_j|/h^2$ for $i<j$ must be
  congruent numbers. This gives a criterion using the slope alone.
  If **one** is noncongruent, then $r\ge360$, or $r\ge366$ under
  the extra nondivisibility. This applies in particular if two
  reduced absolute offsets have the same square class.

## 1. Halves on a common formal disk

Consider any four-cell subset $I$ and its reflection $I'=8-I$
with $I'\ne I$. Use the monic quartic of branch labels from $I$
and the two points above $X=-E,E$, respectively. Their ordinates
are the products of the four chosen roots for $I,I'$. Denote the
two points by $Q,Q'$ and the positive infinity by $R$.

Use [the cubic transformation](near-progression.md#1-a-local-condition-on-a-rank-one-quartet)
with ordered labels $\alpha,\beta,\gamma,\delta$, differences
$p=\beta-\alpha,q=\gamma-\alpha,r_0=\delta-\alpha$ and
$U=q(r_0-p)$, $V=p(r_0-q)$. For either of the two points write
$a,b,c,f$ for the four signed roots, in corresponding order.
Their squares are the four $X-\lambda$ up to one common sign.
Set
$$
 w_0=af+bc,\qquad w_1=ab+cf,\qquad w_2=ac+bf .
$$
On $W:y^2=x(x+U)(x+V)$ the chord formula
[(2) of the center calculation](center-quartets.md#2-three-sign-comparisons-at-a-fully-shared-axis)
gives $x(Q-R)=w_0^2$ and the other two translates are $w_1^2,w_2^2$.
Here and below the same formula holds for $Q'$.

Define a half $H$ up to sign by
$$
 x(H)=(w_0+w_1)(w_0+w_2),\qquad
 y(H)=(w_0+w_1)(w_0+w_2)(w_1+w_2).
$$
The two translates of $x(H)$ have the analogous products with
index 1 or 2 in place of 0, by $U=w_1^2-w_0^2$ and $V=w_2^2-w_0^2$.
Thus $H$ lies on $W$ and $x(2H)=w_0^2$ by duplication, so
$2H=\pm(Q-R)$. Each $w_i+w_j$ is a product of two pair sums
of roots, using each root once. For example
$w_0+w_1=(a+c)(b+f)$. Each pair sum has 2-valuation one, so
$v_2(x(H))=4$ and $v_2(y(H))=6$.

After dividing the cubic coordinates by $h^2,h^3$ its coefficients
are integral and the formal parameter of either half has valuation
$k-2\ge1$ with $k=v_2(h)\ge3$. The formal logarithm is injective
and valuation-preserving even at valuation one in this model.
Indeed negation acts by $\xi\mapsto-\xi$ on the parameter
$\xi=-x/y$, so the invariant differential is an even integral
series times $d\xi$. Its formal integral has only odd powers with
odd denominators and leading term $\xi$. This proves the assertion.

If $W(\mathbb Q)$ has rank one, the two halves therefore generate
a torsion-free cyclic group and both are **odd multiples** of its
generator by the equal valuations. In particular corresponding
abscissa products $x(H),x(H)+U,x(H)+V$ have the same respective
square classes for the two copies. Indeed each is the usual
two-descent homomorphism at a rational branch point, as follows
from the chord formula after translating that branch to zero.
None of the displayed factors vanishes.

## 2. A square class on every edge

Write $i^*=8-i$. Give each pair of distinct indices the class
$$
 \delta_{ij}=[(x_i+x_j)(x_{i^*}+x_{j^*})].
$$
For $I=\{i,j,k,l\}$ consider the three matchings into two pairs.
The conclusion of §1 is precisely that in rank one
$$
 \delta_{ij}\delta_{kl}
 =\delta_{ik}\delta_{jl}
 =\delta_{il}\delta_{jk}. \tag{2}
$$
Each product of two different matchings is the class ratio
for one of the three translated abscissas. Multiplying each
edge by a separate factor for each endpoint does not change (2).

Normalize by multiplying edge $ij$ by
$\delta_{i4}\delta_{j4}$, interpreting $\delta_{44}=1$.
Edges incident with the center or joining opposite indices now
have trivial class. Extend $b_{i^*}=-b_i$ for noncentral indices.
The other normalized edges are exactly
$$
 \delta_{ij}\delta_{i4}\delta_{j4}=[1-b_i b_j]. \tag{3}
$$
Indeed, put $r_i=D_i/(e+S_i)$, so that
$S_i/e=(1-r_i^2)/(1+r_i^2)$ and $D_i/e=2r_i/(1+r_i^2)$,
with $D_{i^*}=-D_i$ and $S_{i^*}=S_i$. Substitute these expressions.
The product of the three defining edge products divided by
$1-b_i b_j$ is the square of
$$
 \frac{8e^3(1-r_i^2)(1-r_j^2)(1+r_i r_j)}
      {(1+r_i^2)^2(1+r_j^2)^2} .
$$
No denominator or pair sum vanishes by distinctness. This proves
(3), giving the twelve classes in (1).

## 3. Counting forced ranks

Take the 32 reflected pairs of noncentrally symmetric quartets
having both coordinate widths two. There are exactly two copies
per such shape, since it is impossible to translate either set
nontrivially in the grid, and the only four-point subset admitting
a shrink by two is the four corners, which are centrally symmetric.
Each failure of (2) forces two extra ranks, one for each copy.

Use the 12-dimensional binary vector space $V$ freely generated
by the symbols in (1). Each shape gives two vectors $a,b$ by
taking the differences of the first matching with the second
and third in (2), using (3). For (2) to hold both must be in
the kernel of $V\to\mathbb Q^\times/\mathbb Q^{\times2}$, a
space of dimension $12-d$.

The table is an exact finite calculation, given in
[quartet_classes.py](quartet_classes.py). For $M_d$ use all
32 shapes. For $N_d$ omit
$$
 0238,\quad0256,\quad0168,\quad0267
$$
and their reflected copies. These are precisely the width-$(2,2)$
shapes that may have been counted in
[§2 of the center calculation](center-quartets.md#2-three-sign-comparisons-at-a-fully-shared-axis).
All other shapes there and in the edge and box arguments are
disjoint from the 32 families.

Here is the complete counting rule. Start with the zero space,
and for each generated space $U$ include every extension
$U+\langle a,b\rangle$ by one shape. Store reduced bases to
avoid duplicates. For each dimension bound $12-d$ maximize
the number of shapes with both vectors in one generated space
of at most that dimension. Subtract this maximum from the
number of shapes. This is exact for an arbitrary kernel, since
the span of the pairs it covers has no greater dimension and
covers exactly the same pairs. The computation uses only bit
operations and finite sets.

The [combined proof](README.md) has 350 ranks before the
near-progression step, including the ten from
[the shared-axis refinement](shared-axes.md).
Thus the 28-shape calculation gives $350+2N_d$ without
overlap. Under the extra nondivisibility that proof gives 356
using just the shears and the two T shapes for the center.
All 32 reflected pairs are then available, giving $356+2M_d$.
The two extra octic ranks, when available, are disjoint in
either case.

## 4. A prime of the center and the alternative at $d=0$

At an odd prime dividing $e$, at least three of the $c_i$ are
units by primitivity and the four forms $A,B,A\pm B$. For these
indices both $S_i,D_i$ are units and $b_i^2\equiv-1\bmod p$.
Choose between $i$ and $i^*$ in each of the three pairs to make
the three $b_i$ equal modulo $p$. Their three normalized edges
then have $1-b_i b_j\equiv2\bmod p$. If $p\equiv5\bmod8$ the
quadratic character is negative on all three edges. Applying
to (1) the linear functional given by the quadratic character
of the leading $p$-adic unit therefore gives a bit mask
containing these three edges. The local part of
[the count](quartet_classes.py) takes every triple of the four
pairs, both signs independently, and all 12-bit masks containing
its three edges. At least eight shapes fail (2), in both the
28- and the 32-shape lists. This proves the claimed improvement.

Finally if $d=0$, (1) and $1+b_i^2=(e/S_i)^2$ give the strong
quadruples immediately. Also $1-b_i b_j,1,1+b_i b_j$ are
three distinct rational squares in arithmetic progression.
Their difference in absolute value is
$$
 |b_i b_j|=\frac{|c_i c_j|}{h^2}
                   \left(\frac{h}{2S_i S_j}\right)^2 .
$$
Thus $|c_i c_j|/h^2$ is the area of a rational right triangle.
Indeed three squares $x^2,y^2,z^2$ in increasing arithmetic
progression give legs $z+x,z-x$ and hypotenuse $2y$, and the
area can be rescaled by a rational square. A square area is
impossible by [Fermat's right-triangle theorem][F].

These restrictions are necessary only in the low-rank alternative.
The calculation does not assert that a kernel attaining a
combinatorial minimum occurs on an actual square.

[DP]: https://dujella.github.io/pdf/strong3.pdf
[F]: https://kconrad.math.uconn.edu/blurbs/ugradnumthy/congnumber.pdf#page=3
