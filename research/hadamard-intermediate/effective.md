# Effective finiteness when even one slope is bounded

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [hypotheses and signed phases](README.md#hypotheses) of the
three intermediate Hadamard rows. Write $M=\prod_j w_j$.

**Theorem.** For any given integer $A$, one can effectively bound
the center root of every solution with
$3\le\min_i\alpha_i\le A$. Neither other slope needs an upper bound.
Together with the [small-slope exclusions](README.md), for every
$\epsilon>0$ there is a computable bound beyond which **all three**
intermediate magnitudes exceed $(1-\epsilon)$ times their respective
widths. The algorithm is not intended as a practical enumeration.
There is no bound here independent of $\epsilon$.

We use the three-group block comparisons
[§§2–5](../three-near-full/README.md#2-removing-both-outside-denominators).
Specifically, writing $B_i=P_i^{k_i}$, the center $e$ satisfies
$e<B_i^{14}$ for every $i$, and the second smallest slope is less
than 208 times the smallest. Thus for the present theorem at least
two slopes are at most $208A$. These comparison results themselves
use earlier proposed proofs including finite calculations. The
curve argument below uses neither a conjecture on rational points
nor a theorem of ineffective finiteness.

## 1. A nonconstant integral expression for each unit interval

Work on the affine phase surface $S$ over $\mathbf Q(\mathrm i)$
defined by $w_j-w_j^{-1}=2\mathrm i D_j$ with
$D=(a,b,a+b,a-b)$. Here $a,b$ vary. The surface is geometrically
irreducible. Indeed the four radicands $1-D_j^2$ have eight distinct
linear factors, so are independent modulo squares in the function
field of the plane. The monic quadratic equations give a free
module over the plane and the generic fiber is a field.
Real and imaginary parts of monomials here denote the two Laurent
expressions using the monomial and its inverse, without complex
conjugation of the coordinates on $S$.

Designate a group attaining the minimum and take
$L=\lfloor2\min\alpha_i-1\rfloor\ge5$. Use the exceptional pair
$r,o$ there and let $V=w_rw_o=1/(2X)$. In the notation of
[the determinant construction](README.md#5-the-pair-determinant)
let $B$ be the bilinear determinant times four for this partition.
Take $R=12$, $T=LR$. Use the functions
$$
 \Im(M^j V^d),\quad B\Im(M^j V^{d-1}),\qquad
 2\le d\le R,\quad 1-T\le j\le T-d.                        \tag{1}
$$
This gives $(4T-R-2)(R-1)$ functions.

They are linearly independent even modulo constants. In the formal
expansion of [§2](README.md#2-an-identity-for-a-whole-unbounded-interval)
in $X$ over $\mathbf C((Q))$, the initial value $M_0$ of $M$ is
nonconstant in $Q$. In fact, with the two remaining slots $p,q$
and $z=2Q$, it is
$$
 M_0=\frac{z}{(A_p+B_p z)(A_q+B_q z)} .
$$
The initial coefficient of $B/V$ has square, up to a nonzero
constant, one of
$$
 4+M_0^{-2},\quad 1+4M_0^{-2},\quad
 1\pm6/M_0+1/M_0^2 .
$$
This follows from the determinant square, since the two pair
products are $V$ and $M/V$ up to fixed signs and order.
None is a square in $\mathbf C(M_0)$, by the simple nonzero roots.
The largest $d$ present in a putative dependence therefore has
a nonvanishing coefficient of $X^{-d}$, a contradiction.

Impose vanishing of the following coefficients of $2\mathrm iJ$
for a linear combination $J$ of (1). At the designated group the
smallest possible $X$ degree is $-R$. At each other group it is
nonnegative, because the two products for this partition have
$X$ degree zero there and $B$ has nonnegative order by its square.
Every starting $Q$ degree is at least $-T$. Indeed $M$ has starting
degree one and $V$ has starting degree zero or one in each chart.
Each Laurent monomial of $B$ uses two different slots with exponents
$\pm1$, hence has starting degree at least $-1$ by (1) of the
linked expansion. The ranges in (1) include this cost in both
orientations.

* In the designated group with $x=-d<0$ cancel the terms up to
  $y=(L+1)d$, at most $R(T+1)+(L+1)R(R+1)/2$ equations.
* In all three groups with $x\ge0$ cancel the terms up to
  $y=-Lx$, at most $3((R+1)(T+1)-LR(R+1)/2)$ equations in total.

There are at most $456L+129$ equations against $528L-154$ unknowns.
The equations have rational coefficients. Take any nonzero integral
kernel vector by linear algebra. The remaining terms have strictly
positive valuation at every center group, also at both endpoints
of the interval for the minimum. Thus $J$ is an integer. It is
bounded by the sum of absolute coefficients after expanding the
determinant. Each of the finitely many possible levels gives a
proper equation on $S$, so it remains to bound points on explicitly
computable curves. We may include isolated points separately.

## 2. Boundary rays that no complete curve can have

Take a geometrically irreducible curve on $S$ and work on its
smooth projective normalization $C$ over $\mathbf C$. A boundary
point means a zero or pole of some $w_j$. Associate its vector of
pole orders divided by their largest absolute value, up to overall
sign. The following configuration is impossible.

* There is one ray per group and all three are represented.
  In group $i$ the ray is
  $H_i-\lambda_i e_{o_i}$, where $H_i$ is the sign vector oriented
  positive at $o_i$, $e_{o_i}$ is the coordinate vector and
  $0\le\lambda_i\le1/3$. Every boundary point is on one of these rays.
* At least two of the $\lambda_i$ are positive. Allowing one to be
  zero is important for unbounded slopes.

Indeed $M$ is nonconstant since it has nonzero order on every
nonfull ray. There is a vector $c$ with nonzero entries perpendicular
to all three rays. To see this, express
$c=\mathbf1+\sum_i t_i H_i$. Orthogonality gives
$4t_i=\lambda_i c_{o_i}$. Substitution on the right is a contraction
in the maximum norm with constant at most $1/4$. Its fixed point
has $\max |t_i|\le1/9$, so $c_j\ge2/3$. We can clear denominators
since the rays are rational. The function $w^c$ has no poles or
zeros on $C$, hence is constant.

At each zero of $M$ on ray $i$ use the sign orientation stated above,
since the sum of the oriented pole orders is negative. Write
$m=\operatorname{ord} M>0$, $z=w_o/w_r$ with $o=o_i$, and
$\alpha=1/\lambda_i\ge3$. Then $z$ has order $m$ and
$X$ has order $(2\alpha-1)m\ge5m$. Use $p,q$ in increasing order for
the two remaining slots. To precision modulo elements of order
at least $5m$, the unit factors in the phase expansions agree with
those obtained at $X=0$. In particular, with
$$
 U(z)=A_p+B_p z,\qquad V_*(z)=A_q+B_q z,
$$
the equation for $z$ is $z=M U(z)V_*(z)$ to **relative** precision
$5m$. Replace $z$ inside the unit factors by the unique formal
solution of this last equation with $z(0)=0$. This substitution
preserves the precision by subtraction of the two equations,
since the multiplier $M$ has positive order. Consequently, in
slot order $r,o,p,q$, we have
$$
 (w_r,w_o,w_p,w_q)
 =\left(w_r,\ w_r M U V_*,\ \frac{-1}{w_r U},
                   \ \frac{-1}{w_r V_*}\right)
       \quad\text{up to factors }1+O(5m).                   \tag{2}
$$
Here $O(b)$ describes terms of order at least $b$ in a local
uniformizer and the $U,V_*$ on the right are series in $M$.

Write $d\log f=df/f$. For $h\ne i$, the logarithmic differential
of $w^{H_h}$ is, up to the stated precision, a multiple of
$d\log M$ plus **one** of $\pm2\,d\log U$, $\pm2\,d\log V_*$.
In fact $H_h$ has opposite signs at $r,o$ and at $p,q$, so the
$w_r$ terms cancel and exactly one of the two differences of signs
at $(o,p),(o,q)$ is nonzero. The choice depends only on the two
sign rows. For $h=i$, use $d\log(w^c)=0$ in (2) to eliminate
$d\log w_r$, since its coefficient $H_i\cdot c=\lambda_i c_o$
is nonzero. This gives a linear combination of $d\log M$ and the
two unit differentials with constants fixed on this entire ray.

For $a=A_p,b=B_p,c'=A_q,d=B_q$ set
$$
 \Delta=1-2(ad+bc')M+(ad-bc')^2 M^2,\quad
 G_i=\Delta^{-1/2},\quad F_i=(G_i-1)/M
$$
with $G_i(0)=1$. Implicit differentiation gives
$$
 \frac{d\log U}{dM}=\frac{F_i+(bc'-ad)G_i}{2},\qquad
 \frac{d\log V_*}{dM}=\frac{F_i-(bc'-ad)G_i}{2}.
$$
Indeed $M z'/z=G_i$ and subtraction of the two logarithmic
derivatives gives $(bc'-ad)G_i$. Substitution of the four physical
forms, for all choices of exception, gives
$$
 \Delta_0=1+u^2 M^2,\qquad
 \Delta_1=1-6M+M^2,\qquad \Delta_2=1+6M+M^2,
$$
where $u=2$ for an aligned corner and $u=1/2$ for an aligned edge.
Thus $|bc'-ad|=u_i$ with $(u_0,u_1,u_2)=(u,1,1)$.

For a series $f$ let $[f]$ be its column of coefficients in degrees
zero through three. For every $h$, if $i,j$ are the other two
indices, the matrix
$$
      [G_h],\ [F_h],\ [F_i\pm u_iG_i],\ [F_j\pm u_jG_j]       \tag{3}
$$
has rank four for **both independent signs**. This includes all
24 cases. A short exact check, using the coefficient recurrence
of $(1-2xM+yM^2)^{-1/2}$, is below.

~~~python
from fractions import Fraction as Q
from itertools import permutations, product

def det(rows):
    ans = 0
    for p in permutations(range(4)):
        t = 1
        for i in range(4):
            t *= rows[i][p[i]]
            for j in range(i):
                if p[j] > p[i]:
                    t = -t
        ans += t
    return ans

for u in (Q(2), Q(1, 2)):
    U = [u, 1, 1]
    G, F = [], []
    for x, y in [(0, u*u), (3, 1), (-3, 1)]:
        a = [Q(1), Q(x)]
        for n in range(1, 4):
            a.append(((2*n+1)*x*a[-1] - n*y*a[-2])/(n+1))
        G.append(a[:4])
        F.append(a[1:])
    for h in range(3):
        others = [i for i in range(3) if i != h]
        for signs in product([-1, 1], repeat=2):
            rows = [G[h], F[h]]
            for i, s in zip(others, signs):
                rows.append([a+s*U[i]*b for a, b in zip(F[i], G[i])])
            if not det(rows):
                raise ArithmeticError("Dependent residue vectors")
~~~

Choose a nonfull $h$ different from the ray of at least one zero of
$M$, possible since there are at least two nonfull rays.
Apply the residue theorem on $C$ to the four differentials
$$
              M^{-l}\,d\log(w^{H_h}),\qquad l=1,2,3,4.
$$
Poles of $M$ give zero residues. At a full ray $M$ is a unit and
$w^{H_h}$ has order zero by orthogonality. At all other points away
from zeros of $M$ the forms are regular. At a zero of order $m$,
the errors from (2) do not affect the residues since differentiation
loses at most one order and $5m-1-4m\ge0$. The $d\log M$ term
contributes zero because $M^{-l}d\log M$ is exact. A term
$f(M)dM$ before multiplication contributes $m[f]$ to the vector
of residues, by the local change of parameter. The sum of residues
therefore gives a dependence in (3). Every nonempty zero class
other than $h$ has a nonzero coefficient, as the same sign applies
to all its positive multiplicities. This contradicts (3).

## 3. From an unmarked branch to an effective bound on a curve

Here are details to handle varying slopes, singularities and fixed
bad primes. They avoid any assumption that the reductions of the
boundary points are always distinct.

Pass to a number field $K$ containing $\mathrm i$, a field of
definition of each component and all its boundary points on the
normalization. A rational grid gives a $\mathbf Q(\mathrm i)$-point
of $S$. Singular points of a component and intersections of distinct
components form an effectively finite set, so work at a smooth point
with unique lift $P\in C(K)$. Each $w_j(P)$ has complex modulus one
in every embedding. Its finite valuations come just from the three
groups. At any place over $p^u\parallel P_i$, in valuations normalized
by $v(p)=1$, the maximum absolute valuation is $2uk_i$ and the vector
of pole orders normalized by that maximum is
$\pm(H_i-\lambda_i e_{o_i})$ with $\lambda_i=1/\alpha_i$.

On vectors of maximum norm one take the maximum distance minimized
over global sign. For the parameter triple take the compact set
$$
 0\le \lambda_i\le1/3,\qquad
 \text{at least two }\lambda_i\ge 1/(208A).
$$
For each triple compare its set of three rays with the finite
boundary set of $C$. There is an effective $\eta>0$ such that
**mutual** matching within $\eta$ is impossible. Otherwise by
compactness we get identical sets for some triple, contradicting
§2. To find $\eta$ try successive inverse powers of two. For each
trial check all assignments in both directions and choices of
signs by rational linear inequalities. Thus at least one of the
following holds at the actual parameters.

1. Some boundary point $Q$ has ray farther than $\eta$ from every
   actual ray.
2. Some group $i$ has ray farther than $\eta$ from every boundary ray.

For each boundary point $Q$ take a nonconstant rational function
$f_Q$ with its only pole there, of order $b>0$. Such functions
exist by Riemann–Roch, taking a sufficiently large multiple of $Q$.
They can be computed, for example by enumerating functions and
checking pole divisors on the normalization. The following three
elementary integrality properties give effective place estimates.

* Each $f_Q$ is integral over the affine coordinate ring generated
  by the $w_j^{\pm1}$. Indeed it is regular on the normalization of
  that affine curve. Monic equations and $|w_j(P)|=1$ give uniform
  bounds on all archimedean $|f_Q(P)|$.
* Put $f=\sum_Q f_Q$. It has precisely the boundary for its pole
  set. Each $w_j^{\pm1}$ is integral over $K[f]$, by finiteness of
  the nonconstant map $f:C\to\mathbf P^1$ restricted over the affine
  line. Thus if all $f_Q(P)$ are integral at a place outside a
  computable finite set, all $w_j(P)$ are units there.
* Write $d_j=-\operatorname{ord}_Q w_j$ and
  $T_j=w_j^b f_Q^{-d_j}$. Both $T_j$ and $1/T_j$ are regular at
  $Q$. They are integral over the local ring $K[z]_{(z)}$ for
  $z=1/f_Q$, since the fiber over zero consists only of $Q$.
  Indeed the integral closure for the finite map is obtained by
  allowing functions regular at the points in that fiber.

In the last bullet the monic equations have coefficients that are
rational functions of $z$ with denominators nonvanishing at zero.
These and the preceding equations can also be found by enumeration
and identity checks in the function field. Normalize each denominator
to have constant term one. Except at finitely many places all
coefficients of the numerators and denominators are integral.
There $v(f_Q(P))<0$ implies $v(T_j(P))=0$ for every $j$ and hence
an **exact** match of rays. At each exceptional finite place, as
soon as $-v(f_Q(P))$ is sufficiently large, every nonconstant
denominator term has strictly positive valuation, and all numerator
values have an explicit lower valuation bound. A monic equation
$Z^m+\sum_{l<m}a_lZ^l=0$ gives
$v(Z)\ge\min_{l<m}v(a_l)/(m-l)$ for a nonzero root, by comparing
the leading term. Applying this also to the inverse bounds
$|b v(w_j(P))-d_j v(f_Q(P))|$ by computable constants. Since some
$d_j\ne0$, increasing the explicit threshold ensures a ray match
within $\eta$. For example if the vector error has maximum norm at
most $C_0$, it suffices to have
$(-v(f_Q(P)))\max|d_j|>2C_0(1+1/\eta)$ by normalizing the two
vectors and using the triangle inequality. These estimates include
bad primes dividing the orders in question.

In case 1 we have now bounded the denominators of $f_Q(P)$ at a
fixed finite set of places and proved integrality at every other
finite place. Its archimedean bounds give an effective finite list
in a fractional ideal of $K$. Each fiber of $f_Q$ is effectively
finite, as required.

In case 2 no good prime can occur in group $i$. Indeed any such
prime requires a pole of some $f_Q(P)$ by the second bullet, hence
a match by the third. At the bad primes in that group every
$-v(f_Q(P))$ is bounded above. So is $-v(f(P))$, and the second
bullet and the monic root bound control $|v(w_j(P))|$ for each
$j$. This bounds every exponent $uk_i$ in that group and hence
$B_i$. The bound $e<B_i^{14}$ finishes the argument.

Finally the denominator of the normalized grid determines its
primitive scale, or one may clear the rational root coordinates
and divide by their common gcd. Thus finite points and bounded
centers both give effective finite lists. The proof uses all
possible branches, including several branches with the same ray.
It does not require the primes in a group to give a common residue
point on the curve.
