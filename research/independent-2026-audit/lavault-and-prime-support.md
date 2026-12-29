# What finiteness changes for the prime-support search

**Source comparison, 2026-12-27, updated 2026-12-29.** The existence question remains open.
Antoine Lavault reports a global finiteness theorem. Christopher D. Long's
work on the 16 matrices that pass our filters suggested a way to prove
nonexistence in specific cases. We now have a separate finite proof
for all 134 matrices, a lower bound for rank three, and exclusions
with one exponent unrestricted.

## Where the project is mentioned

In [Lavault's preprint][paper], bibliography entry [9] on
[page 25][citation] names U. Schwarz for the squarefree three-prime
exclusion. The entry cites Drew Carlson's software release 0.9.3.
[Section 8 of Carlson's note][carlson-note] identifies our
[three-block argument](../prime-support/three-block-squarefree.md) at
revision `d35c18fd`, compares the two classifications and describes a
second route to the same squarefree result. Carlson separates the three
Lean divisibility lemmas from the rest of that argument.

Lavault uses [Carlson's geometric work][carlson-paper] on curves of low
genus. Our prime-support exclusions are background. The citation gives
no Lean verification of our classification or proofs.

## Two different questions

| Result | Scope | What it leaves open |
| --- | --- | --- |
| [Lavault, Theorem 1][paper] | Finitely many magic squares of nine distinct rational squares up to common rational-square scaling | Existence, their number and any search cutoff |
| [Explicit height bound](../global-height/) | For all primitive solutions the logarithm of the largest root is below $A(5,8886)$ | A feasible upper limit and the existence question |
| [Our prime-support argument](../prime-support/README.md) | Excludes center roots with exactly two prime divisors and the balanced/extreme three-block case, including squarefree `p q r` | Intermediate indices and larger supports |
| [Our weighted filter](../prime-support/three-block-p2qr.md) and [scans](../coupled-p2qr-scan/README.md) | 16 of 134 classes pass the filter for `p^2 q r`. The complete prime box through 20,000 contains no solution | The filter and scans alone do not decide existence above their bounds |
| [Long, Theorems 1 and 2][long] | Proposed exclusion of all 16 at every height, also for matching rows on disjoint groups of split primes | Independent review of his computation and other row patterns |
| [Our Laurent proof](../laurent-certificates/) | All 134 classes of normalized widths `(2,1,1)` at every height, allowing groups of primes | Other intermediate patterns |
| [Width-six proof](../width-six/) | Normalized widths `(3,2,1)` and `(2,2,2)` for three disjoint prime groups | Other three-row widths and general larger supports |
| [Rank-three proof](../rank-three/) | At least nine prime factors with multiplicity in rank three. [All endpoint rows](../endpoints/) force rank four | Larger widths and rank four |
| [One wide row](../one-wide-row/) | Excludes `p^k q r` for every `k`. Rank three requires two distinct normalized directions with intermediate entries | Two or more such directions |
| [Variable widths](../variable-width/) | For three distinct prime divisors the two smallest exponents sum to at least five. The proof covers intervals of exponent ratios | General pairs of unrestricted exponents |
| [Two wide rows and a full row](../two-wide-full/) | Both intermediate magnitudes are at least three quarters of the corresponding width | Simultaneously approaching the two full rows |
| [Three-prime bound](../three-prime-bound/) | Effective finiteness for exactly three prime divisors. The exponent lists start at `(1,11,11)` or `(7,10,10)`, depending on the rows | Whether any such primitive solution exists |
| [Up to five primes in rank three](../four-prime-curves/) | Effective finiteness for rank three with arbitrary exponents on at most five center primes | Rank four and larger supports |
| [Six primes in rank three](../four-prime-curves/six.md) | Effective bounds on fixed curves and a search with $\exp(O((\log X)^{1-\epsilon}))$ candidates up to center root $X$ for some effective $\epsilon>0$ | A uniform bound across two families of varying relations |
| [Signed boundary](../global-gaussian/) and [half-angle calculation](../split-edge/) | Among four primes of a squarefree center root at least three are full. If exactly three are full their sign products agree | Three or four full primes |
| [One-parity](../axial-integers/) and [mixed integer obstructions](../axial-mixed/remaining/) | With exactly four primes, all full, both products of opposite outer gcds are nonsquares. If the four sign products agree, [each whole prime power exceeds ten million](../axial-integers/#corollary-for-four-prime-divisors) | Larger powers, other row patterns |
| [Least-root search](../progression-descent/least-scan.md) | Every entry must exceed $10^{20}$, with no separate cutoff on the center | Larger least entries |
| [Three corner exceptions](../intermediate-roots/) | For three center primes each dividing a corner pair, the three exceptional indices must all be nonzero | Mixed positions and three nonzero exceptions |
| [Square relation](../phase-square/) and [proportional columns](../proportional-columns/) | Two Gaussian index columns cannot be in absolute ratio two. Any proportional pair needs at least four distinct primes | Larger ratios on larger supports and independent columns |

### The same normalization

In [our centered grid](../prime-support/block-balance.md) the center is
$e^2$ and the top corners are $e^2+x,e^2+y$. In Lavault's equation (1)
take $E=e^2$, $X=-x$, $Y=-y$. Dividing all entries by $e^2$ gives his
center-one grid. His root coordinates satisfy $u^2=1-x/e^2$ and
$v^2=1-y/e^2$.

Conversely, no entry of a distinct rational solution can vanish
([Lemma 3][lucas]). Clear the denominators of the nine positive roots
and divide by their gcd. This yields a unique primitive integer root
tuple for that ordered grid, since proportional primitive positive
integer tuples coincide. Thus qualitative finiteness applies to every
prime support, including all 16 classes. It does not imply finiteness
of the isolated three-offset relations `111` or `211`.

### From qualitative finiteness to a height bound

[Lavault's Theorem 2][conditional] takes two hypotheses, qualitative
Bombieri–Lang and a height bound for plane curves. The first puts the
relevant points on finitely many curves. Carlson's differentials and a
modular elimination give genus at least two on the relevant components.
The second bounds points on each specified curve. [Proposition 5][prop5]
does not supply the covering polynomial, so the curve bound yields no
number to put into a scanner.

[Sections 8–9][lean] report how Theorem 1 discharges both hypotheses
using the unrefereed `abc-lean` revision `6b1a33c1a329`. The separate
[Lean project][formal] reports only the three standard axioms for both
theorems.

Our [height argument](../global-height/) goes inside the same arithmetic
library to use [its dimension induction](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/GeneralType/BigPairs/DimensionInduction.lean#L343).
On a surface, ratios of regular two-forms recover two corner coordinates.
On a curve the genus calculation gives a moving canonical system. These
are exactly the two cases needed to force a drop in dimension when the
height is large. The resulting bound is independent of the center primes.
It is too large to run a search, even if the candidates cost one operation
each. Our [Lean replay](../global-height/verification.md#completed-replay)
checked both final height theorems, including the two inputs about
Carlson's family. These statements require no assumptions about
the prime divisors of the center.

### A smaller geometric argument for our matrices

There is a useful way to apply the geometry without the global
Bombieri–Lang step. Specialize [Long's Gaussian relation][relations] to
one of our matrices $J$. Its four columns have a nonzero integer relation
$Jh=0$. The normalized column monomials $W_j$ in
[the coupled system](../coupled-p2qr-scan/rigidity.md) therefore satisfy
$\prod_j W_j^{h_j}=1$.

Fix signs and edge order. The imaginary parts $D_j$ of these monomials
are the signed forms $a,b,a+b,a-b$ in normalized corner offsets, up to
those choices. Each $W_j$ solves $T^2-2iD_jT-1=0$. Taking the product
of $\prod_j T_j^{h_j}-1$ over the 16 choices of roots gives a polynomial
in $a,b$ over $\mathbb Q(i)$. Indeed $T_j^{-1}=T_j-2iD_j$, and the
product is symmetric in the two roots of each quadratic separately.

This polynomial is nonzero. The eight distinct linear factors of the four
$1-D_j^2$ make the four square classes independent in $\mathbb C(a,b)$.
If one product relation held identically, flipping just one root with
$h_j\ne0$ would replace $T_j$ by $-1/T_j$ and force $T_j^{2h_j}$ to be
constant. Its imaginary-part equation precludes this. Thus a fixed matrix
already puts the squares over a proper plane curve. The lift to the
center-one surface is finite because each cell has at most two roots.

Taking [Carlson's curve theorem][carlson-paper] and Faltings as inputs
now gives finiteness for primitive solutions on each of these curves. This
argument applies to all 16 matrices, including the six for which the
[earlier genus calculation](../coupled-p2qr-scan/coupled-curves.md)
stopped before that calculation was withdrawn. It gives neither the
genera of our projected slope curves nor a list of rational points
on them.

## Which 16 cases Long treats

[Long's audit][audit] reproduces the reduction at our revision
`d35c18fd` using weaker inequalities. We compared the non-excluded rows
of [class_table.h](../coupled-p2qr-scan/class_table.h), in file order,
with [his Section 1][long]. All 16 labels in that order decode to the
same matrices. For each matrix we computed the signed maximal minors
$h_j=(-1)^j\det J_{\widehat j}$, deleting column $j$ starting at zero.
After dividing by their gcd, the four absolute values agree in column
order in all 16 cases.

The three letters describe the rows for $p,q,r$ in order. C and E
place the exceptional index at a corner or an edge respectively. F
means that all four indices are extreme.

| Long's zero-based indices | Local row roles | Proposed route |
| --- | --- | --- |
| 0, 8 | CFF, EFF | Laurent certificates and an alternative argument for mixed pairs |
| 2, 4 | ECE | [Direct derivation here](../coupled-p2qr-scan/two-ece-classes.md) for all eight signs per matrix |
| 3, 5 | ECE | Laurent certificates |
| 6, 7, 13, 14 | EFE | Laurent certificates |
| 11, 12 | EFC | Laurent certificates |
| 1, 9, 10, 15 | CFF, EEE, EEE, EFF | [Separate descent and unit-circle arguments](../coupled-p2qr-scan/four-angular-classes.md) |

The key extra information is that the three Gaussian phases have disjoint
prime supports. Long rewrites a Laurent polynomial using the two coupled
equations to remove possible poles one prime at a time. Once its value is
a Gaussian integer, size and congruences leave a short list. For indices
2 and 4 we matched the first polynomial for each sign choice against the
[certificate data][certificates] and derived the contradiction directly.
We used the same matrices in the [four angular cases](../coupled-p2qr-scan/four-angular-classes.md).
The full external algebraic computation has not been replayed here.

## What we could build on

The most useful part of Long's approach for this repository was the
integrality argument. Our [new calculation](../laurent-certificates/proof.md)
forms an integer combination of real or imaginary parts of monomials.
For each prime group the checker subtracts Laurent multiples of the
coupled equations, allowing powers of two in denominators. A short
expansion at 2 then forces a nonzero value larger in absolute value
than the triangle inequality allows. Other signs admit a direct
cancellation. This treats the 134 classes, including all 16 survivors,
without the later stages of the monomial filter.

Two issues in the earlier arithmetic were addressed separately.
[Long's audit][audit] pointed out that after (17) in
[block balance](../prime-support/block-balance.md) the inequality
$2h+4|j|>2h$ requires $j\ne0$. At a balanced exception (17) gives
divisibility only. Keeping the full offset valuation repairs the
argument. [The three-block note](../prime-support/three-block-squarefree.md#12-rigidity-of-the-four-remaining-two-f-classes)
also checks both orders of the two all-extreme blocks whenever
interchanging them changes the physical class.

Long [proposes a lower bound of six][widths] on the sum of the normalized
row widths in rank three. Here each width is the row maximum in absolute
value divided by the row gcd. The [width-six calculation](../width-six/)
addresses both three-prime cases left at equality in his note.
The [rank-three argument](../rank-three/) also addresses the four-
and five-prime lists at equality, then covers total widths seven and eight.
It gives a proposed lower bound of **nine** without using Long's
bound as an input. In particular a center root with just three prime
divisors must have at least nine prime factors with multiplicity.

A second argument [allows a width to grow without bound](../one-wide-row/).
It starts with the same 134 patterns and reduces them uniformly in
the two nonzero magnitudes of that row. The four remaining patterns
admit Long's interval bound. Simultaneous approximations and the
[exponent calculation](../one-wide-row/exponents.md) rule them out.
This result reaches centers such as `p^100 q r`. It makes no use of
the finiteness assumption and gives an explicit exclusion at all
heights for the family it treats.

The [variable-width proof](../variable-width/) also reaches families
with two or three intermediate entries in different rows. It treats
one width as a parameter, checks pole cancellation on open intervals
of exponent ratios and uses separate calculations at common endpoints.
[Interpolation at 2](../variable-width/interpolation.md) makes some
large expressions usable by proving divisibility by a power of two
greater than their magnitude. The argument rules out even a single
isolated example with `e = p^k q^2 r`, `p^k q^2 r^2` or `p^k q^3 r`
for arbitrary `k`.

The [endpoint proof](../endpoints/) treats all numbers of prime
divisors when each width is one. In checking Long's separate
[character argument][characters] we found a missing factor in the
doubled-corner substitution. The
[replacement descent](../endpoints/descent.md) uses the elliptic
curve $Y^2=X^3-4X^2+16$. This correction concerns a proof in the
external research notes. It has no bearing on the Lean finiteness
theorem or Carlson's comparison.

### An effective bound for three distinct primes

The next two cases in the original comparison, $(k,4,1)$ and
$(k,3,2)$, are now covered. For exactly three distinct primes
the [balanced calculation](../two-intermediate-balanced/) first
excludes a zero index. The [two-wide-row proof](../two-wide-full/)
and the [three-intermediate sign proof](../repeated-directions/)
force three orthogonal sign rows. With one full row the
[joint interval bound](../two-intermediate-full/intervals.md)
excludes $(k,j,1)$ for every $j\le10$.
With three intermediate rows the
[higher-order bounds](../hadamard-intermediate/bands.md) require
widths at least $(7,10,10)$ after sorting. In particular across
the two cases the two smaller exponents sum to at least twelve.
The lower bound of 23 on total multiplicity
uses the **three-prime** assumption. The bound of nine above
applies more generally in rank three.

The [new height argument](../three-prime-bound/) differs from
applying Faltings separately to each fixed matrix. It bounds the
center even while the matrix varies. If an intermediate magnitude
stays away from the full width in relative terms, the old and new
height comparisons bound the center directly. If all the ratios
tend to one, a product of the phases has a small height relative to
the center. Its poles depend only on the gaps between indices
and full widths. [Interpolation](../hadamard-intermediate/interpolation.md)
bounds the height of this product absolutely. A quartic equation
then bounds the remaining heights by an explicit theorem of
[Bérczes, Evertse and Győry](https://arxiv.org/pdf/1301.7168#page=4).

This route yields $\log\log e<2^{48}$ with natural logarithms for
three primes, independently of Lavault's theorem. The bound does
not decide whether a solution exists. For larger supports, a
single sign direction can occur with different exceptional slots.
The proof that controls the gaps for three rows does not justify
combining those local conditions into one.

### Computing the curves in rank three

The [five-prime argument](../four-prime-curves/) supplies its own
finite list of equations. It uses the linear relation between the
Gaussian index columns to predict the relative sizes of the prime
powers at the boundary of the surface. The prediction also records
signs of ratios of square roots. When it requires six different
primes, any example with at most five must lie on one of the
exceptional curves that enter the height estimates.

On a fixed curve, a rational function with a single pole at a
chosen point at infinity forces a large solution to approach that
point at some finite place. Different orders or incompatible
relative signs can require different rational primes. The
[fixed-curve case split](../four-prime-curves/README.md#4-the-fixed-curve-cases)
gives an effective bound for up to five primes in rank three.
For example, [reduction at 2](../four-prime-curves/dyadic.md)
can force two different signs at a single boundary direction.
The argument is independent of Lavault's theorem. Its rank
assumption excludes squarefree center roots, which would have
rank four.

For [six primes in rank three](../four-prime-curves/six.md),
every fixed curve can still be handled effectively. Two families
of varying relations survive the height estimates. In both of
them the prime powers have to fall into two pairs and two
singletons, with one Gaussian row up to scaling in each group.
The [outer progressions](../four-prime-curves/progressions.md)
force at least one singleton to be nonfull. The
[width proof](../four-prime-curves/arithmetic-widths.md) shows that the
exponents of all nonfull primes must grow. For any prescribed
$\epsilon>0$ the product of those primes is then at most $e^\epsilon$
above an effective bound. A [quantitative estimate](../four-prime-curves/moving-geometry.md)
controls the relative gaps of both singletons by a negative
power of $\log e$. It allows a [search](../four-prime-curves/moving-geometry-search.md)
that enumerates just two groups and recovers the other two by
elimination. The size of the center across the whole family
remains open.

### A second use of the geometry

One might try to contradict finiteness by producing infinitely many
squares from any single example. Fixing the ratio of the two steps
already restricts the normalized scale to a curve of genus 321.
By Faltings, this family has only finitely many rational points.
Our [analysis of transformations](../global-descent/README.md#does-one-square-force-infinitely-many-primitive-squares)
also limits several ways of changing the ratio using elliptic curves.
We have no general construction of infinitely many squares from one.

Instead the genus-321 curve gives a necessary condition on a single
square. The [fixed-slope Jacobian argument](../global-descent/)
raises [Long's bound of 312][slope-jacobian] to
[**384**](../global-descent/all-heights.md) on the Mordell–Weil
rank. The sign decomposition separates the contributions from 219
factors. Thus a rank upper bound of 383 for the whole Jacobian
excludes a slope at every height. With exactly three distinct
prime divisors of the center root the [necessary rank is at least
484](../global-descent/intermediate-pairs.md). For any slope that actually
works, classical Chabauty's requirement of rank below genus fails on
the full curve. This calculation uses the ratio of the two square-grid
steps. The next section uses different parameters.

[slope-jacobian]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/slope-jacobian.md

### Why the slope computations need a separate check

Two errors in the slope equations at `de45dd8` invalidated the old
point and genus tables. The [corrected calculation](../coupled-p2qr-scan/coupled-curves.md)
replaces all five ledgers and withdraws the ten-class finiteness claim.
Its first-slope search now covers all 557 signed slopes of height at most
30 with the other two rational slopes unrestricted.

* [slope_search.py](../coupled-p2qr-scan/slope_search.py) and the rational
  residual function in [torus_curve.py](../coupled-p2qr-scan/torus_curve.py)
  used $(1+it)/(1+t^2)$ where the intended phase is
  $(1+it)^2/(1+t^2)$. At $t=1$ the former is $(1+i)/2$ and the latter is $i$.
* In the symbolic `pattern_equations` each imaginary numerator has its
  own denominator $\prod_s(1+t_s^2)^{2|j_{s,c}|}$. Adding the numerators
  directly can lose solutions. For `I2:0000/0101/*001` at slopes
  $(1,0,1/2)$ the true imaginary parts are $(0,-24,24,24)/25$.
  With signs $(1,1,-1,1)$ and no swap both residuals vanish. The old code
  combined $(0,-24,6,24)$ instead, giving first residual $18$. This
  degenerate example checks the equations only.

These issues concern the slope-based calculations. The comparison above
uses the integer index matrices and the [Gaussian identities](../coupled-p2qr-scan/rigidity.md)
directly.

[paper]: https://hexagonmath.org/pdf/2612.08411v1
[citation]: https://hexagonmath.org/pdf/2612.08411v1#page=25
[conditional]: https://hexagonmath.org/pdf/2612.08411v1#page=3
[lucas]: https://hexagonmath.org/pdf/2612.08411v1#page=4
[prop5]: https://hexagonmath.org/pdf/2612.08411v1#page=5
[lean]: https://hexagonmath.org/pdf/2612.08411v1#page=11
[formal]: https://github.com/ALavault/mss-finiteness-lean/tree/5096afc1b46c1eb26b5489617e1581ce94b22da0
[carlson-paper]: https://aixiv.online/abs/2612.02329v2
[carlson-note]: https://github.com/drew2apps/magic-square-of-squares-lean/blob/b24197c9a763fe8be6679394ca737483718877f7/experiments/centre_primes/nine_three_primes_squarefree/THREE_PRIMES_SQUAREFREE.md#8-agreement-with-schwarzs-proof-and-what-is-his
[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md
[audit]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/audits/schwarz-p2qr.md
[relations]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-equations.md
[certificates]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/code/intermediate_certificates.json
[characters]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#L101-L108
[widths]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-five-factors.md
