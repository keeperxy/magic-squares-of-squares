# A lower bound at both ends of the side exponents

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

In a primitive magic square of nine distinct positive squares let
$x=p^k q^\ell$ be one of the two largest coefficient corners, with
$p,q$ distinct primes. Suppose one side at $x$ has progression gcd
$G=p^g q^h$ with $g,h>0$. The [full-power exclusion](../full-double-support/)
gives $g<k,\ h<\ell$. The two other lines at $x$ are primitive.

**Theorem.** At every height,
$$
        \boxed{M=\gcd(G,x/G)
            =p^{\min(g,k-g)}q^{\min(h,\ell-h)}>20\,000 .}
$$
In particular $G>20\,000$. The argument permits all four
exponents $k,\ell,g,h$ to be unbounded. It uses the
[local method for two partial sides](../pair-local/) with two
choices of a ratio of denominator $M$. The finite calculation
enumerates ratios and residue classes of exponents only.

## 1. Removing the large powers

For the three lines write $z_r$ for the other corner root and
$y_r$ for its midpoint root. Label the shared side $t$ and the
primitive lines $i,j$. Put
$$
 \lambda=1+\sqrt2,\qquad w_r=(\pm z_r+\sqrt2 y_r)/x,\qquad
 w^*=\sqrt2+\sqrt3 .
$$
Since $2y_r^2=x^2+z_r^2$ and $z_r<\sqrt2x$, each $w_r$ has
norm $-1$ and lies between $1/w^*$ and $w^*$. Changing the sign
of $z_r$ inverts $w_r$. The orders of $w_t$ at the two primes
over $p$ are $\pm(k-g)$, and over $q$ they are $\pm(\ell-h)$.
Indeed after dividing the progression by $G$, its endpoint and
midpoint are units at $p,q$. The conjugate numerators cannot
both vanish at a prime above either one.

Both shares cannot be at least one half by [the half bound](halves.md).
If both are at most one half, name the larger prime $p$.
Otherwise name the primes so that $2g>k,\ 2h<\ell$.
With this order fixed, choose signs so that $w_i,w_j$ have poles
at the same prime over $q$ as $w_t$. At $p$ their poles are
opposite. The
[primitive factorization](README.md#1-proof-of-lemma-1) gives
$$
 w_i=\sigma\psi,\qquad w_j=\sigma/\psi,\qquad
 \sigma,\psi>0,\qquad
 N(\psi)=(-1)^\delta,\qquad N(\sigma)=(-1)^{1-\delta}
$$
for $\delta=0,1$. Here $\sigma$ has orders $\pm\ell$ over $q$
and is a unit elsewhere, while $\psi$ has orders $\pm k$ over
$p$ and is a unit elsewhere. Both satisfy the same real bounds
as $w_r$ by taking positive square roots of $w_iw_j,w_i/w_j$.

Swapping $i,j$ simply replaces $\psi$ by $1/\psi$.
We fix these names in each of the two cases.

* If $2g\le k,\ 2h\le\ell$, let
  $i$ be the primitive line whose pole agrees with $w_t$ over $p$.
  Write $\epsilon=1$ if $i$ is a side and $-1$ if it is the diagonal.
  Take $\tau=w_t/w_i$. Its orders above $p,q$ have absolute
  values $g,h$ and its norm is one. Put $\xi=\tau$.
* If $2g>k,\ 2h<\ell$,
  let $i$ be the other side and $j$ the diagonal.
  Take $\tau=w_t/\sigma$. Its orders above $p,q$ have absolute
  values $k-g,h$ and its norm is $(-1)^\delta$.
  Put $\xi=\tau/\lambda^\delta$. The verifier marks this case
  by $\epsilon=0$ and includes both orders of the primes.

In each case the denominator of $\tau$ is exactly $M$ and
$1/(w^*)^2<\tau<(w^*)^2$. Simultaneous inversion of the three
$w_r$ inverts $\tau$, so we may suppose $1<\tau<10$.
Since $\xi$ is totally positive of norm one,
$$
        \xi=(a+b\sqrt2)/M,\qquad
        (a,b)=1,\qquad a^2-2b^2=M^2,\qquad 0<a<6M .
$$
Here $a/M=(\xi+1/\xi)/2$ and $1/\lambda<\xi<10$.
If $\tau=\xi$ then $b>0$. If $\tau=\lambda\xi$ then
$0<(a+2b)/M=(\tau-1/\tau)/2<6$.
The verifier uses these relaxed coefficient bounds, so its list
may include ratios with $\tau\ge10$.

## 2. A finite list of ratios

In $\mathbb Z[\sqrt2]$ the ideal of $a+b\sqrt2$ is a square.
Indeed its norm is $M^2$ and at each split prime only one of
the conjugate primes can divide it by primitivity. Since the
ring is principal and totally positive units are squares, the
element itself is a square. Consequently
$$
 a=r^2+2s^2,\qquad |b|=2rs,\qquad M=|r^2-2s^2|,
 \qquad r,s>0,\quad (r,s)=1,\quad r\text{ odd}.
$$
For $M\le20\,000$ these are covered by the loops
$r^2+2s^2\le6\cdot20\,000$. The verifier keeps exactly two
distinct prime factors of $M$, imposes the bounds in §1, and
retains both signs of $b$ when $\tau=\lambda\xi$ and permitted
by those bounds.

For each of $p,q$ choose a positive norm-one generator
$\alpha,\beta$ with reduced denominator $p,q$ respectively.
The same finite list with prime denominator supplies them.
Such a generator has orders $1,-1$ at the two primes over its
denominator and is a unit elsewhere. Hence for integers $K,L,I,J$
we have
$$
       \psi=\lambda^\delta\alpha^K\lambda^{2I},\qquad
       \sigma=\lambda^{1-\delta}\beta^L\lambda^{2J}.
$$
In fact $|K|=k,\ |L|=\ell$, by taking orders and then using
the positive units of the required norm. We allow arbitrary
signed exponents with no size or orientation restriction.

## 3. Congruences on the same four exponents

At an auxiliary prime $P\nmid 2M$, index the norm-one group
modulo simultaneous sign in the ring $\mathbb F_P[T]/(T^2-2)$
by a full cycle of length $d$. Write $\sqrt2$ for the class of $T$,
also when the ring splits. The verifier checks that the cycle visits every
norm-one pair up to sign. If the index $u$ represents $A+B\sqrt2$,
put $S(u)=(A+2B)^2\bmod P$. Thus $S$ applied to the index of
$w_r/\lambda$ gives $z_r^2/x^2$.

Let $a',b',c,t'$ be the indices of $\alpha,\beta,\lambda^2,\xi$.
Put $i'=a'K+cI,\ j'=b'L+cJ$. The indices of
$w_i/\lambda,w_j/\lambda,w_t/\lambda$ are respectively
$$
 u=i'+j',\quad v=j'-i'-\delta c,\quad
 w=\begin{cases}i'+j'+t'&\epsilon=\pm1,\\
                 j'+t'&\epsilon=0 .
    \end{cases}
$$
Let $D$ be $S(u)$ if $\epsilon=-1$ and $S(v)$ otherwise.
It is the normalized diagonal square. The identity between
the four corners and the two remaining midpoint conditions require
$$
 S(w)+\epsilon_0(S(u)-S(v))=1,\qquad
 S(u)+S(v),\ S(w)+D\ \in 2\{a^2:a\in\mathbb F_P\},
$$
where $\epsilon_0=-1$ for $\epsilon=-1$ and $1$ otherwise.

The first two exponents have period $d$ at this prime and the
last two have period $d/\gcd(c,d)$. Start with the single class
modulo one in each coordinate. At each successive prime, lift
every surviving class to all classes modulo the coordinatewise
least common multiples of the periods. Keep only those satisfying
the three conditions above. Skip primes dividing $M$. By induction,
if a grid exists its four fixed exponents survive every step.

## 4. Verification

Run [the certificate](small-support.py) with Python 3.9 or later
from the repository root.

~~~sh
python3 -B research/partial-double-support/small-support.py
~~~

The counts are numbers of models with at least one surviving class.

| Initial | 41 | 29 | 59 | 19 | 31 | 11 | 5 | 7 | 17 | 179 | 73 | 107 | 53 |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 28008 | 27267 | 25263 | 12746 | 4107 | 1784 | 1109 | 872 | 660 | 363 | 12 | 3 | 1 | 0 |

The last entry excludes every model of denominator at most $20\,000$.
