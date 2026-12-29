# A uniform bound in the three-weight equality case

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
This uses the proposed [fixed-curve](fixed.md),
[boundary](boundary.md) and [two large weights](pair-limit.md)
arguments. The last interpolation case is in a
[companion calculation](equality-twist.md).

**Theorem.** There is an effective finite list of proper primitive
grids with at most **six** distinct center primes admitting, up to
permutations and switches, a Gaussian relation of the form
$$
                     (B+C,B,C,0),\qquad B,C>0 .
$$
Here $B,C$ may vary through all coprime positive integers. The result
concerns exact equality, including arbitrary exponents on the primes.

We use the [fixed-weight theorem](equality-six.md) and its notation.
In particular $n=B+C$, $m=C$, $d=n-m$ and
$$
        U_0=Y,\qquad U_m=Yz^m,\qquad U_n=Yz^n .
$$
The fourth root is $G$. A primitive relation on the valuation rows
gives a unit constant on the signed roots by Gaussian factorization.
Use the finite choices of signs and units of the fixed-weight proof.
By the [rank bound](../prime-support/edge-norm.md) the rank is three.
Thus throughout we may exclude a fixed effective finite list of
proper equations on the original surface. Indeed [the fixed-curve
argument](fixed.md) leaves only finitely many possible normals or a
finite search there, and for each normal here the fixed-weight
theorem applies. We can also assume $n$ larger than any fixed
effective constant.

## 1. Four primes on the varying part

Write $s=\min(m,d)$, $b=\max(m,d)$ and use $t=z$,
$x=t^s$, $y=t^b$. Denote by $L$ the odd denominator of $t$ on the
rational circle, so its absolute logarithmic height is $(\log L)/2$.
We have $L>1$, since a Gaussian unit for $t$ identifies two
offsets up to sign.

At $p^k\parallel e$ orient by the pole of $Y$. The three active
orders are in arithmetic progression with index set $0,m,n$.
If the step is nonzero, at least two active entries are extreme,
so the endpoints are opposite extremes, $G$ is extreme, and
$$
             v(t)=v_p(L)=2k/n .
$$
Call these the varying primes. The others have three identical
active entries. The two varying rays are (1) of
[the fixed-weight calculation](equality-six.md#1-the-two-easy-placements).
When the middle slot is an edge, the relative sign of the ordinary
corners gives two base marks on each ray. For a middle corner use
any one pair of ordinary slots.

Off computable equations each of the four base marks occurs, and
at least two other primes are needed. Here are details concerning
uniformity.

* For $s/n$ bounded below use the invariant tests of
  [the boundary estimate](boundary.md#3-uniform-control-of-the-prime-distribution).
  The section of the cube has the two varying rays and the two
  full rays $(1,1,1,\pm1)$. Choose disjoint neighborhoods of the
  four base marks and the two full vertex pairs. Every one has
  positive mass. Keep the neighborhoods of the full vertices
  separated from both varying rays. The varying marks can also
  be separated from the entire line of rows with the three active
  entries identical. Compactness gives a finite list of tests as
  in that estimate.
* For $s/n$ small use [the two large weights proof](pair-limit.md).
  In its notation the heavy weights are $1,1-s/n$ and the light
  weights $s/n,0$. Exactly two labels have nonzero $d_s$, both
  equal to $2s/n$, and both are large. These are precisely the
  varying rows. Both signs there are forced by §§3–5 of that
  proof, which uses the prime count only after forcing the signs.
  When the omitted slot is a corner we use the particular pair
  chosen in that proof. The two other labels each require a
  prime by its §1. The bounded heavy product case there can be
  discarded by the same fixed-product argument.

Thus with six primes there is exactly **one prime per base mark**,
leaving two primes with constant active orders. The fixed-weight
construction gives eight labels at the varying end, four on each
of its two rays. For a middle edge the extra sign selects one of
two labels over each base mark. In all placements at least one of
the eight labels is absent.

We may assume $L$ larger than any fixed effective bound. For a
bounded list of $L$, divide the varying primes into the two sets
according to the sign of the extreme $G$. Their contributions
to $\log e$ are $n\log L_+/2,n\log L_-/2$ for coprime factors
$L_+L_-=L$. The two rays have equal positive mass by the boundary
formula, and hence the ratio of these two contributions can be
forced arbitrarily close to one off effective equations. For
$s/n$ in a closed interior interval, take tests equal to one on
the respective varying rays including all their signs, zero on
the other varying ray and the constant-active line, using a finite
cover of the interval. As $s/n$ tends to zero use the two limiting
vertex pairs separately. The constant-active line stays away from
them and each limiting mass is $1/4$. This is impossible for a
finite list of unequal coprime products. The argument works with
the two possible orders of the smaller weights separately.

## 2. A fixed set of algebraic functions

Write $\xi=t^m$, $\eta=t^d$ so $(\xi,\eta)$ is $(x,y)$ or $(y,x)$.
We now regard $x,y$ as independent variables. In the notation of
[the trinomial equation](equality.md#1-the-three-active-roots) put
$$
 \begin{aligned}
 M&=a_0+a_m\xi^2+a_n\xi^2\eta^2,&
 N&=a_n+a_m\eta^2+a_0\xi^2\eta^2,\\
 Q&=YU_n,& Q^2&=N/M,\\
 P_+&=G/Y,& P_-&=1/(GY),\\
 P_+P_-&=\xi\eta/Q,&
 P_+^2-P_-^2&=J=g-Y^{-4}g^* .
 \end{aligned}                                                    \tag{1}
$$
In the last formula $g=b_0+b_m\xi^2+b_n\xi^2\eta^2$, star inverts
$\xi,\eta$, and $Y^{-4}=(\xi\eta)^2 M/N$. The value of $J$ at the
origin is $b_0-b_n a_0/a_n\ne0$. All denominators there and the
nonzero leading squares are units away from 2.

Use the following extensions of (1).

* For a middle corner no extension is needed.
* For a middle edge and unused edge use $V^2=Q$ from
  [the fixed-weight proof](equality-six.md#1-the-two-easy-placements).
* For a middle edge and unused corner take the root $V$ of (4)
  in [that proof](equality-six.md#2-a-square-class-from-the-two-edges).
  With $W=\lambda_n U_n$ put $S=2WV\sqrt D$, so that
  $$
    S^2=\epsilon\big((1-\lambda\eta)^2+
         (1+\lambda\eta)^2(\lambda_m\lambda_n)^2 Q^2\xi^2\big),
               \qquad \lambda=\lambda_n/\lambda_m .             \tag{2}
  $$
  This defines the fixed functions independently of $D$. At a
  grid the evaluation uses either $D=1$ or $D=1+t^4$.

The cover has degree $r=8$ in the first case and $16$ otherwise,
also over $\overline{\mathbf Q(x)}(y)$. Over the origin the lists
of values are simple. Choose $Q$, choose which of $P_\pm$ is a unit
and its sign, and finally choose the extra square root if present.
The other $P$ is determined by the product. The equations give
power series by the implicit function theorem, integral at odd
primes, and a basis with invertible evaluation matrix there is
$$
       (1,Q)\otimes(1,P_+,P_-,P_+^2)\otimes (1,\text{extra root}),
                                                                  \tag{3}
$$
omitting the last factor if absent. This follows by the two
successive sign choices and the two values $0,J(0,0)$ of $P_+^2$.
Each of the eight labels of §1 is a union of these branches.
In (2) read the extra sign from $S/\sqrt D$ or
$S/(Q\sqrt D)$. At a grid these are Gaussian rational, exactly
as in the fixed-weight proof. In the leading values the division
uses the sign of $\sqrt D$ at zero. For (1) and $V$ use the
same ratios as there. All distinctions persist at odd primes.

Here is a degree verification. Fix the ratio $x$ of two adjacent
active roots, take one of the two as free variable and regard the
other two slots as dependent. The [degree-sixteen proof](pair-limit.md#2-a-curve-of-degree-sixteen)
applies over $k=\overline{\mathbf Q(x)}$ after inverting one
root to change product to ratio and updating the offset signs.
Thus the third active root has degree four and then $G$ has
degree four. Equivalently, writing $y$ for the remaining ratio,
the active field is $K=k(y,Y)$ with
$Y^4=N/(M\xi^2\eta^2)$. This degree over $k(y)$ is four, since
$M$ has simple nonzero roots in $y$ disjoint from $N$.
Indeed for $\xi=x$ the determinant of their constant and
quadratic coefficients is
$(a_0+a_m x^2)(a_m+a_0 x^2)-a_n^2 x^2$, and for $\eta=x$
it is $a_0^2 x^2-(a_m+a_n x^2)(a_n+a_m x^2)$, both nonzero.
The variable $y$ is nonconstant, also immediate from the degree
four of the third active root. In $K(G)$ simultaneous negation
of all roots fixes precisely the degree-eight field (1), since
adjoining $Y$ recovers everything and $Y^2=Q/(\xi\eta)$.

For the extra root of $Q$, one endpoint root belongs to the pair
with fixed ratio and the other is a dependent root $U$. Negating
$U$ alone is an involution of $K(G)$ over the free variable by
the degree-sixteen proof. It negates $Q$. On a square root of
$Q$ in that field it would act by multiplication by $\pm\mathrm i$,
impossible for an involution. For (2) use
[the square-class argument](equality-six.md#3-the-extra-sign-is-geometric)
in $K(G)$ verbatim with $D=1$. The involution now inverts both
$x,y$ and conjugates the algebraic constants. To realize it on
$k$, embed $x$ as a transcendental complex number of modulus
one and restrict complex conjugation to the relative algebraic
closure of $\mathbf Q(x)$ in $\mathbf C$.
The independent classes $1\pm H$ follow from the degree four
of $G$ over $K$. Thus both extra roots really double the degree.

Multiply (3) by one fixed polynomial in $x,y$ to make the entries
$\Phi$ integral over the polynomial ring over Gaussian integers.
Use only powers of $2,M,N$ for this, by the quadratic equations
and $P_\pm^4\mp JP_\pm^2-Y^{-4}=0$. This retains the invertible
matrix at zero. The multiplier is nonzero at a grid, as in the
constant-$z$ discussion of the equality proof. For some fixed
$C$ the entries also become integral over the inverse chart
after multiplication by $(xy)^{-C}$, by their monic equations.
Consequently they cost at most $Cn$ in pole order in units of
$-v(t)$ at poles of $t$, are integral at every other finite
place and are bounded at archimedean places in all embeddings.
At the origin the series of (3) after scaling have exponential
coefficient and common denominator bounds through any given
total degree, by the implicit expansion with simple initial
values as in [the series estimate](../paired-wide/near-equal.md#1-the-sixteen-choices-over-the-small-power).

## 3. Comparable exponents without a moving factor

Suppose $D=1$, including the two placements not using $D$, and
$s/n$ is bounded below. For a fixed interior slope use the linear
weight $w(i,j)=(si+bj)/n$ on $x^i y^j$, allowing the two
coefficients of the weight to be real for this construction.
Use combinations of the entries $\Phi$ with polynomial coefficients
of weight at most $A$. At each of the at most $r-1$ branches
outside a missing label impose vanishing of every series coefficient
of weight below $A+C+2$. These are Gaussian linear conditions,
counting each geometric branch once, since the missing label is
Gaussian invariant. Equivalently expand conjugate equations in
a field basis. The number of monomials through weight $A$ is
$A^2/(2w(1,0)w(0,1))+O(A+1)$ by summing the rows, uniformly on
a closed interior interval. Thus for large $A$ there is a nonzero
combination, nonzero as a function by §2.

Clear constant denominators. At all varying primes it has order
at least $(A+C+2)n v(t)$ at the zero and at worst
$-(A+C)n |v(t)|$ at the pole. Hence the product formula bounds
$n\log L$ unless the value is zero. In that case the norm of the
combination gives a proper equation in $x,y$, which are independent
functions on the signed surface by the two-dimensional construction
in §2. This is an allowed exceptional equation by §1. The strict
margin persists on a neighborhood of the slope by changing the
two weights by small relative amounts. A finite list suffices,
effectively by enumerating rational cutoffs and neighborhoods
with the same margin, or just using the uniform monomial estimate
with a fine rational mesh.

## 4. A single slow parameter near an endpoint

We treat $b/s$ sufficiently large. Suppose either $D=1$ or
$s$ belongs to a fixed finite set. Put
$$
   u=t^a,\qquad x=u^{s/a},\qquad h=b/a,
   \qquad a=\begin{cases}s&D=1,\\1&D\ne1.\end{cases}
$$
Thus the exponent of $u$ in $x$ is fixed, and in the second
case $D=1+u^4$. Only the value of $y$ will vary rapidly, with
order $h$ times the order of $u$ at the varying primes.

View §2 as a fixed smooth projective curve over
$\overline{\mathbf Q(u)}$ in the variable $y$. Its genus is $g$
and there are $r$ distinct points over $y=0$. Take the fixed
splitting cover of the $u$-line for these points, adjoining
$\sqrt D$ as well when needed. It is unramified over zero, with
the integral end expansions there supplied by §2. At every
point over $u=0$ at least one of the $r$ points is excluded by
the missing label. The identity of the excluded point may depend
on the point of the splitting cover. At an actual lift of $u$
the Taylor columns in $y$ at these $r$ points are held fixed
during interpolation. We give details of the one-sided version
of [the paired interpolation](../paired-wide/near-zero.md).

Take a large integer $J_0$, $B_0=J_0^2$. Choose a basis $\Psi$
of functions with pole bound $B_0$ times the fiber of $y=\infty$,
adapted to every lower integral bound $l=0,\ldots,B_0$.
Include the powers of $y$, and index an entry by its smallest
allowed bound $l$. The dimension is at most $rB_0+1$. Restricted
to the entries of bound $\le l$, initial segments of the Taylor
columns at the $r$ points are independent whenever their total
length is $\le r l-2g$, by Riemann–Roch. Keep these finitely
many minor conditions after specialization at $u$, discarding a
finite list of $u$ by §1. Such a basis and the pole tests are
effective as in [the basis construction](../paired-wide/near-zero.md#2-a-basis-with-independent-jets).
All spaces descend to a fixed number field with parameter $u$ by
linear algebra. Multiply the entire basis by a nonzero polynomial
in $u$ to ensure that each entry is integral over the polynomial
ring in $u,y$ over algebraic integers, and that $u^{-c}y^{-l}$
times it is integral in the inverse chart for some fixed $c$.
This follows by clearing the coefficients of the monic equations
on the two charts, increasing $c$ after clearing.

The resulting entries have joint expansions at the origin with
at most exponential costs. Indeed the trace matrix of the scaled
basis (3) over the rational function field in $u,y$ has nonzero
determinant there, by its evaluation matrix. Express each integral
entry by trace pairing in that basis. The traces are polynomials
by integrality and normality, so the resulting denominators are
units at the origin over the number field. This also proves that
the expansions evaluate to the specified entries at all sufficiently
close specializations. At the actual evaluation exclude zeros
of this trace determinant. For $u=x$ this is a fixed proper
equation in the independent ratios $x,y$. When $u=t$ and
$s$ is fixed, take its norm along $u^s=x$ for the same
conclusion. These exceptions are covered by §1. Finitely many
bad constants are harmless as detailed below.

### Interpolation

Set
$$
 q=B_0 h,\qquad q_1=\lfloor q\rfloor,\quad
 d_0=\lfloor q/(8J_0)\rfloor,\quad e_0=\lfloor d_0/(8r)\rfloor,
 \quad T=q_1-e_0 .
$$
On the splitting cover take coefficient
functions with poles only above infinity, bounded for entry $l$
by $\lfloor T-lh\rfloor$ times that fiber. Negative bounds mean
zero. At each point over zero require the contraction with the
frozen Taylor column of index $j$ at each allowed point to vanish
to order $\max(0,\lceil q_1-jh\rceil)$. Also impose orders
with $q_1-d_0$ instead of $q_1$ at the excluded points.

The first $r_0=\lfloor\gamma q\rfloor$ scalar jets at the actual
lift, contracted with the actual evaluation of $\Psi$, have full
rank on this space for a small fixed $\gamma>0$ and large $h$.
To prove this use the [dual differential and Wronskian](../hadamard-intermediate/interpolation.md#3-the-dual-differential)
with common pole bound $T$ at infinity. At zero its pole level $k$
permits the span of the first
$\max(0,\lceil(q_i-k+1)/h\rceil)$ columns per point, where
$q_i=q_1$ or $q_1-d_0$. At infinity level $k'$ permits the
coordinate subspace on entries with $\lceil lh\rceil\ge k'$.
For ramification index $v$ at infinity each such level is
repeated $v$ times, since the bound is on the full fiber.

Project off the first $\lceil j d_0/h\rceil$ columns per point
at zero and the coordinate subspace $\lceil lh\rceil>q_1-jd_0$
at infinity for $j=0,\ldots,J_0$. These subspaces are nested,
and the actual evaluation survives by the monomial
$y^{\lfloor B_0/2\rfloor}$. For $\delta=1/(100r)$ and large $J_0$
some $j<J_0$ gives a drop of at most $\delta$ times the current
dimension of the constant span of the differential, since
$(r B_0+1)(1-\delta)^{J_0}<1$. Fix this projection and denote
the span by $W_*$ of dimension $w_*$. Above $q_1-jd_0$ the
projected flags vanish. On the next $d_0$ levels their intersections
with $W_*$ have dimension at most $\delta w_*$.

On the middle interval
$$
 jd_0+d_0-2e_0< k\le q_1-(j+1)d_0
$$
pair with $k'=q_1-2e_0+1-k$ at infinity. Both flags include
their removed prefixes before projection. They are disjoint
after projection since on the entries $\lceil lh\rceil<k'$
the total jet length is at most
$$
     \frac{r(q_1-k+1)-d_0}{h}+r
                \ \le\ r\lfloor(k'-1)/h\rfloor-2g .
$$
The inequality holds for large $J_0$ since
$(d_0-2r e_0)/h$ grows with $J_0$. Use the trivial bound $w_*$
on each remaining bottom level. The Wronskian inequality divided
by the cover degree and $w_*$ gives
$$
        T\le q_1-2e_0+2\delta d_0+r_0+O(1).
$$
This contradicts the choice of $T$ for sufficiently small $\gamma$.
The dimension of the constant vector space is independent of $h$.

### Arithmetic

Use [the small-vector and divided derivative argument](../paired-wide/near-equal.md#4-arithmetic-on-a-fixed-cover)
with $u$ as parameter. We spell out the changes for the unequal
pole bounds. Take a fixed integral function-field basis $E_i$
over the $u$-line, with pole bounds $c_0$ times the infinity
fiber, using algebraic integers as constant coefficients. For
each entry retain $u^j E_i$ through $j=\lfloor T-lh\rfloor-c_0$.
This loses only $O(1)$ dimensions by Riemann–Roch, including
when the bound is small. Only expansions at zero are used.
The equations and expansions have logarithmic sizes and common
denominator cost $O(q+H_u)$ with $H_u=a\log L$, since the
frozen columns have height $O(1+H_u)$. The evaluation field of
the splitting cover has bounded degree. The scalar rank remains
$\gg q$, so the cited pigeonhole argument supplies integral
coefficients of logarithmic sizes $O(q+H_u)$ and a nonzero
contraction after a divided derivative of index $i<r_0$ in the
coefficient functions alone, cleared by $\Pi(u)^i$ for a fixed
polynomial $\Pi$. The derivative adds at most $C_1 i+O(1)$ to
the infinity cost in units of the order of $u$. This follows
directly from the fixed basis and the cleared derivative formula
there and does not require unramifiedness at infinity. The
archimedean logarithmic sizes of the contraction are $O(q+H_u)$.

At a zero of $u$ over a varying prime the frozen $y$ expansion
uses an allowed point for the branch of the chosen lift. Indeed
the normalized leading terms in §2 distinguish all choices at
odd primes, including the sign of $\sqrt D$ when present.
All extensions select compatible expansions, since the simple
series exhaust the splitting cover over zero. Applying the
divided derivative preserves each imposed order by multiplying
the coefficient of $u^j$ by $\binom ji$. A term of index $j$ in
$y$ therefore has order at least $q_1$ in units of the order of
$u$, allowing bounded denominator costs at the bad constants.
At a pole the cost is at most $T+C_1 i+O(1)$, including the
fixed $c$ of the scaled basis. Outside these primes integrality
follows from the monic equations.

More precisely, at any fixed bad place the Taylor coefficients
of total index $j$ have valuation at least $-C_v(j+1)$ by the
simple implicit expansions, inversion of units and fixed polynomial
scalings. Here $C_v=0$ except at finitely many places. At a zero
of $u$ of order $>2C_v+2$ one may estimate the series with the
order reduced by $C_v$, losing $O_v(q+1)$ in ordinary orders.
For the frozen columns the coefficient of index $j$ in $y$
therefore costs $O_v(j+1)$, which is absorbed in this same
error through the required index and on the remaining tail.
If the order of $u$ is smaller, use integrality of all scaled
entries instead, again losing only $O_v(q+1)$. This reasoning
also allows exceptional primes of the number field bases.

The product formula now gives
$$
           (e_0-C_1 i-O(1))H_u\le O(q+H_u).
$$
Here the sum of normalized positive orders times log primes of
$u$ is $H_u/2$, and the negative orders have the same total
magnitude. Choose $\gamma$ small enough after fixing $C_1$.
This excludes simultaneously large $h,H_u$, as required by §1.

## 5. Ranges of the parameters

For $D=1$ use §4 for sufficiently large $b/s$ and §3 on the
remaining closed interval. For $D=1+t^4$ the
[second interpolation](equality-twist.md) handles large $s$
and large $b/s$ together, and also each bounded range of $b/s$
for large $n$. The threshold on $s$ in the first of these
assertions is fixed. For the finitely many smaller $s$ use §4
for large $b$ and the fixed-weight bound otherwise. Every bounded
$L$ or fixed exceptional equation used in the proof is covered
by §1. This gives an effective construction without evaluating
the resulting constants.
