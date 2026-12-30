# One relative sign in the $(3,-1)$ orientation

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use exactly the setting of [the opposite endpoint theorem](split-y-13.md),
including $Y_1=1$, $Y_2=N$ a prime power, and the square product of
the two outer gcds at $1\pm a$. In the orientation left over from
that theorem the sign at $b$ is $-\epsilon$. Take the same rational
root $h$ with $T=h/Z_a$ reducing to one at the pole of $\rho$.

**Theorem.** At the zero of $\lambda$ we must have $T\equiv-1$.
The [last certificate](split-y-last.md) excludes this negative
relative sign separately.

## 1. Local signs

In the [phase table](split-y-13.md#1-four-vertices-and-three-auxiliary-functions)
replace just the entry at $b$ by
$Z_b=(\beta_1\beta_2/(\lambda\rho))^\epsilon$. This gives
$$
 u=\lambda^3,\quad x=\rho^4/\lambda,\quad
 v=\beta_1^4/\lambda,\quad w=\beta_2^4/\lambda.
$$
Write $t=\lambda^4$, $r=\pm\rho^2$ and $l=r^{-2}$.
Thus $ux^3=r^6\ne-1$ and $u/x=tl\ne\pm1$.
The same formulas in $u,x$ hold for $T,y,Z,W$ and their
absolute values. In particular with $Y=y/x^2$, $S=Z/(ux^3)$
and $V=W/x^2$ we have
$$
\begin{aligned}
 Y^2&=1+4t^3+6t^2l^2+(t^4+4t)l^4,\\
 S^2&=1+tl+\tfrac12\{-t^{-1}(1+Y)l^2+(5+Y)l^3-tl^4+t^2l^5\},\\
 S&=(1+l^3)/T,\qquad V=(Y-(1-tl)^2)/T.                         \tag{1}
\end{aligned}
$$

Put $E=(\beta_1/\beta_2)^2$ and $F=(\beta_1\beta_2)^2$.
At the zero of $\lambda$, comparing the terms of order
$\lambda^{-2}$ in $c+d=2a$ and $c-d=2b$ gives
$$
 E-E^{-1}\equiv0,\qquad -(E+E^{-1})\rho^2\equiv 2\epsilon F/\rho^2 .
$$
Thus $F^2\equiv r^4$, which also holds at the conjugate place by
inversion. By the [axial identity](axial-bound.md#1-a-quartic-equation),
$$
               T^2=\frac{1+t/(F^2r^4)}{1+t/r^2}.
$$
At $t=0$ we have $T^2\equiv1$, and at $t=\infty$ we have
$T^2\equiv r^{-6}$. Choose the sign of $r$ for $Tr^3\equiv1$
at $t=\infty$. Suppose for contradiction $T\equiv1$ at $t=0$ too.

At both of these places $S$ is integral. At $t=0$, $Y$ is integral,
so multiplying (1) for $S^2$ by $t$ gives $Y\equiv-1$.
At $t=\infty$, $Y'=y/u^2=Y/(tl)^2$ is integral and multiplying
the same identity by $t^{-2}$ gives $Y'\equiv-1$.

## 2. A certificate with two zeros

A row $[i,j,m,[c_0,\ldots,c_d]]$ in [the data](split_y_31.json)
contributes
$$
        t^i \sum_{h=0}^d c_h r^{j+h}\cdot (1,Y,S,V)_m
$$
to the polynomial $P$, using zero-based indices.
The ranges are $-14\le i\le11-2(m\bmod 2)$ and
$(0,4,5,3)_m\le j+h\le42$. The lower bounds for the second
variable again ensure integrality at the zero of $r$ by the
[orders of the four functions](split-y-13.md#3-the-certificate-at-odd-primes).
Away from $2MN$ these functions are integral.

The [verifier](split_y_31.py) uses the following three formal tests.

| Local variable $z$ | Product | Divisible by |
|---|---|---|
| $t$ | $z^{14}P$ | $z^{14}$ |
| $1/t$ | $z^{11}P$ | $z^{12}$ |
| $1/r$ | $z^{42}P$ | $z^{44}$ |

For the last row use (1), with $S\equiv1$ and $Y$ kept as
a formal root of its monic equation. For the other rows set
$U=tl$ and use the [quartic identity](axial-bound.md#1-a-quartic-equation)
$$
 T^2=
 \frac{2tr^4(1+U)-1+5U-U^2+U^3+(1-U)Y}
      {2\{tr^4(1+U)^2-(1-U)^2\}}.
$$
At $t=0$ expand $Y$ about $-1$ and $1/T$ about $1$.
At $t=\infty$ divide numerator and denominator by $U^3$,
substitute $Y=U^2Y'$ and expand $Y'$ about $-1$ and $1/(Tr^3)$
about $1$. These use only powers of two and units in the denominators.
In particular the argument does not divide by $1+l^3$ at either
place over $M$. As in the preceding proof, exact divisibility
of the truncated power series specializes at every odd prime
concerned. Hence $P$ has Gaussian divisors of absolute values
$M^2,N^2$ and is integral away from two.

## 3. At two

Put $t=1+16A$, $r=e_0(1+8B)$ with $e_0=\pm1$ and $A,B$ integral
at two. We have $B\ne0$. Again expand about $Y_0=\pm4$ and $S_0=\pm2$.
The [convergence and tail estimates](split-y-13.md#4-dyadic-nonvanishing)
hold with the same bounds. Indeed the degree one and two parts
of $Y^2/16$ are
$$
 32(A-B),\qquad 384A^2-896AB+960B^2.
$$
For $S^2/4$ omitting the terms containing $Y$ they are
$8A-32B$ and $960B^2-320AB$. The omitted contribution is
$(Y/4)t^{-1}l^3(t-r^2)/2$. The bounds in higher degrees follow
as before from the factors 16 and 8, including for negative powers.
In $V$ the denominator $(1+l^3)/2$ after extracting $S/2$
has constant term one and coefficient valuations at least $3n-1$
in degree $n>0$. Thus every coefficient of total degree $n$ in
$P$ has valuation at least $n$.

On seven branches the verifier finds the constant term has valuation
13 and all other terms through degree 13 have strictly greater
valuation. On $(e_0,Y_0,S_0)=(1,-4,2)$ this holds for the coefficient
of $B$ instead. On this branch the verifier checks the exact
vanishing at $B=0$ by substituting the section
$$
          r=1,\quad Y=-(1+t)^2,\quad S=2,\quad V=-2(1+t^2).
$$
Hence $B$ divides the whole series on this branch and the tail
after division still has coefficients of valuation greater than 13.
In every case $P\ne0$ and $2^{13}\mid P$.

## 4. Finite check

By the coefficient sum with weights $(1,4,4,7)$,
$$
  2^{13} M^2N^2\le |P|\le18653361771229973882,\qquad MN<48000000.
$$
Use the [same Gaussian parameters](split-y-13.md#5-bound-and-enumeration).
Here $ux=\lambda^2\rho^4$ and $u/x=\lambda^4/\rho^4$.
Consequently the required square after clearing denominators is
$$
 \big(M^2(A_0R-B_0H)\big)^2-
          \big(A_0B_0 R-(A_0^2-B_0^2)H/2\big)^2 .
$$
Run from the repository root with Python 3.

~~~sh
python3 research/hadamard/split_y_31.py
~~~

There are 1,527,899 individual parameters, 14,679,862 coprime
pairs and 23,164,101 nonnegative signed trials. None is a square.
