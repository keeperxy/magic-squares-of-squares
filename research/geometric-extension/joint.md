# The eight progressions and their height pairings

**2026-12-31. AI-generated proposed proofs, unrefereed.**
This combines the [CM surface model](../surface-differentials/README.md)
with a function-field obstruction at the two zero-step fibers.
The results use no bound on the ranks of the T quotients and no
bound on the prime support of the center. They give restrictions
on any putative sequence of unbounded height. They do not
establish finiteness for unrestricted grids.

Use primitive proper integer grids of squares
$X_{ij}^2=E+iA+jB$, with $E=e^2$, $A,B>0$ and $-1\le i,j\le1$.
Put $H=\log E$, $p=A/E$, $q=B/E$. On the fixed elliptic curve
$\mathcal E:y^2=x^3-x$ consider the eight points with abscissas
$$
 f_i=(1+ip)/q,\qquad g_j=(1+jq)/p,\qquad
 d_\pm=1/(p\pm q).
$$
These correspond to the three rows with step $B$, the three
columns with step $A$, and the diagonals with steps $A\pm B$.
The signs of their ordinates can be arbitrary. In particular
the points $R_i$ over $f_i$ are the images of the rational points
$$
 (E+iA,\ \prod_j X_{ij})\in
 \mathcal E_B(\mathbf Q),\qquad \mathcal E_B:y^2=x^3-B^2x
$$
under $(x,y)\mapsto(x/B,y/B^{3/2})$, and likewise for the
points $S_j$ over $g_j$ on $\mathcal E_A$. Use the Néron–Tate
pairing with $\widehat h$ equal to half the limiting abscissa
height. Let $G$ be the $8\times8$ pairing matrix, normalized
so each diagonal entry is the canonical height of that point. Let
$G_B,G_A$ denote the corresponding three-by-three principal
blocks. Write $\lambda_k$ for the $k$-th smallest eigenvalue.

**Theorem 1.** There is an absolute $c>0$ such that, outside
finitely many primitive proper grids,
$$
 \min(\lambda_2(G_A),\lambda_2(G_B))\ge cH,\qquad
 \max(\lambda_1(G_A),\lambda_1(G_B))\ge cH .                    \tag{1}
$$
In particular the three marked rational points on at least one
of the two congruent number curves are independent, and the
three on the other generate rank at least two. On the independent
side every integer combination with coefficient vector $m$ has
height at least $cH\|m\|^2$. Thus simultaneous dependence on the
two sides has only finitely many exceptions, without prescribing
a step class or a bound on either relation.

**Theorem 2.** For each $\epsilon>0$ there is a proper closed
subset of the parameter plane, a finite union of curves and
points, outside which
$$
 \boxed{\quad\left\|\frac{2G}{H}-I_8\right\|_{\rm F}
                      \le 1+\epsilon .\quad}                   \tag{2}
$$
Here the subscript denotes Frobenius norm, the square root of the
sum of squares of all entries. In particular outside a fixed
proper closed subset the eight points have rank at least seven.
If a Zariski-generic sequence has rank seven, any limiting
normalized matrix $2G/H$ is an orthogonal projection of rank
seven. The conclusion follows from the norm inequality because
a zero eigenvalue accounts for a full unit of squared distance
from the identity. A Zariski-generic sequence here means that
each proper closed subset contains only finitely many terms.

A useful scalar consequence of (2) replaces each diagonal entry
$2G_{kk}$ by the logarithmic Weil height of its displayed
abscissa, at cost $O(1)$ before normalization. For example
$h(f_0)=H-\log\gcd(E,B)$. The diagonal $d_\pm$ similarly
give $H-\log\gcd(E,A\pm B)$. The squared deviations of all
eight heights and the squared off-diagonal pairings share the
single bound in (2).

## 1. A simultaneous cover and the intersection form

Over the parameter plane with affine chart $E=1$ take the
cover given by square roots of the twelve distinct linear forms
$$
 p,\ q,\ p+q,\ p-q,\qquad
 1+ip+jq\quad ((i,j)\ne(0,0)).
$$
Their classes are independent by valuations at their own lines.
Take a smooth projective model $Y$ resolving the projection to
$\mathbf P^2$ and the eight maps $F_k:Y\to\mathcal E$ above.
We may resolve outside the open set where the parameters and
all displayed linear forms are finite and nonzero.
The degree of the projection $\pi$ is $2^{12}=4096$.
For the grid roots in this chart write $x_{ij}^2=1+ip+jq$
and take $x_{00}=1$. If $C_i=\prod_j x_{ij}$, then the
ordinate of $R_i$ is $C_i/q^{3/2}$. The column formulas are
the transposes. The diagonal ordinates are
$x_{-1,\mp1}x_{1,\pm1}/(p\pm q)^{3/2}$. This gives the two
additional diagonal maps on the enlarged cover.

For $\omega=dx/(2y)$, each pullback $F_k^*\omega$ is a
rational differential in $p,q$ times one sign character.
For the rows these forms are
$$
 \frac{iq\,dp-(1+ip)\,dq}{2\sqrt q\, C_i},
$$
with the transposed expressions for columns. For a diagonal
the form is $-d(p\pm q)/(2\sqrt{p\pm q}\,x_{-1,\mp1}x_{1,\pm1})$.
The 28 pairwise wedge products have distinct characters.
Here are the details.

* The three row pairs have characters given by the union of two
  rows, omitting the central cell. The three column pairs have
  the analogous column characters. These six masks are distinct.
* A mixed row and column pair has the factors $\sqrt p,\sqrt q$
  and the four cells in their union other than the intersection,
  again omitting the central cell. The original four-cell mask
  is recovered from its size after omission. Its unique row
  and column of size two recover the pair.
* Pairs involving a diagonal have the corresponding new square
  roots of $p\pm q$, which distinguish them from the earlier
  pairs. With a given diagonal, the factors $\sqrt p,\sqrt q$
  distinguish columns from rows and the different cell products
  distinguish the three choices in each group.

Every pair of abscissas gives a birational map from
$\mathbf P^2$ to $\mathbf P^1\times\mathbf P^1$. Indeed they
are linear pencils with distinct centers, so their general
fibers are two lines meeting in one point. Hence every wedge
is nonzero and every pair map $(F_i,F_j)$ has degree
$4096/4=1024$. The wedge products are mutually orthogonal
for integration of a form against the conjugate of a second
one. A deck transformation changing the sign of their product
preserves that integral. One can integrate over the common
étale open set since the omitted divisors have measure zero.

Put $L=\pi^*\mathcal O(1)/2$. For a real symmetric $8\times8$
matrix $M$ use the linear divisor class $D_M$ defined by
$$
 D_{uu^\mathsf T}=\left(\sum_k [u_k] F_k\right)^*(O)
                       \quad (u\in\mathbf Z^8)
$$
and polarization, in numerical equivalence. This identity
follows by pulling back the translation-invariant area form of
total mass one on $\mathcal E$, which represents the class of
$(O)$. For rational $M$ take the corresponding rational
combination of the individual classes and those of pair sums,
so the same polarization gives the associated height up to
$O_M(1)$.

With $b_0=1024$, the intersection formulas are
$$
\begin{aligned}
 L^2&=b_0,\qquad L\cdot D_M=b_0\operatorname{tr}M,\\
 D_M\cdot D_N&=b_0\big(\operatorname{tr}M\operatorname{tr}N
                                      -\operatorname{tr}(MN)\big).
\end{aligned}                                                     \tag{3}
$$
For the second equality intersect with the pullback of a
general line. Each abscissa pencil restricts to degree one
on the line, and $x:\mathcal E\to\mathbf P^1$ has degree two.
The cross terms vanish by the distinct individual characters,
or by the deck action on the divisor classes. For the last
equality take $M=uu^\mathsf T,N=vv^\mathsf T$ first.
Orthogonality of the 28 wedges and their equal pair degrees
give $b_0\sum_{i<j}(u_iv_j-u_jv_i)^2$. Bilinearity proves
the formula.

## 2. From intersections to heights

Write $J_M=D_M-(\operatorname{tr}M)L$. By (3),
$J_M\cdot L=0$ and $J_M^2=-b_0\|M\|_{\rm F}^2$.
For any rational symmetric $M$ with $\|M\|_{\rm F}<1$,
the rational divisor $L+J_M$ has positive square and positive
intersection with the nef divisor $L$. Hence some multiple
is linearly equivalent to an effective divisor. Indeed for
large divisible $n$ the leading term of
[the surface Riemann–Roch formula](https://ocw.mit.edu/courses/18-726-algebraic-geometry-spring-2009/04b88b86e6364cac8c3f9d20d984dbc6_MIT18_726s09_lec26_higher_riemann_roch.pdf#page=2)
for $n(L+J_M)$ is positive quadratic, while
$K_Y-n(L+J_M)$ has negative intersection with $L$ and
therefore no section.

The [Weil height machine](https://swc-math.github.io/aws/2024/2024SilvermanNotes.pdf#page=16)
gives a lower bound off the support of that effective divisor.
The height of $L$ is $H/2+O(1)$ by primitivity and $0<A,B<E$.
Canonical height on the fixed elliptic curve differs from the
height of $(O)$ by $O(1)$. Thus off the projected divisor,
$$
 1+\operatorname{tr}\left(M(2G/H-I_8)\right)\ge -O_M(1/H).
$$
The same calculation holds for every lift of a grid, and sign
changes conjugate $G$ by a diagonal sign matrix.
Taking a finite set of rational matrices in the open unit ball
whose convex hull contains the ball of radius
$1/(1+\epsilon/2)$ yields (2) after excluding the finitely many
grids of bounded $H$. This proves Theorem 2.

## 3. The exceptional curves for the two triples

Suppose (1) fails along grids of unbounded $H$, with its
left-hand side divided by $H$ tending to zero in one of the
two inequalities. The matrices $2G/H$ are bounded since each
abscissa has logarithmic height at most $H+\log2$ and the
pairing is positive semidefinite. Pass to a convergent
subsequence. Its limit has kernel of dimension at least two.
Indeed either one triple block has nullity at least two or
each block has positive nullity, and a vector of zero quadratic
form in a positive semidefinite matrix is in its kernel.
Thus the limiting distance to $I_8$ is at least $\sqrt2$.
By (2) with $\epsilon=1/4$ we can restrict to one fixed
irreducible curve on $Y$ with nonconstant projection.

Normalize this curve and let $a>0$ be the degree of
$\pi^*\mathcal O(1)$ on it. The limiting quadratic form
on any integer vector $m$ is
$$
 \lim\frac{2\widehat h(\sum_k [m_k]F_k)}H
   =\frac{2}{a}\deg\left(\sum_k[m_k]F_k\right) .              \tag{4}
$$
A constant map has degree zero here. This follows from the
ratio of heights on a fixed curve, or by applying positivity
to rational divisor differences of either sign after adding
any positive rational multiple of an ample divisor of the
same degree scale. Thus the limit is a rational matrix,
by polarization. Every nullspace in question has a basis
over $\mathbf Q$ and gives constant integer combinations
of the corresponding points.

Two independent constant combinations on one triple would
place its image in a translate of an elliptic curve in
$\mathcal E^3$. The image is nonconstant because the abscissas
recover $p,q$. Its inverse image under coordinatewise doubling
is a union of elliptic translates. Take a component through
a lift of a proper grid. All three doubled points have finite
abscissas, so none of their halves is in $\mathcal E[2]$.
On the dense open of this component where all three doubled
abscissas are finite, they satisfy the progression equation.
It is therefore an elliptic translate contained in $W$ and
meeting $W^\circ=W\cap(\mathcal E\setminus\mathcal E[2])^3$
of the [CM model](../surface-differentials/README.md).
Theorem A there puts every such translate over degenerate
parameters. This excludes the first type of failure.

In the remaining case there is one constant combination on
each triple. Both constants belong to $\mathcal E[2]$.
For example, for the rows the specializing points have
ordinates in $\sqrt q\,\mathbf Q$ and rational abscissas,
where $q$ is evaluated at the grid. Addition and multiplication
preserve this property, either by the twist isomorphism or
by simultaneous negation under the quadratic conjugation.
If the constant is not two-torsion, its nonzero ordinate fixes
the square class of $q$ at every grid in the sequence.
This contradicts [Corollary B of the CM model](../surface-differentials/README.md#4-proofs-of-the-corollaries),
which uses Faltings on the fixed twist and its elliptic
translates. Likewise on the column side. The same corollary
excludes constant $p$ or $q$.

The [zero-step argument](zeros.md) proves that no such pair
of torsion combinations can persist on a curve through a
proper rational grid. This excludes the second type of failure
and proves Theorem 1.
