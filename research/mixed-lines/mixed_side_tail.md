# A strict one-twentieth bound for the side of a mixed pair

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [mixed setting](mixed_twelfth.md) at either of the
two largest coefficient corners of a primitive magic grid of
nine distinct positive squares. Suppose the corner root is
$x=p^kq^j=PQ$ with two distinct prime divisors, an incident
side has progression gcd $A=p^g>1$, and the incident diagonal
has progression gcd $B=q^h>1$.

**Theorem.** Under these hypotheses at every height,
$$
                             g/k<1/20 .
$$

## 1. Two remaining cases

Put $\rho=2k/g-1$ and $\sigma=2j/h-1$. By
[the one-twelfth bound for the side](mixed_extension.md),
$\rho>23$. Assume $\rho\le39$. The
[one-twentieth bound](mixed_double_change.md) gives
$\sigma>39$. By [the agreement bounds](mixed_single_change.md)
we need only $\theta=0$ and $-1$. The signed norm in §1 of
the side argument gives
$$
                  B^{\sigma-1}=q^{2j-2h}<64p^{4k}.           \tag{1}
$$
Use the odd Laurent monomials, signs, nonvanishing test and
real bounds of the [two-change proof](mixed_double_change.md).
The [data](mixed_side_tail.json) have the format of
[the one-twelfth bound for the diagonal](mixed_high_diagonal.md).
Here $\alpha=1$ indicates that the bounded slope belongs to
the side. Use $L=23$, $U=39$ and let $C$ be the largest
absolute bound for any of the vectors in a case.

If $\theta=0$, apply §2 of the diagonal argument at the
prime $q$. The checker verifies that every term including
the conjugates has pole index $n\le1$ in $Z$, and that the
entire coefficient of $Z^{-1}$ vanishes. The exponent of
$S$ is now $-(l+j-n)$, with the auxiliary coordinates
accounting for both roots of $-1$ as in the two-change proof.
Thus order $d$ at weights $(1,39)$ gives the same order at
$(1,\sigma)$ for every larger $\sigma$. Over $p$ check order
$d$ at weights $(1,23),(1,39)$ and interpolate. It follows
that $(AB)^d\le C$.

If $\theta=-1$, put $\Delta=d-80$. At the bounded slope
the checker verifies normalized order at least
$$
            d+2(\rho-39)=\Delta+2(\rho+1)
$$
in weights $(\rho,1)$ at both endpoints. Interpolation gives
the same bound throughout. Above $q$ every term has $r\le2$
and $n\le1$, so for $z=-3$ the order is at least
$-2-\sigma=1+z-\sigma$. Thus
$$
        A^\Delta p^{4k}\le C B^{\sigma+2},\qquad
        A^\Delta<64 C B^3
$$
by (1). The [trace inequality](mixed_twelfth.md) gives
$B^2<3A$, whence $A^{2\Delta-3}<27(64C)^2$.
Here $\Delta=26$.

## 2. Finite tests

Enumerate the two prime powers within the resulting bounds and
use the traces from §§1 and 6 of the
[one-twelfth proof](mixed_twelfth.md). For $12g\le k\le20g$
require $q^2B^{38}<64p^{4k}$ by (1). First require $B^2\mid u'$
with denominator $p^{2k-g}$ for $\theta=0$ or $p^g$ otherwise.
Then for every $j\ge20h+1$ allowed by (1) require $A^2\mid v$
with denominator $q^{2j-h}$.

Across the two cases 11,242 tuples meet the preliminary tests.
Of these 57 pass the first divisibility and none passes both.
This proves the theorem.

## Reproduction

Keep [mixed_high_diagonal.py](mixed_high_diagonal.py), its
dependencies and the JSON file alongside the
[checker](mixed_side_tail.py). Use standard Python 3.9 or later
with assertions enabled.

~~~sh
python3 -B mixed_side_tail.py
~~~

The interval lines give $\alpha,\theta,L,U,d,z$, the residue
prime, the number of vectors, the bit length of $C$, the
bounds on $A,B$ and an optional product bound. The final lines
give $\alpha,\theta,L,U$, the number of tuples $(p,g,k,q,h)$
and the counts after each test.

~~~text
bounds 1 0 23 39 18 0 5 3 279 2663 6467 45272
bounds 1 -1 23 39 106 -3 5 4 277 3160 97 None
finite 1 0 23 39 6472 30 0
finite 1 -1 23 39 4770 27 0
~~~
