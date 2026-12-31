# Opposite missing edge signs at index three

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the [one-balanced convention](../one-balanced/bounds.md#1-indexing-the-comparisons)
for a primitive grid of nine distinct positive squares with center
$e^2$. The power $P=p^k$ omits the edge $d$. There are three full
directions of one parity $\epsilon$, with $m=3$. Suppose the missing
direction has opposite edge signs. Assume $N=Q_c$ is a prime power.
The other two full blocks may contain arbitrarily many primes.

**Theorem.** The product $L_b$ of the outer root gcds at $1\pm a$
is nonsquare.

## 1. The phases and a common normalization

Suppose $L_b$ square. Orient positively at $a$ and write
$(1,-\epsilon,\eta,-\eta)$ for the missing direction. Its
restriction $(1,-\epsilon,\eta,0)$ is the balanced row. The
direction at $N$ is $(1,-\epsilon,-\eta,\eta)$. Let $\lambda=\pi/\bar\pi$
and $\rho=\gamma/\bar\gamma$ be the ratios at $P,N$ respectively,
with primitive Gaussian parameters of those norms and odd real parts.

As in [the corner-index calculation](edge-corner.md#1-removing-the-balanced-power-from-one-coordinate),
take
$$
 u=Z_a Z_b^{-\epsilon}(Z_c/Z_d)^\eta=\lambda^3,\qquad
 x=Z_a Z_b^{-\epsilon}(Z_d/Z_c)^\eta=\lambda\rho^4 .
$$
Indeed orthogonality leaves only the indicated full contribution
at $N$, and the exponents at $P$ are the dot products with the
balanced row. For $\eta=-1$ this amounts to exchanging $c,d$ and
negating $b$ in the axial identities. Write $R_j=\Re Z_j^2$.
The [edge factorization](endpoint-axis.md#1-a-disk-with-a-pole-on-only-one-side)
gives a rational $h_0$ with $h_0^2=R_a-\eta(R_c-R_d)/2$.
Put $T=h_0/Z_a$. At the unique pole of $\rho$ the other two
vertices are units. Thus $T^2$ reduces to one by the
[axial identity](axial-poles.md#2-a-pole-of-order-three).
Choose the sign so $T$ reduces to one. The support at $N$ gives
$u\ne\pm x$ and $ux^3\ne-1$.

Take $\mu\in\{1,\mathrm i\}$ and write
$$
 w=\pm\mu\lambda,\qquad r=\pm\mu\rho^2,\qquad h=u/x=(w/r)^2.
$$
Using the same $\mu$ preserves $u^4=w^{12}$, $x^4=w^4r^8$ and
$ux^3=(wr)^6$. Use the [four integral functions](axial-full.md#1-four-integral-functions)
in the form
$$
 Y=y/x^2,\qquad S=Z/(ux^3)=\frac{1+(wr)^{-6}}T,\qquad
 V=W/x^2=S\tau,\qquad \tau=\frac{Y-(1-h)^2}{1+(wr)^{-6}}.
$$
The equations for $y^2,Z^2$ give
$$
\begin{aligned}
 Y^2&=1+4w^{12}+6h^2+h^4+\frac4{w^4r^8},\\
 S^2&=1+h+\frac{(h-1)Y+h^3-h^2+5h-1}{2w^8r^4}.
\end{aligned}                                                    \tag{1}
$$
The [aligned determinant](common-parts.md#2-denominators-and-a-norm-identity)
makes $y/(ux)$ real since its square is a rational square.
Consequently
$$
 \bar Y=Y/h^2,\qquad \bar\tau=\tau/(w^{10}r^2).
$$
Use the basis indexed from zero
$$
 \mathcal B=\left(1,Y,S,V,S\bar S,\frac{V\bar S}{w^5r},V\bar V\right).
$$
Its last three entries are real. All entries are integral away
from $2PN$ and have absolute values at most $1,4,4,7,16,28,49$
respectively by the formulas for the four functions.

## 2. Selecting the branches

At $w=0$ set $y_0=w^2Y$, $s=w^5S$, $s'=w\bar S$. The first
equation of (1) gives $y_0r^4\equiv\pm2$. Changing $\mu$ from
one to $\mathrm i$ negates $y_0r^4$, so we can take the negative
sign. The second equation and its conjugate give
$$
\begin{aligned}
 s^2&=w^{10}(1+h)+
       \frac{(h-1)y_0+w^2(h^3-h^2+5h-1)}{2r^4},\\
 (s')^2&=w^2+r^2+\frac{r^4}2
  \left(w^2r^4y_0(r^2-w^2)+w^4(r^6-w^2r^4+5w^4r^2-w^6)\right).
\end{aligned}
$$
Thus $s^2\equiv r^{-8}$ and $(s')^2\equiv r^2$.
Choose the sign of $w$ so that $sr^4\equiv1$, then the sign
of $r$ so that $s'/r\equiv1$. These choices preserve all
earlier conditions. With
$$
 q=\tau/w^4=\frac{(y_0-w^2(1-h)^2)r^6}{1+(wr)^6}
$$
we have $wV=sq$ and $w^7\bar V=s'q/r^2$.

## 3. A certificate integral at both places over the full block

For each row $[i,j,m,[c_0,\dots,c_d]]$ in
[the coefficient file](edge_three.json), include in $H$ the term
$w^i\sum_{n=0}^d c_n r^{j+n}\mathcal B_m$. Put
$$
             F=H+w^{-4}\bar H=w^{-4}\bar F.
$$
The [verifier](edge_three.py) checks two Laurent expansions.

* At $w=0$ it multiplies $F$ by $w^{20}$ and uses the three
  roots of §2. The coefficients through degree 20 vanish as
  Laurent polynomials in $r$.
* At $z=1/r=0$ it keeps $Y$ with its monic equation (1) and uses
  $S\equiv1$. Write $F=A+B\bar S$ by substituting $V=S\tau$,
  $\bar V=\bar S\tau/(w^{10}r^2)$ and $\bar Y=Y/h^2$.
  The coefficients of $z^{20}A$ through degree 19 and of
  $z^{20}B$ through degree 24 vanish after reduction by (1).
  Since $\bar Y$ has pole order at most four, the conjugate
  of (1) bounds the pole order of $\bar S$ by five. Thus $F$
  is integral here.

Only powers of two occur in denominators of the expansions.
Each specified square root, normalized to have constant term
one, specializes at the indicated odd prime by factoring the
difference of squares. The monic equation for $Y$ at $z=0$
requires no choice of root or division by its residue.

The first check gives divisibility by $\pi$. The relation with
$\bar F$ then gives divisibility by $\bar\pi^5$ at the pole of $w$,
and the second check gives integrality also at the zero of $r$ by
the same relation.

## 4. Nonvanishing and the bound

At two the original phases are one modulo four and $T$ is a
unit. Hence $Y^2\equiv0\bmod4$ by (1), so $Y\equiv0\bmod2$.
Also $S,V\equiv0\bmod2$ by their numerators $1+(wr)^{-6}$ and
$Y-(1-h)^2$ over $T$. Since $w,r\equiv\mu\bmod2$, the constant
basis entry contributes one modulo two for both choices of
$\mu$. Indeed its total coefficient sum is $1464544545$, and
the sum over monomials $w^i r^j$ with $i+j$ odd is $714731034$.
Thus $H\equiv1\bmod2$. As $w^{-4}\equiv1\bmod4$ we obtain
$F\equiv2\bmod4$ by adding the conjugate.

Therefore $F$ is a nonzero Gaussian integer divisible by
$2\pi\bar\pi^5$. Twice the absolute coefficient sum weighted
by the basis bounds gives
$$
       2P^3\le |F|\le293525487078<2\cdot73^6.
$$
This forces $P<73^2$. Even $k$ is impossible since the
[edge theorem](../one-balanced/edge.md#1-statement) gives
$p\equiv1\bmod8$ with $2$ a fourth power at $p$. Neither
$17$ nor $41$ passes this test. The
[odd exponent sieve](../one-balanced/sieve.md#5-completed-calculation)
excludes the remaining range.

From the repository root with assertions enabled, run

~~~sh
python3 -B research/hadamard/edge_three.py
python3 -B research/one-balanced/sieve.py 5329
~~~

The second command uses python-flint 0.9.0. The output is

~~~
1328 1464544545 714731034 293525487078
norm limit 5329 after preliminary filters 2 survivors [0, 0]
~~~
