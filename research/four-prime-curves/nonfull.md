# Four distinct nonfull rays on a signed character curve

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
This is a fixed-curve obstruction. It uses no height cutoff or
enumeration of Gaussian widths.

## 1. Statement

Use the [signed-root surface](../global-gaussian/interior.md) in
the center-one chart. Write $(D_a,D_b,D_c,D_d)=(a,b,c,d)=(a,b,a+b,a-b)$ and
$$
 W_j=Z_j^2,\qquad W_j-W_j^{-1}=2\mathrm i D_j .
$$
Here $Z_j$ are the rational circle phases before squaring. One
may switch a column by $Z_j\mapsto\mathrm i/Z_j$, preserving $D_j$.
Consider a geometrically irreducible curve $X$ on this surface
defined over $\mathbf Q$ in circle coordinates. Over $\mathbf Q(\mathrm i)$
we use the coordinates $Z_j$ themselves. Thus ordinary Galois action
over $\mathbf Q(\mathrm i)$ preserves $X$, as does the real structure
$Z_j\mapsto 1/\overline{Z_j}$. Assume the offsets are nonzero and
pairwise distinct up to sign as functions on $X$. Suppose
$$
                  \prod_j Z_j^{h_j}=\kappa,\qquad
       h=(A,B,C,D)\ge0,\qquad \kappa\in\mu_4,                    \tag{1}
$$
where the weights are integers, at most one of them zero. We take
$h$ primitive. Dividing by the common gcd still gives a constant
character on $X$, a root of unity in $\mathbf Q(\mathrm i)$ by
geometric irreducibility, hence in $\mu_4$.

On the smooth projective normalization, take every point where some
$Z_j$ has a pole or zero. Its **ray** is its vector of pole orders
divided by their greatest absolute value, modulo overall negation.
At least three entries have magnitude one. Indeed the four offset
forms have pairwise independent coefficient vectors, and a pole of
$D_j$ has order twice the absolute order of $Z_j$. A nonfull ray has
one exceptional slot $o$ with magnitude strictly below one, possibly
zero. We require $h_o>0$ at every omission. Equivalently every
nonfull ray is a vertex of the section of the four-cube by
$h^\perp$. At such a point the three ordinary offsets have leading
multipliers, up to common scaling,
$$
\begin{array}{c|rrrr}
 o&a&b&c&d\\ \hline
 a&0&1&1&-1\\
 b&1&0&1&1\\
 c&1&-1&0&2\\
 d&1&1&2&0 .
\end{array}                                                     \tag{2}
$$

For each nonfull ray fix a representative $r$. For ordinary $j,l$
of equal absolute multiplier, require the value of
$$
                 Z_j^{r_j}/Z_l^{r_l}                            \tag{3}
$$
to agree at all points of this ray, using the **same exponents**
also at points of the opposite orientation. We call this one mark
on the ray. Its square is $r_j m_j/(r_l m_l)$ by (2), where $m$
denotes the multipliers. This holds also in the opposite orientation
since the square is its own reciprocal. The two orientations give
the same mark under the real structure. In terms of the signed
node orbits this condition retains the three ordinary sign ratios
at a corner omission and only the corner ratio at an edge omission.

**Claim.** The boundary of $X$ cannot consist of exactly four
distinct rays, all nonfull, with one mark on each.

The three ordinary signs at a specified omission determine the
whole ray by (1). Any three distinct rays are linearly independent.
Indeed they have a common ordinary slot. Orient it to be $1$.
The resulting vectors are vertices of the convex section
$[-1,1]^4\cap h^\perp$ since the three fixed extremes determine
the fourth coordinate. Linear dependence would now imply three
collinear vertices.

## 2. Rotations at an individual branch

Consider a ray written in primitive integer pole orders
$$
         R_j=s_j k\quad(j\ne o),\qquad R_o=s_o(k-n),
         \qquad 0<n\le k,\quad \gcd(k,n)=1 ,
$$
where $s_j=\pm1$ and either sign works at a zero. The curve is
invariant under the automorphism
$$
                Z_j\longmapsto \delta^{R_j} Z_j,\qquad
 \delta=\begin{cases}-1& n\text{ odd},\\ \mathrm i& n\text{ even}.\end{cases} \tag{4}
$$
For even $n$ all $R_j$ are odd, so this negates all offsets.
In both cases $R\cdot h=0$ preserves (1).

Here is a local proof including a possible multiple of the
primitive orders. Choose an ordinary slot $l$. After extracting a
local root write
$$
 u=Z_l^{-s_l}=T^k,\qquad V=T^{-n}u Z_o^{s_o},\qquad
 U_j=u Z_j^{s_j}\quad(j\ne o),\qquad U_l=1 .
$$
The functions $V,U_j$ are units. Write $D_j=p_jD_l+q_jD_o$ for
the other ordinary slots. The equations become
$$
 U_j^2-T^{4k}/U_j^2
  =s_js_l p_j(1-T^{4k})
     +s_js_o q_j(T^{2n}V^2-T^{4k-2n}/V^2),\qquad
 V^{s_o h_o}\prod_{j\ne o} U_j^{s_j h_j}=\kappa .
$$
The powers of $T$ in the character cancel by orthogonality.
At zero the ordinary equations have independent nonzero derivatives
in their own units. The last equation has nonzero derivative in
$V$. The units are therefore unique series with their specified
constants, unchanged by $T\mapsto\delta^{-1}T$. This substitution
gives (4). Even if $T$ has order above one on a local cover, the
series in $T$ give the same branch image. Equivalently every Laurent
identity of $X$ holds in these series and still holds after substitution.

An odd gap $n$ flips just its exceptional column up to simultaneous
sign. An even gap gives an odd shift $Z_j\mapsto\mathrm i^{u_j} Z_j$
with $u_j=\pm1$ modulo four. On a marked pair at **any** ray such
a shift must satisfy $u_j r_j=u_l r_l\bmod4$, by (3). Thus its
sign vector agrees projectively with every marked ordinary triple
at a corner omission and with the corner signs at every edge omission.

Suppose a corner and a different slot are both omitted somewhere.
No gap can be odd. A flip at a corner would be detected at the other
omission, and a flip at an edge would be detected at the corner
omission. If both corners are omitted, their two triples overlap
in two slots and fix the projective shift uniquely. In (4) the shift
on the ordinary slots is proportional to the ray there. Hence every
ray has ordinary signs from the same vector $u$, up to reversal.
There is at most one ray per omission. Four rays would require every
slot $o$ to satisfy
$$
                       0<(u\cdot h)/u_o<2h_o ,
$$
which requires four positive weights and forces all $u_o$ equal,
giving a contradiction on summing.
If only one corner is omitted, there is only one ray omitting it,
and the edge omissions all have the same relative corner sign.
For fixed corner signs a line cuts the square in the two remaining
coordinates in at most two nonfull endpoints. This again leaves
fewer than four rays.

We are left with a single corner omitted throughout, or only edge
omissions. We treat both using the two corner axes.

## 3. Symmetries forced by a smooth point on an axis

An inversion $Z_j\mapsto\lambda_j/Z_j$ with every $\lambda_j=\pm1$
preserving $X$ would require
$$
                     \lambda_j\lambda_l=r_jr_l m_j/m_l          \tag{5}
$$
on every marked pair by (3). For a single corner omission all four
projective ordinary sign triples must occur. They are inconsistent
with (5). For edge omissions orient the corners to $(1,\sigma)$.
There are at most two endpoints per $\sigma$, hence both signs
occur with two endpoints each. If both edges are omitted for the
same $\sigma$, their multiplier ratios in (2) are opposite. Otherwise
both endpoints for each $\sigma$ omit the same heavier edge, since
a line $Cx+Dy=\mathrm{constant}$ can meet the interiors of both
horizontal sides only when $C>D$, and similarly for vertical sides.
Again (5) is impossible.

By exchanging corners and changing the last offset sign if needed,
let $a$ be the omission in the single-corner case. Consider the
axis $b=0$ in this case, and either
axis in the edge-only case. A simultaneous flip of the three slots
other than the axis slot cannot preserve $X$. It would change a
marked ratio involving that slot. At an affine point of this axis
the phase of the axis slot is in $\mu_4$. On the other three slots
$I$, multiply $W_j$ by the signs $m_j$ in (2) for this axis so the
three adjusted offsets agree there. Denote the adjusted phases by
$W'_j$. Away from common adjusted offset $\pm1$, the three phases
have the form
$$
               W'_j=s_j t^{2s_j},\qquad
               Z_j=\xi_j t^{s_j},\qquad
               s_j=\pm1,\quad \xi_j\in\mu_4 .                  \tag{6}
$$
We can take $t$ to be the phase $Z$ of the other corner. The
orientation $s$ is well defined up to reversal. We claim
$$
                            \sum_{j\in I}s_jh_j=0 .              \tag{7}
$$
Otherwise (1) makes $t$ a root of unity. The surface is smooth
there, as none of the phase maps to its offset is ramified. The
character restricted to the axis is a nonzero constant times a
nonzero power of $t$, so the fiber is smooth too. It has a unique
component through the point.

If the order of $t$ is divisible by eight, $t\mapsto-t$ is a
Galois conjugation over $\mathbf Q(\mathrm i)$, since $1+\operatorname{ord}(t)/2$
is prime to the order and is $1\bmod4$. Thus the forbidden triple
flip sends the point to another point of $X$. It preserves the
fiber since both points satisfy (1), so uniqueness at the image
would make it preserve $X$. Otherwise write $t=\xi t_0$ with
$\xi\in\mu_4$ and $t_0$ of odd order. Galois conjugation fixing
$\mathrm i$ and inverting $t_0$ sends every $Z_j$ to
$\lambda_j/Z_j$ with $\lambda_j=\pm1$, including the axis slot.
The same uniqueness argument gives the forbidden inversion. This
proves (7).

## 4. Degrees seen from a corner axis

For each ray take the sum $K_r$ of the positive scaling factors
of its oriented pole vector $r$ at all points with that orientation.
It is an integer and the opposite orientation gives the same sum by
the real structure. Write
$$
            L=\sum_r K_r,\qquad M_{jl}=\sum_r K_r r_j r_l .
$$
For a pair in $I$ as in §3, consider
$$
                 F_-=W'_j/W'_l-1,\qquad F_+=W'_j W'_l+1 .
$$
Their zero degrees differ by
$$
       2\sum_r K_r (|r_j-r_l|-|r_j+r_l|)=-4M_{jl}.            \tag{8}
$$
Indeed their pole degrees give the sum, and at least one entry of
each pair is extreme. Neither function vanishes at the boundary.
Their product equals $2\mathrm i W'_j(m_jD_j-m_lD_l)$.
If one entry is exceptional their orders of $W'$ differ in
magnitude. If both are ordinary the adjusted leading offsets would
have to agree for either zero, by this product or the phase
equations. Their difference is a nonzero multiple of the axis
offset, which is ordinary on every ray under consideration.

At an affine zero the axis offset vanishes. At a point of (6)
exactly one function vanishes to the same order as the axis
offset. Its contribution to the difference of zero degrees is that
order times $s_js_l$. At common adjusted offset $\epsilon=\pm1$
we give the details to allow singular branches. On a normalized
branch put $W'_j=\mathrm i\epsilon\exp(v_j)$, where $v_j$ vanish.
The adjusted offsets are $\epsilon\cosh(v_j)$. The orders of
$F_-,F_+$ are the orders of $v_j-v_l,v_j+v_l$ respectively.
Let $m=\min_{j\in I}\operatorname{ord}v_j$. The axis offset has
order at least $2m$ as it is a difference of adjusted offsets.
If any pair has unequal orders for the two functions, its two
$v$'s have equal leading terms up to sign. The adjusted offsets
are three distinct affine translates of the same form by multiples
of the axis offset. Thus their quadratic leading terms all agree
at order $2m$. If the pair had orders above $m$, the difference
would force the third order above $m$ as well. Hence the three
$v_j$ have common leading coefficient up to signs $s_j$. Equation
(1) to first order gives (7), since the axis phase changes only
at order at least $2m$. In this case the difference of orders for
every pair is
$$
            s_js_l\big(\operatorname{ord}(\text{axis offset})-2m\big).
$$
Indeed the smaller order is $m$ and the sum of orders is the order
of the axis offset by the product identity.

Consequently, if no signed sum (7) vanishes, all three moments in
$I$ are zero. If every vanishing sum has $s_c=-s_d$, we have
$M_{jc}+M_{jd}=0$ for the remaining slot $j\in I$. These statements
include points where different components of the character fiber
meet and use no transversality at the outer nodes.

## 5. Only edge omissions

Interchange the edge labels if needed so $C\ge D$. In each of the
two corner orientations the rays are the two nonfull endpoints
of
$$
                Cx+Dy=-(A+\sigma B),\qquad |x|,|y|\le1 .
$$
In particular $A+B<C+D$. Indeed equality gives at most a vertex
if $D>0$, and when $D=0$ it forces $x=-1$ so only the slot of
weight zero could be omitted. The equality $A+B=C-D$ would also
put an endpoint at a vertex for $D>0$. If $A+B<C-D$ then $C$
dominates the sum of the other weights, so (7) is impossible on
either axis. By (8) both corners have zero moments with both
edges. Multiplying $r\cdot h=0$ by either corner entry and summing
with weights $K_r$ now gives
$$
                  AL+B M_{ab}=BL+A M_{ab}=0 ,
$$
impossible since $|M_{ab}|<L$ and $A+B>0$.

Otherwise $C-D<A+B<C+D$. On either axis (7) requires opposite
edge signs, since $A,B<C+D$. Hence
$$
                    M_{ac}+M_{ad}=M_{bc}+M_{bd}=0 .
$$
Adding shows that the weighted sum of $x+y$ at $\sigma=1$ is zero.
Yet both endpoints there have $x+y<0$ since one has $x=-1$ and the
other $y=-1$, with the remaining coordinate strictly interior.
This excludes the edge-only case.

## 6. A single corner omission

Since all four ordinary sign triples occur, $A>B+C+D$.
On the axis $b=0$ no signed sum (7)
vanishes. Thus $M_{ac}=M_{ad}=M_{cd}=0$, and every affine point
above $Z_b\in\mu_4$ is an outer node with $a=\pm1$.

First exclude a zero weight. If $B=0$, multiply $r\cdot h=0$
by $r_c$ and sum to get $CL=0$, impossible. If one edge has
weight zero, name it $d$. The nonconstant function $Z_b$ takes
both values $1,\mathrm i$ and their preimages are affine because
$b$ is ordinary on every ray. At either value $W_a=W_c=\epsilon
\mathrm i$ with $\epsilon=\pm1$. Squaring (1) gives
$$
                (\epsilon\mathrm i)^{A+C} Z_b^{2B}=\kappa^2 .
$$
The value $1$ forces $A+C$ even. The first factor is now independent
of $\epsilon$, so the value $\mathrm i$ forces $B$ even. By
primitivity $A,C$ are odd. Every absolute exceptional ratio
$|B\pm C|/A$ therefore has odd numerator and denominator in lowest
terms. Its gap is even, and (4) would force a single projective
ordinary sign triple on all four rays. This is impossible.

For positive weights we bound $L=\deg Z_b$. Translate $X$ by the eight independent
choices of signs on $Z_a,Z_c,Z_d$, fixing $Z_b$. Each image occurs
at most twice, since preserving the marks requires the signs at
$c,d$ equal to the unchanged sign at $b$. At any of the sixteen
nodes above $Z_b=1$ (two choices of $a$ and two signs for each
remaining phase), every image through it lies in the same character
fiber, whose value is determined at the node. Its local intersection
length with $Z_b=1$ is four. In fact on this axis there are four
smooth local branches, corresponding to the two choices each of
$W_c,W_d$ relative to $W_a$, and $Z_a$ is a local parameter on
each. The axis is reduced since the two monic quadratics for $W_c,W_d$
give a free module over the $W_a$ line with reduced generic fiber,
and the square-root maps are étale. On each branch the character
is a constant times a nonzero power of $Z_a$ by dominance of $A$,
giving length one. Equivalently the sum follows by taking the norm
of the character difference on that free module. Local intersection
multiplicities of the distinct image curves are bounded by this
total, with each component of the fiber counted at least once.
Indeed the local surface is a complete intersection, so the two
equations with finite intersection form a regular sequence in
either order. On either resulting curve the intersection length
is the sum of orders on the normalization with component multiplicities.
Therefore
$$
                         8L\le16\cdot4\cdot2,\qquad L\le16 .
$$
Also $4\mid L$. Each branch above $Z_b=1$ has even order of
$Z_b-1$ by §4, since both zero orders for a pair agree. The nodes
are paired without fixed points by Galois conjugation over
$\mathbf Q(\mathrm i)$ negating the eighth roots of unity, with
equal total orders in a pair.

Finally orient at $b$ and write
$$
         r=\left(-\frac{B+C\sigma+D\tau}{A},1,\sigma,\tau\right).
$$
The three zero moments give weighted means
$\mathbb E(\sigma\tau)=0,\ \mathbb E\sigma=-C/B,\
\mathbb E\tau=-D/B$. Hence
$$
                    K_{\sigma\tau}=\frac{L(B-C\sigma-D\tau)}{4B}.
$$
All four are positive, so $B>C+D$. Assume $C\ge D$ and put
$u=K_{++}$, $v=K_{+-}$, $x=L/2-u$, $w=L/2-v$.
We have $u<v\le L/4$. The absolute pole or zero orders in slot $a$,
summed in each of the first two orientations, give positive integers
$$
   y=\frac{u(B+C+D)}A=\frac{4Bux}{AL}<u,\qquad
   z=\frac{v(B+C-D)}A=\frac{4Bvw}{AL}<v .
$$
Thus $2\le u<v\le L/4$. For $L=12$ the only pair is $(2,3)$,
and for $L=16$ the pairs are $(2,3),(2,4),(3,4)$. Their respective
ratios $z/y=vw/(ux)$ are $9/8,15/12,16/12,16/15$. None gives
integral $z$ with $1\le y<u$. This finishes the proof.
