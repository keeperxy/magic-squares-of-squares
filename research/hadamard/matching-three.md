# Filling the missing matching direction

**Proposed computer-assisted proof, 2026-12-30. AI-generated and unrefereed.**

Use the [one-balanced convention](../one-balanced/bounds.md#1-indexing-the-comparisons)
with $b$ omitted at $M=p^k$. For a primitive grid of nine distinct
positive squares the three full directions have a common parity
$\epsilon$. Assume $m=3$ and the missing direction has opposite
edge signs. In the [projection onto $a,c,d$](axial-recovery.md#1-statement)
the exceptional prime then fills the missing matching direction.
Suppose the full block at the other matching direction consists
of a single prime power $N$. The full nonmatching blocks may
contain arbitrarily many primes.

**Theorem.** The product $L_b$ of the outer root gcds at midpoints
$1\pm a$ is nonsquare.

**Consequence for four distinct center primes of width one.**
With a single balanced row omitting a corner we now have the
following bounds on the balanced power and the center root.

| Index | Exponent | Balanced power | Center root |
|---|---|---:|---:|
| $m=1$ | odd | $M>10^8$ | $e>9\cdot10^{70}$ |
| $m=1$ | even | $M>10^{16}$ | $e>9\cdot10^{206}$ |
| $m=3$ | odd | $M>10^7$ | $e>7\cdot10^{54}$ |
| $m=3$ | even | $M^3>10^{16}$ | $e>7\cdot10^{39}$ |

Indeed the [odd case](corner-cube.md) and the [whole $m=1$ case](other-axis.md)
are known in this calculation. For even $k$, the
[remaining possibility](corner-cube.md#8-the-effect-on-even-exponents)
for $M^3\le10^{16}$ would have opposite missing edge signs and
$L_b$ square, excluded here. In particular we use
[the square denominator bound](square-denominators.md) when
both products are nonsquares, and [the height inequality](../one-balanced/advance-corner.md)
$e>2^{-27}M^9$. When $m=3$ and the missing edge signs agree,
a square $L_b$ is still open, but would imply $M>10^9$ by
[axial recovery](axial-recovery.md#1-statement). The table does
not exclude the existence of a grid above these lower bounds.

## 1. The positive branch

Suppose $L_b$ square. We have $M\ge17$ and $M\equiv1\bmod8$ by
[the individual character test](corner-cube.md#6-a-residue-test-for-either-index).
Use the notation and orientation of the
[repeated block proof](other-axis.md#1-the-phases), except that
the balanced row now occupies $Y_1$, with the full matching block
still at $Y_2$. Thus
$$
 Z_a=F\rho\lambda,\qquad Z_b=(F/\rho)^\epsilon,\qquad
 Z_c=D\lambda/\rho,\qquad Z_d=D\rho/\lambda,
 \qquad D=\beta_1/\beta_2,\qquad F=\beta_1\beta_2 .
$$
Here $\lambda=\pi/\bar\pi$ and $\rho=\gamma/\bar\gamma$ have
primitive parameters of odd real part and norms $M,N$ respectively.
In the same vertex order as there,
$$
 u=\lambda^3,\qquad x=\rho^4/\lambda,\qquad
 v_1=\beta_1^4\lambda,\qquad v_2=\beta_2^4\lambda .
$$
Put
$$
 w=\pm\mathrm i\lambda^2,\quad t=-w^2,\quad r=\pm\rho^2,\quad
 l=r^{-2},\quad h=tl,\qquad J=F^4 .
$$
Write $T$ for a rational square root of $R_a-(R_c-R_d)/2$
divided by $Z_a$. Its existence follows from
[the two axial roots](axial-recovery.md#2-two-square-roots-on-the-unit-circle).
The [quartic identities](axial-bound.md#1-a-quartic-equation) give
$$
             T^2=\frac{1+1/(v_1v_2x^2)}{1+u/x}
                 =\frac{1+1/(Jr^4)}{1+h}.
$$
At the unique pole of $r$, choose the sign so $T\equiv1$.

At the zero of $\lambda$ put $E=D^2$. Multiplying
$2\mathrm i(c-d)=4\mathrm i b$ and
$2\mathrm i(c+d)=4\mathrm i a$ by $\lambda^2$ and reducing gives
$$
 E+E^{-1}\equiv0,\qquad (E-E^{-1})\rho^2\equiv-2/(F^2\rho^2).
$$
Hence $Jr^4\equiv-1$ and $T^2\equiv0$ at this place.
Use the same $y,Y=y/x^2,S,V$ as in
[the $(3,-1)$ calculation](split-y-31.md#1-local-signs).
There is a change of branch here. From the quartic expression for $y$,
$$
 (1-h)Y=2\{tr^4(1+h)^2-(1-h)^2\}T^2
       -\{2tr^4(1+h)-1+5h-h^2+h^3\}.
$$
Consequently $Y\equiv1$ at $w=0$.

## 2. Two independent sign choices

The functions satisfy
$$
\begin{aligned}
 Y^2&=1+4t^3+6t^2l^2+(t^4+4t)l^4,\\
 S^2&=1+h+\tfrac12\{-t^{-1}(1+Y)l^2+(5+Y)l^3-tl^4+t^2l^5\},\\
 S&=(1+l^3)/T,\qquad \tau=V/S=(Y-(1-h)^2)/(1+l^3).
\end{aligned}
$$
In particular $S\equiv1$ at the pole of $r$. As in
[the conjugate-paired calculation](split-y-last.md#1-the-setup-and-the-extra-functions),
$\bar Y=r^4Y/t^2$ and $\bar\tau=\tau/(tr)^2$.
The basis
$$
        \mathcal B=(1,Y,S,V,S\bar S,V\bar S/(tr),V\bar V)
$$
has real last three entries, is integral away from $2MN$ and has
absolute values bounded by $1,4,4,7,16,28,49$ respectively.

At $w=0$ we have
$$
\begin{aligned}
 (w r^2 S)^2 &= -tr^4(1+h)+\tfrac12\{1+Y-h(5+Y)+h^2-h^3\},\\
 (w^2\bar S/r^5)^2 &= t^2l^5+tl^4+\tfrac12\{1+Y-h(1+Y)+5h^2-h^3\}.
\end{aligned}
$$
Both right sides reduce to one. Choose the signs of $w$ and $r$
so that both roots on the left reduce to one. The first sign
affects just the first root and the second sign just the second
root. To expand $V$ without dividing by $1+l^3$ here, observe
$$
 \tau=tQ,\qquad
 Q=\frac{4(l+t^2)}{Y+(1-h)^2}.
$$
This follows by subtracting $(1-h)^4$ from $Y^2$. Its denominator
reduces to two. In particular, with $s=wS$, $s'=w^2\bar S$,
$$
 V=-wsQ,\quad \bar V=-w^{-4}s'lQ,\quad
 w^3(\mathcal B_4,\mathcal B_5,\mathcal B_6)=ss'(1,Q/r,lQ^2).
$$

## 3. Certificate

For each row $[i,j,m,[c_0,\dots,c_d]]$ in
[the coefficient file](matching_three.json), include in $H$ the term
$w^i\sum_{n=0}^d c_n r^{j+n}\mathcal B_m$, with indices starting
at zero. Put
$$
                P=H+\bar H/(wr)=\bar P/(wr).
$$
The [verifier](matching_three.py) checks exact Laurent polynomial
identities at the two places.

* At $w=0$ clear $w^{16}$ and expand with the three specified
  roots $Y,w r^2 S,w^2\bar S/r^5$. The coefficients through degree
  16 vanish.
* At $z=1/r=0$ clear $z^{18}$, keeping $Y$ with its monic
  equation and using $S\equiv1$. The part independent of $\bar S$
  vanishes through degree 18 and the coefficient of $\bar S$
  through degree 23. The conjugate equation for $S^2$ bounds the
  pole order of $\bar S$ by five since $\bar Y$ has pole order
  at most four.

Only powers of two occur in the denominators of the expansions.
The monic relations and the selected unit roots justify specializing
as in [the repeated block proof](other-axis.md#3-two-divisibilities-and-nonvanishing).
At two the proof there applies unchanged to $Y,S,V$ since
$T$ is a unit, $S=(1+l^3)/T$ and $V=(Y-(1-h)^2)/T$. In particular
they vanish modulo $1+\mathrm i$. The sum of the coefficients
at $m=0$ is odd, so $H$ is a unit there. The equality $P=0$
would give $1/(wr)=-H/\bar H$, impossible modulo 2.

Thus $P$ is a nonzero Gaussian integer divisible by $\pi^2$
and $\bar\gamma^2$. At the pole of $w$ the conjugate identity
gives the additional factor $\bar\pi^4$, and it gives integrality
at the zero of $r$. The sum of the absolute coefficients weighted
by the basis bounds, doubled for the conjugate, gives
$$
                     M^3N\le |P|\le 2103691872 .
$$

## 4. Finite check

Use the [same pair enumeration](other-axis.md#4-checking-the-small-pairs)
with this bound. This time $ux=\rho^4\lambda^2$ while
$u/x=\lambda^4/\rho^4$. Thus the first numerator becomes
$M^2\Re(\gamma^8\pi^4)$ and the second stays
$\Re(\pi^8\bar\gamma^8)$. None of the 166,834 oriented pairs
gives a square aligned determinant.

Run `python3 research/hadamard/matching_three.py` from the
repository root with assertions enabled. The columns count the
terms of $H$, give the sum at $m=0$ and the bound, and count the
oriented pairs.

~~~text
413 -14387443 2103691872 166834
~~~
