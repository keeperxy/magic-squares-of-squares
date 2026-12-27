# Further restrictions on the even index

**Proposed results, 2026-12-27.** This is unrefereed AI-generated
mathematics. All indices and heights are unrestricted unless a
condition is stated.

Let $l$ be the even index and $k$ the odd one, in a pair of
proportional columns including a corner. Keep the notation
$\alpha=x+iy$, $h=x^2+y^2$, $c+is=\alpha^4/h^2$ of the
[main note](README.md#1-the-underlying-circle-points).
Write $D>0$ for the squarefree part of $|C|=|\Re(\alpha^4)|$.

**Theorem.** If the only prime factor of $l$ congruent to $\pm1\bmod8$
is 7, then $4\mid l$. If the only such prime is 17, the pair is
impossible. In particular **an index 14 cannot occur** in any
proportional pair including a corner. If the **smaller column is
an even edge and the larger one is a corner**, then $m\ge19202$.

Sections 1 and 2 give more general tests. The first step uses the
square conditions on just one further offset $s_k\pm s_l$, where
$s_j=\sin(j\theta)$ and $c+is=\exp(i\theta)$.

## 1. Two coprime factors

By [§2 of the main note](README.md#2-a-prime-of-the-even-index),
$D>1$ and every prime dividing $D$ divides $l$ and is $\pm1\bmod8$.
The two odd integers
$$
         R_+=x^2-y^2+2xy,\qquad R_-=x^2-y^2-2xy
$$
are coprime and $R_+R_-=C$. If $D_+,D_-$ denote the respective
positive squarefree parts of their absolute values, then
$D=D_+D_-$. In fact $D$ is a congruent number. For $|c|=D z^2$ with
$z>0$ rational, the point
$$
             X=1/z^2,\qquad Y=s/z^3
$$
satisfies $Y^2=X(X-D)(X+D)$ with $Y\ne0$. Thus the positive leg
lengths $|(X^2-D^2)/Y|,|2DX/Y|$ give a right triangle of area $D$
with rational hypotenuse $(X^2+D^2)/|Y|$. Here $X$ is a square
and $X\pm D$ are each twice a square because $1\pm c$ are twice
squares.

For every $p\mid D$ with $p\equiv1\bmod8$, let $D'$ be the
factor $D_+$ or $D_-$ **not** divisible by $p$. Then
$$
                  (D'/p)=(-1)^{(p-1)/8}(2/p)_4 .              \tag{1}
$$
In particular if all primes of $D$ are $1\bmod8$, the product of
the right sides must be 1 by quadratic reciprocity. This includes
the quartic test in [§3 of the main note](README.md#3-an-even-larger-index-in-a-pair-containing-a-corner)
and also applies when the even index is the smaller one. It excludes
$D=17$ since $2^4\equiv-1\bmod17$.

Indeed at $p\mid D_+$ we have $p\nmid y$, $x/y=-1\pm\sqrt2$
and $R_-=-4xy$ modulo $p$. At $p\mid D_-$ use
$x/y=1\pm\sqrt2$ and $R_+=4xy$. The other factor therefore has
symbol $(1+\sqrt2\,/p)$, independent of the chosen root because
the product of the two choices is $-1$. Write
$2+\sqrt2=(\zeta+\zeta^{-1})^2$ for a suitable primitive sixteenth
root in the algebraic closure of $\mathbb F_p$. Frobenius fixes
$\zeta$ for $p\equiv1\bmod16$ and negates it for
$p\equiv9\bmod16$. Thus the symbol of $2+\sqrt2$ is
$(-1)^{(p-1)/8}$. Now use $2+\sqrt2=\sqrt2(1+\sqrt2)$ to get
(1), where $(2/p)_4$ is the sign given by $2^{(p-1)/4}\bmod p$.

## 2. A test in $\mathbb Z[\sqrt2]$ at 31

Suppose each prime $p\mid D$ is a **nonzero** square modulo 31.
Choose a totally positive generator $\pi_p$ of norm $p$ in
$\mathbb Z[\sqrt2]$. Use the reduction $\sqrt2\mapsto8$ at 31
and put
$$
                         \chi(p)=(\pi_p(8)/31).
$$
Here $\pi_p(8)$ means evaluation at 8. Then
$$
        \boxed{\qquad l\equiv2\bmod4\ \text{or}\ l=n
             \quad\Longrightarrow\quad
              \prod_{p\mid D}\chi(p)=1 .\qquad}               \tag{2}
$$

The ring is Euclidean for absolute norm. Rounding both rational
coordinates makes the absolute norm of the error at most $1/2$.
Each $p$ splits since $(2/p)=1$. Adjust the sign and multiply by
$1+\sqrt2$ if necessary to obtain totally positive generators.
Every totally positive unit is a square. Indeed, multiply by a power
of $3+2\sqrt2$ to bring its first real value into $[1,3+2\sqrt2)$.
For a norm-one unit $a+b\sqrt2$ in this interval, $0\le b<2$,
and $b=1$ would require $a^2=3$. This proves the claim since
$3+2\sqrt2=(1+\sqrt2)^2$. Conjugate generators have the same
symbol by the assumption on $p$, so $\chi$ is independent of the
choices.

Put $U=|R_+|$, $V=|R_-|$. They satisfy
$$
 U^2+V^2=2h^2,\qquad s=\frac{U^2-V^2}{U^2+V^2},\qquad
 c=\pm\frac{2UV}{U^2+V^2} .
$$
Work in the completion $\mathbb Q_{31}$ at the indicated place
and put $Z=(U+\sqrt2h)/V$. Both $U,V$ are local squares, by the
hypothesis on $D$. So is $Z$, since
$$
  \sqrt2h+R_+=(1+\sqrt2)(x+(\sqrt2-1)y)^2,\qquad
  \sqrt2h-R_+=(\sqrt2-1)(x-(1+\sqrt2)y)^2
$$
and $1+8=9$ is a square. These assertions about classes allow
nonzero even valuations.

Now $E=U-V+\sqrt2 h$ has norm $-2UV$. It is coprime to its
conjugate away from 2, since any common odd prime divides $h$ and
$UV=|C|$, which are coprime. Thus, for suitable choices between
$\pi_p$ and its conjugate,
$$
                     E\ \sim\ \sqrt2\prod_{p\mid D}\pi_p
                        \quad\text{modulo squares}.
$$
Indeed the two elements have the same valuation parities at every
finite prime, including the prime of norm 2. The quotient is totally
positive since $E$ has positive first real value and negative norm.
Unique factorization and the unit calculation give the square class.
Since 8 is a square modulo 31, this proves that $Z-1=E/V$ has
even valuation and unit symbol $\prod\chi(p)$. From
$Z-Z^{-1}=2U/V$, the same is true of $Z+1$.

Suppose this product is $-1$. Then $Z$ is a square and $Z-1,Z+1$
are nonsquares. The valuation of $Z$ cannot be negative because
$Z\pm1$ would have its class. It cannot be positive because then
$Z+1$ would be a square. Its reduction cannot be $-1$ since $-1$
is a nonsquare, nor 1 since $2$ is a square. Thus all three are
units. The nonzero squares modulo 31 are
$$
              1,2,4,5,7,8,9,10,14,16,18,19,20,25,28 .
$$
Only $14,16,25,28$ are squares with both neighbors nonsquares.
Putting $T=Z-Z^{-1}$ gives the following table directly.

| $Z$ | $T$ | $s=(T^2-4)/(T^2+4)$ | $4T/(T^2+4)=\pm c$ |
|---:|---:|---:|---:|
| 14 | 25 | 7 | 18 |
| 16 | 14 | 27 | 4 |
| 25 | 20 | 24 | 18 |
| 28 | 18 | 4 | 4 |

For the rows with $s=\pm4$, an odd multiple has sine $\pm4$ and
a multiple $2\bmod4$ has sine $\pm1$. For the rows with $s=\pm7$,
the corresponding possibilities are $\pm7,\pm13$ and $\pm4$.
These follow by squaring the phase. In the first case the double
has zero cosine, and in the second its sine and cosine are both
$\pm4$, so the fourth multiple has zero cosine.

An offset $w$ with both $1\pm w$ squares modulo 31 must belong to
$\{0,\pm1,\pm4,\pm7,\pm13\}$ by the same list of squares.
None of $\pm4\pm1$, $\pm7\pm4$, $\pm13\pm4$ belongs to this set.
Thus $s_k\pm s_l$ is impossible when $l\equiv2\bmod4$.
If $l=n$ and $4\mid n$, every full phase is an $n$-th power
of a square in the norm-one group of order 32 at 31, up to sign.
Here $31\nmid h$ since 31 is inert. All full offsets then reduce
to $0,\pm1$. Two such offsets have sum or difference $s_m$ up
to sign, impossible since the odd multiple has sine $\pm4$,
$\pm7$ or $\pm13$. This proves (2).

Finally, if 7 is the only eligible prime of $l$, then $D=7$.
Here $7$ is a square modulo 31 but $\pi_7=3+\sqrt2$ reduces to
the nonsquare 11. This proves the assertion about 7.

## 3. A smaller even edge

Take $m$ even, $n$ odd with the larger index on a corner. Every
prime $p\mid C$ is $1\bmod24$ by [§2 of the main note](README.md#2-a-prime-of-the-even-index).
At such a prime the remaining edge has sine $\pm2$, so its phase
at a split place is $\pm i(2\pm\sqrt3)$. Its quotient by $t^{2n}$
is a fourth power by [§1 there](README.md#1-the-underlying-circle-points).
Since $t^{2n}=\pm i$ modulo $p$ and $-1$ is a fourth power,
$$
                   (2+\sqrt3)^{(p-1)/4}\equiv1\bmod p .       \tag{3}
$$
The two choices of the root give inverse elements.

We have $D\equiv1\bmod48$. In fact $C>0$ since $C\equiv1\bmod8$
and its primes are $1\bmod8$. Each prime of $h$ is $1\bmod8$
and admits 2 as a fourth power by the [center prime comparison](prime-orders.md#1-the-two-sides-of-an-equal-coefficient-pair).
Thus $4\mid y$ and $C\equiv1\bmod16$. Removing the square of a
product of primes $1\bmod8$ preserves that congruence, and
$D\equiv1\bmod3$ follows from the primes of $C$.

Also $D$ is a nonzero square at 5 and 17. Neither prime divides
$h$ by the center prime comparison. At 5 the phase $t^2$ is
$\pm1$. At 17 it has order dividing 8 and cannot have order 4
since $17\nmid C$. At order 8 we would have $s_n=\pm3$, while
$s_m$ is either $\pm1$ or 0. In the first case $s_n\pm s_m$ is
forbidden, since the only offsets with $1\pm w$ squares modulo
17 are $0,\pm1,\pm3$. In the second case the remaining edge
would be $\pm6$, also forbidden. Hence $c=\pm1$ at both primes,
proving the assertion.

Suppose $m<19202$. Then $1<D\le m/2<9601$. It must be prime.
Indeed the first two primes $1\bmod24$ are 73 and 97, both
excluded by (3), and the next prime is 193. For a single prime
$p=D$, (1) requires $2^{(p-1)/4}\equiv1\bmod p$ since
$p\equiv1\bmod16$. The following check of the remaining possibilities
prints $1249,6481,6529,7489,8161,8209$ and only 6481 passes (3).

~~~python
from math import isqrt

for p in range(49, 9601, 48):
    if pow(p, 2, 5) != 1 or pow(p, 8, 17) != 1:
        continue
    if any(p % j == 0 for j in range(2, isqrt(p) + 1)):
        continue
    if pow(2, (p - 1) // 4, p) != 1:
        continue
    a = next(j for j in range(p) if (j*j - 3) % p == 0)
    print(p, a, pow(2 + a, (p - 1) // 4, p))
~~~

For $D=6481$ one would need $m=2D$, so (2) applies.
Here $6481\equiv2\bmod31$ is a square but the generator
$91+30\sqrt2$ reduces to the nonsquare 21. This rules out the
last case.
