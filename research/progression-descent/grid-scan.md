# Every entry of a full grid exceeds $10^{24}$

**2026-12-31. Proposed computer-assisted proof, AI-generated and
unrefereed.** The [program](grid_scan.cpp) found no magic square
of nine distinct positive integer squares with least root at most
$10^{12}$. There is no independent cutoff on its center or greatest
entry. The [seven-root search](least-scan.md) proves a stronger
exclusion in the smaller range $x\le10^{10}$, where it does not
need the last two midpoints.

## Reconstructing the other squares from two progressions

Write the four positive corner roots in coefficient order as
$x<a<b<c$. Set $X=x^2$, $A=a^2$, $B=b^2$, $C=c^2$.
Opposite corners sum to the same value and each pair of corners
has a square as its mean. In particular
$$
         A=X+C-B,\qquad X+B=2y_b^2,\qquad X+C=2y_c^2.
$$
Once the two progressions from $x$ to $b,c$ are known, it suffices
to require $X<A<B<C$ and test whether
$$
               A,\quad 2(X+A),\quad 2(B+C),\quad 2(A+C)
$$
are squares. The missing mean $(A+B)/2$ equals $(X+C)/2$.
For each other mean the test multiplied by four is equivalent,
since an integer whose square is even is even. We do not discard
a candidate on the basis of any further distinctness conditions.

The [least-entry theorem](least-entry.md#1-statement) gives $c^2<x^7$.
The arguments for [admissibility](least-scan.md#admissible-least-roots),
[seeds](least-scan.md#one-representative-per-orbit) and
[close pairs](least-scan.md#finite-shifts-and-close-pairs) therefore
apply unchanged. In particular, after dividing by the common gcd
we have $x>1$ supported on primes $\pm1\bmod8$. We keep every
allocation of their powers in each progression, including
allocations that give nonprimitive individual progressions.

Put $q=3+2\sqrt2$. Each $z+y_z\sqrt2$ of norm $-x^2$ with $z>x$
and $y_z>0$ is a seed with $x<z_0\le7x$ multiplied by $q^n$ for
some $n\ge0$. For $x\le U$, it is enough to use
$n<L=\lceil\log_2 U\rceil\le40$. For the ordered pair $b,c$ we have
$$
             1<\frac{c+y_c\sqrt2}{b+y_b\sqrt2}<\sqrt2 .
$$
Sort the seeds by root and divide out the shift of $b$.
The second seed follows the first, possibly after wrapping once
and multiplying by $q$. For a first seed $(b_0,y_0)$ and a
successor with root $c'$ the strict upper test is
$2(2c'-y_0)^2<9b_0^2$. Its upper endpoint increases with $b_0$,
so only the initial segment close to the last seed needs to be
appended after multiplication by $q$. The second index increases
monotonically. We use common shifts $0,\ldots,L-1$, omitting
$L-1$ in a wrapped pair.

## Eight residue tests and the exact check

At each of $67,83,107,131,109,139,157,179$, denoted here by $r$,
the class of 2 is nonsquare, so $r\nmid x$. The normalized seeds
$(z/x,y/x)$ satisfy $2(y/x)^2-(z/x)^2=1$ over the residue field.
There are $r+1$ solutions by the norm map on the quadratic
extension. Up to simultaneous negation there are $(r+1)/2$,
a count checked when constructing each table. Filling in every
nonzero scalar multiple gives an unambiguous lookup for a raw
seed, since the scaling factor is determined up to sign by its
square. Advancing $(z,y)$ to $(3z+4y,2z+3y)$ commutes with scaling.

One table per prime stores, for every pair of classes, the bits
for those common shifts at which the four squares above are
possible modulo $r$, including zero. This uses $X=1$ and all
other entries divided by $x^2$. The scanner intersects the first
four masks, restricts the shift range, then intersects two more
pairs of masks. For every remaining bit it regenerates $B,C$
with GMP integers from the signed recurrence and checks the order
and all four squares exactly.

## Prime generation and integer ranges

The unique representation $p=r^2-2s^2$ with $r>2s>0$ for a split
prime gives $r$ odd and $2s^2<p$. Let $R=\lfloor\sqrt U\rfloor$.
The scanner tabulates all split primes through $R$ directly.
For larger values it sieves each row of fixed $s$ over the odd
$r>2s$ with $R<r^2-2s^2\le U$. Every composite here has an odd
prime divisor $t\le R$. For split $t$, strike
$r\equiv\pm s\sqrt2\bmod t$. For inert $t$ a multiple requires
$t\mid s$ and $t\mid r$, so it suffices to use the inert divisors
of $s$. Each strike removes only composites in this range.
The recursion starts at the largest prime and visits strictly
smaller primes after processing each power. It retains an $x$
for scanning only if it exceeds the lower interval endpoint.

* The sieve uses corrected integer square roots for arguments
  at most $2U$. Products in the modular calculation of $\sqrt2$
  and the sieve offsets have magnitude at most $2U$. The trial
  product of a smaller prime and the current $x$ is at most
  $10^6U\le10^{18}$.
* Since $7^{15}>10^{12}$, the initial list and fourteen further
  levels suffice. The seed count $S(x)=\prod_{p^k\parallel x}(2k+1)$
  is at most $3^{14}$. In the lift by $(r+s\sqrt2)^2$ or its
  conjugate, $r^2+2s^2<3p$ and $2rs<2p$. The old coordinates
  are bounded by $7x_{\rm old},5x_{\rm old}$. All intermediate
  signed coordinates, including the single unit correction, have
  absolute value below $300U$. Wrapped roots are at most $41x$.
  The close-pair comparison uses unsigned 128-bit products.
* At most one orientation of an unordered seed pair is close,
  since the product of the two cyclic ratios is $q>2$.
  Thus even $40\sum S(x)^3/2=211420832747533840$ is a conservative
  upper bound on the number of shifted comparisons. This and
  the other counters fit unsigned 64-bit integers. All masks
  use at most 40 bits.

## Reproduction

Both runs of the compiler used Clang 21.1.8 on 64-bit Linux.
The lower endpoint is exclusive. From this directory run

```sh
clang++ -O3 -march=native -Wall -Wextra -std=c++20 -pthread grid_scan.cpp -o grid_scan -lgmpxx -lgmp
./grid_scan 10000000000 3 0
./grid_scan 100000000000 5 10000000000
./grid_scan 400000000000 3 100000000000
./grid_scan 1000000000000 5 400000000000
python3 least_counts.py 1000000000000
```

The SHA-256 digests were

```text
8854ee84240135aa5f5cecb6dfa78a6b36487ff03d4b795c8714bd2dea24735c  grid_scan.cpp
0545df8ad8153359bdf99b855315d1de5473c1c80b07c70c7f2719adb8f93e2e  least_counts.py
```

Only the split-prime count is cumulative in this table.

| Upper root | Split primes | Roots in interval | Seeds | Close pairs | Shifted comparisons | GMP checks | Ordered grids |
| ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $10^{10}$ | 227524967 | 596402905 | 7396610923 | 55406263124 | 1877412841095 | 68857 | 0 |
| $10^{11}$ | 2059026114 | 5093419406 | 69781901592 | 650698770348 | 24002772547885 | 914026 | 0 |
| $4\cdot10^{11}$ | 7790494908 | 16477676452 | 239022249680 | 2534739895356 | 98574238078681 | 3789028 | 0 |
| $10^{12}$ | 18803945053 | 32334307853 | 486434682377 | 5604515075891 | 223565396673795 | 8753477 | 0 |
| Total | 18803945053 | 54501806616 | 802635444572 | 8845360004719 | 348019820141456 | 13525388 | 0 |

The [independent counter](least_counts.py) uses a prime-counting
sieve by quadratic character and recurses from the **least** prime.
The split-prime count, cumulative root count and cumulative seed
count agree at all four endpoints, using the
[earlier count](least-scan.md) at the first endpoint. The counter
also gives $\sum S(x)^3=10571041637376692$ for the full interval.
This checks coverage totals independently of the row sieve.
It does not independently check the rejection of each pair.
