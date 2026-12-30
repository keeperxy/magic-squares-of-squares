# A repeated matching block on the second axis

**Proposed computer-assisted proof, 2026-12-30. AI-generated and unrefereed.**

Use the [one-balanced convention](../one-balanced/bounds.md#1-indexing-the-comparisons)
with the corner $b$ omitted at $M=p^k$. For a primitive grid
of nine distinct positive squares, the three occupied full directions
have one parity $\epsilon$. Project them onto $a,c,d$ using
[the four blocks](axial-recovery.md#1-statement). Assume the missing
direction has opposite edge signs, and the balanced row projects
to the **occupied** matching block. Assume the full part of this
matching block is a prime power $N$. The full nonmatching blocks
may each have any number of primes.

**Theorem.** The product $L_b$ of the two outer root gcds at
midpoints $1\pm a$ is nonsquare. There is no assumption that the
local signs at $M$ and $N$ agree.

**Consequence.** With four distinct center primes of width one and a
single balanced row omitting a corner, if $m=1$ then **both** outer
products are nonsquares at all heights. Indeed the product at the
omitted corner is [already excluded from being square](split-y-last.md).
For the other axis the [previous cases](corner-cube.md#8-the-effect-on-even-exponents)
leave only opposite missing edge signs with agreeing index $z=a$.
This means the balanced row agrees up to orientation with the
restriction of the full row indexed by $a$. That row is the other
matching direction. The theorem applies, with all exponents arbitrary.
Consequently
$$
\begin{array}{c|c|c}
 m=1 & \text{balanced power} & \text{center root}\\ \hline
 k\text{ odd}  & M>10^8    & e>9\cdot10^{70}\\
 k\text{ even} & M>10^{16} & e>9\cdot10^{206}.
\end{array}
$$
This uses the [ordinary](variable-denominators.md) and
[square](square-denominators.md) denominator results at $n=M$
and the [corner height estimate](../one-balanced/advance-corner.md).
The case $m=3$ with opposite missing edge signs has a different
projection, since the balanced row fills the missing block.

## 1. The phases

Suppose $L_b$ square. We have $p\equiv1\bmod8$ by the
[residue test](corner-cube.md#6-a-residue-test-for-either-index),
so $M\ge17$. Interchange $c,d$ and negate $b$ if needed so that
the missing projected direction is $Y_1$. Let $\beta_1,\beta_2$
be the two nonmatching phases and put
$$
 M=\pi\bar\pi,\quad N=\gamma\bar\gamma,\quad
 \lambda=\pi/\bar\pi,\quad \rho=\gamma/\bar\gamma
$$
using primitive Gaussian parameters of odd real part. Orient the
exceptional row positively at $c$ and the full rows positively at $a$.
With $D=\beta_1/\beta_2$, $F=\beta_1\beta_2$ this gives
$$
 Z_a=F\rho/\lambda,\quad Z_b=(F/\rho)^\epsilon,\quad
 Z_c=D\lambda/\rho,\quad Z_d=D\rho/\lambda.
$$
The [four vertices](split-x.md#1-the-phases-and-the-two-height-scales)
are thus
$$
 u=\lambda,\quad x=\rho^4/\lambda^3,\quad
 v_1=\beta_1^4/\lambda,\quad v_2=\beta_2^4/\lambda .
$$
Take the rational square root $h$ of $R_a-(R_c-R_d)/2$ from
[axial recovery](axial-recovery.md#2-two-square-roots-on-the-unit-circle).
Put
$$
 T=h/Z_a,\quad w=\mathrm i\lambda^2,\quad t=-w^2=\lambda^4,\quad
 r=\pm\rho^2,\quad l=r^{-2},\quad J=F^4 .
$$
The [quartic argument](axial-bound.md#1-a-quartic-equation)
with the parity convention of [the equal-sign case](split-x.md#2-a-laurent-polynomial-vanishing-at-the-second-pole)
gives
$$
 T^2=\frac{1+1/(v_1v_2x^2)}{1+u/x}
     =\frac{1+t^2l^2/J}{1+tl}.
$$
Here $u\ne\pm x$ and $ux^3\ne-1$ by the separate supports.
The two vertices $u,x$ have exactly the relation in
[the $(1,-3)$ calculation](split-y-13.md#1-four-vertices-and-three-auxiliary-functions).
We use its identities, with **different** local square root choices.
In particular, for the quartic root $y$ in that calculation and
$Z=(ux^3+1)/T$, put
$$
 Y=y/x^2,\qquad S=Z/(ux^3)=(1+t^2l^3)/T,\qquad
 \tau=\frac{Y-(1-tl)^2}{1+t^2l^3},\qquad V=S\tau .
$$
Then
$$
\begin{aligned}
 Y^2&=1+4t+6t^2l^2+(4+t)t^3l^4,\\
 S^2&=1+tl+\tfrac12\{-t(1+Y)l^2+t^2(5+Y)l^3-t^3l^4+t^4l^5\}.
\end{aligned}                                                    \tag{1}
$$
The [aligned determinant](common-parts.md#2-denominators-and-a-norm-identity)
makes $y^2/(ux)^2=4(4\Re(ux)^2+\Re(u/x)^2-1)$ a rational
square. Thus $y/(ux)$ is real, giving
$$
              \bar Y=r^4Y/w^4,\qquad \bar\tau=\tau/r^2 .
$$
The last three entries of
$$
       \mathcal B=(1,Y,S,V,S\bar S,V\bar S/r,V\bar V)
$$
are real. By the same [squares of the functions](split-y-13.md#1-four-vertices-and-three-auxiliary-functions)
the entries have absolute values at most $1,4,4,7,16,28,49$
respectively and are integral away from $2MN$.

## 2. Selecting the branches

At the unique pole of $r$, choose the sign of $h$ so $T\equiv1$.
This is possible by the formula for $T^2$ since $J$ is a unit.
Thus $S\equiv1$ as well.

At $w=0$ the same formula gives $S^2=1+tl+O(t^2)$
since $J$ is a unit at this place too. Comparing (1) after
division of the difference by $t$ gives $Y\equiv-1$.
Write $S\equiv\sigma$ with $\sigma=\pm1$.

It remains to select the sign of $r$. At the pole of $w$ the
conjugate of $Y$ reduces to $-1$. Equivalently, at $w=0$ direct
conjugation of (1) gives
$$
  (w^3\bar S/r^5)^2
   = \frac{(1+Y)(1-lt)+5l^2t^2+(2l^4-l^3)t^3+2l^5t^4}{2w^2}.
                                                               \tag{2}
$$
Since $Y=-1-2t+O(t^2)$ and $t=-w^2$, the right side reduces
to one. Choose $r$ so $w^3\bar S/r^5\equiv1$ here. This leaves
both previous sign choices unchanged. The coefficient $-1$ of
$t$ in $w^2$ is the reason for using $\mathrm i\lambda^2$.

## 3. Two divisibilities and nonvanishing

For the selected sign let a row $[\sigma,i,j,m,[c_0,\dots,c_d]]$
in [the data](other_axis.json) contribute
$w^i\sum_{n=0}^d c_n r^{j+n}\mathcal B_m$ to $H$, indexing from zero.
Use
$$
                 P=H+(w^\sigma/r)\bar H
                   =(w^\sigma/r)\bar P .
$$

At $w=0$ the [verifier](other_axis.py) expands (1)–(2) with the
selected branches. After clearing $w^{16}$ all terms have nonnegative
order and the coefficients through degree 16 vanish identically as
Laurent polynomials in $r$. The two extra degrees used in the code
allow the division by $w^2$ in (2). Thus $P$ has order at least
one in $w$.

At the pole of $r$ put $z=1/r$. Keep $Y$ with its monic
equation and take $S$ with constant one. Write $z^{16}P$ as
the sum of two terms, the second carrying a factor $\bar S$.
The verifier checks vanishing through degree 16 of the first
coefficient and through degree 21 of the second, both after
reduction by (1). From the conjugate of (1) and the displayed
$\bar Y$, the pole order of $\bar S$ in $z$ is at most five.
Thus $P$ has order at least one in $z$. In both checks the
binomial expansions have only powers of two in their denominators
and unit constant terms after the indicated normalizations. They
are valid at the odd primes by factoring the difference of squares.

At two the phases are one modulo four and $T$ is a unit, since
$R_a,R_c,R_d$ are one modulo four. Thus $Y,S,V$ vanish modulo
$1+\mathrm i$ by (1), $S=(1+t^2l^3)/T$ and the definition of $V$
as $(Y-(1-tl)^2)/T$. The sum of the coefficients at $m=0$ is odd
for each polynomial. Therefore $H$ is a unit at $1+\mathrm i$.
If $P=0$, then $w^\sigma/r=-H/\bar H$. The right side is one
modulo 2 since conjugation is trivial modulo 2. The left side is
$\mathrm i$ modulo 2, a contradiction.

We conclude that $P$ is a nonzero Gaussian integer divisible by
$\pi^2$ and $\bar\gamma^2$. Indeed these are the factors at the
two checked places. The relation with $\bar P$ gives the additional
factor $\bar\pi^{2(1-\sigma)}$ at the pole of $w$ and integrality
at the zero of $r$. The triangle inequality now gives
$$
         M^{2-\sigma}N\le |P|\le
         \begin{cases}
           374&(\sigma=1),\\
           11451764&(\sigma=-1).
         \end{cases}
$$

## 4. Checking the small pairs

The verifier takes all primitive Gaussian parameters of the
indicated sizes with odd real part, even nonzero imaginary part,
$M\ge17$, $M\equiv1\bmod8$, and $\gcd(M,N)=1$. It allows composite
norms and tests both relative conjugations. To check the aligned
determinant, clear the two real parts $\Re(ux),\Re(u/x)$ by
$M^4N^4$. Their numerators are
$M^2\Re(\gamma^8\bar\pi^4)$ and $\Re(\pi^8\bar\gamma^8)$.
No pair gives a square determinant.

Run `python3 research/hadamard/other_axis.py` from the repository
root with assertions enabled. The output columns are $\sigma$,
the number of nonzero terms of $H$, the bound and the number of
oriented pairs tested.

~~~text
1 10 374 10
-1 355 11451764 900
~~~
