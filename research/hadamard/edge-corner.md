# A deficient edge with a corner index on the second axis

**Proposed computer-assisted proof, 2026-12-30. AI-generated and unrefereed.**

Use the [one-balanced convention](../one-balanced/bounds.md#1-indexing-the-comparisons)
with $d$ omitted at $P=p^k$, three full directions of one parity
$\epsilon$, $m=1$ and $z=a$ or $b$. Suppose the missing direction
has opposite edge signs. Assume only that $N=Q_c$ is a prime power.

**Theorem.** The product $L_b$ of the outer root gcds at $1\pm a$
is nonsquare.

Thus for four distinct center primes of width one, a balanced
edge with a corner index forces **both products nonsquare**.
Indeed exchanging $a,b$ and negating $d$ changes opposite edge
signs into equal ones and preserves the corner-index hypothesis.
Apply [the deficient endpoint result](endpoint-axis.md) on the
other axis. The [missing vertex](../one-balanced/sieve.md#1-an-integer-with-restricted-prime-factors)
has denominator $P$ since its absolute dot product with the
balanced row is one. Hence the [square denominator theorem](square-denominators.md),
the [odd exponent sieve](../one-balanced/sieve.md#5-completed-calculation)
and the [edge height bound](../one-balanced/advance-edge.md#6-reproduction-and-conclusion)
give

| Exponent | Balanced power | Center root |
|---|---:|---:|
| odd | $P>10^9$ | $e>1.5\cdot10^{67}$ |
| even | $P>10^{16}$ | $e>1.5\cdot10^{123}$ |

These bounds use $e>2^{-16}P^8$. The case $z=c$ on this axis has
different exponents.

## 1. Removing the balanced power from one coordinate

Take the missing row with leading sign positive, so it is
$(1,-\epsilon,\eta,-\eta)$ for some $\eta=\pm1$.
The row at $N$ is $(1,-\epsilon,-\eta,\eta)$, and the balanced
row is the restriction up to sign of one of the other two full
rows. In particular its two corner signs have product $\epsilon$.
For the pair $a,b$ the only full direction with different sign
product is the one at $N$. The
[linear factor comparison](../one-balanced/bounds.md#1-indexing-the-comparisons)
therefore gives
$$
                      P^2<\sqrt 2 N .
$$
For equal corner signs it gives even $P^4<2N$.

As in [the axial calculation](axial-poles.md#1-both-configurations) set
$$
 u=Z_a Z_b^{-\epsilon}(Z_c/Z_d)^\eta,\quad
 x=Z_a Z_b^{-\epsilon}(Z_d/Z_c)^\eta.
$$
For $\eta=-1$ this amounts to exchanging $c,d$ and negating
$b$, which also reverses the full parity. No condition on which
endpoint is deficient is needed in the quartic identities.
The balanced exponents of $u,x$ are opposite of magnitude one
since the corner terms cancel. By orthogonality the full part of
$u$ is trivial and the full part of $x$ is supported only at $N$.
Thus
$$
 u=\lambda,\quad x=\rho^4/\lambda,\quad
 U=u^2,\quad X=ux=\rho^4 ,
$$
for Gaussian ratios $\lambda,\rho$ with primitive parameters of
norms $P,N$ respectively. This separates their poles.

Assume $L_b$ square. The
[edge factorization](../one-balanced/edge.md#2-two-axes-and-their-outer-gcds)
gives the two rational axial roots as in the
[endpoint argument](endpoint-axis.md#1-a-disk-with-a-pole-on-only-one-side).
Use $h^2=R_a-\eta(R_c-R_d)/2$ and $T=h/Z_a$ where $R_j=\Re Z_j^2$.
At the unique pole of $\rho$ the other two vertices are units,
so $T^2\equiv1$ by [the first axial identity](axial-poles.md#2-a-pole-of-order-three).
Choose $T\equiv1$ there. The hypotheses $u\ne\pm x$ and
$ux^3\ne-1$ follow from the support at $N$.

## 2. A short polynomial certificate

Take $y,Z,W$ of [the four integral functions](axial-full.md)
and write $Y=u^2 y$, $S=u^2 Z$, $V=u^2 W$. Substitution gives
$$
\begin{aligned}
 Y^2&=(4U^2+1)X^4+6U^2X^2+U^4+4U^2,\\
 S^2&=X^6+UX^5+(-X^4-X^2Y+5UX^3+UXY-U^2X^2+U^3X)/2,\\
 V^2&=4U^3X^3+4U^2X^4-2U^3X+10U^2X^2-2UX^3+2UXY+2X^4-2X^2Y,\\
 SV&=U^3X^2-U^2X^3+UX^4+UX^2Y-X^5+X^3Y+2U^2X-2UX^2 .
\end{aligned}
$$
The [integer certificate](edge_corner.gp) gives
$$
      H=A+B Y+C S+F V,\qquad A,B,C,F\in\mathbf Z[U,X].
$$
A row $[m,i,j,[c_0,\ldots,c_r]]$ contributes
$U^i X^j\sum c_n X^n$ to coefficient $m$, numbered from zero.
Use the following weights on $1,Y,S,V$ respectively.

* At infinity the absolute values are at most $1,4,4,7$ by the
  [original formulas](axial-full.md). The sum of absolute
  coefficients with these weights is $720781906$.
* At the pole of $u$ use pole orders in units of $k$.
  They are bounded by $0,4,3,3$ by the displayed squares since
  $X$ is a unit. Counting $U$ with weight two, every term has
  weight at most 18.
* At the pole of $X$ use its own pole order as unit. The weights
  are $0,2,3,2$. Every term has weight at most 13, with leading
  coefficients at that weight $-2^{17},0,2^{17},0$ respectively.

There are no other odd poles. At two the normalized ratios give
$u,x\equiv1\pmod4$, hence $U,X\equiv1\pmod4$. The three
nonconstant functions vanish modulo $1+\mathrm i$ by the original
formulas, and $A(1,1)$ is odd, so $H\ne0$.

At the pole of $X$, $S/X^3=(1+1/(ux^3))/T$ reduces to one.
Thus $(A+B Y-C S-F V)/X^{13}$ reduces to $-2^{18}$, a unit.
But reducing the product
$$
           (A+B Y)^2-(C S+F V)^2=I(U,X)+J(U,X)Y
$$
by the four identities gives $\deg_X I=10$ and $\deg_X J=8$.
Consequently $H$ has a zero of order at least three times the
pole order of $X$.

The reduced Gaussian denominator of $X$ has absolute value $N^2$.
Its cube divides the numerator of $H$, whose denominator has
absolute value at most $P^9$. Hence
$$
       P^{12}/8<N^6\le 720781906\,P^9,\qquad P<1794 .
$$
The [edge theorem](../one-balanced/edge.md#1-statement) gives
$p\ge73$, excluding every $k\ge2$. For $\epsilon=1$ the stronger
comparison $P^4<2N$ yields $P^{15}<64\cdot720781906<6^{15}$,
again impossible. Only $\epsilon=-1$, $k=1$ needs the sieve
above, already with limit 42025.

To verify the four polynomial tests and the small odd range, run
from the repository root with PARI/GP and python-flint 0.9.0,
leaving assertions enabled.

~~~sh
gp -fq research/hadamard/edge_corner.gp
python3 -B research/one-balanced/sieve.py 42025
~~~

~~~
degrees 10 8, weighted sum 720781906
norm limit 42025 after preliminary filters 13 survivors [0, 0]
~~~
