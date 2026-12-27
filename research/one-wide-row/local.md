# Eliminating the small bases at an edge and at gap three

**Proposed computer-assisted proof, 2026-12-27.** The checker
[local.py](local.py) uses only exact finite arithmetic.

Use $n=k-m$, $\gcd(k,n)=1$ and the signs and columns of the
[one-wide-row reduction](README.md). Take $k/n\ge 50$. By the
[mixed bound](mixed.md) we have $P^n<625$ in the mixed cases.
By the [aligned bound](aligned.md) the corresponding limits are
$256$ for a corner and $2^{23}$ for an edge.

**Theorem.** Under these assumptions the mixed edge case is
impossible. The other three cases satisfy the following conditions.

| Placement | Gap $n$ | Wide base $P$ |
| --- | ---: | --- |
| Aligned corner | 1 | $P<256$ |
| Mixed corner | 1 | $P<625$ |
| Mixed corner | 2 | $5,13,17$ |
| Aligned edge | 2 | $P^2<2^{23}$ and $2$ is a fourth power at every divisor prime |

The proof covers disjoint groups of split primes. The range
$k/n<50$ is excluded separately by [Long's paired interval result][long].

## 1. Signs at the wide primes

At a pole of $X$ above $p\mid P$, ratios of ordinary offsets reduce
to ratios of the corresponding signed phases. The three ordinary
columns in each case have the same $X$ exponent. Their remaining
exponents are $\pm1$, so every ratio of **unsigned** ordinary phases
is a fourth power in the residue field. Indeed each difference of
narrow exponents is even and $Y,Z$ are themselves squares.

For an edge exception the ordinary multipliers are $1,-1,2$.
We already have $p\equiv1\bmod8$, so $-1$ is a fourth power.
Thus $2$ is a fourth power as well. This implies $p\ge73$, as is
also checked by enumeration. For a corner exception at a prime
$p\equiv5\bmod8$, the multipliers are $1,1,-1$ at columns $1,2,3$.
Since $-1$ fails to be a fourth power we must have
$s_1=s_2=-s_3$.

In particular, at a corner $n\le3$ with $P=5$ when $n=3$. For
$n=2$ the aligned limit gives $P=5,13$ and the mixed limit gives
$P=5,13,17$. At a mixed edge $n=1$. At an aligned edge $n\le3$
and $n=3$ requires $P<256$.

## 2. Inert-prime calculation

For $q\equiv3\bmod4$ prime, every phase reduces to the subgroup of
squares of the norm-one group in $\mathbb F_{q^2}$. Its order is
$h=(q+1)/2$. The checker constructs a generator by successive powers
and verifies the order. Use exponents in $\mathbb Z/h\mathbb Z$.
Write $x,y,z$ for those of $X,Y,Z$, and $v_j$ for those of the four
unsigned phases. Then

$$
 v_j=kx-nx[j=o]+y f_j+z b_j ,
$$

where $f,b$ are the two narrow rows. For each sign choice the checker
lists all possibilities for the two corner offsets modulo $q$ from
the imaginary coordinates of the subgroup. This set is closed under
negation. The edge offsets are their sum and difference. The checker
takes every preimage $v$ of these four offsets with the chosen signs.

Here is a short way to collect the needed congruences without looping
over $x,y,z,k$. The vector $u_j=f_j b_j$ is orthogonal to the two
narrow rows and the all-ones vector, since the four narrow sign
pairs are all different. Hence

$$
 nx=-u_o\sum_j u_jv_j,\qquad w_j=v_j+nx[j=o].
$$

All $w_j$ have common parity as $h$ is even. For the index $i$ with
narrow signs opposite those at zero, $2kx=w_0+w_i$. Keep both
solutions for $kx$. Thus each $x$ gives a list of possible classes
of $k$ modulo $h/\gcd(h,x)$. Only necessary conditions are used.
In particular, for a class $k_0\bmod l$ we require
$\gcd(k_0,\gcd(l,n))=1$.

For each primitive Gaussian orientation $\alpha=a+ib$ of norm $P$
evaluate $X=\alpha^4/P^2$ in the field and look up its exponent $x$.
When combining two moduli the checker takes the complete list of
lifts of each old residue to the lcm and retains every lift meeting
the next condition. An empty list excludes all positive integer
widths simultaneously.

## 3. Coverage

The edge sieve marks primes $p\equiv1\bmod8$ with
$2^{(p-1)/4}\equiv1\bmod p$ and their products below $2^{23}$.
To mark composites it suffices to multiply by eligible primes up to
the square root of the bound, processing them in increasing order
and scanning forward for powers. Every composite has at most one
factor above that square root, counted with multiplicity.

For each marked norm, enumerate primitive Gaussian integers with
positive odd real part and positive even imaginary part. Multiplication
by a unit leaves $X$ unchanged. Conjugation can be applied simultaneously
to all phases, so these representatives suffice. In particular a
composite norm with several orientations is checked for **each**.

| Excluded case | $n$ | Orientations | Signs per orientation | Auxiliary primes |
| --- | ---: | ---: | ---: | --- |
| Mixed corner | 3 | 1 | 2 | 11, 107 |
| Aligned corner | 3 | 1 | 2 | 11 |
| Aligned corner | 2 | 2 | 8 | 31 |
| Mixed edge | 1 | 12 | 8 | 7, 23, 31, 47 |
| Aligned edge | 3 | 4 | 8 | 7, 11, 23, 31 |
| Aligned edge | 1 | 86,213 | 8 | See below |

The four aligned edge orientations with $n=3$ deliberately include
$P=233$, although $233^3>2^{23}$ already excludes this base.

The last row uses the primes
$7,31,47,79,71,127,23,191,239,59,19,11,179,199,359,431,479$.
All the residue lists in the table become empty.

Run from the repository root with Python 3.11 or newer.

~~~sh
python3 -B research/one-wide-row/local.py
~~~

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-intervals.md
