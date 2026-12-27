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
* **Sizes at all heights.** [The product bounds](bounds.md) give
  $e>P^5/2$ for a corner and $e>P^{13/4}/4$ for an edge. Combining
  with [the fixed-midpoint count](../four-prime-endpoints/count.md)
  gives at most $H^{1/5+o(1)}$ and $H^{4/13+o(1)}$ grids respectively
  for $e\le H$.

## Finite calculation

The [outer-gcd argument](sieve.md) bounds both outer gcds at once
using just $P$ and its Gaussian factor. In the edge case the
[certificate](sieve.py) combines this with character conditions
at the full primes and at auxiliary primes away from the center.
For **odd** $k$ and an omitted edge, it gives **$P>10^9$** with
no height bound on the full blocks. By the product bound this also
forces $e>4\cdot10^{28}$. See [reproduction and output](sieve.md#5-completed-calculation).

The edge case above the computed range, the edge case with even
$k$, and the corner case remain open. The all-height restrictions
apply in these ranges as well.
