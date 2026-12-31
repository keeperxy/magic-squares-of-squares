# An individual one-twelfth bound for the side in a mixed pair

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [mixed setting](mixed_twelfth.md) at either of the
two largest coefficient corners of a primitive magic grid of
nine distinct positive squares. Suppose the corner root is
$x=p^kq^j=PQ$ with two distinct prime divisors, an incident
side has progression gcd $A=p^g>1$, and the incident diagonal
has progression gcd $B=q^h>1$.

**Theorem.** Under these hypotheses at every height,
$$
                             g/k<1/12.
$$
This bounds the side fraction individually, independently of
the relative signs and of the diagonal fraction.

## 1. The norm on the diagonal

Write $\rho=2k/g-1$ and $\sigma=2j/h-1$. If $\theta=1$ in the
notation of §1 of the [one-twelfth bound](mixed_twelfth.md),
the [agreement argument](mixed_single_change.md) gives
$g/k<1/20$. It remains to exclude $\rho\le23$ for
$\theta=0$ or $-1$.
For $\theta=0$ the [one-eighth bound](mixed_side.md)
already gives $\rho>15$.
The [one-twentieth bound](mixed_double_change.md) gives
$\sigma>39$ and hence $j\ge20h+1$. The side lemma gives
$\rho\ge2$ and the diagonal prime satisfies $q\equiv1\bmod8$,
so $q\ge17$. Keep the orientations from §1 of the
[one-twelfth bound](mixed_twelfth.md) in each case.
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
from [the two-change proof](mixed_double_change.md). The formulas
for both branches and their signs also hold for $\theta=-1$,
since the signs of the orders of $W$ and $Z$ are unchanged and
the normalized weights remain positive. Each row of
[the data](mixed_extension.json) specifies $\theta$, endpoints $L,U$ for
$\rho$, three integers $d,s,z$, a residue prime and a list of
sparse vectors with the same format as there.

Put $H=2(U+1)$ and $\nu(r)=d+s(r-U)$ with $s=0$ or $2$ and $d\ge H$.
On the interval $[15,23]$ the choice $\nu(r)=2(r+1)+10$
keeps the excess over the exponent in (1) constant. This
reduces the number of cancellation conditions at the lower end.
The [checker](mixed_extension.py) verifies order at least $\nu(r)$ over
$p$ at both endpoint weights. These are $(1,L)$ and $(1,U)$
for $\theta=0$ and $(L,1)$ and $(U,1)$ for $\theta=-1$.
Linearity in $r$ gives order at least $\nu(\rho)$ everywhere
in the interval.
At $q$ the order is at least $z-38$ in weight $(1,39)$.
The interpolation test is unchanged, with the interpolation
variable on $X$ in the swapped weights. In each term including the
conjugates the pole index $n$ over $q$ satisfies $n\le1$.
The Laurent expansion over $q$ thus has no term of $Z$-degree
below $-1$. Increasing the weight from 39 to $\sigma$ can
decrease the lower bound on each term by at most $\sigma-39$.
This proves normalized order at least $1+z-\sigma$ over $q$.

Let $C$ denote the largest absolute bound per vector. The
residue test verifies that at least one of the vectors gives
a nonzero rational value. Clearing the denominator yields
$$
               A^{\nu(\rho)} B^z\le C B^{\sigma-1}.         \tag{2}
$$
Since $p^{4k}=A^{2(\rho+1)}$ and
$\nu(\rho)-2(\rho+1)\ge d-H$, (1) and (2) give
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
        q^2 B^{38}<64p^{4k},\qquad A^{\nu(\rho)} B^z<64 C p^{4k}.
$$
Here $g\nu(\rho)=gd+s(2k-(U+1)g)$ is integral.
For the first trace take denominator $p^{2k-g}$ for
$\theta=0$ and $p^g$ for $\theta=-1$, and require
$B^2\mid u'$. For every survivor take all $j\ge20h+1$
satisfying (1), and require $A^2\mid v$ with denominator
$q^{2j-h}$. These are exactly the two divisibilities from §1
of that proof.

Six of the nine intervals fail (3). Across the other three,
30,465 candidate tuples meet the preliminary inequalities,
including any overlap at endpoints. Of these 390 pass the
first divisibility and none passes both. This proves the theorem.

## Reproduction

After verifying [the two-change side bound](mixed_side.md),
keep [mixed_side.py](mixed_side.py),
[mixed_double_change.py](mixed_double_change.py),
[mixed_common.py](mixed_common.py) and the JSON file alongside
the checker. Use standard Python 3.9 or later with assertions enabled.

~~~sh
python3 -B mixed_extension.py
~~~

The interval lines give $\theta,L,U,d,s,z$, the residue prime,
the number of vectors and the bit length of $C$. A line marked
“closed” fails (3). The other lines add the upper bounds for
$A,B$. The final lines give $\theta,L,U$, the number of
candidate tuples $(p,g,k,q,h)$ and counts after each test.

~~~text
bounds 0 15 23 58 2 22 5 3 247 76212 354
closed -1 2 3 8 0 26 3 6 67
closed -1 3 4 12 0 21 5 5 51
closed -1 4 6 16 0 21 5 4 69
closed -1 6 8 22 0 23 5 5 97
closed -1 8 10 26 0 25 3 4 108
closed -1 10 12 30 0 27 5 4 121
bounds -1 12 15 37 0 30 5 3 158 307 24
bounds -1 15 23 58 2 32 3 5 264 14789 109
finite 0 15 23 25595 311 0
finite -1 12 15 27 0 0
finite -1 15 23 4843 79 0
~~~
