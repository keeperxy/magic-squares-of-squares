# Three full directions of one parity and one balanced prime

**AI-generated research, 2026-12-27. Unrefereed.** Consider primitive
magic squares of nine distinct positive squares with center $e^2$.
Assume $P=p^k\parallel e$ is balanced, with one zero Gaussian index
and three extreme indices. All other primes of $e$ are full in
exactly three projective sign directions of one parity. Each full
direction can contain any number of primes with arbitrary exponents.

Use [the Gaussian encoding](../prime-support/block-balance.md) and
the [physical sign convention](../global-gaussian/two-edges.md#1-the-lift-and-a-congruence).
The three full directions are orthogonal. Their orthogonal
complement is the fourth direction of this parity, whose dot product
with the balanced row has absolute value 1 or 3. Thus the rank is
four automatically. The [case of both parities](../global-gaussian/three-full.md)
is separate.

## Consequences

* **Omitted edge.** [The matching theorem](edge.md) forces every
  full block product to be $1\bmod8$. For $e$ squarefree with four
  prime factors, every prime is then $1\bmod8$. The balanced prime
  admits 2 as a fourth power. Among the three full primes, either
  all three admit 2 as a fourth power or just one does, with the
  choice governed by the Gaussian coordinates at $p$.
* **Omitted corner.** [The two-axis calculation](corner.md) forces
  two specified full block products to be $1\bmod8$. The remaining
  two, including a possible empty block, are congruent modulo 8.
  They are $5\bmod8$ precisely when $e/P\equiv9\bmod16$.
* **Sizes at all heights.** The [three-slot argument](advance.md)
  strengthens the [product bounds](bounds.md). At a corner
  $e>2^{-116}P^{10}$. At an edge a [further calculation](advance-opposite.md)
  gives $e>2^{-81/5}P^{51/10}$ and $e>2^{-683/4}P^{21/4}$. Conversely
  [each full block](advance-individual.md) must satisfy $e<(8Q_i)^{35/3}$.
  The number of grids with $e\le H$ is at most $H^{1/10+o(1)}$ for
  [corners](advance-corner.md) and $H^{2/11+o(1)}$ for
  [edges](advance-count.md). Both exponents improve if the balanced
  row has dot product of absolute value 1 with the missing direction.

## Finite calculation

The [outer-gcd argument](sieve.md) bounds both outer gcds at once
using just $P$ and its Gaussian factor. In the edge case the
[certificate](sieve.py) combines this with character conditions
at the full primes and at auxiliary primes away from the center.
For **odd** $k$ and an omitted edge, it gives **$P>10^9$** with
no height bound on the full blocks. The [edge bound](advance-opposite.md)
then forces $e>10^{41}$. See [reproduction and output](sieve.md#5-completed-calculation).

The edge case above the computed range, the edge case with even
$k$, and the corner case remain open. The all-height restrictions
apply in these ranges as well.
