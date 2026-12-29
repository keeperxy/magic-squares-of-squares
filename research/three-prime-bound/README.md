# An explicit upper bound with three center primes

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** This note combines the case reductions, the two
uniform estimates and an explicit hyperelliptic height theorem.
The final search has **not** been run. In particular we do not
know whether there is a solution.

**Theorem.** Suppose a magic square of nine distinct positive squares
has primitive integer roots and center $e^2$. If $e$ has exactly
three distinct prime divisors, then
$$
                 \boxed{\quad \log\log e < 2^{48}.\quad}        \tag{1}
$$
Both logarithms are natural. In particular there is an effective
finite search for this entire support size. The bound is far too
large for enumeration.

There are two cases left by our all-height exclusions. The width
bounds are componentwise after sorting and also apply to the sorted
exponents of the three primes.

| Gaussian rows | Minimum widths | Minimum $\Omega(e)$ |
| --- | --- | ---: |
| Two strictly intermediate, one full | $1,11,11$ | 23 |
| Three strictly intermediate | $7,10,10$ | 27 |

In both cases the three sign rows are mutually orthogonal and no
row has a zero. The conclusions in the table are necessary conditions.
Thus the two smaller exponents sum to at least 12 and the three
sum to at least 23. We do not assert that equality can occur.

Three restrictions of a different kind follow at every height.
[Both aligned Jacobians](../aligned-curve/blocks.md) must have
rational rank at least eight, and at least six distinct
[$j$-invariants](../direction-index/) occur among direction curves
of rank at least three. [Both T quotients](../slope-obstruction/three-groups.md)
need rank at least four. Together with [other quartet factors](../global-descent/intermediate-pairs.md)
the necessary rank of the slope Jacobian is at least 484.
None of these restrictions is needed for (1).

[The finiteness preprint](../independent-2026-audit/lavault-and-prime-support.md)
reports a result for **all** primitive squares, without an explicit
search bound. The proof here uses neither that result nor the
Bombieri–Lang or $abc$ conjectures. Its finite checks, the
interpolation argument and the height estimates all require review.

## 1. Why there are just two cases

For $p^a\parallel e$ the [Gaussian index row](../prime-support/block-balance.md#3-exact-local-valuation-spectrum)
has at least three indices of magnitude $a$. Call the row full,
balanced or strictly intermediate according as the remaining magnitude
is $a$, zero, or strictly between them. Divide by the gcd of the four
indices. The largest resulting magnitude is its width $k$ and divides
$a$. In a strictly intermediate row write $k-n$ for the exceptional
magnitude and $\alpha=k/n$ for the slope. A full or balanced row has
width one.

* The [rank bound](../prime-support/edge-norm.md) forces rank three.
  The [endpoint theorem](../endpoints/) therefore requires at least
  one strictly intermediate row. [One wide row](../one-wide-row/)
  is impossible.
* [The balanced case](../two-intermediate-balanced/) excludes a zero
  in the third row when the other two are strictly intermediate.
  This step uses the individual primes.
* If the third row is full, [the four sign pairs](../two-wide-full/)
  give the orthogonality assertion. After
  [excluding width four](../two-intermediate-full/), the
  [joint interval calculation](../two-intermediate-full/intervals.md)
  gives $\alpha>10$ on both other rows, so each has $k\ge11$.
* Otherwise [the repeated-direction argument](../repeated-directions/)
  gives orthogonal signs. [The three-row inequalities](../hadamard-intermediate/)
  followed by the [higher-order calculation](../hadamard-intermediate/bands.md)
  give $\alpha_{(1)}>6$ and $\alpha_{(2)}>9$ in increasing order.
  Since $k\ge\alpha$ on each row this gives the second line of
  the table.

In either surviving case the following arguments also apply to three
nonempty **groups** of primes, each carrying one normalized row up to
reversal. Take $P_i$ to be the product over group $i$ of each prime
raised to its row gcd. The $P_i$ are pairwise coprime and
$e=\prod_i P_i^{k_i}$. We give the bound $\log\log e<2^{51}$ for
these two grouped cases. We make no extension of the balanced-row
exclusion to composite groups here.

## 2. Two different uses of the slope

Put
$$
 s=\min_i(k_i/n_i),\qquad G=\sum_i n_i\log P_i ,
$$
using just the strictly intermediate rows. Let $H=\log e$.
For $s<2^{30}$ we can bound $H$ directly.

* With three intermediate groups use the
  [quantitative curve estimate](../hadamard-intermediate/quantitative.md#5-one-explicit-constant)
  $\log_2 e<2^{200}s^7<2^{410}$. The required lower bound $s>3$
  was checked in §1.
* With two use the [projected curve estimate](../two-intermediate-full/slopes.md)
  $\log_2 e<2^{3420}s^2<2^{3480}$.

In both cases $\log H<2500$, which suffices for (1).

For $s\ge2^{30}$ the key input is instead
$$
                          G<2^{31}.                           \tag{2}
$$
For [three intermediate groups](../hadamard-intermediate/uniform.md)
use the large-$s$ calculation at the end of the
[explicit estimate](../hadamard-intermediate/gap-bound.md).
It bounds $G/\log 2$ by $2^{31}$. With a
[full third group](../two-intermediate-full/uniform.md) use the
corresponding [large-$s$ estimate](../two-intermediate-full/gap-bound.md),
again converting from bits. The weaker bounds for the gap product
over the **entire** slope range are unnecessary here.

In brief, the small quantity on a logarithmic scale is the height
of a product of the Gaussian phases in which the full powers cancel.
The remaining coordinates lie on a genus-one curve over this
parameter. At the primes of each intermediate group the signed
indices specify which points of that curve the coordinates approach.
The [interpolation lemma](../hadamard-intermediate/interpolation.md)
constructs sections vanishing to high order there while retaining
enough freedom to get a nonzero value at the putative solution.
Comparing the required divisibility of this value with its size
bounds the parameter height. This step works even when all slopes
grow together.

## 3. From gaps to the entire center

We give a common explicit calculation for the last step. Work over
$K=\mathbf Q(i)$ and let $\mathcal S$ contain the complex place,
the prime over 2 and both primes over each rational prime dividing
an **intermediate** group base. Write $s_0=\#\mathcal S$ and
$Q_{\mathcal S}$ for the product of its finite prime norms.
With $r$ the number of these rational odd primes,
$$
            s_0=2+2r,\qquad \log Q_{\mathcal S}\le\log 2+2G.
$$

In both cases there are $\mathcal S$-integers $v,y$ satisfying
$F(v)=y^2$. The polynomial has degree four and no repeated root.
Here is the size information needed to use an explicit theorem.

* For [three intermediate groups](../hadamard-intermediate/uniform.md#2-a-curve-with-twelve-marked-points)
  take the parameter $m$, the pair product $v$ and determinant $b$
  there. Multiplying the equation by $4m^2v^2$ gives
  $$
     F(v)=(4m^2+1)v^4+6m^2 v^2+m^2(4+m^2),\qquad y=2mvb.
  $$
  We have $h(m)=G$ in the absolute logarithmic height. The leading
  and constant coefficients are nonzero and the discriminant in
  $v^2$ is $-16m^2(m^2+1)^2\ne0$, since $|m|=1$ and $m$ has a pole.
  The valuations of $v$ over group zero have absolute values at least
  $2u k_0$ at $p^u\parallel P_0$, contributing at least
  $k_0\log P_0$ to $h(v)$. The [block comparisons](../three-near-full/README.md#4-explicit-block-bounds)
  give $H<14 k_0\log P_0\le14h(v)$.
* For [two intermediate groups](../two-intermediate-full/uniform.md#5-from-bounded-gaps-to-a-finite-search)
  take the parameter called $s$ there, denoted by $m$ here.
  Its height is again $G$ by the disjoint Gaussian supports.
  The quartics there have $y=mvW$ and nonzero discriminant.
  All primes of the full group have disappeared. For either chosen
  intermediate group $j$ the pair product has absolute order
  $4u k_j$ over $p^u\parallel P_j$ and hence
  $2k_j\log P_j\le h(v)$. Use the quartic once for each choice of
  $j$. For any common upper bound $B\ge1$ on these two heights,
  the [full-group estimate](../two-intermediate-full/height.md#7-recovering-the-center)
  gives $H\le2B+\frac12\log 3$.

All coefficients of the three types of quartic are integral
polynomials in $m$ of degree at most four and sum of absolute
coefficients at most 36. Thus the joint logarithmic height
$\widehat h$ of 1 and the coefficients is at most $4G+\log36$.
At every finite place use the fourth power of $\max(1,|m|)$,
and at infinity include the factor 36, with the usual place weights.

By [Bérczes, Evertse and Győry, Theorem 2.2, equation (2.6)](https://arxiv.org/pdf/1301.7168#page=4)
with $n=4$, $d=2$, $|D_K|=4$ and right-hand coefficient 1,
a common upper bound $B$ for the heights $h(v)$ is given by
$$
 \log B =
 212\cdot4^4 s_0\log(16s_0) + 8\cdot4^3\log4
 +20\cdot4^3(\log2+2G)+100\cdot4^4(4G+\log36).              \tag{3}
$$
Consequently $H\le14B$. For three primes we have $s_0\le8$,
so $\log H< 2300000+105000G <2^{48}$ by (2).

For composite groups $r\ge2$, $r\log5\le G$ and
$r\log r-r\le\log(r!)\le G$. Thus
$$
 s_0\log(16s_0)\le3r\log(48r)
 \le 3G+3r(1+\log48)<13G .
$$
Substitution in (3) gives $\log H<2^{20}G<2^{51}$, as claimed.

The bound applies to each ordered primitive solution. Once $e$ is
bounded, each root is less than $\sqrt2 e$ by its opposite pair.
This completes the effective reduction. A proof of nonexistence
would still need to exclude all admissible points within the bound.

## 4. Verifying the reduction

Start with the [rank bound](../prime-support/edge-norm.md),
[endpoint proof](../endpoints/) and [one-wide-row reduction](../one-wide-row/).
The last two have their own computation guides. The following
commands cover the subsequent case reductions, including the
earlier inputs on the two slopes and on three slopes. Run them
from the repository root in an environment with NumPy and
python-flint. The recorded computations used Python 3.14.4,
NumPy 2.3.5 and python-flint 0.9.0. Keep assertions enabled.

~~~sh
python3 -B research/two-intermediate-balanced/verify.py
python3 -B research/two-wide-full/verify.py
python3 -B research/two-wide-full/ranges.py
python3 -B research/two-intermediate-full/verify.py
python3 -B research/two-intermediate-full/corners.py
python3 -B research/two-intermediate-full/intervals.py
python3 -B research/repeated-directions/verify.py
python3 -B research/three-near-full/verify.py
python3 -B research/hadamard-intermediate/check.py
python3 -B research/hadamard-intermediate/through_five.py
python3 -B research/hadamard-intermediate/bands.py
~~~

For the balanced row expect 8,000 signed branches, each empty or
isolating only the origin. With a full row, the first strict bound uses
192 cases. The interval calculation verifies 192 expressions over 24
representatives and four bands, with 1,612,560 final congruence
checks for small gap products. In the remaining case the sign proof
checks 853 certificates. The three slope calculations check 1,324,
372 and 660 regions respectively. The last includes 31,363
determinant checks. Some verifiers construct short vectors
at run time, so witness counts can depend on the library version.

The programs check the finite parts. To audit the uniform step,
check [independence of prescribed jets](../hadamard-intermediate/interpolation.md)
first, then the local orders, sizes of coefficients and product
formula in the two applications in §2. Finally compare (3) with
the height theorem, using absolute logarithmic heights throughout
§3. No computation of points up to (1) is part of these checks.
