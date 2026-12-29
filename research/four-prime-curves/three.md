# Three independent rays on a fixed signed curve

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**

Use the [signed-root surface](nonfull.md#1-statement) with slots
$a,b,c,d$, offsets $(a,b,a+b,a-b)$ and
$$
             w_j=Z_j^2,\qquad w_j-w_j^{-1}=2\mathrm i D_j .
$$
A ray is a nonzero vector of pole orders of the $Z_j$ on the smooth
projective normalization, divided by its maximum absolute entry and
taken up to overall reversal. At least three entries have magnitude
one. Call the ray full if all four do. Otherwise the remaining slot
is the omission. It is balanced if the omitted entry is zero and
strictly intermediate otherwise.

**Theorem.** Let $X$ be a given geometrically irreducible curve on
this surface over a number field. Suppose its rays are exactly three
independent directions and, after column switches $Z_j\mapsto\mathrm i/Z_j$,
their common normal has strictly positive entries. The primitive
proper grids on $X$ with Gaussian rank three and $\omega(e)\le4$
form an effectively finite set.

In particular the character constant need not be torsion. For a
torsion constant the new case here is **two strictly intermediate
groups and a balanced group**, allowing several primes in any
group. The [three-prime balanced exclusion](../two-intermediate-balanced/)
uses individual primes.

## 1. The constant and the actual rows

If $X$ differs from a conjugate over $\mathbf Q(\mathrm i)$ or from
its image under $Z\mapsto1/\overline Z$, the points in question
lie in their effectively finite intersection. Hence assume both
invariances. Also assume the offsets are nonzero and distinct up to
sign as functions, as required at a proper grid. Let $h=(A,B,C,D)$
be the primitive positive integral normal. Its character has zero
divisor, so
$$
                 Z^h=\kappa\in\mathbf Q(\mathrm i)^\times .
$$
We may assume $|\kappa|=1$ by the points sought.

First suppose $\kappa\notin\mu_4$. There is an odd place at which
it has a pole. By the [local graph lemma](local.md) every projective
vertex of the section $[-1,1]^4\cap h^\perp$ occurs as a boundary
ray. With only three opposite vertex pairs,
[the vertex count](boundary.md#4-counting-the-necessary-cuts)
forces $h=(1,1,1,1)$. The three directions are the partitions
into two pairs, with two pluses and two minuses.

Let $S$ consist of the Gaussian places over 2 and over every
rational prime in the support of $\kappa$. Outside $S$ every
nonzero row is full, since the four
entries sum to zero and three are extreme. The actual rows cannot
use all three full directions outside $S$. They would already span
$h^\perp$, and a row at a pole of $\kappa$ lies outside it.

Choose a missing partition and use one pair product $v=w_jw_l$
from it. At either other partition the pair cancels, so $v$ is an
$S$-unit. It is nonconstant on $X$ by the boundary ray of the
missing partition. Use the pair containing $a$ and the
[pair determinant](../hadamard-intermediate/README.md#5-the-pair-determinant),
including the sign change there for the pair $a,d$. The second
product is $s/v$ with $s=\pm\kappa^2$. Write
$x=(v+v^{-1})/2$, $y=(s/v+v/s)/2$. The determinant gives a square
$$
 H^2=\begin{cases}
 4x^2+y^2-1 & \text{aligned},\\
 (1+x-y)^2+4(1+x)(1-y)& \text{mixed}.
 \end{cases}
$$
After multiplication by $4s^2v^2$ these are quartics in $v$.
In descending order their coefficients are
$$
 \begin{aligned}
 &(4s^2+1,0,6s^2,0,s^2(s^2+4)),\\
 &(s^2-6s+1,12(s^2-s),24s^2-6(s^3+s),12s^2(1-s),
                  s^2(s^2-6s+1)).
 \end{aligned}
$$
Both discriminants are $2^{12}s^6(4s^2+1)(s^2+4)(s^2+1)^4$
by the [quartic formulas](../two-intermediate-full/uniform.md#5-from-bounded-gaps-to-a-finite-search),
allowing reversal. The leading coefficients and discriminants
are nonzero by $|s|=1$ and the pole of $s$. The square root is
integral outside $S$ by its square. The
[effective two-variable unit equation reduction](../hadamard-intermediate/uniform.md#6-the-bounded-gap-case)
gives an effective finite list of $v$ for each of the three choices.
Take their finite fibers on $X$.

Now suppose $\kappa\in\mu_4$. The zero-level part of the
[local graph lemma](local.md#5-unit-constants-and-actual-rows)
applies at **every** odd prime. Each
nonzero row at a grid is exactly a boundary ray after normalization,
even at the finitely many places of bad reduction. Indeed the
valuation graph away from the origin consists of straight rays for
positive $h$, so an occupied direction continues to infinity.
Rank three therefore gives exactly three nonempty groups, one per
ray. By the [endpoint](../endpoints/) and
[one-wide-row](../one-wide-row/) results at least two groups are
strictly intermediate.

If the third is full, the [two-wide result](../two-wide-full/)
gives orthogonal sign rows and intermediate magnitudes at least
three quarters of the widths. If all three are strictly intermediate,
the [repeated-direction result](../repeated-directions/) gives
orthogonal signs and the [slope bounds](../hadamard-intermediate/)
give magnitudes above two thirds of the widths. In either case
switch columns by the missing Hadamard row, making the three sign
rows the three partitions. The [three-ray residue obstruction](../hadamard-intermediate/effective.md#2-boundary-rays-that-no-complete-curve-can-have)
now applies on the image curve in the $w_j$. The map of projective
normalizations is finite and onto. The orders of the $w_j$ upstairs
are twice the orders of the $Z_j$ and also the orders downstairs
times the ramification index. Thus the ray set is unchanged.
This leaves only the balanced case.

## 2. Marks and degrees in the balanced case

All three rays are now nonfull. At a point with pole vector $k r$,
$k>0$, the ordinary offsets have leading multipliers $m_j$ given by
[the omission table](nonfull.md#1-statement). Fix one orientation
$r$ per ray. Its mark consists of the values of
$$
                \eta_{jl}=Z_j^{r_j}/Z_l^{r_l}
$$
on the ordinary pairs with $|m_j|=|m_l|$. There are three pairs
at a corner omission and just the corner pair at an edge omission.
Their squares are $r_jr_l m_j/m_l=\pm1$, so these values lie in
$\mu_4$. Use the same functions at the opposite orientation.
The real structure exchanges the two ends and preserves the values.

Discard the effectively finite set of singular affine points.
If the total number of marks, counted separately on each ray, is
at least five, the [one-pole function argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively)
gives effective finiteness. Choose a point of the fixed orientation
for each mark. Impose proximity for every ratio in that mark.
Distinct marks on a ray differ on some pair by a sign and therefore
need different rational primes. Distinct rays also need different
primes. With four primes some point is missed, giving a bounded
one-pole function and effectively finite fibers. We can thus assume
that at least two rays have just one mark, and the third has at
most two.

Let $K_r$ be the sum of $k$ at all points of pole vector $kr$.
The sum at the other end is identical. If a pair has the same
value $\alpha$ at every mark on $r$ with omission $o$, then
$$
  4(1-|r_o|)K_r\ \le\ \deg\eta_{jl}
          =\sum_q K_q |r_j q_j-r_l q_l| .                     \tag{1}
$$
Indeed at both ends $\eta_{jl}-\alpha$ vanishes to order at least
$2k(1-|r_o|)$. The exceptional offset divided by an ordinary one
has at least that order, and dropping the inverse terms in the
oriented phase equations costs relative order $4k$. Squaring the
ratio changes no order of contact with its nonzero value. The
function cannot be identically $\alpha$ by distinctness of the
absolute offsets. Counting poles gives the equality.

## 3. Edge omissions come in pairs

Use the valuation $v_2(2)=1$ on algebraic constants. At a boundary
point $Q$ write $Z_j=t^{-d_j}(u_j+O(t))$ in a local parameter, and
$z_j=v_2(u_j)$. Write $d=d(Q)$ and $z=z(Q)$. Weil reciprocity
applied to pairs of coordinates gives
$$
                   \sum_Q d(Q)\wedge z(Q)=0 .                  \tag{2}
$$
In detail the local symbol of two functions $f,g$ with orders $m,n$
and leading coefficients $u,v$ is $(-1)^{mn}u^n/v^m$. Its product
is one, and taking valuations gives (2). One can see the valuation
identity directly by taking the norm of $g$ down to the $f$-line.
Over $f=0$ the leading coefficient of that norm is, up to sign,
the product of $v^m/u^n$, by multiplying the $m$ local expansions
over each point. Over infinity use $1/f$ instead. For each other
fiber the order of the norm is the sum of the orders $n$. Factoring
the resulting rational function on the line and comparing its
leading coefficients at zero and infinity gives the identity.

Scaling $t$ changes $z$ by a multiple of $d$. Normalize one
ordinary coordinate to have leading coefficient of valuation zero.
At a corner omission the three ordinary valuations are then zero,
and so is the remaining one by $h\cdot z=0$. At an edge omission
orient $r_b=1$ and normalize at $b$. Both corner valuations vanish.
If $c$ is omitted, the multiplier of $d$ has magnitude two,
so $z_d=r_d/2$ and $z_c=-(D/C)z_d$. If $d$ is omitted,
$z_c=r_c/2$ and $z_d=-(C/D)z_c$. At the opposite end these
valuations change sign together with the pole vector. Taking the
two corner components against slot $d$ in (2) gives
$$
 \sum_{o=c} K_r r_d (r_a,1)
          -\frac CD\sum_{o=d} K_r r_c (r_a,1)=0 .              \tag{3}
$$

For each fixed $r_a=\pm1$ the line
$Cx+Dy=-Ar_a-B$ has at most two nonfull endpoints in the
square $[-1,1]^2$. The vectors $(1,1)$ and $(-1,1)$ are independent,
so (3) forbids a singleton for either sign. There are thus zero or
two edge omissions. In the latter case the two have identical
corner signs in this orientation.

## 4. The moment condition at a corner axis

In the applications below $b$ is ordinary everywhere and some
pair involving $b$ has a unique value on its ray. Put
$$
        M_{jl}=\sum_r K_r r_jr_l,\qquad j,l\in I=\{a,c,d\}.
$$
We record the [axis calculation](nonfull.md#3-symmetries-forced-by-a-smooth-point-on-an-axis)
in the form needed when an inversion might preserve $X$.
The triple $(M_{ac},M_{ad},M_{cd})$ is a sum of terms
$$
            -\rho(s_as_c,s_as_d,s_cs_d),\qquad
                  \rho>0,\quad s_j\in\{1,-1\},                \tag{4}
$$
where each term satisfies at least one of the following conditions.

* The signed sum $A s_a+C s_c+D s_d$ vanishes.
* There is an inversion $Z_j\mapsto\lambda_j/Z_j$ preserving $X$,
  with $\lambda_j=\pm1$ and $\lambda_j\lambda_l=s_js_l$ on $I$.

Here and below the linear conditions on $h$ also work after column
switches and nonzero rational rescaling. The character itself always
uses the integral switched weights and a constant in $\mu_4$.

For clarity, the difference between the zero degrees of
$w_j/w_l-1$ and $w_jw_l+1$ is $-4M_{jl}$ by counting poles.
Their product is $2\mathrm i w_j(D_j-D_l)$. Neither function has
a boundary zero. Such a zero would require equal absolute orders
and equal leading offsets, whereas $D_j-D_l$ is a nonzero multiple
of the everywhere ordinary $b$. At an affine point with $b=0$
and $a\ne\pm1$ write
$w_j=s_j t^{2s_j}$ on $I$ with $t=Z_a$, $s_a=1$.
The local difference of zero orders is then $s_js_l$ times the
order of $b$. At $a=\pm1$ the
[local order calculation](nonfull.md#4-degrees-seen-from-a-corner-axis)
gives either zero differences or the same pattern with a positive
common factor and a vanishing signed sum.

At a point of the first kind with nonzero signed sum, the
character on the axis is a fourth root of unity times a nonzero
power of $t$. Thus $t$ is torsion and the character fiber is
smooth there. If the order of $t$ is divisible by eight, Galois
conjugation over $\mathbf Q(\mathrm i)$ can negate $t$, flipping
the three slots of $I$. By uniqueness of the component at the image
this preserves $X$, impossible by the fixed pair involving $b$.
Otherwise write $t=\xi t_0$ with $\xi\in\mu_4$ and $t_0$ of odd
order. Inverting $t_0$ by Galois conjugation gives the inversion
in (4). Indeed $Z_j=\xi_j t^{s_j}$ with $\xi_j^2=s_j$ on $I$,
so $\lambda_j=s_j\xi^2$ there, and $\lambda_b=Z_b^2=\pm1$.
The inversion negates all offsets and sends the character fiber
to itself since both points belong to it. Smoothness at the image
again gives invariance of $X$. This proves (4).

Every such inversion must satisfy
$$
               \lambda_j\lambda_l=r_jr_l m_j/m_l              \tag{5}
$$
for each pair having just one value at a ray, since it sends the
ratio to $\lambda_j\lambda_l/\eta_{jl}$.

## 5. Only corner omissions

A balanced ray acts by flipping its omitted slot up to simultaneous
sign, by the [branch rotation](nonfull.md#2-rotations-at-an-individual-branch).
Thus two rays omitting the opposite corner would both acquire two
marks. If just one ray omits the opposite corner, it acquires two
marks and the other two must have one each. The rotation at that
opposite omission cannot have odd gap, since it would split both
single marks. With even gap the shift by odd powers of $\mathrm i$
must agree projectively with both ordinary sign triples by the
same rotation calculation. Those triples are different since they
determine the ray at a fixed omission. This too is impossible.

We may therefore suppose all rays omit $a$, after a corner exchange.
Orient $r_b=1$ and write
$$
             r=(-(B+C\sigma+D\tau)/A,1,\sigma,\tau).
$$
Two rays with one mark each forbid an inversion by (5), since
their ordinary sign triples differ. Balance requires the largest
of $B,C,D$ to be the sum of the smaller two, say $p,q$. The four
possible absolute numerators are $0,2p,2q,2(p+q)$. The occurrence
of three nonfull rays forces $A>2\max(p,q)\ge |C-D|$.

If $A=C+D$, then $B<C+D$ by this strict inequality and balance.
In (4) only $s_c=s_d=-s_a$ is possible, giving
$M_{ac}+M_{ad}\ge0$. Yet each ray with $\sigma=\tau$ contributes
strictly negatively to this sum, and at least one occurs. All
other rays contribute zero. Hence $A\ne C+D$. There is now no
vanishing signed sum on $I$, so all three moments vanish.

Writing $L=\sum K_r$, the vanishing moments give weighted means
$\mathbb E(\sigma\tau)=0$, $\mathbb E\sigma=-C/B$ and
$\mathbb E\tau=-D/B$. Thus
$$
                K_{\sigma\tau}=L(B-C\sigma-D\tau)/(4B),
$$
including zero for the missing sign choice. Nonnegativity forces
$B\ge C+D$, so balance gives $B=C+D$. The balanced ray is
$(-,-)$ in the two signs and carries $L/2$. With at most two marks
at this ray some ordinary pair must have a single value. Indeed
if both ratios to the same slot change sign, their quotient does
not change.
For this pair (1) requires degree at least $2L$, but the other
rays contribute at most $2(L-L/2)=L$. This is a contradiction.

## 6. Two edge omissions and a corner omission

Name the omitted corner $a$. A balanced corner would flip the
corner ratio at both edge rays, exceeding the mark budget. So an
edge ray is balanced, say it omits $c$. The two edge rays have
the same corner signs by (3). By column switches make the rows
and proportional weights
$$
 r_1=(1,1,0,1),\qquad r_2=(1,1,x,y),\qquad
 r_3=(z,1,u,v),\qquad h\sim(A,1-A,T,-1),\quad T>0 .
$$
Here $u,v=\pm1$ and $0<|z|<1$. The switches on $a,b,d$ normalize
$r_1$, and the switch on $c$ allows the choice $T>0$. Equations
(3) and (4) use the new signed weights. Exchanging the edges when
necessary uses $b\mapsto-b$, and exchanging corners negates $a-b$.
Multiplication of the relevant $Z$ by $\mathrm i$ accommodates
either change.

The balanced rotation flips $c$ up to simultaneous sign. It
creates two marks at $r_3$, leaving both edge rays with one each.
The pair $b,d$ at $r_3$ has a single value since the rotation
fixes that ratio and already exchanges the two marks. The pair
$a,b$ at $r_1$ gives by (1)
$$
                         (1-z)K_3\ge4K_1,                     \tag{6}
$$
where $K_i=K_{r_i}$. We have $y=1+Tx$. The other nonfull endpoint
of this line in the square gives two cases. At $T=2$ that endpoint
would be full.

**Different edge omissions.** If $0<T<2$, then
$(x,y)=(-1,1-T)$, and (3) gives $K_1=T K_2$. The two corner
ratios have opposite squares at $r_1,r_2$, ruling out inversion
by (5). As the three weights on $I$ are nonzero, at most one
projective sign triple has vanishing signed sum. Hence in (4)
the moments are all zero or have the same absolute value with
negative product. Directly,
$$
 M_{ac}=-K_2+zuK_3,\qquad M_{ad}=K_2+zvK_3,\qquad
 M_{cd}=(T-1)K_2+uvK_3 .
$$
Equality of the first two absolute values forces $u=-v$ since
$z\ne0$. Thus $M_{ad}=-M_{ac}$ and $M_{cd}\ge0$. This gives
$K_3\le(T-1)K_2$, whereas (6) gives $K_3>2T K_2$.

**The same edge omitted twice.** If $T>2$, then
$(x,y)=(-m,-1)$ with $m=2/T\in(0,1)$, and (3) gives
$K_1=K_2=K$. Any inversion in (4) satisfies
$\lambda_a\lambda_b=-1$ from $r_1$ and
$\lambda_b\lambda_d=-v$ from $r_3$ by (5). Hence
$\lambda_a\lambda_d=v$. Now
$$
 M_{cd}-v M_{ac}=m(1+v)K+uv(1-z)K_3 .
$$
By (6) this is nonzero of sign $uv$. In (4) normalize $s_a=1$.
A term contributes $\rho s_c(v-s_d)$, zero for every inversion
term. Some term of the required sign must therefore have
$s_d=-v$, $s_c=u$ and vanishing signed sum. This gives
$A+Tu+v=0$. But $r_3\cdot h=0$ gives $A(1-z)=1+Tu-v$.
Eliminating $A$ yields
$$
                         (2-z)Tu=vz-1 ,
$$
impossible since $T>2$ and $|z|<1$.

This excludes the balanced configuration with at most four marks
and finishes the effective finiteness proof. From a finite list
of signed points recover the primitive scales by clearing the
normalized root denominators and removing the common gcd.
