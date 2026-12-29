# A search by the least root

**2026-12-29. Proposed computer-assisted proof, AI-generated and
unrefereed.** In any magic square of nine distinct positive squares,
**every entry must exceed $10^{20}$**. The search excludes even
the seven-root configuration (1) for $x\le10^{10}$, independently
of how large the other roots are.

Write the least entry as $x^2$. A full grid supplies positive
integers with
$$
 x<a<b<c,\qquad
 x^2+z^2=2y_z^2\quad (z=a,b,c),\qquad a^2+b^2=x^2+c^2.       \tag{1}
$$
In the [coefficient order](least-entry.md) these are the corner roots
$x,z_2,z_1,z_3$ and the three midpoints on lines from $x$. In the
physical square, $x^2$ is halfway along one of the four sides.
The center is $y_c^2$. Only the four corner roots need to be strictly
ordered for (1).

Lee Morgenstern used this same seven-entry configuration, a Pell
recurrence and a formula for the number of generators in
[*Smallest Entry in a 3x3 Magic Square of Squares*](http://multimagie.com/MorgensternMssSmallestEntry.pdf)
(2007, pp. 2, 7–8, 17–19). He reported that all nine roots would
need at least eight digits. Our [scanner](least_scan.cpp) uses
the [polynomial bound](least-entry.md#1-statement) $c^2<x^7$ to set
a common stopping point before generating any candidates. It matches
differences of squares modulo $2^{64}$ and checks survivors with GMP.
There is no cutoff on the center other than what follows from (1).

## Admissible least roots

First divide all seven roots by their common gcd. This preserves
(1) and can only decrease $x$. The roots are now all odd by parity
in the three midpoint equations modulo four. If an odd prime
$p\mid x$ has $(2/p)=-1$, each equation forces $p\mid z,y_z$,
contrary to primitivity. Thus only prime factors $p\equiv\pm1\bmod8$
are possible. The bound $c^2<x^7$ excludes $x=1$.

The search starts with each such prime $p\le X$ as the largest
prime factor. After each multiplication by $p$ it processes the
current product and recurses on strictly smaller primes. These
smaller primes are at most $\sqrt X$. This visits each admissible
$x>1$ exactly once, including powers of a single prime. The search
retains progressions with a nontrivial common factor.

## One representative per orbit

Use $R=\mathbb Z[\sqrt2]$, $\epsilon=1+\sqrt2$, and $q=\epsilon^2$.
The ring is Euclidean for the absolute norm. Rounding both rational
coordinates of a quotient leaves an error of absolute norm at most
$1/2$. Its totally positive units are the powers of $q$. Indeed a
unit $1<u<q$ of norm one would have integral coefficient of $\sqrt2$
strictly between $0$ and $2$, and $r^2-2=1$ has no integer solution.

For each split prime choose
$$
  p=r^2-2s^2,\qquad r>2s>0,\qquad \pi=r+s\sqrt2.
$$
There is exactly one such pair. Take a generator of either prime
ideal above $p$, multiplying by $\epsilon$ and by $-1$ as needed
to make it totally positive of norm $p$. Reduce its ratio to
$\sqrt p$ by powers of $q$ into $[1,q)$. For the conjugate ideal
the normalized ratio is its reciprocal modulo $q^\mathbb Z$.
Exactly one ratio is in $(1,\epsilon)$. Equality at either end
would give $p=r^2$ or $p=2s^2$. This interval is precisely
$r>2s>0$, as is seen by comparing $\pi$ with $\bar\pi$ and
$q\bar\pi$. In particular $r$ is odd and $2s^2<p$.
The code sieves odd integers and visits rows of fixed $s$ with
$r=2s+1,2s+3,\ldots$ through $r^2\le X+2s^2$. It checks the
total against a separate count of the two allowed prime classes.

For fixed $x$, put
$$
 v_z=z+y_z\sqrt2=z+\sqrt{z^2+x^2},\qquad N(v_z)=-x^2.
$$
For positive $v$ of this norm, $z=(v-x^2/v)/2$ is strictly increasing.
Use the interval
$$
       \epsilon x<v\le q\epsilon x
       \quad\Longleftrightarrow\quad x<z\le7x.
$$
This shifts the fundamental interval in [§5 of the height proof](least-entry.md#5-enumeration-from-the-least-corner)
to put the first admissible $z$ of each orbit in the list. Every
$z>x$ occurs from exactly one representative by multiplication by
$q^n$ for $n\ge0$. There are
$$
          S(x)=\prod_{p^k\parallel x}(2k+1)
$$
representatives, since the exponents above $p$ in $(v)$ sum to
$2k$, each allocation is principal, and generators with positive
embedding and fixed norm differ by $q^\mathbb Z$.

The initial representative at $x=1$ is $7+5\sqrt2$. On multiplying
$x$ by $p$, multiplying every old representative by $p$ covers
all allocations positive at both places over $p$. To cover the
two remaining allocations, multiply those supported only at the
first place by $\pi^2$ and those supported only at the second by
$\bar\pi^2$. When $p$ is new both lists are the entire old list.
When it is repeated these are the first and last blocks, each
of size $S(h)$ where $h$ is the $p$-free part of $x$. The new
list is in decreasing order of exponent at the first place.
Only a copy is sorted by $z$. One unit correction suffices in
either direction since $1<\pi^2/p<q$ and
$1/q<\bar\pi^2/p<1$.

## Finite shifts and close pairs

Write $z_n$ for the root from a representative $v$ at shift $n$.
We have $z_n\ge q^n z_0>q^nx$. By (1) and $c^2<x^7$,
$q^{2n}<x^5$ for each of the three shifts. Since $q^2>2^5$,
$2^n<x\le X$. Hence we need only
$0\le n<L=\lceil\log_2 X\rceil$, implemented as
`std::bit_width(X-1)`. We can keep the extra shifts even when
$x$ is small.

As $c^2<2b^2$, we have $1<v_c/v_b<\sqrt2$. Thus $b,c$ are
from different representatives. Divide out the shift of $b$.
The candidate representatives for $c$ are the successors of the
one for $b$ in the sorted list, wrapping at most once by a factor
$q$. For the reduced $b$ and its midpoint $y_b$, the root at
embedding $\sqrt2\,v_b$ is
$$
 \frac{\sqrt2\,v_b-x^2/(\sqrt2\,v_b)}2
     =\frac{3b+\sqrt2\,y_b}{2\sqrt2}.
$$
Consequently a successor with root $c'$ can be retained exactly
when $2(2c'-y_b)^2<9b^2$, since $c'>b>y_b$. At the first
failure all later successors fail too. Try all common shifts with
both indices below $L$, including the extra shift for a wrap.

Set $\Delta_z=z^2-x^2$. The recurrence $z_{n+2}=6z_{n+1}-z_n$
allows unsigned arithmetic throughout the computation of
$\Delta_z\bmod 2^{64}$. All indices go into linked lists keyed
by a hash of this residue. For each $(b,c)$ walk the full list
for $\Delta_c-\Delta_b$ and test equality of the 64-bit residues.
An equal index would repeat a root in (1). For every other match
reconstruct all three integers using GMP and test (1) with strict
ordering. The midpoint equations already hold by construction.

## Integer ranges and a second count

For $X\le10^{10}$ there are at most eleven factors with multiplicity
since $7^{12}>10^{10}$. Hence $S(x)\le3^{11}$ by $2k+1\le3^k$,
and $LS(x)\le34\cdot3^{11}$, safely below the 32-bit sentinel.
Row bounds give $r^2<2p$ and $2s^2<p$. The two coefficients of
$\pi^2$ are less than $3p,2p$ respectively. Before multiplication
the input bounds are $7x/p,5x/p$ for the two coordinates, where
$x$ now includes the factor $p$. Thus the raw product coordinates
are at most $41x,29x$ in absolute value and one unit correction
uses at most $239x,169x$. Trial products with a smaller factor
are at most $10^{15}$. All these fit signed 64-bit arithmetic.
The close-pair test uses 128-bit unsigned arithmetic with
$0<2c'-y_b<82x$. Only the residue computation and hash deliberately
wrap modulo $2^{64}$.

[least_counts.py](least_counts.py) computes the numbers of admissible
$x>1$ and of seeds without generating representatives. For each
distinct $\lfloor X/j\rfloor$ it counts odd integers greater than
one in each class of the character $(2/\cdot)$. At a surviving
prime $p$ it removes products $pm$ with $m\ge p$ still present at
the start of that sieve step. The two classes swap for $(2/p)=-1$.
Processing arguments in decreasing order uses the old counts at
$\lfloor X/(jp)\rfloor$. The remaining positive class counts split
primes. Recursion by **least** prime factor, handling single primes
in bulk, then sums $1,S(x),S(x)^3$ by multiplicativity.

In particular $\sum_{1<x\le10^{10}}S(x)^3=36525661724107$ over
admissible $x$. Even the diagnostic counters fit in 64 bits.
Each unordered pair of seeds gives at most one close cyclic
orientation since $q>2$. There are at most $L$ shifts for each
pair and $LS(x)$ possible matches per comparison. The total number
of congruences is therefore at most
$34^2\sum S(x)^3/2=21111832476533846$. Acceptance of solutions
uses the exact comparisons, independently of these count estimates.

## Reproduction

From this directory with a C++20 compiler supporting 128-bit
integers, a 64-bit `long`, GMP and Python 3, run

```sh
clang++ -O3 -march=native -std=c++20 -Wall -Wextra -pthread least_scan.cpp \
  -o least_scan -lgmpxx -lgmp
./least_scan 10000000000 3
python3 least_counts.py 10000000000
```

The second argument is the number of workers. An optional third
argument sets an exclusive lower bound on $x$ for dividing the work.
A run on $(Y,X]$ with $Y>0$ only excludes **primitive** least roots
in that interval. Taking the union over intervals starting at zero
also covers every imprimitive scaling through $X$. The program
prints any hit and exits with status 1 if it found at least one.

## Result

The full run on 2026-12-29 with Clang 21.1.8 on x86-64, three
workers and the commands above took 68 minutes for the C++ step.
The SHA-256 digest of `least_scan.cpp` was
`777d8bfe979184d72d33c6c68afdac3c0e07ec9bbc8bb6792b7d78fcd75d90e3`.

~~~text
Least-root interval: (0, 10000000000]
Split primes through upper: 227524967
Admissible x > 1 in interval: 596402905
Seeds: 7396610923
Close seed pairs: 55406263124
Shifted comparisons: 1877412841095
64-bit congruences: 88991003
With distinct indices: 0
Seven-square hits: 0
~~~

The independent count agreed on split primes, admissible least
roots and seeds. All the congruences in the C++ run reused an index.
Thus none could have the strict order in (1), and no large-integer
reconstruction was needed. A repeated index is possible even in
an exact equality, for instance $7^2+23^2=17^2+17^2$.
