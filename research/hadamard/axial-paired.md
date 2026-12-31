# Paired Laurent functions for four full directions

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the four full directions of [the quotient calculation](mixed-quotients.md)
for a proper primitive grid with center $e^2$. Suppose the
product $L_b$ of the outer root gcds at $1\pm a$ is square.
Let $M,N$ be the two matching blocks, in either order. Split
$N=N_+N_-$ by [axial sign](../free-support/axial-boundary.md#1-results),
including the whole power of each prime. The two other blocks
$B,C$ retain the labels from the quotient calculation.

**Theorem.** For either choice of sign of the axial root at $N$,
$$
     N_+^2 < 325 M^{27/7} N_-^8 < 91 M^4 N_-^8 ,
     \qquad e < 10 M^{205/14} N_-^{25}.                       \tag{1}
$$
In particular, if $N$ is coherent, including a single prime power,
$$
     N^2 < 325 M^{27/7},\qquad B<M^6,\qquad 16C<M^6,\qquad
     5e<2M^{15}.
$$
This strengthens the [exponent-seven bound](axial-full.md).
There is no sign restriction on $M$. The case of two coherent
matching blocks is already [excluded](../axial-integers/README.md#1-statement).

## 1. Real products of the four functions

Orient the two matching vertices as in
[the axial calculation](axial-poles.md#1-both-configurations).
Negating $b$ and exchanging $c,d$ interchanges their roles,
preserving $L_b$. With $\lambda,\rho$ the oriented phase ratios
at $M,N$ respectively, put
$$
      t=\lambda^2,\quad r=\rho^2,\quad u=t^2,\quad x=r^2,
      \quad h=u/x .
$$
Thus the Gaussian poles of $t$ have orders $2k$ over each
$p^k\parallel M$, one of the two places at each $p$. The same
holds for $r$ at $N$. In these coordinates use
$$
     h_0^2=R_a-(R_c-R_d)/2,\qquad T=h_0/Z_a ,
$$
where $R_j=\Re Z_j^2$ and $h_0$ is rational and nonzero by
the axial square assumption. At each pole of $r$, the
[identity for $T^2$](axial-poles.md#2-a-pole-of-order-three)
gives $T\equiv\pm1$ in the residue field. These are precisely
the signs defining $N_+,N_-$. The axial identities apply
separately at each pole, without assuming $N$ a prime power.

Normalize the [integral functions](axial-full.md#1-four-integral-functions)
by
$$
  Y=y/x^2,\qquad S=Z/(ux^3)=\frac{1+t^{-2}r^{-6}}T,\qquad
  V=W/x^2=S\tau,\qquad \tau=\frac{Y-(1-h)^2}{1+t^{-2}r^{-6}} .
$$
The disjoint supports give $ux^3\ne-1$ and $u\ne\pm x$.
The equations for $y^2,Z^2$ give
$$
\begin{aligned}
 Y^2&=1+4t^8+6h^2+h^4+4r^{-8},\\
 S^2&=1+h+\frac{(h-1)Y+h^3-h^2+5h-1}{2t^4r^4}.
\end{aligned}                                                    \tag{2}
$$
By the [aligned determinant](common-parts.md#2-denominators-and-a-norm-identity),
$(y/(ux))^2=4(4\Re(ux)^2+\Re(u/x)^2-1)$ is a rational square.
Hence $y/(ux)$ is real, so
$$
             \bar Y=Y/h^2,\qquad \bar\tau=\tau/(t^6r^2).
$$
Use the basis indexed from zero
$$
 \mathcal B=\left(1,Y,S,V,S\bar S,\frac{V\bar S}{t^3r},V\bar V\right).
$$
Its last three entries are real. All entries are integral
away from $2MN$ and have absolute values at most
$1,4,4,7,16,28,49$ respectively by the integral function formulas.

At two, $u,x,t,r\equiv1\bmod4$, and $T$ is a unit since each
$R_j\equiv1\bmod4$. Thus $2\mid S,V$ from the numerators
$1+t^{-2}r^{-6}$ and $Y-(1-h)^2$, using $4\mid Y^2$ by (2).

## 2. Cancelling one sign at the poles of $r$

For each row $[i,j,m,[c_0,\dots,c_d]]$ in
[the coefficient file](axial_paired.json) include in $H$ the term
$t^i\sum_{n=0}^d c_n r^{j+n}\mathcal B_m$. Put
$$
                      F=(H+\bar H)/2 .
$$
The [verifier](axial_paired.py) checks that the sum of coefficients
for $m=0$ is odd. Thus $H\equiv1\bmod2$ in the Gaussian integers
at two, and its real part $F$ is an odd rational at two.

Use the following upper bounds for pole orders in units of the
order of the local zero or pole in the left column.

| Place | $1$ | $Y$ | $S$ | $V$ | $S\bar S$ | $V\bar S/(t^3r)$ | $V\bar V$ |
|---|---:|---:|---:|---:|---:|---:|---:|
| $t=0$ | 0 | 0 | 2 | 0 | 3 | 4 | 5 |
| $t=\infty$ | 0 | 4 | 1 | 5 | 3 | 4 | 5 |
| $r=0$ | 0 | 4 | 5 | 3 | 5 | 4 | 3 |
| $r=\infty$ | 0 | 0 | 0 | 0 | 5 | 4 | 3 |

The $Y,S$ columns follow from (2). For $V$ use the polynomial
for $W^2$ in the integral function formulas. It is divisible by
$x$, of degree at most five in $u$ and at most four in $x$ when
$y$ has degree two in either variable. The final three columns
use conjugation, which interchanges zeros and poles of either
phase. The verifier checks that each term of $H$ has pole order
at most 27 in $t$ and 56 in $r$, at both ends. The same holds for
$\bar H$.

At any pole of $r$ over $N_+$ put $z=1/r$. Work in
$\mathbf Z[1/2,t,t^{-1}][[z]]$ with $Y$ adjoined by (2),
free with basis $1,Y$. Take $S$ by its equation in (2), with
constant term one. The root exists by successive approximation.
It specializes to the required value since $T\equiv1$.
All the expansions converge locally, as $t$ is a unit here
and the residue characteristic is odd.

Write $2F=A+D\bar S$ using the reality of the last three entries,
$V=S\tau$ and the formulas for $\bar Y,\bar\tau$. The verifier
checks the following identities by exact truncated expansion,
reducing all powers of $Y$ by (2).
$$
             z^{56}A\equiv0\bmod z^{70},\qquad
             z^{56}D\equiv0\bmod z^{75}.
$$
Since $\bar S$ has pole order at most five, this gives a zero
of order at least 14 for $F$, in units of the pole order of $r$.
Rationality gives the same order at the conjugate place. Thus
the reduced numerator of $F$ is divisible by $N_+^{28}$ and the
denominator divides $M^{54}N_-^{112}$.

## 3. Size and verification

The verifier bounds $|F|\le|H|$ by the sum of absolute coefficients
weighted by the bounds from §1, obtaining
$$
 N_+^{28}\le M^{54}N_-^{112}|F| < 325^{14} M^{54} N_-^{112}.
$$
This gives the first bound of (1). For the second inequality
use $325^7 < 91^7\cdot7529$ and the
[individual block bound](README.md) $M\ge7529$. By the
[quotient calculation](mixed-quotients.md),
$$
       e=MNBC < (MN)^5/200801 <
       \frac{325^{5/2}}{200801} M^{205/14} N_-^{25}.
$$
For $N_-=1$ use $(MN)^2<91M^6$ with all three quotient
inequalities. This gives the stated bounds on $B,C,e$.

Run from the repository root with standard Python.

~~~sh
python3 -B research/hadamard/axial_paired.py
~~~

The three outputs give the monomial count, the sum for $m=0$
and the weighted bound.

~~~
983 233835800118144895122215545222149 142906592509313118715596756822028816
~~~
