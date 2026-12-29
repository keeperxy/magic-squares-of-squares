# Two edge exceptions with the same active sign

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**

**Theorem.** In the [three-group application](blocks.md#1-sizes-of-the-intermediate-groups),
suppose the two intermediate rows have edge exceptions and the
same active sign, and the third row is full. On the active $F_X$
the marked subgroup has rank two.

We use the [translated points and their relation](README.md#2-quotients-and-the-edge-relation-on-f).
The three canonical heights will give the squares of the side
lengths of a nondegenerate triangle. This excludes rank one.

## 1. Denominators and a small auxiliary number

Write $e=P^k Q^\ell R$ with gaps $n,r$ in the two intermediate
groups. We use mutual orthogonality of the sign rows and only
$k>3n$, $\ell>3r$ from the
[four-sign-pair theorem](../two-wide-full/). All primes in $PQ$
are $1\bmod 8$ by the [edge argument](blocks.md#4-the-two-independent-directions-at-an-edge).

Write $q^2=X+iY$ for the active sign and $(q')^2=X'+iY'$ for
the other sign. Label the edge products $l_b,l_s$, with $b,s$
as subscripts denoting the larger and smaller pole orders at
the intermediate groups. Write $D,M_b,M_s$ for the denominators
of $q,l_b,l_s$ respectively. Then
$$
 D=P^{2k}Q^{2\ell},\qquad
 M_b=P^{2k-n}Q^{2\ell-r},\qquad M_s=P^nQ^r R^2,
 \qquad \operatorname{den}(q')=R^2.                         \tag{1}
$$
Indeed, reverse rows to make the first corner signs positive.
The intermediate rows agree on both corner signs, so orthogonality
forces opposite signs in both edge slots between the rows. The
full row is orthogonal to their sum and difference, so it reverses
both the product of the corner signs and the product of the edge
signs relative to either row. Now take the
[absolute sums and differences of indices](heights.md#1-choosing-an-edge).
At a split prime where a circle product has nonzero index, each
coordinate has pole order equal to the absolute index, since the
conjugate has the opposite index.

Put $L=\log D$, $G=n\log P+r\log Q$, $Z=\log R$, using natural
logarithms. Then
$$
 L\ge16\log17>45,\qquad G<L/6,\qquad 4Z\le2L+2\log3.       \tag{2}
$$
The last bound is $R^2\le3D$ from the
[full-group estimate](../two-intermediate-full/height.md#7-recovering-the-center).

For $i=b,s$ write
$$
 l_i=u_i+\mathrm i v_i,\qquad c_i=u_i^2-v_i^2,\qquad h_i=2u_i v_i,
 \qquad 4w_i^2=4X^2-h_i^2 .
$$
Thus $c_i^2+h_i^2=1$. The [marked orbit identities](README.md#1-the-marked-orbits)
give, for $\{i,j\}=\{b,s\}$,
$$
        2XX'=1+c_i c_j,\qquad 2(X'-X)=\epsilon h_i h_j,
        \qquad \epsilon\in\{1,-1\}.                         \tag{3}
$$
Indeed $XX'=u_i^2u_j^2+v_i^2v_j^2$ and $X'-X=\pm2ab$ with
$ab=u_iv_i u_jv_j$.

On $F_X:y^2=x(x-1)(x-4X^2)$ put $T_F=(0,0)$. Label the
translated edge points $D_b,D_s$ in the same order as the
products. With the signs of the edge relation we have
$$
 D_b+D_s=D_0,\qquad x(D_0)=1/Y^2,\qquad x(D_i+T_F)=h_i^2 .
$$
Here $Y\ne0$ since $q$ is off the axes.

Choose $\sigma\in\{1,-1\}$ so that the Gaussian indices of
$q'l_s^\sigma$ cancel over $R$. One choice works throughout
the full group since its rows agree up to reversal and scaling.
Set
$$
 K=\Re\big((q'l_s^\sigma)^2\big)=X'c_s-\sigma Y'h_s .
$$
This number is odd at 2 by the normalization of the phases.
In particular $K\ne0$, and its reduced denominator is exactly
$P^{2n}Q^{2r}$ by (1) and the pole rule. Its logarithmic
denominator is $2G$.

## 2. Local corrections under duplication

Write $X=A/D^2$, $Y=B/D^2$ with both numerators coprime to $D$.
As in [the scaled model](blocks.md#2-a-bound-for-the-coefficients-of-a-rank-one-relation-on-f),
multiply the abscissa on $F_X$ by $D^4$ and the ordinate by $D^6$.
The roots $a_0,a_1,a_2$ are $0,D^4,4A^2$. They are distinct
since $X\ne0,\pm1/2$. For a scaled abscissa $[x:z]$ take the
projective vector $r_i=x-a_i z$ for $i=0,1,2$. This includes
the identity at $z=0$. At most one coordinate vanishes.

The [duplication formula](../global-descent/pair-heights.md#1-height-comparison-on-an-integral-cubic)
gives the new vector, without cancellation, as
$$
 r'_i=B_i^2,\qquad B_i=r_i r_j+r_i r_k-r_j r_k,
 \qquad B_i+B_j=2r_i r_j
$$
for distinct indices. The pair sums ensure the vector is nonzero
even at a root. At each place $v$, with $|p|_p=p^{-1}$, let
$M,S$ be the largest and second largest coordinate magnitudes
and $\lambda=\log(M/S)$. Use iteration subscripts starting at
zero and primes for a single step.

For a point $W$ with initial vector $\mathbf r$, put
$$
 \delta_v=\sum_{m\ge0}\frac{4\log M_m-\log M_{m+1}}{2\cdot4^{m+1}},
 \qquad \widehat h(W)=\tfrac12 h(\mathbf r)-\sum_v\delta_v . \tag{4}
$$
Here $h(\mathbf r)=\sum_v\log M_0$. The equality follows by telescoping
since the projective linear embedding of the abscissa changes
height by a bounded amount for the fixed curve. We normalize
$\widehat h$ by half the limiting abscissa height. The following
bounds give convergence, with only finitely many places contributing.

* At an odd prime, $M'=(MS)^2$ by the pair sums and the
  ultrametric inequality. If the smallest magnitude is below $S$,
  the unique largest product dominates all three $B_i$. Otherwise
  the sum of the two smallest $B_i$ in magnitude gives $S'\ge S^4$.
  Thus $\lambda'\le2\lambda$ and
  $$
   \delta_p=\lambda_0/4+\lambda_1/16+\cdots,\qquad
   \lambda_0/4\le\delta_p\le\lambda_0/2 .
  $$
  In particular $\lambda_0=0$ suffices for zero loss.
* At infinity, $(MS)^2\le M'\le9(MS)^2$. If the smallest
  magnitude is below $S/4$, every $|B_i|$ is at least $MS/2$.
  Otherwise the pair of smallest $B_i$ gives $S'\ge S^4/16$.
  Hence $\lambda'\le2\lambda+\log144$. Summing with
  $\lambda_m\le2^m\lambda_0+(2^m-1)\log144$ gives
  $$
   -(\log9)/6\le\delta_\infty\le\lambda_0/2+(\log144)/6 .
  $$
* At 2 the root differences have valuations $0,0,2$ since $A,D$
  are odd. Thus $\lambda\le2\log2$ at every step. Indeed for
  primitive local $[x:z]$ all differences are units if $z$ is
  even, and if $z$ is odd at most one is divisible by eight.
  The pair sums give $(MS)^2/4\le M'\le(MS)^2$, so
  $0\le\delta_2\le\log2$.

## 3. Initial heights and center primes

For $D_0$ the scaled abscissa is $D^8/B^2$. Its primitive vector is
$$
          (D^8,D^4A^2,(D^4-2A^2)^2).
$$
The initial half-height is $4L$. At infinity $S/M\ge1/4$ since
$\max(X^2,(1-2X^2)^2)\ge1/4$. At odd primes outside $D$ at
least two entries are units. At $p\mid D$, writing $d=v_p(D)$,
the valuations are $8d,4d,0$, so $\lambda_0=4d\log p$ and
$\lambda_1=0$ by unique dominance. This costs exactly $d\log p$.
By (4),
$$
               3L-3\le\widehat h(D_0)\le3L+1.                \tag{5}
$$

For an edge use $D_i+T_F$, which has the same canonical height
as $D_i$ since $2T_F=0$. Its difference vector after removing
the common scale $D^4$ is
$$
              (h_i^2,-c_i^2,-4w_i^2).                       \tag{6}
$$
The least common denominator is $\operatorname{lcm}(D,M_i)^4$.
Indeed $h_i^2$ has denominator $M_i^4$ and the first minus the
third coordinate is $4X^2$ of denominator $D^4$. Clearing the
denominator gives a primitive vector since the first minus the
second coordinate is one before clearing. The real maximum lies
between $1/2$ and $4$. Thus the initial half-heights are $2L$
and $2L+4Z$ for $b,s$ respectively, each with an additive error
in $[-(\log2)/2,\log2]$.

At $p\mid D$ let $g=v_p(P^n Q^r)$, so $0<g<d/6$. Multiply
(6) by $D^4$. The third entry is a unit since $v_p(M_i)<d$.
For edge $b$ the first two valuations are $4g,4g$, giving
$0\le\delta_p\le2g\log p$. For edge $s$ they are both
$\beta=4(d-g)>2d$. Here $v_p(r_0-r_1)=4d$, so
$B_0,B_1=r_0r_1\pm(r_0-r_1)r_2$ both have valuation $4d$.
Also $v_p(r_0+r_1)=\beta$ since $p$ is odd and $\beta<4d$,
so $v_p(B_2)=\beta$. Hence $\lambda_1=8g\log p$ and
$$
 (d-g)\log p\le\delta_p
 \le\lambda_0/4+\lambda_1/8=d\log p.                         \tag{7}
$$

At $p^u\parallel R$ the first two coordinates of (6) for $s$
both have valuation $-8u$ and $X$ is integral, so there is no
loss. For edge $b$, both $u_b,v_b$ are units. Indeed $a,b$ have pole
order $2u$ by fullness and each is a product of one coordinate
from each edge, with both coordinates of $l_s$ of pole order
$2u$. Thus $h_b$ is a unit. If $X$ is a nonunit then $4w_b^2$
is a unit. If $X$ is a unit then $c_b$ is a unit by (3), since
$X'$ and $c_s$ both have pole order $4u$. This gives zero loss
also for $b$.

## 4. All other places for an edge

We show that the same $K$ controls both edges. At any odd
$p\nmid e$ and at infinity use (6) and put $\rho=\sqrt S$.
We claim
$$
 |K|_p\le\rho\quad(p\nmid2e),\qquad |K|\le10\rho
 \quad\text{at infinity}.                                  \tag{8}
$$
At these finite places all phase coordinates are integral and
$M=1$. We can assume $S<1$ there and $S<1/4$ at infinity,
since otherwise (8) follows from integrality or $|K|\le1$.
As $h_i^2+c_i^2=1$, the two small coordinates must include the
third. Thus $|2w_i|_v\le\rho$ and either $|h_i|_v\le\rho$ or
$|c_i|_v\le\rho$.

**Small $h_i$.** Use $4X^2=h_i^2+4w_i^2$, (3) and
$$
 h_j^2=4XX'(1-XX')-h_i^2 c_j^2.
$$
At a finite place these give $|X|_p,|X'|_p,|h_j|_p\le\rho$
in turn. At infinity they give $|X|\le\rho$,
$|X'|\le3\rho/2$, $|h_j|^2\le13\rho^2$, using $|1-XX'|\le2$.
Now $K=X'c_s-\sigma Y'h_s$ gives (8) for either choice of $s$
among $i,j$.

**Small $c_i$.** By (3), $c_i c_j-\epsilon X h_i h_j=2X^2-1$.
Squaring and using $c_j^2+h_j^2=1$ gives
$$
 (c_i h_j+\epsilon X h_i c_j)^2
 =c_i^2+X^2h_i^2-(2X^2-1)^2=4Y^2 w_i^2 .
$$
Also, by expanding $1-(X+\epsilon h_i h_j/2)^2$ and using (3),
$$
                4(Y')^2=4w_i^2-4c_i c_j+h_i^2 c_j^2.
$$
At a finite place $h_i$ and $X$ are units since
$h_i^2=1-c_i^2$ and $4X^2=h_i^2+4w_i^2$. The two identities
therefore give $|c_j|_p,|Y'|_p\le\rho$. At infinity
$h_i^2\ge3/4$, so $|Xh_i|\ge h_i^2/2\ge3/8$. Thus
$|c_j|\le 2\rho/(3/8)\le6\rho$ and $4|Y'|^2\le61\rho^2$.
These bounds prove (8) in the second case as well.

Consequently $\lambda_{p,0}/2\le v_p(K)\log p$ outside $2e$
and $\lambda_{\infty,0}/2\le\log20-\log|K|$ since $M\le4$
at infinity. The sum of the finite bounds is at most the log
of the absolute numerator of $K$, namely $2G+\log|K|$.
By §2 the total downward correction outside $e$, including 2
and infinity, plus the possible initial half-height shortfall,
is at most
$$
       2G+\log20+(\log144)/6+\tfrac32\log2<2G+5 .
$$

## 5. The triangle inequality

Combining §§3–4, using $\log2+(\log9)/6<2$ for the upper errors,
gives
$$
 \begin{aligned}
 2L-4G-5 &\le\widehat h(D_b)\le2L+2,\\
 L+4Z-2G-5 &\le\widehat h(D_s)\le L+4Z+G+2 .
 \end{aligned}
$$
By (2) and (5) all three heights are below $10L/3$. Those of
$D_0,D_b$ exceed $11L/9$ and that of $D_s$ exceeds $5L/9$.
Thus any two square roots sum to more than the third, since
$$
              \sqrt{11/9}+\sqrt{5/9}>\sqrt{10/3}.
$$
With the signs of the edge relation, $D_b+D_s=D_0$. In the
real vector space of the marked group modulo torsion, the
canonical height is a positive definite quadratic form. The
three lengths are exactly the distances among $0,D_b,D_0$.
They cannot lie on a line. The relation gives the matching
upper bound of two on the marked rank, proving the theorem.
