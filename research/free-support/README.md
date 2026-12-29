# Boundary heights without a Gaussian rank assumption

**2026-12-29. Proposed AI-generated arguments, unrefereed.**
The existence question remains open. None of the arguments
forces Gaussian rank at most three. No numerical grid search
or height cutoff is claimed.

## Setup

Consider primitive magic squares of nine distinct positive squares
with center $e^2$. Rearrange the entries in coefficient order
$e^2(1+ia+jb)$ for $i,j=-1,0,1$. Use $c=a+b,d=a-b$.
The four **outer gcds** are the gcds of the three integer roots
on the lines $i=\pm1,j=\pm1$, one line at a time. An axis has
a square product when the gcds on the two opposite lines
have square product, equivalently both are squares by their
coprimality. The **central pair gcds** use the two integer roots
at opposite offsets, one pair for each of $a,b,c,d$.

The [normalization](vertex-norms.md#1-statement) gives four unit
phases $Z_j$ in $\mathbf Q(\mathrm i)$. At $p^k\parallel e$
at least three of their four Gaussian orders have magnitude
$k$. A full prime has all four magnitudes equal to $k$. A full
direction records their signs up to overall reversal, and its
parity is the product of those signs. For a nonfull prime the
normalized row lies between the two full directions obtained
by completing the exceptional slot with either sign.

## Effective results

**Four full center primes.** If the center root has at most
four distinct prime divisors, all full, **neither axis has a
square product**. Indeed the [rank restriction](../endpoints/)
forces four independent directions, and [Long's parity obstruction][Long]
leaves two possibilities for the four sign products. Each direction
has just one prime, so each local sign is constant within that block.

* In the four-to-zero split, apply the [integer obstruction](../axial-integers/)
  at both matching directions.
* In the three-to-one split, at least one of the three majority
  directions is matching. The [first mixed certificate](../axial-mixed/)
  and [the other five cases](../axial-mixed/remaining/) together give
  the contradiction using just one matching majority sign.

The same arguments apply with any number of primes per block when
the indicated signs agree within their blocks. The
[three-to-one extension](../axial-mixed/intermediate.md) also
excludes intermediate rows between the minority and any majority
direction, with one sign prescribed at all primes incident to a
matching majority direction. The arguments below for effective
finiteness also control departures from those directions.

**Arbitrary support.** The [weighted theorem](weighted.md)
gives an effective lower bound $(\log e)/30000-C$ on weight
outside specified lifts of four directions. It allows any
number of primes and all intermediate indices. It requires a
square axial product and specifies which signs must be selected
in each parity pattern. In particular it gives effective
finiteness even for arbitrary mixtures of positions on the
three intervals joining one minority direction to three
majority directions with one prescribed matching majority sign.

For at most four distinct primes and all four outer gcds square,
the product of the central pair gcds is at least an effectively
computable positive constant times $e^{1/15000}$.
With one square axial product the same holds unless the nearest
directions occupy one of [two specified patterns](weighted.md#1-statement).
Both exceptions require four distinct primes and nearest
directions spanning at most three dimensions.

### Proof and certificate index

1. The [axial cover](axial-boundary.md) separates two signs even
   at a full row. Surface Riemann–Roch
   gives a computable proper equation for the chosen lifts.
2. [Four directions of one parity](mod-three.md) treats the
   fixed curves by specialization at three. The two matching
   blocks must each have a common sign. Three bounded functions
   separate the affine grid residues locally. The
   [coefficients](coefficients.txt) and [Python checker](verify.py)
   certify the pole and derivative calculations, including the
   additional derivatives in the weighted theorem.
3. [Three directions and one of the opposite parity](three-to-one.md)
   needs a common sign in just one matching majority block.
   The special curves can survive on degenerate offset lines,
   but this forces minority degree one half of the total,
   whereas the generic curve allows at most one quarter.
   The [data](three.txt) and [FLINT checker](three.cpp) verify
   the seven cases over $\mathbf F_3$.
4. [The weighted extension](weighted.md) compares heights on
   the surface and on each fixed curve, including contacts
   inside the intervals. It uses [Long's endpoint obstruction][Long]
   for the two-to-two case. The four-to-zero and three-to-one
   proofs do not need that obstruction.

These arguments make no use of global finiteness, an effective
form of Faltings, or a classification of low-genus curves.

## Other reductions and their limits

The next two reductions give **computable proper curves and
points**. Passing to finiteness of primitive grids on those
curves uses [Carlson's low-genus theorem][Carlson] and Faltings.
That last step is ineffective. The proofs also use the unrefereed
repository arguments linked in the individual notes.

* [Interpolation with one prime per label](singleton-interpolation.md)
  covers at most four distinct primes with one square axial
  product, or at most six with both products square. This
  allows arbitrary prime powers and intermediate indices.
  It completes the limiting patterns in the [one-axis](one-axis.md)
  and [two-axis](intermediate.md) graph estimates.
* [Eight ramified quadratic covers](ramified.md) need no outer
  gcd assumption. Outside a computable proper closed set the
  relation spaces of six forms at a time satisfy a weighted
  support inequality. With at most five center primes the
  eight signed forms must span dimension at least six modulo
  signs and rational squares, and none can be a square up to
  sign, apart from the stated exceptional set.

## Additional results

* [One-block recovery for seven roots](../hadamard/axial-recovery.md)
  uses just the slots $a,c,d$. Assume these are full, the product
  of the two outer gcds at $1\pm a$ is square and the signs agree
  within each matching block after dropping slot $b$. Either
  nonmatching block determines a finite list for all the others.
  If that block is a prime power, at most four trials suffice.
* [The exact label count](full-labels.md) and [matrix criterion](criterion.md)
  characterize strict vanishing at a set of full directions on
  finite étale covers of the smooth affine surface with a
  rational lift over $\mathbf Q(\mathrm i)$. Optimality uses
  the cited fundamental group computation. The positive
  constructions require only the explicit covers.
* [Four norms at every vertex](vertex-norms.md) give necessary
  conditions from quadratic characters for all supports.
* [The exceptional triple at 17](vertex-17.md) recovers the single
  exception in [Christian's rank argument](../hadamard/vertex-ranks.md)
  by comparing four embeddings at 41. The [two descents at denominator
  five](../vertex-five/) show that this triple cannot occur in a grid.
* [Denominator 17](../vertex-seventeen/) is excluded by a separate
  argument over $\mathbf Q(\sqrt{2405})$. The two primes 7 and 23
  in its common divisor must occur on the same axis. This leaves
  just two twists in a single quartic test.
* [Matching the two quartics](../prime-vertices/) excludes another
  19 prime denominators. In 16 cases a dyadic class over a real
  quadratic field suffices. At [13, 61 and 1409](../prime-vertices/adjacent.md)
  we use two isogenies over a cyclic quartic. In all 19 cases only
  two projective pairs of Pythagorean legs survive the simultaneous
  norm equations with the even leg second. Neither comes from a grid.
* The composite denominator 25 is also excluded by Christian's
  [aligned](../hadamard/twenty-five.md) and
  [mixed](../hadamard/mixed-twenty-five.md) arguments.
* [An effective bound from one fixed vertex](effective.md)
  controls the center by the denominator of a phase product
  and the weight of disagreement of certain local signs.
* [Geometry of the fixed product curve](fixed-vertex.md)
  gives genus 73, gonality 16, exactly three minimal pencils
  and finiteness of points of degree at most eleven over a
  fixed number field for every fixed rational circle product
  $U$ with $U^4\ne1$.

[Long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/balanced-directions.md
[Carlson]: https://aixiv.online/abs/2612.02329v2
