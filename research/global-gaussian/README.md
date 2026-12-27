# Signed boundary methods for square grids

**AI-generated research, 2026-12-27.** These are unrefereed working
proofs. They do not prove nonexistence for the general problem.

Write $e^2$ for the center of a primitive magic square of nine
distinct positive squares. For $p^k\parallel e$ a **full** prime
divides none of the other eight roots. A **balanced** prime divides
both roots of one opposite pair to order at least $k$. These two
cases give normalized Gaussian rows with entries in $\{0,\pm1\}$,
called endpoint rows. A full direction means a sign row up to
simultaneous negation. An intermediate row has one coordinate
strictly between $-1$ and $1$, different from zero. See
[the normalization](one-full.md#1-normalization).

The starting points are [Long's comparison of full sign
directions](https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/balanced-directions.md)
and [signed Gaussian sections](https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/gaussian-section.md).
Here the exact exclusions retain individual leading signs and,
in the two-edge cases, a specified local branch on a rational
half-angle cover. Simultaneous real bounds and lifting at two
then exclude all integer levels of the chosen functions.

## Consequence for four prime divisors

**Theorem.** Suppose the primitive center root has four distinct
prime divisors, the Gaussian rank is four and all rows are endpoint
rows. Then at least **three** of the primes are full and their
directions are distinct. If the remaining prime is balanced,
the three full directions all have the same parity.

Indeed the four rows are linearly independent. The first four
exclusions below rule out zero, one and two full rows. For three
full rows use [the split-parity calculation](three-full.md) and
[the half-angle proof for the last four edge patterns](../split-edge/).
Combined with [the separate proposed endpoint rank theorem](../endpoints/README.md)
this also applies without an independent rank hypothesis, including
to every squarefree center root with four prime factors.

## Exclusions without a height cutoff

* [Four balanced primes](midpoint.md) are impossible if they account
  for the whole center. The proof also covers fewer such primes,
  independently of rank. It retains eight small integer quotients
  in the last case and checks lift uniqueness at seven.
* [The grouped theorem](orbit-support.md) needs at least five
  distinct marked midpoint orbits if every prime is balanced.
  This allows arbitrarily many prime powers per orbit. For exceptions
  of one kind it uses an explicit elliptic descent. The
  [five-prime calculation](five.md) then requires at least six
  prime divisors when all omissions are of one kind. In fact
  [six distinct labels](five-support.md) are needed even with
  arbitrarily many primes per label and only one relative leading
  sign recorded in each label.
* In Gaussian rank four, [three balanced primes and just one full
  direction](one-full.md) are impossible. Full directions everywhere
  in these notes may carry arbitrary products of prime powers.
* In rank four, [two balanced primes and two full directions](two-full.md)
  are impossible. The first calculation leaves ten matrices. The
  [half-angle calculation](two-edges.md) and [its extension](hard-edges.md)
  exclude all five two-edge cases. The [mixed calculation](mixed.md)
  excludes the other five.
* [The grouping rule](coherent.md) explains the extra sign data
  sufficient to allow several primes per exceptional direction
  in the last two results.
* For [three full directions of both parities](three-full.md)
  and one balanced prime, the first calculation leaves four explicit
  edge patterns. [The degree obstruction](low-degree.md) shows
  that nonconstant signed-root sections require degree at least 24
  in each. The [half-angle proof](../split-edge/) excludes all
  four using an additional square root. The [one-parity case](../one-balanced/)
  still allows a balanced prime.

The finite parts of these proofs have exact, standalone arithmetic
drivers in this directory. The notes specify the commands, degree
bounds and branch counts. The lattice reductions select candidates.
The checks use integer identities and exhaustive lifting. No conclusion
depends on a floating-point estimate or a conjectural height bound.
The calculation environment was Python 3.14.4 with python-flint
0.9.0 and NumPy 2.3.5. Run the drivers separately as indicated
in the linked proofs. The degree-24 integer coefficient vectors
are supplied in [the coefficient file](degree24.txt).

## General rank and intermediate indices

* [The boundary obstruction](runge.md) characterizes when ordinary
  full sign directions can support a bounded integral function
  in the phase ring, including on finite toric covers.
* [Signed components](signed-boundary.md) give low-degree equations
  on the signed-root surface when the omitted boundary has positive
  square. The explicit degree table concerns existence of equations.
* [The interior inequality](interior.md) sums the contribution of
  successive boundary blowups. It strengthens the quadratic height
  bound for arbitrary interior exponents.
* [Half-angle lifts](half-angle.md) refine the contribution of
  marked exceptional orbits under square-gcd hypotheses.
* [Torsion on covers](torsion.md) gives extra terms depending on
  congruence kernels of the Gaussian exponent matrix, also when
  its rational rank is four.

The height inequalities allow a proper exceptional polynomial and
a bounded-height set. Neither set has been determined. They play
no role in the exact endpoint exclusions.
