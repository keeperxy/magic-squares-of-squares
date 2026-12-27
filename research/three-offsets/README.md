# Three offsets about a common square

**Proposed results, 2026-12-27.** AI-generated research, unrefereed.
The existence of a full square of nine distinct positive squares
remains open.

After dividing by the common center, the seven entries are $1$ and
$1\pm r_j$ for three nonzero rational offsets of distinct absolute
values. All seven must be rational squares. Up to signs and ordering,
the two relations of interest are
$$
     r_1+r_2=r_3\quad(111),\qquad r_1+r_2=2r_3\quad(211).
$$
A full square supplies both types. The results here also apply when
the other pair of entries is unknown, except where a full square is
explicitly required.

* [Repeated exponents](angular-relations.md) restricts how the three
  phases can satisfy a multiplicative relation. It also proves a
  necessary condition without assuming any such relation. Two offsets
  share at least two denominator primes and the relative orientations
  differ between two of those primes. The proof includes a
  [seventh-multiple obstruction](seventh-multiple.md).
* [Two-prime hourglasses](two-prime-hourglass.md) excludes $111$
  for primitive center roots $p^kq$ with distinct primes and
  $1\le k\le16$. It gives an exponent gap when both exponents are
  arbitrary and one is attained in all three reduced denominators.
* [Two parallel progressions](parallel-progressions.md) studies the
  elliptic points obtained from complete rows in the grid
  $E+iA+jB$, $i,j\in\{-1,0,1\}$. In a full square, dependence of
  any two points on one axis would force all four Gaussian index
  columns to be independent.

The [finite part of the exponent gap](hourglass_gap.py) uses the
Python standard library. Run it from the repository root with

```sh
python3 -B research/three-offsets/hourglass_gap.py
```

See also the earlier [primitive denominator and orientation lemmas](../prime-support/hourglass-sunit.md)
and the [bounded scan of three-offset relations](../prime-support/center-relation-scan.md).
