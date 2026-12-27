# A finite sieve using two outer gcds

**AI-generated proposed proof, 2026-12-27. Unrefereed.** We use the
[edge notation and reciprocity theorem](edge.md), with exactly three
occupied full directions of the same parity. The balanced prime power
is $P=p^k$. Its slot is $d$ after changing the sign of $b$ if needed.

## 1. An integer with restricted prime factors

Write $s_*=(1,s,t,u)$ for the missing direction in the common parity.
The dot product with the balanced row has absolute value $m=1$ or 3.
By the orthogonality of the full rows,
$$
 B=W_a W_b^s W_c^t W_d^u=\rho(\alpha_P)^{\pm2m}.
$$
This is the square of the [missing vertex product](../four-prime-endpoints/count.md#2-a-determinant-square-for-every-pair-of-directions).
Write $\alpha_P=x+\mathrm i y$. We claim
$$
          L_a L_b\mid K,\qquad K=\Re(\alpha_P^{4m}) .              \tag{1}
$$
This claim works for a balanced corner as well.

Indeed, a prime $l$ in an outer gcd cannot divide $e$, since that
would make two independent offsets nonunits. It cannot divide both
$L_a,L_b$ since it would kill both steps and a cell, hence $e$.
For $l^j\parallel L_b$ the three roots of one outer progression
are multiples of $l^j$, so $R_a,R_c,R_d$ vanish and $b=0$ modulo
$l^j$. The phases $W_a,W_c,W_d$ are then $\pm\mathrm i$ and
$W_b=\pm1$ in the Gaussian ring modulo $l^j$. Thus the real part
of $B$ vanishes. The other axis works identically. Now
$\Re B=K/P^{2m}$ and $K\ne0$ since $\alpha_P$ is supported over
only one of the two primes above $p$.

Let $u_b,u_a$ be the signed squarefree parts of $\lambda_b,\lambda_a$.
By [the edge result](edge.md#3-characters-at-center-primes) every
prime in them is $\pm1\bmod16$, and
$u_b\equiv u_a\equiv1\bmod32$. Indeed the square of each such
prime is 1 modulo 32. The function `levels` in [the certificate](sieve.py)
factors $|K|$, checks the product and primality of the factors, and
distributes each eligible prime to at most one axis. The sign of each
product is determined already modulo four. When $m=3$ we factor
$T=\Re(\alpha_P^4)$ and $4T^2-3P^4$ separately, using
$K=T(4T^2-3P^4)$.

There is one more test on such assignments. For $l\mid u_b$ split,
$\chi_l(u_a)=1$. Indeed the first-axis vanishing in the proof of (1)
gives $2R_b-R_c-R_d\equiv\pm 2E\bmod l$, nonzero. Its character
is 1 since $l\equiv1\bmod16$. The other-axis factorization gives
$\chi_l(u_a)$ for this character. The reverse implication with the
axes exchanged is equally necessary. This test is `cross`.

## 2. At an odd prime away from the center

Use the norm-one group of the Gaussian ring modulo $l$ with generator
$g$. Its order is $2N=l-\chi_l(-1)$, by the split coordinates or
the cyclic multiplicative group of the quadratic field. The function
`circle` verifies this many distinct powers. Write the four phases as
$g^{2i},g^{2j},g^{2r},g^{2h}$, with indices modulo $N$. The first
three indices have the same parity since their slot supports agree.
Enumerate just the possibilities with
$$
 \Im W_c=\Im W_a+\Im W_b,\qquad \Im W_d=\Im W_a-\Im W_b.
$$
For each choice of missing direction we require
$$
 i+s j+t r+u h\equiv m\log_g\rho(\alpha_P)\pmod N.                \tag{2}
$$
The opposite sign of the right side is equivalent by inverting all
four phases. This operation preserves the real parts and both
addition equations.

The four expressions $F_i/(m_i E)$ from [the two axes](edge.md#2-two-axes-and-their-outer-gcds)
are computable from these real parts. Each nonzero value must have
character $\chi_l(u_b)$. For the exchanged axes the character must
be $\chi_l(u_a)$. If all four values on an axis vanish, allow any
of the three characters, including zero. The function `away` records
the possible missing directions for each right side of (2) and pair
of characters, as an eight-bit mask.

## 3. At a full prime of the center

Here $l\equiv1\bmod4$. Work in one residue field above $l$. Orient
the full row $S$ positively at $a$ by the choice of Gaussian prime.
It agrees with $s_*$ at $a$ and one other slot $j$, the latter
among $b,c,d$. Put $z=b/a$ modulo $l$, so $z\ne0,1,-1$. Write
$$
 (v_b,v_c,v_d)=(S_b z,S_c(1+z),S_d(1-z)).
$$
The ratio of the leading terms of $W_f^{-S_f}$ and $W_a^{-1}$
is $v_f$ since $E W_f^{-S_f}$ reduces to $-2\mathrm i S_f f$.
The same nonzero reduction is a fourth power times the squared
slot gcd. Thus $v_b,v_c$ are fourth powers, and $v_d$ is a square
which is a fourth power exactly when $\chi_l(P)=1$.

The missing vertex product gives
$$
                 B\equiv v_k v_r/v_j,
                 \qquad \{j,k,r\}=\{b,c,d\}.
$$
The common leading factor cancels by orthogonality. We allow either
inversion in identifying this ratio with a power of $g^2$, which
also covers either choice of the image of $\mathrm i$. If the index
is $x$ modulo $N$, then $(-1)^x=\chi_l(P)$ by the norm-one
group identity and oddness of $m$. Finally the two characters of
the signed squarefree parts are $(\chi_l(2),1)$ for $S_c=S_d$
and $(1,\chi_l(2))$ otherwise, by [the calculation at full primes](edge.md#3-characters-at-center-primes).
These are the tests in `full`.

## 4. Combining tests

For each assignment of the two squarefree parts, intersect the masks
over every odd prime through 401 other than $p$. At each prime take
the union of the masks from §§2 and 3. This allows arbitrary numbers
of full primes. An assignment can survive only if some missing
direction remains and the additional test of §1 succeeds.
The certificate first checks that for $l=7,17,31,47,89$ the full table
is empty and the away table is empty for every odd right side in (2).
It can therefore discard $\chi_l(P)=-1$ before constructing $K$.

By the [edge theorem](edge.md#1-statement) the positive coordinates of
$\alpha_P$, up to conjugation and overall sign, have $x$ odd and
$8\mid y$. They are coprime. For **odd** $k$, $P$ is not a square.
The loop in `candidates` includes all such pairs up to the norm limit.
It recognizes primes and odd prime powers by integer primality,
perfect-power and integer-root operations.

## 5. Completed calculation

**Theorem.** For an omitted edge and odd $k$ one has $P>10^9$.
This holds with arbitrarily many prime powers in the three full
directions. There is no upper bound imposed on those prime powers.

To reproduce the calculation use Python 3.14 with python-flint
0.9.0. Keep assertions enabled. From this directory run

~~~sh
nice python3 sieve.py
~~~

The complete output was

~~~
norm limit 1000000000 after preliminary filters 197559 survivors [0, 0]
~~~

The two totals count surviving parameter pairs for $m=1,3$ in
that order. The run used one CPU and integer arithmetic throughout.
No number field certification is involved. An optional positive
integer argument replaces the default norm limit. The calculation
gives no exclusion at even $k$, nor for a balanced corner.
