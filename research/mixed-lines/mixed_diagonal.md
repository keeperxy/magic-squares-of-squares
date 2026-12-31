# An individual bound for the diagonal in a mixed pair

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [mixed setting](mixed_twelfth.md) at either of the
two largest coefficient corners of a primitive magic grid of
nine distinct positive squares. Suppose the corner root is
$x=p^kq^j=PQ$ with two distinct prime divisors, an incident
side has progression gcd $A=p^g>1$, and the incident diagonal
has progression gcd $B=q^h>1$.

**Theorem.** Under these hypotheses at every height,
$$
                             h/j<2/11 .
$$
This is independent of the side fraction and includes an
exclusion of $h=j$.

## 1. A norm at the side prime

Write $\rho=2k/g-1$ and $\sigma=2j/h-1$. Suppose
$1\le\sigma\le10$. The [one-twentieth bound](mixed_double_change.md)
gives $\rho>39$, hence $k\ge20g+1$. The
[agreement argument](mixed_single_change.md) rules out
$\theta=-1$, so $\theta=0$ or $1$. When $j=h$ take
$\theta=1$, as in §1 of [the one-twelfth bound](mixed_twelfth.md).
In its notation, consider
$$
                  R=w_1^2-w_2^2+w_3^2 .
$$
This has trace 6, and $0<|N(R)|<63$ by the same real bound
as in §2 there, which uses only the absolute values of the
three contributions to the coefficient of $\sqrt2$.
At the chosen place over $p$, the first term of $\bar R$
has unique lowest order $2(k-g)$, so $R=6-\bar R$ has
order zero. At the chosen place over $q$, the third term
of $R$ has unique lowest order $-2j$ and $\bar R$ has
the same order. Integrality elsewhere gives
$$
                 A^{\rho-1}=p^{2k-2g}<64q^{4j}.       \tag{1}
$$

## 2. A zero over the diagonal prime

Use the odd powers, conjugation, local signs and real estimates
from [the two-change proof](mixed_double_change.md). The formulas
for both branches and their signs also hold for $\theta=1$,
since the signs of the orders of $W$ and $Z$ are unchanged and
the normalized weights remain positive. Each row of
[the data](mixed_diagonal.json) specifies $\theta$, endpoints
$L,U$ for $\sigma$, integers $d,z$, a residue prime
and a list of sparse vectors with the same format as there.

Put $H=2(U+1)$ and $\nu(r)=d+2(r-U)$ with $d\ge H$.
The [checker](mixed_diagonal.py) verifies order at least
$\nu(r)$ over $q$ at both endpoint weights. These are
$(1,L)$ and $(1,U)$ for $\theta=0$ and $(L,1)$ and $(U,1)$
for $\theta=1$. The interpolation variable goes on $X$ for
the swapped weights. Linearity in $r$ gives normalized order
at least $\nu(\sigma)$ throughout the interval.

Over $p$ check order at least $z-38$ in weight $(1,39)$.
The checker verifies that every term including the conjugates
has pole index $l\le1$ over $p$. Increasing the weight on
$Z$ from 39 to $\rho$ therefore decreases the order of each
Laurent monomial by at most $\rho-39$. The resulting
normalized order bound over $p$ is $1+z-\rho$.

Let $C$ denote the largest absolute bound per vector. The
residue test verifies that at least one of the vectors gives
a nonzero rational value. Clearing the denominator yields
$$
               B^{\nu(\sigma)} A^z\le C A^{\rho-1}.      \tag{2}
$$
Since $B^{\nu(\sigma)}=B^{d-H}q^{4j}$ and $q^{4j}\le B^H$,
(1) and (2) give
$$
\begin{aligned}
 B^{d-H} A^z &<64C,\\
 A^{(\rho-1)(d-H)+Hz}&<64^d C^H .
\end{aligned}
$$
Since $A^{\rho-1}\ge7^{40}$ by $k\ge20g+1$, a necessary
condition is
$$
                  7^{40(d-H)+Hz}<64^d C^H.               \tag{3}
$$

## 3. Finite checks

Every interval satisfying (3) has $d>H$. Use the bounds
$$
        B^{d-H}<64 C/7^z,\qquad
        A^{38(d-H)+Hz}<64^d C^H .
$$
Enumerate the two prime powers as in §6 of the
[one-twelfth proof](mixed_twelfth.md), taking integers $j$
in the given interval for $\sigma$, with $j>h$ for $\theta=0$.
For each pair require
$$
        p^2 A^{38}<64q^{4j},\qquad B^{d-H} A^z<64 C.
$$
For the first trace take denominator $q^{2j-h}$ for
$\theta=0$ and $q^h$ for $\theta=1$, and require $A^2\mid v$.
For every survivor take all $k\ge20g+1$ satisfying (1), and
require $B^2\mid u'$ with denominator $p^{2k-g}$. These are
exactly the two divisibilities from §1 of that proof.

Five of the ten intervals fail (3). Across the other five,
71,082 tuples meet the preliminary inequalities, including
any overlap at endpoints. Of these 7,799 pass the first
divisibility and none passes both. This proves the theorem.

## Reproduction

After verifying [the two-change bound](mixed_double_change.md),
keep [mixed_side.py](mixed_side.py) for its integer root routine,
[mixed_double_change.py](mixed_double_change.py),
[mixed_common.py](mixed_common.py) and the JSON file alongside
the checker. Use standard Python 3.9 or later with assertions enabled.

~~~sh
python3 -B mixed_diagonal.py
~~~

The interval lines give $\theta,L,U,d,z$, the residue prime,
the number of vectors and the bit length of $C$. A line marked
“closed” fails (3). The other lines add the upper bounds for
$A,B$. The final lines give $\theta,L,U$, the number of
candidate tuples $(p,g,q,h,j)$ and counts after each test.

~~~text
closed 0 1 2 6 32 5 3 57
closed 0 2 4 10 34 5 3 73
bounds 0 4 6 18 29 3 3 159 17 1728675
bounds 0 6 8 22 26 5 3 142 19 396087
bounds 0 8 10 28 31 5 3 205 34 1491320
closed 1 1 2 6 32 5 5 54
closed 1 2 4 10 34 3 4 76
closed 1 4 6 14 34 3 4 86
bounds 1 6 8 21 24 5 3 107 13 34229
bounds 1 8 10 28 34 5 3 162 14 4054
finite 0 4 6 32598 3595 0
finite 0 6 8 8434 928 0
finite 0 8 10 29000 3178 0
finite 1 6 8 914 80 0
finite 1 8 10 136 18 0
~~~
