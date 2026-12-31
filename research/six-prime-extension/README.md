# Toward the two moving six-prime families

**Proposed results, 2026-12-31. AI-generated and unrefereed.**

[six.md](../four-prime-curves/six.md) leaves two moving families of
grids with six center primes and Gaussian rank three: the **paired
model** (1) and the **three-weight model** (2). Both families remain open. The results below constrain their
row patterns and the factors of their offsets.

* [Exact singleton rows](exact-rows.md#1-the-singleton-rule).
  Each singleton row is either exactly its model vertex or differs from
  it in one slot $o$. That slot has model sign equal to the sign of
  $c\cdot s$, and its gap is $|c\cdot s|/c_o$. Both families thereby
  reduce to finite lists of exact row patterns, given in two tables.
* [Three-weight family](exact-rows.md#2-the-three-weight-family).
  Above an effective bound the normal satisfies $c_1<c_2+c_3+c_4$.
  The singleton near $(-1,1,1,1)$ is never full and never omits the
  repeated edge. Only five types of omission pattern remain. At most two
  slots are full at all six primes. When two are, they are one corner
  and the second edge.
* [Two fully full slots](exact-rows.md#3-two-fully-full-slots-factor-the-offsets).
  This holds for any primitive grid. If two slots are full at every
  center prime, their offsets satisfy
  $s_jx_j\pm s_lx_l=2G_iH_r,\ 2G_rH_i$ with $G=g^4$, $H=h^4$, coprime
  norms $N(g)N(h)=e$ and explicit coprimality. In the three-weight
  family this writes the offset of the omitted corner as twice such a
  product. It also locates the full power $p^{2\gamma}$ of the omitting
  singleton prime in one factor. In the paired family at most one slot
  is fully full, so this never applies there.

## Dependencies

The proofs use these earlier proposed results:

* the approximate descriptions of
  [six.md §2](../four-prime-curves/six.md#2-statement-for-moving-weights);
* the corner omission with odd gap from
  [the progression theorem](../four-prime-curves/progressions.md);
* the exclusion of the exact model normals by
  [paired-wide](../paired-wide/) and
  [equality-uniform](../four-prime-curves/equality-uniform.md).

Theorem 3 is self-contained.

## Gaps

1. **No elimination and no uniform bound.** The moving normal problem
   is untouched in substance. Both families survive every exact-row
   constraint found here.
2. Theorem 3 is a reformulation, not a reduction in dimension.
   Substituting it into the remaining square conditions gives back the
   original surface, parametrized by two circle points that are fourth
   powers. It yields no height inequality by itself.
3. Two local tests turned out too weak. One was size counting of the
   high-order congruences at the repeated primes, for instance on
   $\bar\alpha_a^2+\bar\alpha_b^2$ in the paired family. The other was
   the parity rules of
   [arithmetic-outer §2](../four-prime-curves/arithmetic-outer.md#2-parities-with-both-axes-present)
   combined with the exact gaps. In the first, the divisor exponent
   $(5-|1-2t|)/(2+t)$ stays below the archimedean exponent $4$ for all
   $0<t<1$. In the second, the parities were consistent in every
   pattern checked by hand, though not all patterns were checked.
   Neither check is written up as a proof.
4. A plausible route for the three-weight family deforms the
   interpolation of
   [equality-uniform §§3–4](../four-prime-curves/equality-uniform.md#3-comparable-exponents-without-a-moving-factor)
   from $c_4=0$ to $0<c_4/c_1=O((\log e)^{-\eta})$, using the exact
   rows of Theorem 2. This would treat $Z_4^{c_4}$ as a perturbation of
   controlled height. It was not attempted rigorously.
5. All inputs are unrefereed proposed results of this project.
