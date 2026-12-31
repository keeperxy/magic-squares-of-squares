# The second axis at a balanced edge of index one

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the [one-balanced convention](../one-balanced/bounds.md#1-indexing-the-comparisons)
for a primitive grid of nine distinct positive squares with center
$e^2$. The power $P=p^k$ omits the edge $d$. There are three full
directions of one parity $\epsilon$, with $m=1$ and $z=c$.
Suppose the missing direction has opposite edge signs.
Assume $N=Q_c$ is a prime power. The other two full blocks may
contain arbitrarily many primes.

**Theorem.** The product $L_b$ of the outer root gcds at $1\pm a$
is nonsquare.

**Consequence.** For four distinct center primes of width one
and a single balanced edge with $m=1$, **both products are
nonsquare for every index**. Exchanging $a,b$ and negating $d$
interchanges equal and opposite missing edge signs. Apply
[the deficient endpoint result](endpoint-axis.md) on the first
axis and either [the corner-index calculation](edge-corner.md)
or this theorem on the second axis. The same
[denominator and height argument](edge-corner.md) now gives

| Exponent | Balanced power | Center root |
|---|---:|---:|
| odd | $P>10^9$ | $e>1.5\cdot10^{67}$ |
| even | $P>10^{16}$ | $e>1.5\cdot10^{123}$ |

This does not exclude grids above these lower bounds.

## 1. The phases

Suppose $L_b$ square. Orient positively at $a$ and write
$(1,-\epsilon,\eta,-\eta)$ for the missing direction.
The direction at $N$ is $(1,-\epsilon,-\eta,\eta)$, with
restriction $(1,-\epsilon,-\eta,0)$ at the balanced power.
Use Gaussian ratios $\lambda=\pi/\bar\pi$ and $\rho=\gamma/\bar\gamma$
with primitive parameters of odd real part and norms $P,N$ respectively.
Let $\beta_1,\beta_2$ be the ratios for the full directions with
edge signs $++$ and $--$ in this orientation. Then for
$F=\beta_1\beta_2$, $D=\beta_1/\beta_2$ the circle roots are
$$
 Z_a=F\rho\lambda,\quad Z_b=(F/(\rho\lambda))^\epsilon,\quad
 Z_c=D(\rho\lambda)^{-\eta},\quad Z_d=D\rho^\eta .
$$
In the units of [the axial calculation](axial-poles.md#1-both-configurations)
write $R_j=\Re Z_j^2$, $j=\Im Z_j^2$. At the zero of $\lambda$,
the offset $d=a-b$ is integral. Comparing $2\mathrm i\lambda^2 a$
and $2\mathrm i\lambda^2 b$ gives
$$
          -F^{-2}\rho^{-2}\equiv\epsilon F^2\rho^{-2},
          \qquad J=F^4\equiv\delta,\quad\delta=-\epsilon .
$$

As in [the other indices](edge-corner.md#1-removing-the-balanced-power-from-one-coordinate),
take
$$
 u=Z_a Z_b^{-\epsilon}(Z_c/Z_d)^\eta=\lambda,\qquad
 x=Z_a Z_b^{-\epsilon}(Z_d/Z_c)^\eta=\lambda^3\rho^4 .
$$
For $\eta=-1$ this amounts to exchanging $c,d$ and negating $b$
in the axial identities. In either case the product of the
other two vertices is $J$. The [edge factorization](endpoint-axis.md#1-a-disk-with-a-pole-on-only-one-side)
gives a rational $h_0$ with $h_0^2=R_a-\eta(R_c-R_d)/2$.
The [quartic identities](axial-bound.md#1-a-quartic-equation)
give
$$
              T=h_0/Z_a,\qquad T^2=\frac{1+1/(Jx^2)}{1+u/x}.
$$
The support of $\rho$ gives $u\ne\pm x$ and $ux^3\ne-1$.
In particular $T\ne0$ as $J$ is a unit at the pole of $\rho$.

## 2. Two choices of sign

Put $t=\delta\lambda^2$, $r^2=\delta\rho^4$, $l=r^{-2}$ and
$h=u/x=l/t$. Use the [four integral functions](axial-full.md#1-four-integral-functions)
in the form
$$
 Y=y/x^2,\quad S=Z/(ux^3)=(1+l^3/t^5)/T,\quad
 V=W/x^2=S\tau,\quad \tau=\frac{Y-(1-h)^2}{1+l^3/t^5}.
$$
Substitution gives
$$
\begin{aligned}
 Y^2&=1+4t^2+6h^2+h^4+4l^4/t^6,\\
 S^2&=1+h+\frac{l^2}{2t^4}\left(-1-Y+(5+Y)h-h^2+h^3\right).
\end{aligned}                                                    \tag{1}
$$
The [aligned determinant](common-parts.md#2-denominators-and-a-norm-identity)
makes $y/(ux)$ real since its square is a rational square.
Hence $\bar Y=t^2r^4Y$ and $\bar\tau=\tau/(t^3r^2)$.
Use the basis indexed from zero
$$
       \mathcal B=(1,Y,S,V,S\bar S,V\bar S/(tr),V\bar V).
$$
The conjugate of entry 5 is entry 5 **divided by $t$**.
The entries are integral away from $2PN$ and have absolute
values at most $1,4,4,7,16,28,49$ by the formulas for the four
functions.

* At the unique pole of $\rho$, choose the sign of $h_0$ to
  give $T\equiv1$, hence $S\equiv1$.
* At the zero of $t$, the formula for $T^2$ gives
  $t^2T^2\equiv l$ since $x^2=\delta t^3r^4$ and $J\equiv\delta$.
  Thus $t^8 S^2\equiv l^5$. Comparing with (1) gives
  $t^3Y\equiv2l^2$. Choose the sign of $r$ so $r^5 t^4 S\equiv1$.
  This does not change $T$ or $S$.
* At the pole of $t$, $T^2$ reduces to one. Thus at the zero
  of $t$, $\bar S$ reduces to a sign $\sigma$. We allow both
  values, with no assumption that the first sign choice fixes a
  particular value of $\sigma$.

## 3. Two paired sums for each branch

For $\sigma=\pm1$ and each pairing sign $\kappa=\pm1$, let
a row $[\sigma,\kappa,i,j,m,[c_0,\ldots,c_d]]$ in
[the data](edge_index.json) contribute
$t^i\sum_{n=0}^d c_n r^{j+n}\mathcal B_m$ to $H$.
Put
$$
     G=H+\frac{\kappa}{tr}\bar H=\frac{\kappa}{tr}\bar G .
$$

At $t=0$ the [verifier](edge_index.py) uses the power series
for $t^3Y$, $t^4 S$ and $\bar S$ with the three leading terms from
§2. With $q=\tau/t^2$ it uses
$$
 q=\frac{t^3Y-t(t-l)^2}{t^5+l^3},\quad
 t^2V=(t^4 S)q,\qquad t\bar V=\bar S ql .
$$
After multiplying $G$ by $t^{12}$ all terms have nonnegative
order and the coefficients through degree 12 vanish.

At $z=1/r=0$ retain $Y$ with its monic equation (1) and expand
$S$ with constant one. The pole order of $\bar S$ is at most
five by the conjugate of (1) since $\bar Y$ has pole order at
most four. Write $z^{14}G$ as a sum of two series, factoring
$\bar S$ out of the second. The first series vanishes through
degree 14 and the coefficient of $\bar S$ through degree 19.
Thus $G$ has order at least one in $z$.

These are exact identities of Laurent polynomial coefficients.
The indicated leading terms are units at the respective odd
primes, and denominators in the square-root expansions are powers
of two. Specialization to the chosen roots follows by factoring
the difference of squares. At the second pole neither a choice
of residue for $Y$ nor an inversion of $Y$ is required.

## 4. Nonvanishing and size

At two $u,x,\lambda,\rho$ are one modulo four by normalization.
Then $Y^2\equiv0\bmod4$, so $Y\equiv0\bmod2$ in the Gaussian
integers localized at two. Also $T$ is a unit by the axial
identity for $h_0^2$. Both $S$ and $V$ vanish modulo two by
their formulas using $T$. The sum of coefficients at $m=0$
is odd in each case, so $H$ is a unit at $1+\mathrm i$.

* If $\delta=1$, then $r=\pm\rho^2$. Choose $\kappa$ so
  $\kappa/(tr)\equiv1\bmod4$. Now $H\equiv1\bmod2$ and
  $G\equiv 2\Re H\equiv2\bmod4$.
* If $\delta=-1$, then $r=\pm\mathrm i\rho^2$. For either sign
  $\kappa/(tr)\equiv\mathrm i\bmod2$, and
  $G\equiv(1+\mathrm i)H\not\equiv0\bmod2$ since
  $\bar H\equiv H\bmod2$.

Thus one of the checked sums is nonzero. Its orders at the
zero of $t$ and pole of $r$ give factors $\pi^2$ and
$\bar\gamma^2$. At the pole of $t$ the conjugate identity gives
the additional factor $\bar\pi^4$, and it gives integrality at
the zero of $r$. Therefore $G$ is a Gaussian integer and
$$
             P^3 N\le |G|\le 1731170118<1201^3.
$$
The second bound uses twice the sum of absolute coefficients
weighted by the bounds in §2. By the
[edge theorem](../one-balanced/edge.md#1-statement) $p\equiv1\bmod8$
and 2 is a fourth power at $p$, hence $p\ge73$. This excludes
even $k$. For odd $k$ already the
[preliminary checks](../one-balanced/sieve.md#4-combining-tests)
of the existing sieve exclude this range.

## 5. Reproduction

Run in the repository root with assertions enabled. The first
check uses only Python integers and rational numbers. The sieve
uses python-flint 0.9.0.

~~~sh
python3 -B research/hadamard/edge_index.py
python3 -B research/one-balanced/sieve.py 1201
~~~

Columns in the first check are $\sigma,\kappa$, number of
nonzero terms, coefficient sum at $m=0$ and weighted bound.

~~~
1 1 229 -1069 127104
1 -1 223 -581 115076
-1 1 682 -2820813 1731170118
-1 -1 685 -1979103 1720106416
norm limit 1201 after preliminary filters 0 survivors [0, 0]
~~~
