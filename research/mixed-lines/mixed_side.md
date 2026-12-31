# Bounding the side fraction in the mixed two-change case

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [mixed setting](mixed_twelfth.md) at either of the
two largest coefficient corners of a primitive magic grid of
nine distinct positive squares. Suppose the corner root is
$x=p^kq^j=PQ$ with two distinct prime divisors, an incident
side has progression gcd $A=p^g>1$, and the incident diagonal
has progression gcd $B=q^h>1$. Suppose the relative sign of
each pair primitive at one prime changes at the other prime.

**Theorem.** Under these hypotheses at every height,
$$
                             g/k<1/8.
$$
This bounds the side fraction individually, even when the
diagonal fraction is very small.

## 1. The norm on the diagonal

Write $\rho=2k/g-1$ and $\sigma=2j/h-1$. Suppose $\rho\le15$.
The [one-twentieth bound](mixed_double_change.md) gives
$\sigma>39$ and hence $j\ge20h+1$. The side lemma gives
$\rho\ge2$ and the diagonal prime satisfies $q\equiv1\bmod8$,
so $q\ge17$. Keep the orientations from §1 of the
[one-twelfth bound](mixed_twelfth.md) with $\theta=0$.
Consider
$$
                  R=w_1^2-w_2^2+w_3^{-2}.
$$
This has trace 6, and $0<|N(R)|<63$ by the same real bound
as in §2 there, which uses only the absolute values of the
three contributions to the coefficient of $\sqrt2$.
At the chosen places over $p,q$ the second term has unique
lowest order $-2k$ and $2(j-h)$ respectively. The conjugate
$6-R$ has orders $-2k$ and zero. By integrality away from
these two primes,
$$
                 B^{\sigma-1}=q^{2j-2h}<64p^{4k}.      \tag{1}
$$

## 2. A zero over the side prime

Use the odd powers, conjugation, local signs and real estimates
from [the two-change proof](mixed_double_change.md). Each row
of [the data](mixed_side.json) specifies endpoints $L,U$ for
$\rho$, two integers $d,z$, a residue prime and a list of
sparse vectors with the same format as there.

The [checker](mixed_side.py) verifies order at least $d$ over
$p$ in both weights $(1,L)$ and $(1,U)$, and order at least
$z-38$ over $q$ in weight $(1,39)$. It uses the same
interpolation test as before. In each term including the
conjugates the pole index $n$ over $q$ satisfies $n\le1$.
The Laurent expansion over $q$ thus has no term of $Z$-degree
below $-1$. Increasing the weight from 39 to $\sigma$ can
decrease the lower bound on each term by at most $\sigma-39$.
This proves normalized order at least $1+z-\sigma$ over $q$.

Let $C$ denote the largest absolute bound per vector. The
residue test verifies that at least one of the vectors gives
a nonzero rational value. Clearing the denominator yields
$$
               A^d B^z\le C B^{\sigma-1}.                \tag{2}
$$
Set $H=2(U+1)$, so $p^{4k}\le A^H$ and $d\ge H$. Equations
(1) and (2) give
$$
\begin{aligned}
 A^{d-H} B^z &<64C,\\
 B^{(\sigma-1)(d-H)+Hz}&<64^d C^H.
\end{aligned}
$$
Since $B^{\sigma-1}\ge17^{40}$ by $j\ge20h+1$, a necessary
condition is
$$
                  17^{40(d-H)+Hz}<64^d C^H.               \tag{3}
$$

## 3. Finite checks

Every interval satisfying (3) has $d>H$. Use the bounds
$$
        A^{d-H}<64 C/17^z,\qquad
        B^{38(d-H)+Hz}<64^d C^H .
$$
Enumerate the two prime powers as in §6 of the
[one-twelfth proof](mixed_twelfth.md), taking integers $k$
in the given interval for $\rho$. For each pair require
$$
        q^2 B^{38}<64p^{4k},\qquad A^d B^z<64 C p^{4k}.
$$
For the first trace take denominator $p^{2k-g}$ and require
$B^2\mid u'$. For every survivor take all $j\ge20h+1$
satisfying (1), and require $A^2\mid v$ with denominator
$q^{2j-h}$. These are exactly the two divisibilities from §1
of that proof.

No pair passes both tests. This proves the claimed side bound.

## Reproduction

After verifying the [one-twentieth bound](mixed_double_change.md)
keep [mixed_common.py](mixed_common.py) and
[mixed_double_change.py](mixed_double_change.py) alongside the
checker and its JSON file. Use standard Python 3.9 or later
with assertions enabled.

~~~sh
python3 -B mixed_side.py
~~~

Each line for an interval gives $L,U,d,z$, the residue prime,
the number of vectors and the bit length of $C$. The first
five intervals fail (3). For the others two final entries give
the rounded down bounds for $A,B$. The last lines count
candidate tuples $(p,g,k,q,h)$ and survivors after each test.

~~~text
closed 2 3 8 24 3 5 64
closed 3 4 12 13 3 6 54
closed 4 6 20 5 5 4 72
closed 6 8 23 15 5 4 94
closed 8 10 26 25 3 4 121
bounds 10 12 30 23 5 4 119 184 20
bounds 12 15 38 22 5 3 160 6038 52
finite 10 12 0 0 0
finite 12 15 422 4 0
~~~
