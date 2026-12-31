# Individual one-twentieth bounds for mixed lines

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [mixed setting](mixed_twelfth.md) at either of the
two largest coefficient corners of a primitive magic grid of
nine distinct positive squares. Suppose the corner root is
$x=p^kq^j=PQ$ with two distinct prime divisors, an incident
side has progression gcd $A=p^g>1$, and the incident diagonal
has progression gcd $B=q^h>1$.

**Theorem.** Under these hypotheses at every height,
$$
                        g/k<1/20,\qquad h/j<1/20 .
$$

## 1. Two remaining cases

Put $\rho=2k/g-1$ and $\sigma=2j/h-1$. By
[the one-twentieth bound for the side](mixed_side_tail.md)
we have $\rho>39$, proving the first assertion. By
[the one-twelfth bound for the diagonal](mixed_high_diagonal.md),
$\sigma>23$. Assume $\sigma\le39$. By
[the agreement bounds](mixed_single_change.md) we need only
$\theta=0$ and $1$. As in the preceding diagonal bound,
$$
              A^{\rho-1}=p^{2k-2g}<64q^{4j}.              \tag{1}
$$
Use the same Laurent monomials, local signs, order tests,
residue test and real bounds. The [data](mixed_individual.json)
have the same format as there, with $\alpha=0$, $L=23$ and
$U=39$. Write $C$ for the largest absolute bound over the
vectors in a case.

For $\theta=0$, use §2 of the preceding diagonal proof.
The [checker](mixed_individual.py) verifies the cancellation
of the entire coefficient of $Z^{-1}$ over $p$ and the three
orders at the endpoints. Hence $(AB)^d\le C$.

For $\theta=1$, use §3 there with $z=-4$, $\Delta=d-80=26$.
Above $p$ every term has $l\le1$ and $r\le3$, giving
normalized order at least $-3-\rho$. Above $q$ check order
$d+2(\sigma-39)$ at both endpoints in weights $(\sigma,1)$
and interpolate. By (1) and $A^4<5B/2$,
$$
         B^\Delta q^{4j}\le C A^{\rho+3},\qquad
         B^\Delta<64 C A^4<160 C B .
$$
Thus $B^{25}<160 C$.

## 2. Finite tests

As in §4 of the preceding diagonal proof, enumerate both prime
powers within their bounds. For $12h\le j\le20h$ require
$p^2 A^{38}<64q^{4j}$ by (1). First require $A^2\mid v$
with denominator $q^{2j-h}$ for $\theta=0$ or $q^h$ otherwise.
Then for every $k\ge20g+1$ allowed by (1) require $B^2\mid u'$
with denominator $p^{2k-g}$.

Across the two cases 591,300 tuples meet the preliminary tests.
Of these 13,047 pass the first divisibility and none passes both.
This proves the theorem.

## Reproduction

Keep [mixed_high_diagonal.py](mixed_high_diagonal.py), its
dependencies and the JSON file alongside the checker.
Use standard Python 3.9 or later with assertions enabled.

~~~sh
python3 -B mixed_individual.py
~~~

The interval lines give $\alpha,\theta,L,U,d,z$, the residue
prime, the number of vectors, the bit length of $C$, the
bounds on $A,B$ and an optional product bound. The final lines
give $\alpha,\theta,L,U$, the number of tuples $(p,g,q,h,j)$
and the counts after each test.

~~~text
bounds 0 0 23 39 18 0 5 3 390 191517 465113 3255796
bounds 0 1 23 39 106 -4 5 2 399 20 76926 None
finite 0 0 23 39 565661 11185 0
finite 0 1 23 39 25639 1862 0
~~~
