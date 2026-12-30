# Opposite endpoint signs and vertex exponents $(1,-3)$

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [deficient midpoint setting](midpoint-axis.md) for a
proper primitive grid. The row at $M=p^k$ omits the corner $a$
and has full magnitude at the other three slots. Its endpoint
signs are **opposite**. The other rows are full, all of parity
$\epsilon$, and the outer progressions at $1\pm a$ have square
product of root gcds. Suppose the matching block $Y_1$ is empty
and $Y_2=N$ is a prime power, after interchanging $c,d$ and
negating $b$ if needed.

**Theorem.** With the exceptional row oriented positively at $c$,
its index at $b$ cannot have sign $\epsilon$. Equivalently, the
two matching vertices cannot have respective exponents $1,-3$
at the distinguished prime in this orientation.

## 1. Four vertices and three auxiliary functions

Suppose the excluded sign occurs. Take the phases
$\beta_1,\beta_2,\rho,\lambda$ at $X_1,X_2,N,M$, respectively,
in the orientation of the deficient midpoint theorem. Write
$\rho=\gamma/\bar\gamma$ and $\lambda=\pi/\bar\pi$ with
primitive Gaussian parameters of odd real part and norms $N,M$.
The signs give
$$
 Z_a=\beta_1\beta_2\rho,\qquad
 Z_b=(\beta_1\beta_2\lambda/\rho)^\epsilon,\qquad
 Z_c=(\beta_1/\beta_2)\lambda/\rho,\qquad
 Z_d=(\beta_1/\beta_2)\rho/\lambda.
$$
The vertices in [the equal-sign calculation](split-x.md#1-the-phases-and-the-two-height-scales)
are now
$$
 u=\lambda,\quad x=\rho^4/u^3,\quad v=\beta_1^4 u,\quad w=\beta_2^4 u.
$$
In particular $x\ne\pm u$ and $ux^3\ne-1$ by the support of
$\rho$. Take $r=\pm\rho^2$ with the sign chosen below, and put
$t=u^4$, so $x=r^2/u^3$.

Use the same [quartic identities](split-x.md#2-a-laurent-polynomial-vanishing-at-the-second-pole)
with $T=h/Z_a$ and $h^2=R_a-(R_c-R_d)/2$ from the
[outer product argument](midpoint-axis.md#1-splitting-the-contribution-of-the-exceptional-prime).
Choose the sign of $h$ so $T\equiv1$ at the unique pole
of $\rho$. The functions $y$ and $Z=(ux^3+1)/T$ satisfy
$$
 y^2=(4u^4+1)x^4+6u^2x^2+u^4+4,\qquad
 Z^2=\frac x2(L-(x-u)y),                                      \tag{1}
$$
where $L=2u^2x^5+2u^3x^4-x^3+5ux^2-u^2x+u^3$.
We also use $W=(y-(x-u)^2)/T$. Multiplication by $(ux^3+1)^2$
and substitution from (1) verify
$$
 W^2=4u^5x^3+4u^4x^4-2u^3x+10u^2x^2-2ux^3+2uxy+2x^4-2x^2y.
$$
Define the four functions
$$
      1,\qquad Y=y/x^2,\qquad S=Z/(ux^3),\qquad V=W/x^2.
$$
Their complex absolute values are bounded by $1,4,4,7$
respectively, by (1) and the displayed square of $W$. Away from
$2MN$ these functions are integral by the same formulas. Directly,
with $l=r^{-2}$,
$$
\begin{aligned}
 Y^2 &=1+4t+6t^2l^2+(4+t)t^3l^4,\\
 S^2 &=1+tl+\tfrac12\{-t(1+Y)l^2+t^2(5+Y)l^3-t^3l^4+t^4l^5\},\\
 V &=(Y-(1-tl)^2)S/(1+t^2 l^3).                              \tag{2}
\end{aligned}
$$

## 2. Three local expansions

The only square root choices needed are the following.

* At the pole of $r$, $S\equiv1$ by $S=(1+t^2l^3)/T$.
  Retain $Y$ with its monic equation.
* At the zero of $u$ we have $Y\equiv1$ and $S\equiv\sigma$
  for some $\sigma\in\{1,-1\}$.
* At the pole of $u$ choose the sign of $r$ so $Z/r\equiv1$.
  There $y/u^2\equiv1$ as well.

For the last two claims put $E=(\beta_1/\beta_2)^2$,
$F=(\beta_1\beta_2)^2$, $J=F^2$. At the zero of $u$ the phases
$Z_c^2,Z_d^2,Z_b^{2\epsilon}$ are $Eu^2/\rho^2,E\rho^2/u^2,
Fu^2/\rho^2$. Compare the leading terms of $2\mathrm i(c+d)$
and $2\mathrm i(c-d)$ with those of $4\mathrm i a$ and $4\mathrm i b$.
Since $a$ is integral there,
$$
            E-E^{-1}\equiv0,\qquad E+E^{-1}\equiv2\epsilon F^{-1}.
$$
Hence $J\equiv1$ there and, by conjugate inversion, at the other
place over $p$. By the [axial identity](axial-bound.md#1-a-quartic-equation),
$$
              T^2=\frac{1+1/(vwx^2)}{1+u/x}
                   =\frac{1+t/(Jr^4)}{1+t/r^2}.
$$
At $u=0$ the first equation of (2) makes $Y$ integral. The
identity $S^2=(1+t^2l^3)^2/T^2$ gives $S\equiv\pm1$.
Comparing $(S^2-1)/t$ with (2) gives $Y\equiv1$.
At the pole of $u$, $T^2\equiv r^{-2}$, so $Z^2\equiv r^2$.
Writing $z=1/t$, $Y'=y/u^2$, $S'=Z/r$, (1) gives
$$
\begin{aligned}
 Y'^2&=1+4z+6r^4z^2+(4+z)r^8z^3,\\
 2S'^2&=(1+Y')(1-r^2z)+5r^4z^2+(2r^8-r^6)z^3+2r^{10}z^4 .
\end{aligned}
$$
This gives $Y'\equiv1$. The last three basis functions become
$$
  z^{-2}r^{-4}Y',\qquad z^{-2}r^{-5}S',\qquad
  z^{-2}r^{-3}\{Y'-(1-r^2z)^2\}S'/(1+r^6z^2).                 \tag{3}
$$

## 3. The certificate at odd primes

For the selected $\sigma$, take $P$ to be the Laurent polynomial
in [the coefficient file](split_y_13.json). A row
$[\sigma,i,j,m,[c_0,\ldots,c_d]]$ contributes
$$
         t^i \sum_{h=0}^d c_h r^{j+h}\cdot (1,Y,S,V)_m
$$
using zero-based indices. The range is $-5\le i\le9$ and
$(0,4,5,3)_m\le j+h\le22$. The lower bounds in the second
variable give integrality at the zero of $r$. In fact $x$ has
twice the order of $r$, $y$ is integral and $Z$ is divisible
by $r$ by (1). This works for $W$ too, since
$W=(y-(x-u)^2)Z/(ux^3+1)$ there.

The [verifier](split_y_13.py) checks three exact polynomial
identities using §2. The table gives the polynomial after clearing
negative orders and its required divisibility.

| Local variable $z$ | Product | Divisible by |
|---|---|---|
| $t$ | $z^5P$ | $z^5$ |
| $1/r$ | $z^{22}P$ | $z^{24}$ |
| $1/t$ | $z^{11}P$ | $z^{12}$ |

In the first two rows substitute (2), and in the third use (3).
For every local square root with specified residue sign expand
the binomial series about that sign. Its coefficients have
only powers of two in their denominators. A truncated root is
correct modulo the indicated power since its square is correct
and its sum with the actual root is a unit. In the middle row
reduce powers of $Y$ by (2), without taking its square root.
All the identities are formal over Laurent coefficients in the
remaining unit variable.

Thus $P$ is integral away from two. It is divisible by $r^{-2}$
at the pole of $r$ and by $u^{-4}$ at the pole of $u$, giving
Gaussian integer divisors $\bar\gamma^4,\bar\pi^4$ of absolute
values $N^2,M^2$, respectively.

## 4. Dyadic nonvanishing

All Gaussian phases are one modulo four at two, so write
$$
          t=1+16A,\qquad r=e_0(1+8B),\qquad e_0=\pm1
$$
with $A,B$ integral at two. Crucially $B\ne0$ by the support
of $\rho$. At $A=B=0$, the four choices in (2) are
$Y_0=\pm4$, $S_0=\pm2$. Expand about each choice, using (2).

The homogeneous terms of degree $n$ in each of $Y,S,V$
have 2-adic valuation at least $n$, normalized by $v_2(2)=1$.
Here are details justifying the tail estimate and convergence.

* For the first right side of (2) divided by 16, the constant
  is one. Terms in degrees 1 and 2 have respective valuations
  at least 5 and 6 by expansion. In degree $n\ge3$ the bound
  $3n-4\ge n+2$ follows directly by substitution. The binomial
  coefficients $\binom{1/2}{j}$ have valuation at least $-2j$,
  so the series for $Y/4$ has valuation at least $n$ in degree $n$.
* For the second right side divided by 4, omit the terms in
  $Y$ first. The constant is one, with bounds 3 and 6 in degrees
  1 and 2 and $3n-3\ge n+2$ thereafter. The omitted contribution
  is $(Y/4)tl^3(t-r^2)/2$. Since
  $(t-r^2)/2=8(A-B)-32B^2$, its terms likewise have valuations
  at least $n+2$ in positive degrees. This proves the estimate
  for $S/2$.
* In the last denominator $(1+t^2 l^3)/2$ the constant is one
  and positive-degree terms have valuations at least $3n-1$.
  Hence inversion preserves the required bound. The factor
  $S/2$ accounts for the two in the denominator of $V$.

Thus the series converge and realize all four choices of the
two successive square roots. The same coefficient bound holds
for $P$ by the binomial theorem on $t^i r^j$.

The verifier uses the following pairs $(b,v)$ for each choice
in order $(Y_0,S_0)=(4,2),(4,-2),(-4,2),(-4,-2)$.

| $\sigma$ | $e_0$ | Pairs |
|---|---|---|
| $+1$ | $+1$ | $(1,5),(0,4),(0,3),(0,3)$ |
| $+1$ | $-1$ | $(0,5),(0,5),(0,3),(0,3)$ |
| $-1$ | $+1$ | $(2,10),(0,7),(0,5),(0,5)$ |
| $-1$ | $-1$ | $(0,7),(1,10),(0,5),(0,5)$ |

For terms through degree ten the coefficient of $B^b$ has
valuation $v$, every other coefficient has strictly larger
valuation and every term contains $B^b$. This last assertion
also holds in **all** degrees. Indeed when $b>0$, substitution
of $r=e_0$ gives the exact section
$$
        Y=(1+t)^2,\quad S=e_0(1+t^2),\quad V=4e_0 t .
$$
The verifier checks that $P$ vanishes there, as does its derivative
in $r$ when $b=2$. For the derivative differentiate (2) with
respect to $r/e_0$ at one, giving
$Y'=-4t^2(t+3)/(1+t)$ and then $S',V'$ by substitution.
After clearing $t^5(1+t)(1+t^2)$ both tests are polynomial
identities of degree below 30 by the exponents in §3.
It suffices to check them at $t=1,\ldots,30$.

Since all higher coefficients have valuation greater than ten,
division by $B^b$ leaves a nonzero constant of valuation $v$ and
strictly smaller terms in dyadic absolute value. Thus $P\ne0$
and $v_2(P)=v+bv_2(B)\ge v$.

## 5. Bound and enumeration

From §§3–4 and the coefficient sums with weights $(1,4,4,7)$,
$$
 2^3 M^2N^2\le |P|\le2763920 \quad(\sigma=1),\qquad
 2^5 M^2N^2\le |P|\le48774437446874 \quad(\sigma=-1).
$$
Hence $MN<1250000$. Enumerate Gaussian parameters for $\pi,\gamma$
of all coprime odd norms $M,N>1$ in this range. They have
coprime coordinates with odd real part. Use positive coordinates,
retaining both relative conjugations. The program does not
require the norms to be prime powers at this step.

Write $\pi^4=A_0+\mathrm iB_0$, $\gamma^4=C+\mathrm iD$,
$R=C^2-D^2$ and $H=\pm2CD$. The
[aligned determinant](common-parts.md#2-denominators-and-a-norm-identity)
gives $4\Re(ux)^2+\Re(u/x)^2-1$ square. Using
$x=\rho^4/u^3$ and clearing a square shows that
$$
   \big(M^2(A_0R+B_0H)\big)^2-
          \big(A_0B_0 R-(A_0^2-B_0^2)H/2\big)^2
$$
must be an integer square. From the repository root run

~~~sh
python3 research/hadamard/split_y_13.py
~~~

There are 39788 individual Gaussian parameters of norm at most
250000, 284640 coprime pairs within the product bound and
453534 nonnegative signed determinant trials. There are **no squares**.
