# Square vertex denominators through $10^{16}$

**Proposed computer-assisted proof, 2026-12-29. AI-generated and unrefereed.**

**Theorem.** In any primitive magic square of nine distinct
positive integer squares whose vertex denominators are squares,
at most **one** of the eight denominators is at most $10^{16}$. If there is such a denominator, both outer
root gcds on one axis must be squares and the product on the other
axis must be nonsquare. There is no assumption on the number of
center primes or their exponents.

The central gcd partition in [the general denominator calculation](variable-denominators.md#1-assigning-the-squarefree-parts-of-the-center-slots)
shows that the eight denominators all have the same square class.
Thus one square denominator suffices for the hypothesis. In this
case all four central classes $d_j$ are one.

### Consequences for full directions

Suppose first that the two products of opposite outer root gcds
are both nonsquares. Every vertex of square denominator then has
denominator **greater than** $10^{16}$. The same conclusion holds
if both products are squares.

In the [three-to-one split](../full-parity-split/), let $P$ be
the product of the prime powers in the minority direction.
Suppose both axial products are nonsquares. Then
$$
                        P>10^8,\qquad e>10^{35}.
$$
Indeed, the missing majority sign row is orthogonal to the three
occupied majority rows. Its dot product with the minority row is
$\pm2$ because the parities differ. The
[denominator formula](variable-denominators.md#1-assigning-the-squarefree-parts-of-the-center-slots)
therefore gives $n=P^2$. Apply the theorem, then the
[minority height certificate](../full-parity-split/levels.md)
$e>1000 P^4$. This argument allows several primes in each block
and arbitrary multiplicities.

In particular, suppose $e$ has exactly **four distinct prime
divisors, all full**. The [axial obstructions](../free-support/README.md#effective-results)
supply both nonsquare hypotheses. They also recall why the only
possible splits are four-to-zero and three-to-one. In the first,
the [whole-block bound](hundred-million.md) gives $p^k>10^8$
for each $p^k\parallel e$. In the second we have just bounded the
minority block. Hence $e>10^{32}$ in both cases. This does not
prove nonexistence or impose the minority bound on the other
three blocks of a three-to-one split.

## 1. The key of a vertex

Use the [general notation and symmetries](variable-denominators.md).
For a vertex of reduced denominator $n=N^2>1$, write
$$
 N=x^2+y^2,\qquad X=|x^2-y^2|,\qquad Y=2xy,
 \qquad U=\frac{A+\mathrm i B}{n}=\frac{(X+\mathrm i Y)^2}{N^2},
 \quad K=(A+B)(A-B).
$$
Here $x>0$ is odd, $y>0$ is even and $\gcd(x,y)=1$.
Indeed $X^2+Y^2=N^2$ is a primitive Pythagorean triple with
$X$ odd and $Y$ even. The absolute value chooses the conjugate
giving $B>0$. For a base $w=(A_0+\mathrm iB_0)/N_0^2$
of the same form define the unordered pair
$$
 \{u,v\}=\{\operatorname{sf}(A_0+B_0),\operatorname{sf}(A_0-B_0)\},
$$
where squarefree parts keep the sign. We prove that for $N\le10^8$
one axis has signed outer classes $1,1$ and the other has
the unordered pair $\{u,v\}$ for either of the following bases.

* The primary base is $w=U$.
* A cube base has $U=w^{-3}$, allowing conjugation of the base.
  Then $N=N_0^3$.

Only these unordered pairs are needed. We do not require the two
signs on the active axis to occur in a fixed order. The product
$|uv|$ is nonsquare by [Fermat's descent](../four-prime-endpoints/signed.md#3-independence).

The [key comparison](square_keys.cpp) finds no equal pairs among
the 15,915,492 possible bases. Since the key removes two copies of
one from the signed outer classes, it is the same at every small
vertex, including after any axis symmetries. The
[general argument excluding two vertices with the same base](variable-keys.md#3-two-vertices-cannot-use-the-same-base)
applies with one change. In the case $U_t=U_s^3$ and an odd number
of sign differences, all center primes divide $n_s=N_0^2$, hence
$N_0$. But $N_0^3\le10^8$ gives $N_0\le464$, too small for three
distinct primes congruent to one modulo four. This proves the
claim once the finite classification is checked.

## 2. Factoring the two quartics

For every odd prime $q\mid K$, the reduction of $U$ in the circle
group has order eight. Since $q\nmid N$, the expression for $U$
makes it the square of $(x+\mathrm i y)/(x-\mathrm i y)$ or of
its inverse. Thus the group order $q-\chi_q(-1)$ is a multiple of
sixteen, and $q\equiv\pm1\pmod {16}$.

The [lattice sieve](square_factors.hpp) handles both signs of $B$.
For a primitive input no such $q$ divides $y$. The eight possible
$t=x/y$ satisfy
$$
 t^8-28t^6+70t^4-28t^2+1=0.
$$
For each eligible prime in the sieve, enumerate
$$
          t=\pm(1+a+b),\qquad a^2=2,\quad b^2=4+2a.
$$
The program checks that all eight roots are distinct and solve
the polynomial. The opposite signs can be handled together by
allowing either sign of $y$ while keeping $x>0$.

For a root $t$ reduce the basis $(q,0),(t,1)$ of
$x\equiv ty\bmod q$ by integral nearest multiples and exchanges.
For the resulting basis $a,b$ write $s=\|a\|^2$ and $h=a\cdot b$.
Every point $ua+vb$ of squared norm at most $T$ satisfies
$$
  |v|q\le\sqrt{Ts},\qquad |u+vh/s|\le\sqrt{T/s}
$$
by taking the determinant and scalar product with $a$.
The integer loops enclose these intervals and record each hit.
For each primitive pair divide out every recorded prime to its
full exponent on the indicated side. A remaining factor greater
than one is prime because the sieve includes all eligible primes
through $\lceil1.19T\rceil$, and
$|A\pm B|\le\sqrt2\,T^2<(1.19T)^2$. Take $T=10^8$ for
the full run. Both sides are coprime. The factorization also
gives the signed squarefree parts by multiplying
$q^*=(-1)^{(q-1)/2}q$ at odd exponents, since
$A\pm B\equiv1\pmod4$.

## 3. Signature calculation

Use the [same auxiliary tables](variable-denominators.md#4-auxiliary-primes-and-poles)
at $p\le601$ outside $NK$, in column $d_j=1$ and at $X:Y$.
There are no odd-order poles. Apply the
[center product tests and forced-prime conditions](variable-denominators.md#2-outer-assignments)
at every prime of $N$ and $K$ respectively. No prime is omitted
from the enumeration of $N$. The [first pass](square_first.cpp)
stores a four-bit group for each prime of $K$. One set bit assigns
the signed prime to the indicated line and all bits zero omit it.
There are at most fifteen primes, since the product of the first
sixteen eligible primes exceeds $10^{32}$. For a character test,
keep the groups for those primes having negative character and
take their bitwise exclusive-or. This gives exactly the four signs
of the signed line classes. Each test can be applied as soon as
its last relevant group is assigned. As in the general calculation,
remove the six ordered primary references in (R) early and verify
their total count.

The [second pass](square_lines.cpp) applies the assigned and
omitted prime tests of [the general calculation](variable-denominators.md#3-the-assigned-primes).
The two coordinates are tested against $A,B$ in the given order.
At $q\mid K$ use $\lambda=2A/n$ as a square root of two modulo $q$,
since $A^2=B^2$ and $A^2+B^2=n^2$. Both signs of each root are
tried. The scale character is one because $d_a=1$ and
$q\equiv\pm1\pmod {16}$. For a forced prime of positive even order
allow the union of the four vanishing lines. For an omitted prime
$q\le601$ with $v_q(K)=1$, test the original table as $q$ cannot
divide the outer gcd product. The quotient and modular products
involving two quartic values are computed with 128-bit intermediates.

## 4. Checking the residual rows

The [final verifier](square_certificate.py) accepts any further
primary row with classes as in §1. It also checks the two ordered
cube cases in (R) by enumerating the bases with $N_0\le464$.
Cubing $u_0+\mathrm i v_0$ with $u_0^2+v_0^2=N_0$ supplies
$x,y$ by taking absolute values of its two coordinates. The
verifier chooses the conjugate base giving $B>0$ and checks
both coordinates of the resulting $U=w^{-3}$.

For every other row, $|K|/L$ is square as checked on the signed
classes. Apply the [general rational-half test](variable-denominators.md#6-the-half-test).
Factor each of the four positive factors of $M$ by PARI/GP with
proven primality, rechecking primality and the product.
The [half-support theorem](half-support.md#1-statement) gives
an extra restriction at every $q\parallel K$, and at every
$q\mid K$ with $\chi_q(3)=-1$. Indeed $v_q(L)=v_q(K)$
in the first case by parity and in the second by the common
divisor theorem. The exponent of the rational generator $q$
is therefore the parity of $v_q(g_3g_4)$ if $s_b=1$, and that
of $v_q(g_1g_2)$ otherwise. No prescription is used at the other
primes of $K$.

At each auxiliary split prime $p\nmid nAK$, scale the Weierstrass
coordinates by $n^{-2},n^{-3}$. Thus the [same local program](variable_ell.cpp)
can take $1,A/n,B/n$ in place of $n,A,B$. The abscissa difference
defining each Gaussian character is divided by a square, including
the derivative convention at a two-torsion root, where the factor
is a fourth power. Neither the center test nor the phase equations
change. Repeated local queries share the normalized answer.

## 5. Reproduction

Run in the source directory with assertions enabled, a compiler
supporting 128-bit integers, Python 3.10 or later, and PARI/GP
available as `gp`. If the general denominator calculation has already
built the auxiliary tables and local library, those can be reused.

```sh
g++ -std=c++20 -O3 variable_build.cpp -o variable_build
./variable_build > variable_tables.bin
g++ -std=c++20 -O3 -fPIC -shared variable_ell.cpp -o variable_ell.so
g++ -std=c++20 -O3 square_keys.cpp -o square_keys
g++ -std=c++20 -O3 square_first.cpp -o square_first
g++ -std=c++20 -O3 square_lines.cpp -o square_lines
./square_keys 100000000
./square_first 1 100000000 > square.raw
./square_lines < square.raw > square.lines
python3 square_certificate.py 100000000 square.lines
```

The sieve records 73,425,221 hits before restricting to primitive
pairs. The key program reports 15,915,492 pairs and no repeated
keys. No input has more than twelve distinct primes of $K$.

The six ordered primary references per parameter give 95,492,952
references in the first pass. The other rows have the following
counts.

| Test | Rows |
|---|---:|
| After the auxiliary and center tests | 1,387,880 |
| After the tests at primes of $K$ | 31,338 |
| Cube references among these | 148 |
| Further primary rows using unordered classes | 12,518 |
| Rows requiring a rational half | 18,672 |
| Of these, rows with both axial products nonsquare | 5,456 |
| After the half tests | 0 |

There are 27,432 distinct integers to factor for $M$. The half
test starts with 526,272 pairs of a row and a Gaussian class.
The support condition leaves 74,400 such pairs, eliminating 3,630
rows outright. The largest auxiliary prime needed to eliminate a
class is 2,129.

**Independent checks.** A separate enumeration using direct
factorization in FLINT instead of the lattice sieve reproduced the
key count, the absence of collisions, and the complete row sets of
sizes 1,387,880 and 31,338. It gave the same primary and cube
partition. For the other rows, recomputing the classes using
[the earlier descent](signed_blocks.py) and the valuations of the
Gaussian coordinates reproduced the counts before and after the
support condition. Computing $2Q-P$ directly by the elliptic
group law recovered all 18,984 distinct unscaled local masks
used by the elimination traces. These comparisons are checks on
the implementation. The commands above suffice for the proof.
