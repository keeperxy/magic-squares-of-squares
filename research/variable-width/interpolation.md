# Making an integral Laurent expression vanish by interpolation at 2

**Proposed lemma and exact calculation, 2026-12-27.** AI-generated
and unrefereed. This step is used by 68 witnesses in the
[variable-width proof](README.md). It works in any number of formal
variables as long as the indicated minor is odd.

## 1. Statement

Let $U_1,\ldots,U_s$ be rational phases of modulus one, with odd
denominators, imaginary parts in $8\mathbb Z_2$ and real parts in
$1+32\mathbb Z_2$. Let $W_j=U^{m_j}$ for four integer columns $m_j$,
and suppose $F=(1,1,-1,0)$ and $G=(1,-1,0,-1)$ annihilate
$(s_j\Im W_j)_j$ for fixed signs $s_j$. Put
$$
 A=\begin{pmatrix}
 \sum_j F_j s_j m_j^{\mathsf T}\\
 \sum_j G_j s_j m_j^{\mathsf T}
 \end{pmatrix}.
$$
Suppose two columns of $A$ give an odd determinant. Call their
variables the pivots. For an integer $h\ge2$ set $D=\lfloor(h-2)/2\rfloor$.

Use coordinates $t_i\in\mathbb Z_2$ given by
$$
 U_i=\phi(t_i)=\frac{1+4it_i}{1-4it_i},
 \qquad t_i=\frac{\Im U_i}{4(1+\Re U_i)}.
$$
Here $i$ inside $\phi$ denotes the imaginary unit. The inverse formula
is integral at 2 by the hypotheses. For each nonnegative integer
tuple of the $s-2$ free coordinates with sum at most $D$, solve the
two equations, divided by eight, for the pivot coordinates modulo
$2^h$. There is exactly one lift.

**Lemma.** Let $J$ be an integer linear combination of imaginary
parts or centered real parts $\Re U^v-1$ of Laurent monomials. If
$J$ vanishes modulo $2^h$ at all the indicated lifts, it vanishes
modulo $2^h$ on **every** solution. In particular if a separate
argument gives $J\in\mathbb Z$ and $|J|<2^h$, then $J=0$.

For example, the first case using this test with $h=42$ has two
free coordinates. A triangle of just 231 points certifies the
congruence, including for solutions whose two powers of a common
generator have arbitrarily large exponents.

## 2. Integrality and degree of the implicit series

Use power series in the coordinates $t_i$. For either sign we have
$$
 \phi(t)^{\pm1}=1+2\sum_{d\ge1}(\pm4it)^d.
$$
Consequently every coefficient of total degree $d>0$ in any Laurent
monomial has real and imaginary parts divisible by $2^{2d+1}$.
Indeed each nonconstant product has at least one factor 2 besides
the $4^d$. Thus the two sine equations divided by eight have linear
term $At$ and higher terms $R(t)$ of degree $d$ divisible
coefficientwise by $4^{d-1}$. These series converge uniformly on
integral arguments.

Write $x$ for the free coordinates and $y$ for the two pivots.
The equation has the form $By+Cx+R(x,y)=0$, with $B$ invertible
over $\mathbb Z_2$. For fixed $x$, the map
$$
             y\longmapsto -B^{-1}(Cx+R(x,y))
$$
is a strict contraction, since all nonlinear coefficients are
divisible by four. This proves existence and uniqueness modulo every
power of two, starting at zero. It also constructs the formal solution
$y(x)$ with zero constant term. At each iteration the degree-$d$
coefficients of $y(x)$ are divisible by $4^{d-1}$ for $d>0$.
In a product of $j$ positive-degree pieces of total degree $d$,
the substituted pieces contribute $4^{d-j}$, and the original
coefficient contributes $4^{j-1}$. Each fixed degree stabilizes
since the nonlinear terms use at least two positive-degree pieces.
The resulting series converges and solves the original equations.

The same substitution into $J$ gives coefficients of degree $d>0$
divisible by $2^{2d+1}$. Indeed a term of degree $j$ originally
has the factor $2^{2j+1}$ before the substitution. Thus $J$ agrees
modulo $2^h$ with a polynomial in the free coordinates of total
degree at most $D$. This argument imposes no extra restriction on
the formal variables. The interpolation covers the actual phases even
when they lie outside the finite grid or share prime support.

## 3. From finitely many values to every point

In the multivariate Newton expansion of that polynomial, the
coefficient of $\prod_i\binom{x_i}{a_i}$ is the iterated forward
difference with orders $a_i$, evaluated at the origin. It uses
only evaluations with $0\le x_i\le a_i$ and integer multipliers.
All terms have $\sum a_i\le D$. Hence all Newton coefficients
are multiples of $2^h$ if the simplex evaluations are. The binomial
polynomials are integral-valued on $\mathbb Z_2$ by continuity
from nonnegative integers. This proves the lemma.

[The verifier](interpolation.py) uses the explicit fraction $\phi$
with odd denominator. It evaluates the equations modulo $2^{h+3}$
before dividing by eight. It then applies the inverse linear
minor to the residual until both divided equations vanish modulo
$2^h$. Finally it evaluates the full Laurent witness at the lifted
point modulo $2^h$. There are no power series truncations in this
computation.

## 4. Finding the witnesses

For a fixed interval first find integral Laurent expressions by the
pole conditions in the [main proof](README.md#2-certifying-integrality-on-an-open-interval).
Let $R$ be a matrix of their coefficient rows and $H$ a matrix
of integer representatives for the values of the individual terms
on the lifted simplex modulo $2^h$. The following lattice makes the extra divisibility inexpensive to impose.
Form a column basis $K$ in Hermite normal form for
$$
              [\,R H^{\mathsf T}\mid 2^h I\,].
$$
The rows of $2^h K^{-1}$ are integral, since $2^h I$ lies in the
column lattice. The rows of $2^h K^{-1}R$ therefore give integral
combinations whose evaluations are all divisible by $2^h$.
Conversely a coefficient row $c$ with $cRH^{\mathsf T}=0\bmod2^h$
has $cK=0\bmod2^h$, giving precisely this lattice of combinations.

Reducing the rows by LLL often gives a height below $2^h$ together
with useful residues at a split prime in the first group. The raw
coefficients can be very large. Only the exact pole, residue, height
and interpolation checks enter the proof.
