# A bound on both side fractions with two sign changes

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [two-side setting](two-sides.md) at either of the
two largest coefficient corners of a primitive magic grid of nine
distinct positive squares. The corner root is $x=p^kq^j=PQ$
with exactly two distinct prime divisors. The incident sides have
progression gcds $A=p^a>1$ and $B=q^b>1$, respectively.
Suppose both pairs of lines primitive at one of the primes have
a relative sign change at the other prime.

**Theorem.** Under these hypotheses, at every height,
$$
             \max(a/k,b/j)<2/9 .
$$
This bounds the larger fraction. The [one-twentieth bound](twentieth.md)
still applies to the smaller one. The argument here needs both
sign changes.

## 1. Orientation and a norm

Exchange sides if necessary. By the one-twentieth bound we can
arrange $k>20a$. Write
$$
          n=2k-a,\qquad \rho=n/a>39,\qquad \sigma=2j/b-1.
$$
It remains to exclude $\sigma\le8$. Orient the positive
norm $-1$ elements $w_i$ as in
[the two-change calculation](two-sides.md#1-two-changes).
At the chosen places over $p,q$ their orders are respectively
$(-k+a,-k,-k)$ and $(j,j-b,-j)$.

First,
$$
                     P/A < 8 Q^2.                                  \tag{1}
$$
Indeed $R=w_1^2+w_2^2-w_3^2$ has trace 6. Over $p$ its conjugate
has order exactly $2(k-a)$ and $R$ has order zero. Over $q$ the
third term gives $R$ order $-2j$, and $6-R$ has the same order.
All other finite places are integral. The
[real norm estimate](sign-norm.md#2-norms) is independent of the
signs and gives $0<|N(R)|<63$, proving (1).

In fact $\sigma>5/2$. Otherwise the
[opposite-sign trace bound](partial.md#4-a-uniform-real-bound)
on the second side gives $B^{3-\sigma}<10A$, so $B<(10A)^2$.
Equation (1) would imply
$$
             A^{19}<P/A<8B^{\sigma+1}\le8B^{7/2}<8(10A)^7,
$$
contradicting $A\ge7$.

## 2. A zero at one prime and a controlled pole at the other

Use $t,W,e,f,X,Z,U,V$ of [the series calculation](two-sides.md#2-two-series-variables).
In particular $X=1/t$, $Z=t/w_3^2$, $U=ZW$, $V=Z/W$.
The normalized orders of $X,Z$ are $(1,\rho)$ and $(1,\sigma)$.
At $p$, $U$ is a unit. At $q$, $V$ is a unit.
Choose the global signs of $e,f$ so their leading values at $q$
are $\sqrt2,1$. Those at $p$ are then $\eta,\eta s\sqrt2$ for
some $\eta,s\in\{1,-1\}$.

Use the same rational columns as in
[the one-change calculation](twentieth.md#4-one-change-a-bound-for-a).
The term
$$
               (\sqrt2)^c t^r U^l W^i e^u f^v
$$
is paired with its conjugate as there, and $|i|\le1$ in both terms.
The [coefficient data](both_sides.json) give rows
$[2\sigma_0,2\sigma_1,g,d,s,\text{columns},\text{vectors}]$.
An entry $s=0$ covers both signs. The following table specifies
the interval and the absolute bound $2^h$ per vector.
For rows marked $\pm1$ the data contain one row for each choice.

| $\sigma$ | $g$ | $d$ | $s$ | $h$ |
|---|---:|---:|---:|---:|
| $[5/2,3]$ | 14 | 12 | 0 | 85 |
| $[3,4]$ | 20 | 18 | 0 | 131 |
| $[4,6]$ | 19 | $-18$ | $\pm1$ | 212 |
| $[4,6]$ | 25 | 20 | 0 | 203 |
| $[6,8]$ | 25 | $-18$ | $\pm1$ | 247 |
| $[6,8]$ | 30 | 22 | 0 | 222 |

For each row the [verifier](both_sides.py) checks that the rational
value $G$ of every vector has normalized orders at least $g$ over
$q$ and $-\rho-d$ over $p$. At $q$ the relevant factor is
$$
                t^r U^l W^i=X^{-r}Z^{2l+i}V^{-l-i}.
$$
Take $D=\max|r|$ and $J=\max(-2l-i)$ over both terms in all
columns. Multiply by $X^D Z^J$ and check $X=4T^2$, $Z=4zT^m$
for $m=2\sigma_0,2\sigma_1$, up to but excluding degree
$L=2D+mJ+2g$. As before, $1\le z\le1+\lfloor(L-1)/m\rfloor$
suffices to recover the individual coefficients of each weight.
Linearity in the slope gives the entire interval.

At $p$ use instead
$$
                t^r U^l W^i=X^{-r}Z^{-i}U^{l+i}.
$$
The regular powers of $Z$ already have order at least $-D$,
and $D\le39+d$. Thus only the coefficient of $Z^{-1}$ can
require cancellation. When $s=0$ we have $D\le d$ and there
is nothing to check. Otherwise take $i=1$, set $Z=0$ in the
remaining factor, and use
$$
 U=(1+X^2)^{-1},\qquad e^2=1+X^2 U,\qquad f^2=1+U.
$$
With $X=4T^2$ the verifier checks that the coefficient multiplied
by $X^D$ vanishes below degree $2(D-d)$ for both choices of
$\eta$. These are exactly the same unit series as at $q$ with
$z=0$, the roles of the two radicals exchanged, and the indicated
signs. This proves the claimed order even when $d$ is negative.

## 3. The finite complement

The real and modulo-three checks reuse the column bounds and
all 64 tuples of [the earlier verifier](single_change.py).
In each row at least one vector gives $G\ne0$, and $|G|<2^h$.
Since $G$ is integral outside $pq$ this gives
$$
                 B^g \le A^{\rho+d}|G|<2^h A^{\rho+d}.
$$
With $H=2(\sigma_1+1)$, equation (1) gives
$p^{n-a}<64 B^H$. Consequently
$$
          p^{(g-H)(n-a)-H(d+1)a}<2^{6g+hH}.
$$
Writing an entry $(u,v)$ for $p^u<2^v$, the simultaneous
requirements on each interval are as follows.

| $\sigma$ | First requirement | Second requirement |
|---|---|---|
| $[5/2,3]$ | $(6n-110a,764)$ | |
| $[3,4]$ | $(10n-200a,1430)$ | |
| $[4,6]$ | $(5n+233a,3082)$ | $(11n-305a,2992)$ |
| $[6,8]$ | $(7n+299a,4596)$ | $(12n-426a,4176)$ |

In each case the first requirement and $n>39a$ give $A<512$
by substitution. Likewise $n<256a$ since $p\ge7$.
The [PARI/GP verifier](both_sides.gp) checks these cutoffs
and takes the union of the four rows. For each eligible $A,k$
it uses the same [finite trace proof](twentieth.md#5-one-change-the-remaining-prime-powers)
on the pair primitive at $q$, which has a change here too.
In particular $B^2$ divides one of the two coprime coefficients
$c,d$ of the square root of the Pell element of norm $p^{2n}$.
Here $c,d$ denote those integers, independently of the column
indices and the pole bound above.

For each prime $q\equiv\pm1\bmod8$ of multiplicity $m$ in
either coefficient, put $B_0=q^{\lfloor m/2\rfloor}$. We would
need $64 B_0^{18}>p^{n-a}$ by (1). None passes. The supplied
trial divisors speed up factoring. The verifier checks the
primality of every factor and multiplies the factors back.
This excludes $\sigma\le8$ and proves the theorem.

## 4. Reproduction

After the [one-twentieth calculation](twentieth.md#reproduction),
run from this directory with standard Python and PARI/GP.

~~~sh
python3 -B both_sides.py
gp -fq -s256M both_sides.gp
~~~

Each Python line gives $2\sigma_0,2\sigma_1,g,D,J$, the column
and vector counts, the bit length of the integer part of the largest
real bound and the number of residue tuples. The GP line gives
candidate powers $A<512$, eligible pairs $(A,k)$, traces and hits.

~~~
5 6 14 12 6 234 3 85 64
6 8 20 18 6 348 4 131 64
8 12 19 17 6 329 2 210 64
8 12 19 17 6 329 4 212 64
8 12 25 20 6 386 2 203 64
12 16 25 21 6 405 4 245 64
12 16 25 21 6 405 2 247 64
12 16 30 22 6 424 2 222 64
49 320 739 0
~~~
