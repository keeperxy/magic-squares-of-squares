# Bounded Laurent approximations at the two matches

**2026-12-29. Proposed AI-generated proof, unrefereed.**

Use the quantities of [the lifting argument](match-lifting.md),
including $Z,M,N$ and the coefficient norm there. Here
$\lambda=1+\sqrt2$, $M=\lambda^m$, $N=\lambda^n$.

**Lemma.** Suppose a grid realizes one of the two match patterns
with $m,n\ge2000$. In pattern 1 suppose $n<m<53n$,
and in pattern 2 suppose $m\le20n$ and $n\le8m$. Then for
$s=4$ and $s=8$ respectively, there is a Laurent polynomial $L$
such that
$$
 |sZ-L(M,N)|\le2^{880},\qquad \|L\|\le2^{880},\qquad
 2^{256}L\in\mathbb Z[\sqrt2][M^{\pm1},N^{\pm1}].
$$
Every term $M^iN^l$ of $L$ has $im+ln\ge0$. In pattern 1,
and in pattern 2 with $m\ge2n$, we have $|i|\le3$. In the
remaining case $|l|\le6$.

The proof retains powers of $\lambda$ with nonnegative exponents
and bounds the total discarded value in the real embedding.
The coefficients retained also need bounds at the other embedding.

## A denominator observation

For an integral polynomial equation $P(T,\mathbf u)=0$ with
$P(T,0)=T^4-1$, consider the series at $T(0)=\pm1$.
At total degree $b\ge1$ its coefficients have denominators
dividing $4^{2b-1}$. In the equation for that degree the unknown
has multiplier $\pm4$. Every other term uses at least two
positive degrees summing to $b$, or degrees summing to at most
$b-1$, by expanding at $T(0)$. Their denominators therefore
divide $4^{2b-2}$ by induction. Integral polynomial expressions
in these series, and reciprocals with constant term one, have
denominators dividing $4^{2b}$ at degree $b$ by multiplication
and the geometric series.

## 1. Two side matches

Write $d=\sqrt2$ in this section and let
$$
        r=\delta\lambda^{-(m-n)},\quad t=\lambda^{-4n},
        \quad rY=\frac X{d-A}.
$$
Here $A<0$. Otherwise $B\ge2V>3q^n$, whereas
$B^2\le C^2+2\le2q^{2n}+2$. Therefore $Y>0$ and $|rY|<1$.
We have
$$
 A=d\frac{r^2Y^2-1}{1+r^2Y^2},\qquad
 X=\frac{2drY}{1+r^2Y^2},
$$
$$
 dq^{-n} B=\frac{2(Y^2-tr^2)}{1+r^2Y^2},\qquad
 dq^{-n} C=\frac{(1+rY)^2-t(1-rY)^2}{1+r^2Y^2}.
$$
The equality $B^2-C^2=X^2-A^2$ gives
$$
 P=4(Y^2-tr^2)^2-
    ((1+rY)^2-t(1-rY)^2)^2+
    4t(1-6r^2Y^2+r^4Y^4)=0.                            \tag{1}
$$
At $t=0$ we use $Y_0=1/(d-r)$. Indeed $B,C>0$ imply
$d q^{-n}|B-C|\le2\sqrt t$ by their squared difference.
Thus $|2Y^2-(1+rY)^2|\le4\sqrt t+5t\le5\sqrt t$.
The two factors are $(d-r)Y-1$ and $(d+r)Y+1$, so
$|Y-Y_0|\le5\sqrt t$.

For complex $|r|\le1/2$, $|t|\le2^{-14}$ the root in
$|Y-Y_0|<1/32$ is unique and analytic. In fact at $t=0$
the four roots $1/(\xi d-r)$, $\xi^4=1$, are separated by
at least $2/(d+1/2)^2>1/2$. The leading coefficient is
$4-r^4$. On the circle of radius $1/32$ around $Y_0$ the
unperturbed polynomial therefore has absolute value greater
than $1/100$. The perturbation is at most $100|t|$ by (1)
and $|Y|<1.13$. Rouché's theorem and simplicity give the claim.
The actual root lies on this branch.

Set
$$
 F=4r^3 t Z
 =\frac{2dY}{1+r^2Y^2}
       \big(1+r^4+12r^4t+r^4(1+r^4)t^2\big).
$$
This has absolute value below eight on the indicated bidisk.
Its first two coefficients in $t$ are polynomials in $r$.
This cancellation allows $m-n$ to stay small. In detail,
$$
 \begin{aligned}
 F(r,0)&=2+dr-dr^3,\\
 F_t(r,0)&=-3+3dr+12r^2+3r^4-3dr^5 .
 \end{aligned}                                               \tag{2}
$$
For example, (1) at $(Y_0,r,0)$ gives
$$
 P_Y=\frac{8d}{(d-r)^2},\qquad
 Y_t=-P_t/P_Y=\frac{3(r^2-1)((d-r)^2-1)}{d(d-r)^2}.
$$
Substituting these into the expression for $F$ gives (2).

Take the terms of (2) and the coefficients of $r^a t^b$ for
$0\le a\le2$, $2\le b\le40$, then multiply by $r^{-3}t^{-1}$
to approximate $4Z$. For those latter terms the coefficients
have absolute value at most $2^{3+a+14b}$ by Cauchy's estimate.
For the conjugates and denominators substitute $T=dY$, $u=r/d$
in (1). The equation is
$$
 (T^2-4tu^2)^2-((1+uT)^2-t(1-uT)^2)^2
            +4t(1-6u^2T^2+u^4T^4)=0.
$$
It is integral with $T(0,0)=1$. Also $F$ is an integral
polynomial in $T,u,t$ divided by $1+u^2T^2$. The denominator
observation bounds the power of two in the denominator after
returning to $r$ by $4(a+b)+a\le170$. Conjugation of a
coefficient merely changes its sign when $a$ is odd.

For completeness the remaining Taylor series contributes less
than one in absolute value after scaling. Put $z=2^{14}t$.
For $a\ge3,b\ge2$ the bound is
$$
        \frac{64}{1-2|r|}\ \frac{2^{14}z}{1-z}<1/2
$$
since $|r|\le\sqrt2-1$. For $a\le2,b\ge41$ it is at most
$$
       \frac{56\cdot 2^{14\cdot41}}{1-z}
                     |r|^{-3} t^{40}<1/2
$$
since $|r|^{-3}t^{40}<\lambda^{-4n}$.
From the finite list keep only terms for which
$(3-a)(m-n)-4(b-1)n\ge0$. The entire list has coefficient
norm below $2^{580}$, so the discarded finite terms have
total absolute value at most $2^{580}$. The retained terms
have $|i|=|3-a|\le3$ and the required denominator.

## 2. A mixed match

Now put
$$
 P=\lambda^{-m},\quad S=\lambda^{-2n},\quad h=2PT,\quad
 A=(1-P^4)^2,\quad C=(1-S^2)^2,\quad
 J=(1-6P^4+P^8)C+16P^4 S^2.
$$
Here $A,C$ are local polynomial names. Then $16P^4S^2 D=J$ and
$$
                    F=8P^3S^2 Z=JT .
$$
Divide (2) of [the lifting argument](match-lifting.md) by
$D^2$ and clear the remaining denominators. The equation for
$T$ is the following polynomial equal to zero.
$$
 \frac{(2P^2 J T^2-16P^5S(1+S^2)T+AC+8P^4S^2)^2
 -(1+P^4)^2AC^2(1+4P^2T^2)}{4P^4}.                     \tag{3}
$$
The numerator is divisible by $4P^4$ over the integers. For
the constant term in $T$ use $A-(1+P^4)^2=-4P^4$, and for
the quadratic term use $J-(1+P^4)^2 C=-8P^4 C+16P^4 S^2$.
The result at $P=S=0$ is $T^4-1$. Its sum of absolute
coefficients as a polynomial in all three variables is below
$2^{13}$, using $\|J\|\le48$ and $152$ for the first bracket.

On $|P|,|S|\le2^{-24}$ and $|T|\le2$ the perturbation from
$T^4-1$ is therefore at most $2^{17-24}$. On each circle
$|T\mp1|=1/16$, $|T^4-1|>1/8$ by the distances to the four
roots. We again have a unique analytic root on each branch.
At the actual point $|T|<2$ by the
[initial mixed estimate](mixed-match.md#1-integral-expressions).
For real $T$, $||T|-1|\le |T^4-1|$, so the point is on one of
these two branches.

We have $|F|\le96$, so the coefficient of $P^a S^b$ has
absolute value at most $2^{7+24(a+b)}$. It is rational
with denominator dividing $2^{4(a+b)}$ by the denominator
observation. Retain the terms of degree at most $35$ with
$$
            (3-a)m+(4-2b)n\ge0
$$
after multiplying by $P^{-3}S^{-2}$. The whole finite list
has at most $666$ coefficients, with total norm below
$2^{858}$. The omitted terms from this list therefore
contribute at most $2^{858}$. To bound higher degrees, set
$u=\min(m,2n)$. Since $3m+4n\le35u$ by the ratio hypotheses,
the scaled tail is at most
$$
     \sum_{b\ge36}(b+1)2^{7+24b}\lambda^{-(b-35)u}<1
$$
for $u\ge2000$. If $m\ge2n$ a retained term has
$-2\le3-a\le3$. If $m<2n$ it has $-6\le4-2b\le4$.
This proves all the claims.
