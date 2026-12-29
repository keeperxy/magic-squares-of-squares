# Finite checks for the two match patterns

**2026-12-29. Proposed AI-generated, computer-assisted proof,
unrefereed.** These are the two finite checks required by
[the line lifting argument](match-lifting.md). Only elementary
arithmetic in small prime fields is used.

From this directory compile and run [match_sieve.cpp](match_sieve.cpp).
Use a C++20 compiler with at least 32-bit `int`, `std::uint8_t`
and `std::uint64_t`.

~~~sh
clang++ -O3 -std=c++20 -Wall -Wextra -Wpedantic \
  -fsanitize=undefined -fno-sanitize-recover=all match_sieve.cpp -o match_sieve
./match_sieve
~~~

The program generates all its primes and tables. It stops with a
nonzero exit status on the first unresolved class or pair, or on a
nonzero remainder in division by a known factor. The complete output
with Clang 21.1.8 on x86-64 was

~~~text
pattern 1
excluded line classes 2951890, largest prime 53
residue pairs mod 360360 4604660
excluded index pairs 253134818, including 524287 on the known-root lines
pattern 2
excluded line classes 8463126, largest prime 53
residue pairs mod 360360 3447349
excluded index pairs 117355632, including 1048574 on the known-root lines
~~~

## 1. Common period and the quartic test

Use the notation of [§1](match-lifting.md#1-two-monic-quartics).
For each odd prime $p\le521$ iterate
$$
          (U,V)\longmapsto (3U+4V,2U+3V)
$$
from $(1,0)$ until the second component first returns to zero,
say at $L$. This happens since the matrix has determinant one.
The first component there is $\pm1$ by the norm. Thus reducing
an index modulo $L$ changes its pair by at most a common sign.

For $Q_1$ this changes no coefficient. For $Q_2$, changing the
sign of $(R,W)$ amounts to negating $Z$, so root existence is
unchanged. The known roots in [§4](match-lifting.md#4-removing-a-known-root)
transform in the same way, including at the primes dividing $T$.
Consequently the monic quotient test is periodic too. The routine
`has_root` tries every $Z\bmod p$ in the quartic, or in the cubic
after synthetic division on the indicated line. No condition on
the nonvanishing of $D$ modulo $p$ is needed.

## 2. Infinite lines

Loop over the primitive directions $(j,k)$ listed in
[§3](match-lifting.md#3-only-a-short-list-of-lines-is-possible).
For the union in pattern 2, the second row there implies $k\le32$,
and the last implies $k\le432$ and $j\le2k$. Hence $k\le432$ and
$j\le21k$ cover the union before testing the individual inequalities.

Every class modulo translations by $(2j,2k)$ has exactly one
representative $(m_0,n_0)$ with $0\le n_0<2k$.
Since $|m_0-jn_0/k|<2$, try the five integers within two of
$\lfloor jn_0/k\rfloor$ and impose the strict bound. Negative
representatives are allowed. Translate both coordinates together
until both are at least two.

For each odd prime through 53 check up to $L$ points along the
progression with step $(2j,2k)$, which covers its entire reduction.
One point without a root modulo one prime suffices by the integer
specializations of the line identity. The quotient cubic is used
only if the **entire** line is one of the known-root lines. No
other conditions from the grid are used in this part.

## 3. Individual index pairs

For individual pairs we use more of the grid. For either match
pattern the side between $x$ and $a$ is primitive by
[the initial reduction](simultaneous.md). Thus the signed roots
$X=\delta x$, $A=\pm a$ and $y$ are not all zero modulo $p$.
Here these are homogeneous coordinates, so the common scaling
may be chosen freely. Try $y=1$ with every $X$, and separately
$y=0$ with $X=1$ since $X^2+A^2=2y^2$. Both signs of the
other square roots are accounted for in the final test.

For each choice and each $n\bmod L$ form
$$
  A^2=2y^2-X^2,\quad c=RX+2Wy,\quad H=X^2+c^2,\quad
  b^2=H-A^2,\quad e^2=H/2 .
$$
Require $A^2,b^2,e^2,H-y^2$ to be squares in $\mathbb F_p$,
including zero. The last is the square at the midpoint of $b,c$.
For each $m\bmod L$ require one of the two signs to give
$$
    b^2=(UA\pm 2Vy)^2 \quad\text{in pattern 1},\qquad
    b^2=(Uc\pm 2Ve)^2 \quad\text{in pattern 2}.
$$
Only $y=0,1$ are used, so $y^2=y$ in the code.
This condition is unchanged by a sign change of either Pell
pair since the two signs are tried. The table for $p$ keeps an
index pair if **any** of the choices works.

Starting with the unique pair modulo one, lift both residues
in all possible ways through successive modulus factors
$2,3,2,5,3,2,7,11,13$. At each lift use all primes whose $L$
divides the new modulus for the first time. From the survivors
modulo $360360$ enumerate every actual pair with $m,n\ge2$ in
the following ranges.

* Pattern 1 has $n\le524288$ and $n<m\le53n-1$.
* Pattern 2 has $m\le18n+24$, $2n\le15m+11$ and either
  $n\le524288$ or $m\le786432$. Thus
  $n\le\lfloor(15\cdot786432+11)/2\rfloor=5898245$.

For a pair on a known-root line use the cubic test for odd
primes through 263. For all remaining pairs use the tables of
the primes whose periods do not divide $360360$. The printed
counts include every pair entering these final tests.

Before the first return, the visited pairs are distinct and
$U^2-2V^2=1$ allows at most two values of $U$ per $V$.
Thus $L^2\le4\cdot521^2=1085764$ bounds each table size.
All field multiplications involving more than two variable
factors reduce intermediate products. In particular `sq` takes
an argument of absolute value below $p$, or an already reduced
residue. The largest loop bound before applying the mixed cap
is $18\cdot5898245+24$, and the arithmetic with $15m$ stays
below $2^{31}$. The pair counts use unsigned 64-bit integers.
