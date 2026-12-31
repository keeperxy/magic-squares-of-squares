# A lower bound for the two parts of a shared diagonal

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Suppose $x=p^kq^\ell$ is one of the two largest coefficient
corners of a primitive magic square of nine distinct positive
squares, with $p,q$ distinct primes. Let the opposite corner $z_t$
have gcd $G=(x,z_t)=p^gq^h$ with $g,h>0$. The two other lines at
$x$ are primitive and $g<k,\ h<\ell$ by the [full-power exclusion](../full-double-support/).

**Theorem.** At every height,
$$
        \boxed{M=\gcd(G,x/G)
            =p^{\min(g,k-g)}q^{\min(h,\ell-h)}>1\,000\,000 .}
$$
We give the diagonal version of the [side method](small-support.md)
with its own certificate. The finite calculation concerns norm-one
ratios and exponent classes only.

## 1. Choosing a ratio

Let $z_i,z_j$ be the two other corners and $y_r$ the midpoint
between $x,z_r$ for $r=t,i,j$. At each prime of $x$, the identity
$z_i^2+z_j^2=x^2+z_t^2$ shows that $-1$ is a square, and
$2y_i^2=x^2+z_i^2$ shows that $2$ is a square. Thus
$p,q\equiv1\bmod8$.

Both shares cannot be at least one half by [the half bound](halves.md).
If both are at most one half, call the larger prime $p$.
Otherwise order the primes so that $2g>k,\ 2h<\ell$.
Set
$$
             \lambda=1+\sqrt2,\qquad
             w_r=(\pm z_r+\sqrt2 y_r)/x .
$$
Each $w_r$ has norm $-1$ and lies between $1/w^*$ and $w^*$ for
$w^*=\sqrt2+\sqrt3$, since $0<z_r<\sqrt2x$. Reversing the sign
of $z_r$ inverts $w_r$. The orders of $w_t$ above $p,q$ have
absolute values $k-g,\ell-h$. Indeed after dividing its progression
by $G$, the two conjugate numerators cannot vanish at the same
prime above either $p$ or $q$.

Choose signs on both primitive lines so their poles over $q$
agree with that of $w_t$. Their poles over $p$ are then opposite.
Call the one matching $w_t$ above $p$ line $i$.
The [primitive factorization](README.md#1-proof-of-lemma-1) gives
$$
 w_i=\sigma\psi,\qquad w_j=\sigma/\psi,\qquad
 N(\psi)=(-1)^\delta,\quad N(\sigma)=(-1)^{1-\delta}
$$
for $\delta=0,1$. Here $\psi$ is positive with orders $\pm k$
over $p$ and $\sigma$ is positive with orders $\pm\ell$ over $q$.
Each is a unit at all other finite places. Both lie between
$1/w^*$ and $w^*$ by taking square roots of $w_i/w_j,w_iw_j$.

The two choices of ratio are as follows.

| Condition | $\tau$ | $N(\tau)$ | $\xi$ |
|---|---|---|---|
| $2g\le k,\ 2h\le\ell$ | $w_t/w_i$ | $1$ | $\tau$ |
| $2g>k,\ 2h<\ell$ | $w_t/\sigma$ | $(-1)^\delta$ | $\tau/\lambda^\delta$ |

In the first row the absolute orders of $\tau$ are $g,h$ and in
the second they are $k-g,h$. Thus both $\tau$ and $\xi$ have
reduced denominator $M$. Simultaneously inverting all three $w_r$
inverts $\tau$, so take $1<\tau<(w^*)^2<10$.

## 2. Enumerating the ratios

The totally positive norm-one element $\xi$ satisfies
$$
 \xi=(a+b\sqrt2)/M,\qquad
 (a,b)=1,\qquad a^2-2b^2=M^2,\qquad 0<a<6M .
$$
Here $2a/M=\xi+1/\xi$ with $1/\lambda<\xi<10$. For $\tau=\xi$
we have $b>0$. For $\tau=\lambda\xi$ we have
$0<(a+2b)/M=(\tau-1/\tau)/2<6$. These relaxed coefficient bounds
suffice for the finite list, which may include $\tau\ge10$.

By primitivity only one prime above each of $p,q$ divides
$a+b\sqrt2$, so its ideal is a square. Since $\mathbb Z[\sqrt2]$
is principal and totally positive units are squares, the element
itself is a square. Thus
$$
 a=r^2+2s^2,\qquad |b|=2rs,\qquad M=|r^2-2s^2|,
 \qquad r,s>0,\quad (r,s)=1,\quad r\text{ odd}.
$$
For $M\le1\,000\,000$ it suffices to take $r^2+2s^2\le6\,000\,000$.
The verifier keeps two distinct prime factors congruent to one
modulo eight. It allows both values of $\delta$ and, in the second
row of the table, both orders of the two primes.

The same parametrization at prime denominators supplies positive
norm-one generators $\alpha,\beta$ with denominators $p,q$.
Each has orders $1,-1$ over its denominator and is a unit elsewhere.
Consequently
$$
       \psi=\lambda^\delta\alpha^K\lambda^{2I},\qquad
       \sigma=\lambda^{1-\delta}\beta^L\lambda^{2J}
$$
for integers $K,L,I,J$. Indeed take the signed exponents
$K=\pm k,\ L=\pm\ell$ giving the correct orders and use the positive
units of each norm. The verifier allows all four exponents to be
arbitrary signed integers.

## 3. The diagonal conditions

At each auxiliary prime $P\nmid2M$ use the norm-one group in
$\mathbb F_P[T]/(T^2-2)$ modulo simultaneous sign, writing $\sqrt2$
for the class of $T$ even in the split case. Index it by a single
cycle of length $d$ and check that every norm-one pair occurs up
to sign. If the index $u$ represents $A+B\sqrt2$ put
$S(u)=(A+2B)^2\bmod P$. Thus $S$ at the index of $w_r/\lambda$
gives $z_r^2/x^2$.

Let $a',b',c,t'$ be the indices of $\alpha,\beta,\lambda^2,\xi$.
Write $i'=a'K+cI,\ j'=b'L+cJ$. The indices of
$w_i/\lambda,w_j/\lambda,w_t/\lambda$ are
$$
 u=i'+j',\quad v=j'-i'-\delta c,\qquad
 w=\begin{cases}
 i'+j'+t'&\text{first row of the table},\\
 j'+t'&\text{second row}.
 \end{cases}
$$
The four corners and the two midpoints on the sides at $z_t$
require
$$
 S(u)+S(v)=1+S(w),\qquad
 S(u)+S(w),\ S(v)+S(w)\ \in 2\{a^2:a\in\mathbb F_P\}.
$$
In particular these conditions are symmetric in the two
primitive lines.

The first two exponents $K,L$ have period $d$ at this prime,
the last two $I,J$ have period $d/\gcd(c,d)$. Start with the
single class modulo one and lift each surviving class to all
classes modulo the coordinatewise least common multiples of
the old and new periods. Keep exactly the lifts satisfying the
three displayed congruences. Skip every prime dividing $M$.
The four fixed exponents of a grid must survive each step.

## 4. Projection and verification

For $P=41,29,59,19,31$ the respective cycle lengths are
$20,15,30,10,15$, all divisible by five. Before the full lifts,
project each set of allowed pairs $(i',j')$ to residues modulo
five. For each prime keep the subset of the $5^4$ exponent
tuples mapping into this projection. If the intersection of
these subsets is empty, the model is impossible. Again skip
primes dividing $M$. Projection is only a preliminary filter.
The full lift for each remaining model starts afresh modulo one.

Run [the certificate](small-diagonal.py) from the repository
root with Python 3.9 or later.

~~~sh
python3 -B research/partial-double-support/small-diagonal.py
~~~

Of $180\,998$ models, $37\,710$ survive projection. The table
counts models with at least one remaining exponent class after
each full lift.

| Prime | 41 | 29 | 59 | 19 | 31 | 11 | 5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Remaining | 29100 | 17313 | 9489 | 4869 | 3349 | 1896 | 1337 |

| Prime | 7 | 17 | 179 | 73 | 107 | 53 | 269 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Remaining | 813 | 376 | 25 | 9 | 2 | 1 | 0 |

Thus no model of denominator at most $1\,000\,000$ survives.
