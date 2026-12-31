# An even prime power at a cube vertex

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the [vertex notation](variable-denominators.md) of a primitive
magic square of nine distinct positive squares with center $e^2$.

**Theorem.** Suppose both products $L_a,L_b$ of the outer root
gcds are nonsquare. If a vertex has reduced denominator $n=P^3$
for a prime power $P=p^k$ with $k$ even, then $P>10^{10}$.
There are no restrictions on the other center primes.

## 1. Consequences for four center primes

Suppose $e$ has exactly four distinct prime divisors and all rows
are [endpoint rows](../global-gaussian/#consequence-for-four-prime-divisors).
The cited classification, including the endpoint rank theorem,
leaves the all-full case or a single balanced power $P$ with three
distinct full directions of one parity. In the latter case the
[missing direction](../one-balanced/bounds.md#1-indexing-the-comparisons)
has denominator $P^m$ by orthogonality. Here $m$ is the absolute
dot product with the balanced row.

For a balanced edge, put the omission at $d$. Both products are
nonsquare. Indeed, consider the axis with midpoints $1\pm a$.

* For $m=1$ see the [index-one conclusion](edge-index.md).
* For $m=3$ with opposite missing edge signs use
  [the paired certificate](edge-three.md).
* For $m=3$ with equal missing edge signs, use the
  [endpoint theorem](endpoint-axis.md) when the ordinary corner
  signs agree and the [four expansions](equal-edge.md) otherwise.

Exchanging $a,b$ and negating $d$ preserves $m$, so the argument
also applies on the other axis. All three full blocks are single
prime powers, as required. For a balanced corner, the two products
are nonsquare by the [deficient midpoint theorem](split-y-last.md)
and the [second-axis results](other-axis.md) for $m=1$, or
[the matching](matching-three.md) and
[nonmatching](nonmatching-slot.md) arguments for $m=3$.

The following are lower bounds on the **center root**.

| Omission | $m$ | $k$ | Balanced power | Center root |
|---|---:|---|---:|---:|
| Edge | 1 | odd | $P>10^9$ | $e>1.5\cdot10^{67}$ |
| Edge | 1 | even | $P>10^{16}$ | $e>1.5\cdot10^{123}$ |
| Edge | 3 | odd | $P>10^9$ | $e>7\cdot10^{36}$ |
| Edge | 3 | even | $P>10^{10}$ | $e>7\cdot10^{41}$ |
| Corner | 1 | odd | $P>10^8$ | $e>9\cdot10^{70}$ |
| Corner | 1 | even | $P>10^{16}$ | $e>9\cdot10^{206}$ |
| Corner | 3 | odd | $P>10^7$ | $e>7\cdot10^{54}$ |
| Corner | 3 | even | $P>10^{10}$ | $e>7\cdot10^{81}$ |

For $m=1$ the tables in [edge-index.md](edge-index.md) and
[other-axis.md](other-axis.md) apply. For $m=3$ combine the theorem
above for even $k$ with the odd-exponent sieves for
[edges](../one-balanced/sieve.md#5-completed-calculation) and
[corners](corner-cube.md). Use $e>2^{-27}P^5$ at an
[edge](../one-balanced/advance-edge.md) and $e>2^{-27}P^9$ at a
[corner](../one-balanced/advance-corner.md).

Consequently **$e>10^{32}$ for four distinct center primes with
endpoint rows**, by including the [all-full bound](square-denominators.md).
The conclusion includes squarefree $e$ with four prime divisors.
This leaves intermediate rows and larger heights open.

## 2. Enumerating the parameters

By the [central partition](variable-denominators.md#1-assigning-the-squarefree-parts-of-the-center-slots)
the four classes $d_j$ are all one, and $p$ splits. Since $n$
is a power of one prime, its primitive Gaussian parameter is the
cube of a primitive parameter of norm $P$. The latter in turn is
a square up to sign, with the real part odd. Take a generator of
$p$ with positive odd real part and positive even imaginary part.
Write $u+\mathrm i v$ for its $(k/2)$-th power. This enumerates
all choices up to signs and conjugation, which are handled by the
[vertex symmetries](variable-denominators.md). The bound on $p$
is $10^5$.

Use
$$
 c+\mathrm i d=(u+\mathrm i v)^2,\quad e_0+\mathrm i f=(c+\mathrm i d)^2,
 \quad X=|\Re(c+\mathrm i d)^3|,\quad Y=|\Im(c+\mathrm i d)^3|.
$$
Then $A+\mathrm iB=(X+\mathrm iY)^2$, $n=X^2+Y^2=P^3$,
$K=(A+B)(A-B)$. As in the [odd cube calculation](corner-cube.md#2-a-short-list-of-factors),
factor the four integers
$$
       e_0+f,\quad e_0-f,\quad P^2+4e_0f,\quad P^2-4e_0f.
$$
The program checks primality, the product in absolute value
against $|K|$, and disjointness. Every prime $q$ of $K$ is
$\pm1\bmod16$ by the [square parameter argument](square-denominators.md#2-factoring-the-two-quartics).

## 3. Testing the four lines

Use the [outer class tests](variable-denominators.md#2-outer-assignments)
in order $+a,-a,+b,-b$. The five choices for $q$ are to omit
$q^*=(-1)^{(q-1)/2}q$ or to assign it to one of the four lines.
If $\chi_q(3)=-1$ then $v_q(K)$ odd forces assignment, even forces
omission. Both pairs of lines must receive at least one assignment
each, since both products are nonsquare.

The four signs of a character test are encoded by bits with one
for a negative sign. At $p$ both pairs have positive product if
$p\equiv1\bmod8$. Otherwise the total product is negative.
At each odd prime through 601 outside $nK$ use column zero of the
[auxiliary tables](variable-denominators.md#4-auxiliary-primes-and-poles)
at $X:Y$. These tables allow both regular and center primes. For
each test keep the subset of $q$ for which $q^*$ is a nonresidue.
The required argument of the test is the bitwise exclusive-or
of the choices in that subset, where omission is zero and the four
lines have codes $1,2,4,8$. Intersect masks with the same subset
and apply each at the last contributing prime, or immediately for
an empty subset. Try all four sign rows.

At each assigned $q$ use the [vanishing line test](variable-denominators.md#3-the-assigned-primes).
Here $2A/n$ is a square root of two modulo $q$, and the scale
character is positive as in [the square case](square-denominators.md#3-signature-calculation).
Enumerate all signs of the four active roots and the relative sign
on the zero offset. Require both coordinates of the vertex to agree
and test the three other line characters. The checker uses arbitrary
precision integers. No test at an omitted prime of $K$ is needed.

## 4. Reproduction

Run in this directory with GCC, Python 3.14 and python-flint 0.9.0.
Use a fresh output directory for the auxiliary tables.

~~~sh
work=$(mktemp -d)
g++ -std=c++20 -O3 variable_build.cpp -o "$work/build"
"$work/build" > "$work/variable_tables.bin"
script="$PWD/even_cube.py"
(cd "$work" && python3 -B "$script" --jobs 8)
~~~

The [checker](even_cube.py) accepts a worker count and an optional
`--trace` flag to print each row reaching the assigned-prime tests.
The complete result is

~~~
powers 4825 max factors 15 late powers 48 late rows 628 survivors 0
~~~

There are 4,825 prime powers in the enumeration, with at most
15 distinct factors of $K$. Exactly 48 powers contribute the 628
late rows. The last test rejects all of them.
