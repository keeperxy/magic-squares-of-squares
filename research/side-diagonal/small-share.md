# Two primes on the diagonal with one small logarithmic share

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
Use the diagonal case of [the double-support setting](../double-series/).
Here the two nontrivial prime powers are in the **same** progression
gcd. Write
$$
 \begin{gathered}
    x=p^kq^\ell,\qquad
    \gcd(x,z_t)=AB,\qquad A=p^g\ge B=q^h>1,\qquad
    0<g<k,\quad 0<h<\ell,\\
    n=k/g,\qquad \rho=2n,\qquad \sigma=2\ell/h,\qquad
    \theta=\log B/\log A .
 \end{gathered}
$$
The two neighboring lines $i,j$ are primitive, and $z_t<x$.
We use the midpoint $2r_i^2=z_i^2+z_t^2$ with the labeling of
[§1 of the double-support argument](../double-series/#1-the-common-variable-and-height-recurrence).

**Theorem.** Without any restriction on $\sigma$ or on the
relative signs of the two local midpoint values,
$$
 \begin{array}{ll}
 A<2^{473}B^{65} & (n\ge1024),\\
 A<2^{390}B^{533/10} & (n\ge10^6).
 \end{array}                                                     \tag{1}
$$
In particular, for $\rho\ge10^7$ and $\theta\le1/55$,
$$
                    \log A<10^4,\qquad \log\log x<10^{10}.
$$
The logarithms in these two bounds are natural.

## 1. What changes at the second prime

We use the [single-diagonal height proof](../diagonal-series/height.md)
with its notation local to this argument. Its two polynomials
$A,B$ are denoted here by $A_0,B_0$ to reserve $A,B$ for
prime powers, and its positive target $l$ is denoted by $l_0$.
With the signs of the double-support argument the orders of
$w_i,w_j,w_t$ are
$$
       (-k,k,-k+g),\qquad(-\ell,-\ell,-\ell+h)
$$
at the chosen places over $p,q$. Thus for
$X=w_t/w_i$, $V=w_j/w_i$, $z=X^2$ we have
$$
   v_p(z)=2g,\quad v_p(V)=2k,\qquad
   v_q(z)=2h,\quad v_q(V)=0.
$$
The orders at the conjugate places reverse. The essential
point is that $V$ remains a unit at both places over $q$.

Put $U=w_i^2+w_j^2-w_t^2-3$, $L=VU$, $S=w_iw_j$. Then
$\bar U=-U$ and the conjugate expression for $U$ is integral
at the chosen place over $q$, so $v_q(U)\ge0$.
By the [two-midpoint identities](../diagonal-series/#2-two-further-midpoints-with-no-denominator-at-q),
$$
  A_0=1-z+V^2=(3V+L)/S,\qquad B_0=1+(1-1/z)V^2 .
$$
In particular $v_q(A_0)\ge2\ell$ and $v_q(B_0)=-2h$.
With $e_i=\pm 2\sqrt2\,r_i/x$ and the sign chosen at $p$ only,
$$
  Y=B_0 e_i/w_i,\qquad Y'=V A_0 e_i w_i,\qquad
  v_q(Y)\ge-2h,\qquad v_q(Y')\ge0 .
$$
As before, $\bar Y=Y'/V^3$ and $\bar Y'=Y/V^3$.

In the notation of
[the cancellation step](../diagonal-series/height.md#1-cancelling-the-term-of-order-zero),
$$
 \begin{gathered}
 C=1+z,\qquad a=2/C,\qquad R=(5z+1)/(zC),\\
 D=V^{-3}(Y-aVY'),\quad
 \bar D=Y'-\bar aY/V,\quad H_-=2C^2(D+R\bar D)/z,\quad H_+=\bar H_- .
 \end{gathered}
$$
At $q$, $C$ is a unit, $v_q(\bar a)=2h$ and
$v_q(R)=-2h$, $v_q(\bar R)\ge2h$. It follows that
$$
 v_q(D)\ge-2h,\quad v_q(\bar D)\ge0,\qquad
 v_q(H_-)\ge-4h,\quad v_q(H_+)\ge-2h .                          \tag{2}
$$
The integrality away from $p,q$ in that step is unchanged.

## 2. The norm estimate

Use [the four large-ratio gaps](../diagonal-series/height.md#4-four-gaps-for-all-larger-ratios),
initially with $m=\lfloor n/2\rfloor$ and $l_0=n/22$.
Neither the formal calculation at $p$ nor the dyadic
nonvanishing argument uses integrality at $q$. Both therefore
apply unchanged. In particular the algebraic number
$$
       F=D_0(P_*z^{-m}H_--J_- -\bar J_+)
$$
is nonzero and has orders at least $2g l_0$ at both places
above $p$. Here $P_*=z^{-d}P(z)$ with $\deg P=2d$, and
$J_\pm$ are the shifted truncations. The factor $D_0$ clears
the polynomial denominators.

The new denominator in (2) gives
$v_q(D_0 P_*z^{-m}H_-)\ge-2h(d+m+2)$ since the coefficients
of $P$ are integral after clearing by $D_0$.
Its conjugate has the better lower bound
$-2h(d-m+1)$. In each $J_\pm$ the exponents of $z$ start
at least at $-d-m-2$ and end at most at $3n-l_0$, by
[the truncation rule](../diagonal-series/height.md#2-a-common-truncation-rule).
Since $d+m+2<3n-l_0$ and $V$ is a $q$-unit, both orders
of $F$ above $q$ are at least $-2h(3n-l_0)$. The
[real estimates](../diagonal-series/height.md#5-real-sizes) use
the same inequalities for the roots, so they give
$$
          A^{2l_0}B^{-2(3n-l_0)}
             \le\sqrt{|N_{K/\mathbf Q} F|}<2^{43n}.             \tag{3}
$$
This proves the first bound in (1).

For $n\ge10^6$ instead use $l_0=10n/181$ with the same formulas
for the five blocks. To check the margins put
$$
  J=\lceil l_0\rceil+4,\quad
  h_0=3\lceil\log_2(5n)\rceil+6,\quad d=8J+h_0 .
$$
Then
$$
 d+l_0+3\le90n/181+49+3\lceil\log_2(5n)\rceil < n/2,
                  \qquad d<0.45n.
$$
The inequalities follow already at $10^6$ on replacing the
ceiling by the logarithm plus one, and the margins increase.
The blocks are positive and disjoint since their centers
are separated by at least $n-2$, and $2J+h_0<n/2$.
The largest truncation index
$k_0=d+\lfloor3n+m\rfloor-J$ is still below $4n$, and
the largest block index below $5n$. These are the bounds used
for the coefficient estimates, the four truncation errors
and the isolated dyadic coefficient. Thus (3) still holds.
It gives $A<2^{43\cdot181/20} B^{533/10}$, proving (1).

Finally $\theta\le1/55$ yields
$$
    \log A<390\log 2/(1-533/550)<10^4 .
$$
Apply the [quartic height argument](../double-series/#5-bounding-the-full-corner)
with this bound on $A$ and $B\le A$. Its diagonal quartic
uses only the two primitive neighbors and the common variable
$X$. The argument has no condition on the relative signs of
the additional midpoint. This gives $\log\log x<10^{10}$.
