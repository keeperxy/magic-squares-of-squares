# An axial bound of exponent seven for full rows

**Proposed computer-assisted proof, 2026-12-30. AI-generated research, unrefereed.**

Use the all-full case of [the axial calculation](axial-poles.md#1-both-configurations).
In particular $u=\lambda^4$, $x=r^4$ have coprime norm
parameters $M,Y$ for $\lambda,r$, the block $Y$ is a prime
power and the specified axial square exists. Then
$$
          Y^2<2^{18}M^7,\qquad
          \max(X_1,X_2)<2^{19}M^9 .
$$
The second bound follows from (1) there. A short calculation
by hand already gives $Y^2<2^{14}M^{11}$. Both calculations
use the additional function $W$ below.

## 1. Four integral functions

Retain $T,y,D,L,Z$ from [the pole calculation](axial-poles.md#2-a-pole-of-order-three).
Thus $y^2=D$, $Z=(ux^3+1)/T$ and
$Z^2=x(L-(x-u)y)/2$. As before choose the sign so that $T$
reduces to one at the unique Gaussian pole of $x$.
Put
$$
            W=\frac{y-(x-u)^2}{T}.
$$
Substitution and reduction by $y^2=D$ give
$$
\begin{aligned}
 W^2&=4u^5x^3+4u^4x^4-2u^3x+10u^2x^2
               -2ux^3+2uxy+2x^4-2x^2y,\\
 WZ&=u^4x^2-u^3x^3+u^2x^4+u^2x^2y
               -ux^5+ux^3y+2ux-2x^2.
\end{aligned}
$$
In particular $1,y,Z,W$ are integral wherever $u,x$ are.
At two, $u,x\equiv1\pmod4$, so $D$ and $W^2$ vanish
modulo $1+\mathrm i$. In the formula for $Z^2$ we have
$L\equiv0\pmod4$ and $4\mid(x-u)$, giving the same conclusion.
At the complex place $|y|\le4$, $|Z|\le\sqrt{10}<4$ and
$|W|\le\sqrt{40}<7$.

At a pole of $\lambda$ over $p^m\parallel M$ the pole orders
of $1,y,Z,W$ are at most $m$ times $0,8,6,10$, respectively,
by the same formulas. Thus for $P=A+B y+C Z+F W$ with
$A,B,C,F\in\mathbf Z[u,x]$, define
$$
 H=\max(2\deg_u A,\ 2\deg_u B+4,\ 2\deg_u C+3,\ 2\deg_u F+5).
$$
All the poles over $M$ together cost at most $M^H$ in absolute
value of the reduced Gaussian denominator. Indeed the pole
order is at most $2mH$ at one prime over $p$ and zero at
its conjugate. These are the only possible poles apart from
the one at $x=\infty$.

## 2. A test for a zero at the pole of $x$

Give $1,y,Z,W$ degrees $0,2,3,2$ in $x$ and let $d$ be the
largest degree of a term of $P$. Write $a,b,c,f$ for the
coefficients of $x^d,x^{d-2},x^{d-3},x^{d-2}$ in $A,B,C,F$
respectively. The following three tests suffice to prove
$Y^{2k}\le M^H |P|$ for a positive integer $k$.

1. $A(1,1)$ is odd.
2. $a+uc-f=b+f=0$, with $(a,b)\ne(0,0)$.
3. On writing
   $$
       (A+B y)^2-C^2 Z^2-2CFWZ-F^2 W^2=I+J y
   $$
   using §1, we have $\deg_x I\le d-k$ and $\deg_x J\le d-k-2$.

Test 1 gives $P\ne0$ by reduction at $1+\mathrm i$. For the
remaining tests put $z=1/x$, $V=z^2 y$, $S=z^3 Z/u$. Work
formally over $\mathbf Z[1/2,u,u^{-1}][[z]]$, adjoining $V$ with
$$
 V^2=1+4u^4+6u^2z^2+(u^4+4)z^4.
$$
This ring is free with basis $1,V$ over the series ring.
Use the root $S$ of the formula for $z^6 Z^2/u^2$
with constant term one, which exists by successive approximation.
Then
$$
              z^2 W=(V-(1-uz)^2)S/(1+z^3/u).
$$
All series specialize at the pole of $x$ since $u$ is a unit
there and the residue characteristic is odd. The root $S$
is the required one since $T$ reduces to one.

Put $G=z^d(A+B y)$ and $F_0=z^d(C Z+F W)$. Modulo $z$,
test 2 says $G+F_0=0$ and $G-F_0=2(a+bV)\ne0$.
The reduction ring is a domain because $1+4u^4$ has simple
roots and is not a square over $\mathbf Q(u)$. By test 3
the product $(G+F_0)(G-F_0)$ is divisible by $z^{d+k}$.
Successive cancellation in the reduction domain therefore gives
$G+F_0\in z^{d+k}$ before specialization. This step avoids
assuming that $a+bV$ remains a unit at any particular prime.

Hence $P$ has order at least $k$ times the pole order of $x$.
The reduced denominator of $x=r^4$ has absolute value $Y^2$.
The nonzero Gaussian numerator of $P$ is divisible by its
$k$-th power, proving the claimed inequality.

## 3. Two certificates

For the small certificate take
$$
\begin{aligned}
 A&=688u-16u^5+(256-34u^4)x+471u^3x^2
             +1388u^2x^3+48ux^4+256x^5,\\
 B&=97u^3+276u^2x-48ux^2-256x^3,\\
 C&=-992u-512x,\\
 F&=-21u^3-204u^2x-80ux^2+256x^3 .
\end{aligned}
$$
Here $A(1,1)=3057$, $H=11$, $d=5$ and the leading coefficients
are $(256,-256,0,256)$. Multiplication gives degrees $4,2$
for $I,J$ in §2. Thus $k=1$ works. Write $\|\cdot\|_1$ for
the sum of absolute coefficients. We get
$$
 |P|\le\|A\|_1+4\|B\|_1+4\|C\|_1+7\|F\|_1=15808<2^{14}.
$$
This proves the short bound.

The [certificate](axial_full.gp) verifies both this example
and a second polynomial with $k=9$, $H\le63$, $d=31$ and
the same weighted coefficient sum below $2^{162}$. Hence
$Y^{18}<2^{162} M^{63}$ as required. Run it from the repository
root with PARI/GP 2.17.3 or 2.19.1.

~~~sh
gp -fq -s512M research/hadamard/axial_full.gp
~~~

The function `verify` does the complete check, including the
identities of §1. The rest of the script reconstructs the
larger candidate. In the formal expansions of §2 it uses
$t=u/x$ and the auxiliary variable $u^{-4}$. It expands $S$
and $W/x^2$, multiplies by the allowed monomials of $C,F$ and
cancels terms using $A,B$ wherever the weights allow this.
All other terms through order $k-1$ must vanish. Sixteen
coefficients select a solution of these linear equations.
Three modular solves and the Chinese remainder theorem recover
the candidate. No rank, uniqueness or reconstruction bound is
needed, as the tests of §2 are then checked over the integers.
