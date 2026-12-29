# Paired weights when the light weight is small

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [paired setting](README.md) with $0<M<N$ coprime,
$N>2$, both exceptional heavy columns present and arbitrary
full groups. Use the [sixteen leading roots](heavy.md#3-leading-roots-and-their-conjugacy-classes)
and [logarithmic shares](balance.md). For a conjugacy class
$\mathcal C$ of these roots put
$$
 \rho=\#\mathcal C/16,\qquad
 w_{\mathcal C}=
 \frac{1}{\log L}\sum_{p\ \mathrm{selecting}\ \mathcal C}
                      v_p(L)\log p .
$$
Here $L=\beta\bar\beta$ is the norm of the nonfull part in the
[Gaussian normalization](factors.md). The class has size at most
four by the table in the leading-root calculation.

**Theorem.** For every rational $\epsilon>0$ the set of primitive
solutions with
$$
             M/N\le1/2,\qquad w_{\mathcal C}\le\rho-\epsilon
                                                               \tag{1}
$$
for some class is effectively finite. This includes every solution
in this range with even one missing class, by $\epsilon=1/16$. There is no upper bound
assumed on the number of primes in any direction.

The [earlier balance argument](balance.md) treats closed intervals
away from the ends. Here the small parameter is the heavy pair
product up to a square. We fix its value while computing the Taylor
coefficients of the other coordinates. At each end there are sixteen
marked points in the remaining variable. The two heavy exceptions
give different orbits, so we use the
[projection argument](../hadamard-intermediate/split-mass.md#3-complementary-levels-after-projection)
to count the orders at the two ends together. No transitivity on
the sixteen points is required.

## 1. A fixed curve and its two fibers

Write
$$
 t=\bar\beta/\beta,\quad y=t^M,\quad u=t^{N-M},\quad
 h=(N-M)/M,\quad G=M\log L.
$$
The absolute logarithmic heights of $y,u$ are $G/2,hG/2$.
For (1) we may assume both $h$ and $G$ larger than any fixed
effective constants. Indeed the [balance inequality](balance.md)
bounds $G$ in terms of $h,\epsilon$ in this half of the interval.
For bounded $G$ see §5 below. Thus any fixed finite list of
exceptional values of $y$ given by nonzero polynomials can be
discarded by increasing the lower bound on $G$.

Use indeterminates $Y,U$ with $X=UY$, later specializing them
to $y,u$. Retain $T$ from the
[quartic equation](quartic.md#1-keeping-the-scale), and put
$$
 \begin{pmatrix}P_0&Q_0\\ P_1&Q_1\end{pmatrix}
  =\begin{pmatrix}1&Y^2\\Y^2&1\end{pmatrix}T,\qquad
 a_j=P_j-X^2Q_j,\qquad b_j=Q_j-X^2P_j .
$$
The actual solution gives the [two square roots](heavy.md)
$\zeta,\gamma$ in $\mathbf Q(i)$, both of modulus one, with
$$
 \begin{aligned}
 w&=\zeta^4,\qquad
 (a_0w+b_0)(a_1w+b_1)=U^2(1-Y^4)^2w,\\
 \gamma^2&=-\frac{a_1+b_1/w}{1-Y^4}
           =-\frac{U^2(1-Y^4)}{a_0w+b_0}.
 \end{aligned}                                                \tag{2}
$$
We use $w$ here only for the function in (2), reserving
$w_{\mathcal C}$ for the share.

Over $k=\overline{\mathbf Q(i)(Y)}$ these equations define
a geometrically integral curve of degree 16 over $k(U)$.
Here are the details.

* In the [discriminant formula](quartic.md#2-irreducibility)
  the second cosine is fixed and transcendental. The quadratic
  in the first cosine has two distinct roots different from
  $\pm1$. The map $U\mapsto\pm(X^2+X^{-2})/2$ is unramified
  there. Thus the discriminant has a simple zero away from zero
  and infinity, and $w$ has degree two.
* The four quadratic polynomials $a_0,b_0,a_1,b_1$ in $U$ have
  simple nonzero roots, all disjoint. Indeed $P_j,Q_j$ are
  nonzero and $P_j\ne\pm Q_j$ by independence of the columns
  of $T$. Comparing different rows uses $\det T\ne0$ and
  $P_0P_1-Q_0Q_1\ne0$, whose constant term
  $T_{00}T_{10}-T_{01}T_{11}$ is nonzero in all three
  [placements](quartic.md#1-keeping-the-scale).
  Therefore the norm $b_0b_1/(a_0a_1)$ of $w$ is nonsquare.
  Adjoining $\zeta$ gives degree four over $k(U,w)$ by Kummer
  theory.
* The [other two norms](heavy.md#2-independence-of-the-new-root)
  are $U^2a_1/b_0$ and $U^2b_1/a_0$. Both are nonsquares by
  the same disjointness. Thus $\gamma^2$ represents neither 1
  nor $w$ modulo squares in $k(U,w)$. The cyclic extension by
  $\zeta$ has only one quadratic subfield, so adjoining $\gamma$
  doubles the degree again.

On the smooth projective model there are sixteen points over
$U=0$. Their coordinates in regular frames are
$$
 \begin{array}{c|c|c}
 j&\zeta^4&\text{second coordinate}\\ \hline
 0&-Q_0/P_0 & \gamma^2=\det(T)/Q_0\\
 1&-Q_1/P_1 & (U/\gamma)^2=\det(T)/P_1 .
 \end{array}                                                   \tag{3}
$$
These follow by substitution into (2). The simple roots for $w$
and the two root extractions give power series in $U$ at each
point. The sixteen points over infinity are given by (3) after
replacing $U,Y,\zeta,\gamma$ by their reciprocals. Indeed (2)
is preserved by this simultaneous inversion, also directly from
the oriented phases. Thus both fibers are unramified.

Use the fixed splitting cover of the $Y$-line for (3) and its
reciprocal list. We mean the smooth curve of the splitting field
over algebraically closed constants, enlarging the number field
of definition of the cover and of all the indicated points as
necessary. All radicands in (3) have nonzero constant terms that
are units away from 2. At infinity their orders are zero for
the fourth powers and two for the squares. The reciprocal list
has the reversed behavior. Thus the cover is unramified at
zero and infinity. All leading roots are distinct within their
equations at odd primes, and the two values for the fourth powers
in the relevant list differ by a unit there. The expansions have
coefficients integral away from 2 by the binomial series. One
can take the constants to include $i$ and $2^{1/4}$.

At any branch $x$ of the splitting cover over $Y=0$, the leading
terms in (3) identify the sixteen points with the roots in
[the class table](heavy.md#3-leading-roots-and-their-conjugacy-classes).
For type 1 use the reciprocal of the second root in that table,
since (3) takes $U/\gamma$. Mark the $\#\mathcal C$ entries
belonging to $\mathcal C$. At a branch over infinity do this in
the reciprocal list, marking the complex conjugate class. This
labels the conjugate places correctly because all four actual
coordinates have modulus one. The labels can vary with $x$.
Both lists and these assignments are fixed before interpolation.

## 2. A basis with independent jets

Let $g$ be the genus of the curve (2) over $k$ and $D_\infty$
the fiber of $U=\infty$. Use a large fixed integer $B$. Take a
basis $\Phi$ over $\mathbf Q(i)(Y)$ of the rational functions
with poles bounded by $B D_\infty$. We can include the monomials
$1,U,\ldots,U^B$. Write
$$
                      n=16B+1-g .
$$
By Riemann–Roch this is the dimension. At zero take coefficients
in $U$, and at infinity take coefficients in $1/U$ after
multiplication by $U^{-B}$. At any of the 32 points, the column
of coefficients of index $j$ in this basis is called its jet
of index $j$. For any initial segments at the 32 points, the
combined jet columns are independent as long as their total
length is at most $16B-2g$. Indeed the divisor remaining after
subtracting those segments has degree at least $2g$, so its
Riemann–Roch dimension drops by the total length.

All columns needed here have bounded indices for fixed $B$ and
are rational functions on the splitting cover of §1. At any lift
of $Y=y$ their independence persists outside a fixed finite set
of $y$. For each of the finitely many lists, keep a nonvanishing
minor and exclude its zeros and poles and those of the necessary
denominators. We call the resulting constant columns at the lift
the **frozen jets**. No assertion about a uniform basis on singular
specializations is needed.

Here and below the choices are effective. For example one can
bound $g$ by the arithmetic genus of a plane model obtained by a
primitive element of the extension in §1. An upper bound for $g$
can replace $g$ in the jet length condition. The needed functions
can even be found by enumeration, retaining the monomials and at
most $16B+1$ functions. Check linear independence, the finitely
many minor conditions and integrality of each $\phi$ and
$U^{-B}\phi$ over $\mathbf Q(i)(Y)[U]$ and
$\mathbf Q(i)(Y)[U^{-1}]$, respectively, by minimal polynomials.
Riemann–Roch guarantees success. In this alternative use the
actual number of retained functions for $n$.

Multiply the entire basis by one fixed nonzero polynomial in $Y$
to make its entries integral over $\mathbf Z[i][Y,U]$. With a
fixed integer $c\ge0$, also arrange
$$
            Y^{-c}U^{-B}\Phi
       \text{ integral over }\mathbf Z[i][Y^{-1},U^{-1}].
                                                               \tag{4}
$$
In detail, clear the coefficients of the monic equations in
both frames by polynomial scalings in $Y$ and $1/Y$, respectively.
Replace the second scaling $p(1/Y)$ by $Y^{\deg p}p(1/Y)$ before
taking the product. A large enough $c$ absorbs the extra powers
at infinity. The monomial entries now have one common nonzero
factor at $y$. Include its zeros in the finite exceptional list.

This gives uniform local estimates. At the corner $Y=U=0$
the functions $\zeta$ and either $\gamma$ or $U/\gamma$ in (2)
have power series integral at odd primes on each indicated
branch. In fact (3) and the simple roots at $Y=0$ give these
series by implicit expansion. All denominators inverted in
forming the regular coordinates are units there. Each scaled
basis entry, as a rational function of these coordinates,
belongs to the fraction field of the two-variable series ring
over the local integers, after adjoining the leading constants.
It is integral over the ring by (4) and its zero-frame counterpart,
so belongs to the ring because the ring is regular and integrally
closed. The identical argument works at infinity in the second
frame of (4). In particular all these series converge and are
integral when both local parameters have positive order.

For clarity, evaluation of $\Phi$ at the solution is defined over
$\mathbf Q(i)$. At a prime of $\bar\beta$ the two values of $w$
remain distinct on reduction, so the derivative in $w$ in (2)
does not vanish. The two actual roots are nonzero. Thus the
actual point is smooth on this affine chart, and an integral
function there is regular in its normal local ring. Equivalently
one can use the convergent expansions just described. A rational
presentation with a removable denominator takes the same value
by regularity. At every place away from $L$ these values are
integral by the first monic equations. At the complex place their
sizes are bounded by a fixed constant by those equations and
$|u|=|y|=1$.

## 3. Complementary levels for a deficient class

Fix a lift $P_*$ of $y$ on the splitting cover. For each branch
$x$ at $Y=0,\infty$ the assignment at the end of §1 chooses
$a=16\rho$ out of sixteen points. Use their formulas at $P_*$
to select frozen columns from §2. Let $0<\epsilon\le\rho$ be
as in (1). Choose an integer $J$ sufficiently large in terms
of $\epsilon$ and $g$, then put
$$
 \begin{gathered}
 B=J^2,\quad \eta=\epsilon/16,\quad
 q=\lfloor(B-g-10)h\rfloor,\quad d=\lfloor q/(16J)\rfloor,\quad
 e_0=\lfloor 2\rho d\rfloor,\\
 T_0=\lceil q-e_0+\epsilon d/2\rceil,\qquad
 r_0=\lfloor\delta d\rfloor .
 \end{gathered}                                                \tag{5}
$$
Here $0<\delta<\epsilon/16$ is fixed, made smaller in §4.
We require $(1-\eta)^J(16B+1)<1$ and
$(g+10)h+3<\epsilon d/4$ for large $h$. Both hold for $J$
large since $d/h$ tends to $(B-g-10)/(16J)$.

Consider $n$-vectors of functions on the splitting cover with
poles bounded by $T_0$ times the fiber of infinity. At $x$ use
the coefficient expansion in $Y$ or the expansion in $1/Y$
after multiplication by $Y^{-T_0}$. For each point give its
jet of index $l\ge0$ order
$$
                 \lceil q_i-lh\rceil,\qquad
 q_i=\begin{cases}
 q-d &\text{for one of the selected points},\\
 q   &\text{otherwise}.
 \end{cases}
$$
Ignore nonpositive orders. Require contraction with the frozen
column to vanish to this order at $x$. The special feature of
these linear conditions is that the column stays fixed as $Y$
varies. Put $c_*=\Phi(u,y)$, with the actual roots understood.

**Claim.** On the constrained space the first $r_0$ coefficients
of the scalar contraction with $c_*$ at $P_*$ range over all
of $\mathbf C^{r_0}$ for sufficiently large $h$.

Suppose otherwise. Take the
[dual differential](../hadamard-intermediate/interpolation.md#3-the-dual-differential)
for the failed scalar jet assertion. Its principal part at $P_*$
is nonzero and along $c_*$. At an end $x$ its allowed column space
at pole level $k$ is the span of the initial
$$
                \max(0,\lceil(q_i-k+1)/h\rceil)                 \tag{6}
$$
jets per point, using the dual frame at infinity. Denote this
space by $A_{x,k}$. The formula follows from $lh<q_i-k+1$.

For $j=0,\ldots,J$ project the differential modulo the first
$b_j=\lceil jd/h\rceil$ jets at each of the 32 points. These
are nested constant subspaces. Since $2b_J\le B$, the entry
corresponding to $U^{b_J}$ vanishes on all removed jets at both
ends and is nonzero at the actual point. Thus $c_*$ survives
and the dimension $w_j$ of the constant span of the projected
differential is positive. By (5) some $j<J$ gives
$w_j-w_{j+1}\le\eta w_j$. Fix it and write $W$ for this span,
$w_*=w_j$. Use the projected $A_{x,k}$ from now on.

For $k>q-jd$ nothing remains. On the next $d$ levels, namely
$q-(j+1)d<k\le q-jd$, all surviving columns die at the next
projection. The intersection with $W$ thus has dimension at
most $\eta w_*$ per branch and level. The middle levels are
$$
                jd+d-e_0< k\le q-(j+1)d.
$$
Pair each branch at zero at level $k$ with a branch at infinity
at level $k'=q-e_0+1-k$ by a fixed bijection. This reflects
the middle interval into itself. At these levels all lengths
in (6) are at least $b_j$ before projection. The total combined
length of the two lists, **including** the removed prefixes,
is at most
$$
 \frac{16(q+e_0+1)-2ad}{h}+32
                  \ \le\ \frac{16(q+1)}h+32 <16B-2g.
$$
Here $16e_0\le 2ad$. The two lists have disjoint support on
the fast curve. By §2 the surviving spans are disjoint in the
quotient. The two intersection dimensions with $W$ add to at
most $w_*$. On the lowest $jd+d-e_0$ levels use the trivial
bound $w_*$ per branch.

Let $b_*$ be the degree of the splitting cover. The resulting
sum of intersection dimensions divided by $b_*w_*$ is at most
$$
 2(jd+d-e_0)+q-2(j+1)d+e_0+2\eta d
                         =q-e_0+2\eta d .
$$
The [Wronskian inequality (3)](../hadamard-intermediate/interpolation.md#4-counting-orders-with-a-wronskian)
for the projected differential gives
$$
               T_0\le q-e_0+2\eta d+r_0/b_*+O(1).
$$
The last constant depends only on the fixed cover and $n$.
This contradicts (5) for sufficiently large $h$ and proves
the claim.

## 4. Specialization and the product formula

Apply [arithmetic on a fixed cover](near-equal.md#4-arithmetic-on-a-fixed-cover)
with variable $Y$ and evaluating parameter $y$. Its hypotheses
hold here. The radical generators in §1 have integral expansions
at both ends at every odd prime. Their coefficients through
degree $q$ have a common denominator of logarithmic size $O(q)$
and logarithmic sizes $O(q)$ at every archimedean place. Indeed
they are products of powers of $Y$, constants and
$(1+c'Y^2)^\nu$ with $\nu$ a signed multiple of $1/4$ and
$c'$ a signed power of two, or the corresponding expressions in
$1/Y$. Use the binomial formula, with at most an exponential
power of two in the denominators. The frozen columns are from
finitely many fixed rational formulas on this cover by §2.
Take $\delta$ in (5) so small that $C_1\delta<\epsilon/8$
for the derivative denominator degree $C_1$ of the cited argument.
Exclude zeros of the clearing polynomial $\Pi$ and the finitely
many branch parameters. The degree $C_1$ depends on the fixed
cover and generators alone.

The argument gives a vector $\mathcal F$ satisfying the end
conditions, with algebraic integer coefficients of archimedean
sizes $\exp(O(q+G))$ in the indicated basis, and an index
$0\le k<r_0$ with
$$
      I=\Pi(y)^k c_*^{\mathsf T}
            (\partial_k\mathcal F)(P_*)\ne0,\qquad
      \partial_k f=[z^k]f(Y(1+z)).
$$
The frozen coefficients are held constant in this derivative.
All archimedean absolute values of $I$ are at most
$\exp(O(q+G))$ by the same argument and §2. At finite places
away from $L$ it is integral.

At $p\mid L$ measure orders in units of $M v_p(L)$. At one
Gaussian place the orders of $y,u$ are $1,h$, at the other
$-1,-h$. At each extension of the first place the chosen lift
$P_*$ belongs to one of the expansions at $Y=0$ from §1.
Indeed all radical functions have convergent expansions there,
with distinct normalized leading choices for the different
branches. These give the whole fiber by its degree. Thus the
actual branch of (2) at $u$ uses one of the frozen points at
this $x$. Its leading class is determined by the reduction at
that Gaussian prime, independent of the extension, since
$\mathcal C$ is closed under conjugacy over $\mathbf Q(i)$.

For an index $l$ with prescribed positive order, the contraction
of the divided derivative with its frozen column vanishes to that
order at $x$. Each coefficient is integral there in the local
number field by §2 and integrality of the vector series. This
gives order at least
$$
                       \lceil q_i-lh\rceil+lh\ge q_i
$$
after multiplication by $u^l$. The remaining tail has the same
bound since it starts at $\lceil q_i/h\rceil$. This proves
$\operatorname{ord} I\ge q_i$ in the stated units. The reciprocal
argument gives
$$
                \operatorname{ord} I\ge
                    q_i-Bh-T_0-C_1 k-c
$$
at each extension of the other place. The terms removed here
are from (4), the scalar pole allowance and the derivative
polynomial. In particular at the second end the same rational
primes receive the reduced weight as at the first.

Each end contributes total weight $G/2$ with absolute logarithmic
heights. Summing by the product formula gives
$$
   \big(2q-2w_{\mathcal C}d-Bh-T_0-C_1 k-c\big)G/2 \le O(q+G).
$$
By (1) and (5) the coefficient in parentheses is at least
$$
      (2\epsilon-\epsilon/2-\epsilon/8)d-(g+10)h-O(1)
                  \ \ge\ \epsilon d
$$
for large $h$. Since $d\gg q$, this bounds $G$ effectively
in terms of $\epsilon$. In particular both $G$ and $h$ cannot
be arbitrarily large under (1).

## 5. Bounded height of the heavy product

When $G$ is bounded, $M,L,\beta,t,y$ have finite effective
lists. For each choice put $Z=X^2=t^{2N}$ and write
$x=\pm(Z+Z^{-1})/2$ and $y_0=\pm(y^2+y^{-2})/2$, using the signs
of the [discriminant formula](quartic.md#2-irreducibility).
By (2) the discriminant of the quadratic in $w$ is a square
over $\mathbf Q(i)$, since it is the square of the derivative
at the given root. Thus so is $\Delta(x,y_0)$ of that formula.

Here $y_0$ is real with $|y_0|<1$ and differs from $0,\pm1/2$,
since the excluded values force $y$ to be a root of unity.
The three possible quadratics are
$$
    4x^2+y_0^2-1,\qquad 4y_0^2+x^2-1,\qquad
    (1+x-y_0)^2+4(1+x)(1-y_0).
$$
They have distinct roots different from $\pm1$. In the mixed
case the discriminant is $16(1-y_0)(1-2y_0)$ and the value
at $-1$ is $y_0^2$. Therefore $Z^2\Delta$ is a quartic in $Z$
with four simple roots and nonzero constant coefficient.
It takes a square value at an $S$-unit, for the set of places
above $2L$ and infinity. The square root is also an $S$-integer.
The [explicit hyperelliptic theorem](https://arxiv.org/pdf/1301.7168#page=4)
bounds $h(Z)=N\log L$ effectively, where here $h(Z)$ denotes
absolute logarithmic height.

Finally the two possible roots $w$ in (2) give finitely many
light phases and hence the two offsets, as in the
[quartic reduction](quartic.md#1-keeping-the-scale). The
quadratic is nonzero even at these specialized values by its
nonzero leading coefficient modulo a prime of $\bar\beta$.
The primitive roots are determined by the rational normalized
grid and positivity. This proves effective finiteness. The
argument supplies no practicable enumeration or exclusion of
the remaining points.
