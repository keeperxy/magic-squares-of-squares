# An effective bound for the isolated grids

Assume the five points of the [main note](README.md) satisfy
two independent integer relations $v,w\in\mathbf Z^5$ with
coefficients of magnitude at most $10^9$.
The [function-field proof](family.md) excludes a curve of such
solutions. This note converts that exclusion to a height bound
using only determinants in two parameters.

**Proposition.** Under these assumptions $\log E<10^{55}$.

## 1. A polynomial for each relation

Write $q=B/E,\rho=B/A$. Translate both $S$ points by $T$,
which is harmless upon doubling each relation.
In the order $P_+,P_-,S_++T,S_-+T,R$ the abscissas are
$$
 q,\quad -q,\quad q/(1+q),\quad -q/(1-q),\quad 0 .
$$
They are distinct for $0<q<1$. All ordinates are nonzero by
the strict grid inequalities. Put $Q=1-q^2$ and rescale the
abscissas by $Q$ and the ordinates by $Q^{3/2}$ to get
$$
 Y^2=f(X)=(X-Q)(X^2-\rho^2 Q^2).
$$
The five new abscissas $X_i$ are integral polynomials of degree
at most three with coefficient one-norm at most two.

For $j=0,\ldots,16$ take the nonzero vector $c=2(v+jw)$.
Let $m_i=|c_i|$ and $N=\sum m_i$, so $N$ is even and
$2\le N\le 170\cdot10^9$. Absorb signs by negating ordinates.
On the cubic use the $N$ functions
$$
 1,X,\ldots,X^{N/2},\qquad Y,XY,\ldots,X^{N/2-2}Y ,
$$
omitting the second list when $N=2$. These form a basis of
$L(NO)$ by their distinct pole orders at infinity and
Riemann–Roch. Apply the derivation
$$
 \mathcal D=2Y\partial_X+f'(X)\partial_Y
$$
to each function. For each point take the rows of derivatives
of orders $0,\ldots,m_i-1$, evaluated at that point, giving an
$N$-row square matrix.

Its determinant is zero precisely when the indicated sum of
points with multiplicities is $O$. Indeed $\mathcal D$ is a
nonvanishing tangent field on the affine smooth curve.
A kernel vector gives a nonzero function vanishing with the
prescribed multiplicities at the distinct points. The total
degree forces its divisor to be exactly the indicated effective
divisor minus $NO$. The equivalence follows from the
[principal divisor criterion for elliptic curves](https://www.pdmi.ras.ru/~lowdimma/BSD/Silverman-Arithmetic_of_EC.pdf#page=81).

Take the product of the determinants for all 32 choices of
ordinate signs, including that of $R$, then replace each
$Y_i^2$ by $f(X_i)$. Sign invariance gives an integer polynomial
$F_j(q,\rho)$ vanishing at the given grid.
Using the product permits different sign choices for different
$j$. The number of relations in this pencil accounts for that.

## 2. Sizes and removal of common factors

Let $D_0=2\cdot10^{26}$. Each $F_j$ has total degree at most
$D_0$ and coefficient one-norm at most $\exp(D_0)$.
Here are explicit estimates. In $X,Y,q,\rho$ the polynomial
$f$ has degree at most eight and norm at most 15.
Before substituting $X_i$, the matrix entries have degree at
most $7N$ because a derivative increases degree by at most six.
One application increases the norm by a factor at most $400N$
by the degree bound and $\|f'\|_1\le45$.
Substitution of $X_i$ gives degree at most $21N$ and norm
at most $(10^6N)^N$. Thus before substituting the squares of
the ordinates the product has degree at most $672N^2$ and
norm at most
$$
 (N!)^{32}(10^6N)^{32N^2}.
$$
Each substituted $f(X_i)$ has degree at most nine and norm at
most 32. The resulting degree is at most $3360N^2$ and the
norm gains a factor at most $32^{336N^2}$. These suffice for
the claimed bounds.

There is no irreducible curve through the grid on which every
$F_j$ vanishes. Indeed the generic parameters of such a curve
still give a nonsingular cubic with finite distinct abscissas
and nonzero ordinates. Adjoin the ordinates to its function
field. For each of the 17 relations there must be a sign
choice making the relation hold, by the determinant criterion.
Up to simultaneous negation there are only 16 choices.
Two different $j$ therefore give two independent relations on
the same five points, even after undoing the torsion translation.
The [function-field argument](family.md) excludes this since
any constant $q$ or $q/\rho$ must take its value at the grid.
In particular the $F_j$ are not all identically zero.

Discard zero polynomials and divide by the common gcd in
$\mathbf Z[q,\rho]$. That gcd cannot vanish at the grid by
the preceding paragraph. The quotients $G_j$ still vanish
there and have no common curve, also over $\mathbf C$.
Indeed a common irreducible factor over an algebraic closure
would give a common rational factor by taking conjugates,
and extension of algebraically closed fields preserves
irreducibility.

For completeness the quotients have norm at most $\exp(5D_0)$.
For a nonzero polynomial $F$ let $m(F)$ be the mean of
$\log|F|$ on the product of unit circles. In one variable it is
the log of the absolute leading coefficient plus
$\sum_\alpha\log\max(1,|\alpha|)$ over roots, by averaging the
linear factors. Thus each coefficient of a degree-$d$ polynomial
has log absolute value at most $m(F)+d\log2$.
Applying this estimate in each variable gives the bound
$m(F)+(d_1+d_2)\log2$ for any nonzero coefficient in two
variables, with $d_i$ the separate degrees.
These means are finite by the same one-variable formula
and induction on the leading coefficient in the remaining
variable. The formula also gives $m(F)\ge0$ for any nonzero
integer polynomial by retaining the leading coefficient at
each step. By additivity and $m(F_j)\le\log\|F_j\|_1$ we
obtain $m(G_j)\le D_0$. Counting at most $(D_0+1)^2$
coefficients proves the norm estimate.

## 3. Two resultants

Choose one nonzero quotient $G$. It is nonconstant since it
vanishes at the grid. Some integer linear combination $J$ of
the quotients, of norm at most $\exp(6D_0)$, is coprime to $G$.
Indeed try $\sum_j k^j G_j$ for $0\le k\le17D_0$ with omitted
terms set to zero. Each irreducible factor of $G$ excludes at
most 16 values since the combination modulo that factor is a
nonzero polynomial in $k$. There are at most $D_0$ factors.

Eliminating $\rho$ from $G,J$ gives a nonzero polynomial in
$q$ vanishing at the grid. If only one input depends on $\rho$
the resultant is a power of the other, and if neither did
they could not be coprime at a common root. The Sylvester
determinant has size at most $2D_0$, hence log norm at most
$$
 \log((2D_0)!)+12D_0^2<20D_0^2 .
$$
The same holds with the two variables exchanged. By the rational
root theorem the reduced denominators and absolute numerators of
$q,\rho$ are each bounded by $\exp(20D_0^2)$, removing powers
of the variable first. The number $E$ is the least common
denominator of $q=B/E$ and $q/\rho=A/E$ by primitivity, hence
is at most the reduced denominator of $q$ times the absolute
reduced numerator of $\rho$. We conclude
$$
 H=\log E\le40D_0^2<10^{55}.
$$
