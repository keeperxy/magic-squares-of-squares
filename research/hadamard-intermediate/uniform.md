# Bounding the gap product independently of all three slopes

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
This is a finiteness argument. It does not show that the finite set
is empty. It uses the [three intermediate Hadamard hypotheses](README.md),
including the actual rational circle squares. It has no restriction on
the number of prime divisors in a group.

**Proposed theorem.** There is an absolute effective bound on
$$
                   G=\sum_i n_i\log P_i .
$$
Consequently there is an effective finite search for all primitive
grids in this case. The [explicit estimate](gap-bound.md) is
$G<2^{384}$ using natural logarithms. The [center bound](../three-prime-bound/)
uses a direct height bound on the quartic for the last step.

The main point is [an interpolation lemma](interpolation.md).
Fixing the algebraic coefficients at the actual phase product
makes the vanishing conditions constant subspaces. This lets us take many
derivatives before substituting the actual phases. On the dual side a
Wronskian bounds the total pole orders at the two ends of the cover.
Two independent sets of linear forms suffice at low orders. At high
orders we use four.

## 1. Parameters

Use $w_j$, $H_i$, $o_i$, $\alpha_i$ and $B$ as in the
[finite proof](README.md), always taking the determinant $B$ for
partition zero. Put
$$
 m=\prod w_j,\quad v=w_0w_1,\quad b=B/4,\quad
 x_i=k_i\log P_i,\quad g_i=n_i\log P_i,\quad
 l_i=2\alpha_i-1,\quad z_i=l_i g_i,\quad S=\sum_i 1/l_i .
$$
Here $b$ denotes the determinant value, not an offset. At each
$p^u\parallel P_i$ use the place where $m$ has a zero, of order
$2un_i$, and its conjugate, where it has a pole of that order.
In particular $h(m)=G$ in absolute logarithmic height.
We first work for $s=\min_i\alpha_i$ sufficiently large. The
[previous height bound](quantitative.md) handles any bounded range
of $s$.

Use the [Vieta estimate](../three-near-full/README.md#3-keeping-the-gap-contribution-throughout-vieta-iteration)
$$
 (z_i-z_j)^2\le(G+\log5)(z_i+z_j).
$$
Since $G\ge\log5$ and $G/S$ is a weighted mean of the $z_i$, this gives
$$
             z_i=(1+O(\sqrt S))\,G/S,\qquad
             4Lx_0/G=2L/S+O_L(1/\sqrt S)                    \tag{1}
$$
for fixed $L$. Indeed $Z=\max z_i$ satisfies
$Z-G/S\le2\sqrt{GZ}$, hence $\sqrt{Z/G}\le1+\sqrt{1+1/S}$.
No comparison of the individual gap sizes is needed.

Fix
$$
 L=24,\quad n=4L,\quad q=\lfloor 45/S\rfloor,\quad
 T=\lfloor0.79q\rfloor,\quad r=\lfloor q/128\rfloor .
$$
In particular $q$ grows with $s$, and $q/l_i\le45$.
Only the jet indices $j=0,\ldots,44$ can have positive weight
$$
                         a_{ij}=\lceil q-j l_i\rceil .
$$

## 2. A curve with twelve marked points

Use $M$ as an indeterminate. The identity
[§5, (3)](README.md#5-the-pair-determinant) gives a point
$(V,Y)=(v,b)$ at $M=m$ on
$$
 Y^2=(V+V^{-1})^2-1+(M/V+V/M)^2/4
     =A V^2+3/2+C V^{-2},
 \quad A=1+1/(4M^2),\quad C=1+M^2/4.                       \tag{2}
$$
Over the algebraic closure of $\mathbf Q(M)$ this is a genus-one
curve. The polynomial for $(VY)^2$ is a quartic with four simple
nonzero roots since $AC\ne0$ and $9/4-4AC\ne0$ generically.
The map $V$ has two simple poles and two simple zeros. Let $D$ be
$L$ times their sum. A basis of the space with poles bounded by $D$ is
$$
 \mathcal B=\{V^j:-L\le j\le L\}
 \ \cup\ \{Y V^j:1-L\le j\le L-1\}.
$$
Independence follows from the quadratic extension and the count
$n=4L$ from Riemann–Roch. Regard evaluation of this basis as a
column. At a pole of $V$ first multiply the column by $V^{-L}$,
at a zero by $V^L$, and elsewhere use it as it stands. A jet of
index $j$ is the column of coefficients of the $j$th power of a
local parameter in this regular frame.

We use six pairs of points, two pairs for each partition. For
each partition one pair corresponds to $H_i$ and the other to
$-H_i$. The points have the following description.

* For partition zero take the points over $V=\infty$ when slots
  $0,1$ have poles, and over $V=0$ when slots $2,3$ have poles.
  The two leading values are $\pm\sqrt A$ for $Y/V$ and
  $\pm\sqrt C$ for $VY$, respectively. Use $1/V$ and $V$ as
  parameters.
* For partition one with poles in slots $0,2$ take
  $V^2+(M-1)V+M=0$ and $Y=-(V^4+1)/(V(V^2-1))$.
  For partition two with poles in slots $0,3$ take
  $V^2+(M+1)V-M=0$ and the opposite sign in that expression
  for $Y$. For the reversed orientations replace $(M,V)$ by
  $(1/M,1/V)$, keeping $Y$. Use the difference from the indicated
  $V$-value as parameter.

Here and below the choices specify algebraic functions of $M$.
For the mixed partitions the displayed quadratics come from
$M=-V(V-1)/(V+1)$ and $M=-V(V+1)/(V-1)$, respectively.
They can be checked by putting $w_0=F$, $w_1=V/F$ and expanding
at $F=\infty$ with $V$ fixed. The differences $w_j-w_j^{-1}$
in slots 2 and 3 are
$$
 F(1-1/V)+(V-1)/F,\qquad F(1+1/V)-(1+V)/F .
$$
In the first mixed case take the large root in slot 2 and the
small one in slot 3. For difference $d$ the corresponding doubled
real parts are $d+2/d+O(d^{-3})$ and $-d-2/d+O(d^{-3})$.
Substitution in $Y=R_1(R_3-R_2)-R_0(R_3+R_2)$ cancels the
$F^2$ term and gives the stated constant. Switching both roots
negates it. Inverting all phases preserves the determinant.
This also verifies the listed points directly in (2).

The four polynomials for the mixed $V$-values are distinct monic
irreducible quadratics over $\mathbf C(M)$. Their discriminants
are $1-6M+M^2$ and $1+6M+M^2$ for the respective partitions in
either orientation. Thus all twelve points are distinct. They
are defined over the cover $\mathcal Y$ obtained by adjoining
the four radicals
$$
 \sqrt{1+4M^2},\qquad \sqrt{4+M^2},\qquad
 \sqrt{1-6M+M^2},\qquad \sqrt{1+6M+M^2}.                   \tag{3}
$$
Use its smooth projective model. The radicands have disjoint simple
roots. This is a geometrically connected cover of degree $b_0=16$,
split with rational branches over both 0 and infinity. Denote the
two reduced fibers by $Z_0,Z_\infty$. The involution $\sigma$
changing all four radical signs exchanges both points in each pair.

All the required facts persist at the actual $M=m$. Indeed
$|m|=1$ and $m$ is not a root of unity by its finite valuations.
The radicands in (3) and $AC$ are nonzero there, and
$9/4-4AC=-(m+1/m)^2\ne0$. For clarity, the four mixed quadratics
have coefficient pairs (linear, constant)
$$
             (m-1,m),\ (1-m,m),\ (m+1,-m),\ (-m-1,-m).
$$
A common root within either equal-constant pair would require
$m=\pm1$. Across the pairs subtraction forces $V=\pm m$ or
$V=\pm1$, and substitution rules out the corresponding candidate
since $m\ne0$. Also $V=0,\pm1$ is impossible. A zero of the
listed $Y$ would give $V^4=-1$. The modulus-one relation for
$m$ in §2 would then require $|V-1|=|V+1|$, impossible.
Thus the mixed local parameters are valid and all twelve points
remain distinct.

Any collection of initial jets at distinct marked points, of total
length strictly below $n$, is independent. Indeed the kernel of the
evaluation map is given by subtracting those points with their
multiplicities from $D$. Its dimension is exactly the remaining
degree by Riemann–Roch.

## 3. Which points occur at the center primes

At the zero of $m$ for a prime of group $i$, the orientation is $H_i$.
At the conjugate place it is $-H_i$. There is one **specified**
choice of a point in the corresponding pair as a Laurent expansion
in $m$ at zero, or in $1/m$ at infinity. It works for all primes of
the group. We explain the precision, including a bounded loss in
units of the gap valuation.

At the zero, measure orders in units $2un_i$, so $m$ has order one.
In the local calculation of [§2](README.md#2-an-identity-for-a-whole-unbounded-interval)
write $z=w_o/w_r$ for the ratio to the ordinary partner and $X$
for the other parameter. Then $z$ has order one and $X$ has order
$l_i$. At $X=0$, with $p',q'$ the two remaining slots,
$$
 M_0=\frac{z}{(A_{p'}+B_{p'}z)(A_{q'}+B_{q'}z)} .
$$
Here $A_j,B_j$ are the offset coefficients of that calculation.
All leading constants are signed powers of two. Thus $M_0=m$
has a unique small solution for $z$ by formal inversion, with
dyadic coefficients. The actual $z$ agrees with that solution to
relative order at least $l_i$, by the unit equations for $K_j$.
This follows also by subtracting the equations in
[the boundary calculation](effective.md#2-boundary-rays-that-no-complete-curve-can-have).

For the aligned partition $V$ or $M/V$ equals $1/(2X)$.
Consequently the indicated parameter at the marked point has
order $l_i$ or $l_i+1$. The sign of the leading value of the
regularized $Y$ is obtained by setting $X=0$ in the determinant
after multiplication by $1/V$ or $V$. For a mixed partition $V$
is a product of an opposite pair, of the form
$-z^\epsilon/(A_jK_j)$ with $\epsilon=0$ or 1. Its value at
$X=0$ is one of the listed roots by the computation in §2.
Its ratio to this marked value $V_0$ at $m$ differs from one
by order at least $l_i$. The same relative estimate holds under
inversion at the conjugate place. In particular $V-V_0$ has
order at least $l_i-1$ since $|\operatorname{ord}V_0|\le1$.

The same substitution gives the stated branch of $Y$. Indeed $Y$
has no negative $X$ powers in the mixed case by (2), and its
coefficient at $X^0$ is the calculation with $F$ in §2, or its
inversion. In checking the sign of the determinant in the regular
frame, each monomial uses at most four factors $w_j^{\pm1}$.
Its starting degree in $Q=z/2$ is at least $-6$ by (1) of the
local calculation. After cancellation of negative $X$ degrees,
the error from positive degrees has order at least $l_i-6$.
Replacing $z$ in the degree-zero coefficient has the same lower
bound. This determines the leading sign at every odd prime for
large $s$. At the conjugate place invert all phases.

Explicitly the choices at zero are as follows. In the first two
rows $\sim$ gives the leading Laurent term. In the other rows
the limit of the marked $V$ distinguishes the two roots, with $Y$
as in §2. Use $(M,V,Y)\mapsto(1/M,1/V,Y)$ for infinity.

| pole slots | exception in the first listed slot | exception in the second listed slot |
|---|---|---|
| $0,1$ | $Y/V\sim -1/(2M)$ | $Y/V\sim 1/(2M)$ |
| $2,3$ | $VY\sim-1$ | $VY\sim1$ |
| $0,2$ | $V\to0$ | $V\to1$ |
| $0,3$ | $V\to0$ | $V\to-1$ |
| $1,2$ | $V\to0$ | $V\to1$ |
| $1,3$ | $V\to0$ | $V\to-1$ |

For the first line put $y=w_1/w_0$. At the boundary the leading
functions are $M=y/(1-y^2)$ and $Y/V=(1+y^2)/(2y)$. For the
second put $y=w_3/w_2$ to obtain $M=4y/(1-y^2)$ and
$VY=(1+y^2)/(1-y^2)$. In each line $y$ becomes large for the
first exception and small for the second. In the mixed lines the
ratio of the pole in the second slot to that in the first is,
respectively, $1-1/V$, $1+1/V$, $1-1/V$, $-1-1/V$ at the boundary.
These identities follow by keeping the leading pole terms in the
two offset equations and the determinant.

In particular $Y_0$ at every mixed marked point has order $-1$,
by its displayed formula and the monic equations. Near $V_0=\pm1$
in the sense of leading terms, $V_0\mp1$ starts with a signed
power of two times $m$ or $1/m$ and $V_0^4+1$ starts with 2.
In the aligned frame the leading value of the regularized $Y$
has order $-1$ or 0. All the indicated leading coefficients
are units at every odd prime.

Write $h=V-V_0$ in the mixed case. For $j\ge1$ the coefficient
of $h^j$ in $Y^2/Y_0^2$ has order at least $-j-2$, by expanding
(2) and using the lower bounds $-2$ for the orders of $A,C$,
$-1$ for $V_0^{\pm1}$ and $+2$ for $Y_0^{-2}$. The square root
series at one has only dyadic denominators, so the coefficient of
$h^j$ in $Y$ has order at least $-1-3j$. In the aligned frames
the same estimate holds for the regularized $Y$ by expanding
the square root of the corresponding quartic in the parameter
at zero. For $V^a$ the mixed expansion costs at most $|a|+j$
orders at index $j$. The entries containing $Y$ have $|a|\le L-1$.
Thus every term of index $j$ in the actual regular frame has order
at least
$$
                          -L+(l_i-4)j .                       \tag{4}
$$
This bound increases with $j$ and applies to the entire tail
starting there. The expansions converge to the actual branches
by the leading sign calculation and uniqueness of the close square
root at odd primes.

## 4. Small sections and a nonzero value

Write $m=a_*/b_*$ in coprime Gaussian integers, so
$|a_*|=|b_*|=\exp(G)$. Write $\Delta_\nu(M)$ for the four
radicands in (3) and $\Delta(M)$ for their product. Work with
the algebra
$$
 \mathcal A=\mathbf Q(\mathrm i)[\beta_1,\ldots,\beta_4]/
         (\beta_\nu^2-b_*^2\Delta_\nu(m):1\le\nu\le4).
$$
It is free of dimension 16 with basis $\beta_I$ of squarefree
products. After extension to $\mathbf C$ it is the product of
the 16 fields of values at the lifts $P$ of $m$, each identified
with $\mathbf C$ by $\beta_\nu=b_*\sqrt{\Delta_\nu(m)}$ using
the indicated lift. No irreducibility at $m$ is required.

Write $E_I(M)$ for the corresponding products of radicals on
$\mathcal Y$. A basis of functions with poles bounded by
$T Z_\infty$ consists of
$$
                 M^j E_I(M),\qquad 0\le j\le T-|I|.
$$
Indeed the sign projections for the Galois group preserve the pole
bound and separate these summands over $\mathbf C(M)$. A rational
multiplier of $E_I$ cannot have a finite pole. Even at a branch
point the zero of the radical has order at most one while a pole
of the multiplier there would have order at least two. The bounds
at infinity give the asserted degrees.

Use an $n$-vector $F$ in this basis with coefficients in
$\mathcal A$. Impose the constant coefficient conditions of the
[interpolation lemma](interpolation.md) in $\mathcal A$, using
$\beta_\nu/b_*$ for the radical values at the fixed point.
These equations over $\mathbf Q(\mathrm i)$ become the direct
sum of the 16 separate systems for $\mathcal V_P$ after extension
to $\mathbf C$. The number of scalar coordinates is
$N\le16^2 n(T+1)$. The entries of the defining matrix after
clearing denominators are Gaussian integers of logarithmic size
$O(q+G)$. Indeed the algebraic coefficients are fixed rational
expressions in $a_*,b_*,\beta_\nu$, with bounded exponents
since the jet indices are at most 44. Denominators are nonzero
in every component by §2. The expansions at zero and infinity
on $\mathcal Y$ are products of at most four binomial series
with dyadic coefficients. The [explicit estimate](gap-bound.md)
gives the details.

Set $c(h)=\mathcal B(v,b)^{\mathsf T}h$ for $h\in\mathbf C^n$.
This functional is nonzero since the basis includes 1.
By the lemma, simultaneous vanishing of the first $r$ Taylor
coefficients of $c(F_P)$ at $P$ in **every** component imposes
codimension $16r$ on the complex kernel, where $F_P$ denotes
the component of $F$ at $P$. The constant coefficients in $F_P$
are held fixed while taking these Taylor expansions.

Let $d$ be the nullity and retain $N-d$ independent rows of the
matrix with maximum absolute entry $A_0\ge1$. For Gaussian integer
inputs with both coordinates in $[0,Z]$, some fiber has at least
$$
                  (Z+1)^{2N}/(6N A_0 Z)^{2(N-d)}
$$
points. Choose $Z=\lceil(6NA_0)^{N/(16r)}\rceil+1$ so this
exceeds $(Z+1)^{2(d-16r)}$. The differences from a fixed point
of the fiber span dimension greater than $d-16r$, since
projection onto a suitable set of coordinates is injective on
any complex affine subspace of its own dimension. Thus some
difference $F$ has a nonzero scalar jet in some component $P$.
It has Gaussian integer coordinates of logarithmic size $O(q+G)$.

For $0\le k<r$ define
$$
            \partial_k f=[h^k] f(M(1+h)),
$$
expanding each radical at its given branch. At $P$ this computes
the $k$th Taylor coefficient times $m^k$. For the component and
some $k<r$ found above the algebraic number
$$
       J=\Delta(m)^k\,
               \mathcal B(v,b)^{\mathsf T}(\partial_k F_P)(P)
                                                               \tag{5}
$$
is nonzero. The operator acts only on the variable $M$, leaving
the values of the $\beta_\nu$ in the coefficients unchanged.

## 5. The size of (5)

At zero the operator $\partial_k$ preserves every lower power
bound on a Laurent series. It multiplies the coefficient of $M^j$
by $\binom{j}{k}$ for any integer $j$. At infinity this also
preserves the filtration after the regularization by $M^{-T}$.
In particular the constant subspace conditions of the lemma hold
unchanged for $\partial_k F_P$ at the two ends.

For a basis monomial,
$\Delta(M)^k\partial_k(M^j E_I(M))$ is $E_I(M)$ times a polynomial
of degree at most $j+8k$ with dyadic coefficients. Indeed in each
radical factor expand
$$
 \left(1+\frac{\Delta_\nu(M(1+h))-\Delta_\nu(M)}
                     {\Delta_\nu(M)}\right)^{1/2}
$$
by the binomial series. The positive powers of $h$ in the numerator
require at most $k$ such factors. All denominators in $M$ cancel
and the degree bound follows. A common dyadic denominator divides
$2^{2k}$, by $v_2(k!)\le k$ and summing the orders used in the
individual binomial factors. The sums of absolute coefficients
are bounded by $\exp(O(q))$ from the fixed polynomials, the factor
$(1+h)^j$ and $k<r$. In particular no $k!$ loss is needed.

After multiplying (5) by $2^{2k+2}$, all places outside the center
are integral. Indeed $v,m$ are units there, $4b$ is an integral
Laurent expression and the radicals are integral. The $\beta_\nu$
are integral everywhere at finite places. All archimedean
absolute values are at most $\exp(O(q+G))$, since $|m|=|v|=1$,
$|b|\le 2$ by (2), and $|\beta_\nu|\le4\exp(G)$.

Consider any place over a center prime, in the order units of §3.
At a zero of $m$ the lift $P$ lies on a definite branch $x$ over
zero in the local expansion. At a pole use its branch over infinity.
Indeed the radical expansions at these ends have dyadic coefficients
and distinct leading signs at every odd prime. The radicals frozen
in the coefficients are exactly $b_*$ times the radical values
at this same lift. Thus at every such place the marked jets used
in the conditions at $x$ correspond to the actual choices of §3.
In particular the choice can vary with the place in the splitting
field without changing the construction of $F$.

Choose the regular frame of §2 at that marked point. For an
index $j$ of positive weight the contraction of $\partial_k F_P$
with the frozen jet column vanishes through degree $a_{ij}-1$,
after regularization by $M^{-T}$ at infinity. Each coefficient of
the vector series is integral at the odd prime, since the $\beta_\nu$
are integral and the scalar series have dyadic coefficients.
Thus specialization to $M=m$ and multiplication by the actual
parameter to the jet power give order at least
$a_{ij}-L+(l_i-4)j\ge q-L-4j$ by (4), still in the regular frame.
The tail begins at $\lceil q/l_i\rceil\le45$ and satisfies the
same lower bound with that index by (4). The loss at each end
is at most $L+180=204$. The prefactor $\Delta^k$ costs at most
$8k$ orders at infinity, none at zero.

Finally undo the regular frame. Only partition zero requires
this step. There it costs $L|\operatorname{ord}v|$ in ordinary
prime valuations, at most $4Luk_0$ at each of the two places.
In particular, writing $J'=2^{2k+2}J$ and normalizing finite orders
by $\operatorname{ord}p=1$, the bounds over the two places are
$$
\begin{aligned}
 \operatorname{ord}_{m\ {\rm zero}} J'
     &\ge 2un_i(q-204)-4Luk_i[i=0],\\
 \operatorname{ord}_{m\ {\rm pole}} J'
     &\ge 2un_i(q-T-8k-204)-4Luk_i[i=0].
\end{aligned}
$$
All extensions of each place satisfy the corresponding bound.
Each of the two places of $\mathbf Q(\mathrm i)$ has weight
$1/2$ over the split rational prime. The product formula and the
archimedean bound therefore give
$$
              (2q-T-8k-408)G-4Lx_0\le O(q+G).                 \tag{6}
$$
By (1) the coefficient of $G$ after absorbing $4Lx_0$ on the left
is at least
$$
             (2-0.79-8/128-48/45)q-O(\sqrt q+1).
$$
The leading coefficient is greater than $0.08$. Thus $G$ is
bounded absolutely. The conclusion also holds for bounded $s$
by the previous height bound, completing the main assertion.
The [numerical version](gap-bound.md) gives explicit constants
for the whole argument.


## 6. The bounded gap case

A bound on $G$ gives finitely many $P_i,n_i$ and finitely many
$m$, since $m$ has height $G$ and degree at most two. Alternatively
enumerate the Gaussian prime factors in the gap product with their
orientations and the possible units. At any such $m$ the quartic
in (2) still has four simple nonzero roots: $A=0$, $C=0$ and
$9/4-4AC=0$ would require respectively $m^2=-1/4,-4,-1$,
all excluded by the complex modulus or the finite valuations.
Thus we have a fixed genus-one equation with $v$ and $b$ integral
outside the finite set of primes over $2\prod P_i$.
Siegel's theorem on integral points already gives finiteness.

For effectivity one may instead use the standard effective
two-variable $S$-unit theorem. Here is the reduction, so the
external input required is just the effective solution of
$u+v'=1$ in units outside a given finite set of places of a
number field. Split the quartic over a number field and enlarge
the set to make the leading coefficient, all roots $\beta_j$
and all nonzero pair differences units. Outside this set the
factors $v-\beta_j$ are pairwise coprime and their product is a
square times a unit. Thus each nonzero factor has even valuation
there. There are finitely many effective square classes with this
property. For example enlarge the set by primes generating the
ideal class group so the localized ring is principal, then use
the finitely generated group of units modulo squares. Adjoin
square roots of representatives for these classes, so that
$v-\beta_j=y_j^2$ with integral $y_j$ outside the enlarged set.
A zero factor gives a known $v$ and can be set aside.

For any distinct $j,k$, the two numbers $y_j\pm y_k$ are units
outside that set since their product is a unit. The identity
$$
  \frac{y_1-y_2}{y_1-y_3}+\frac{y_2-y_3}{y_1-y_3}=1
$$
determines a finite effective list for the first quotient $u$.
Writing $d=y_1-y_3$ gives
$2y_1=d+(\beta_3-\beta_1)/d
=ud+(\beta_2-\beta_1)/(ud)$.
As $u\ne0,1$, this bounds the choices of $d$ and then of $v$.
The prime orders of $v$ recover $k_0$ from the aligned group
since its nonzero absolute order there is either $4uk_0$ or
$2u(2k_0-n_0)$ for $p^u\parallel P_0$. Finally
$e<(P_0^{k_0})^{14}$ by the
[block comparison](../three-near-full/README.md#4-explicit-block-bounds).
This gives an effective finite list of centers and hence of primitive
grids. The estimates here alone do not rule out an individual
center on that list.
