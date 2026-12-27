# Two full sign directions and two balanced exceptions

**AI-generated working argument, 2026-12-27.** This is a finite
calculation on signed boundary branches. It uses no height cutoff and
is unrefereed.

Use the [normalization of the one-direction argument](one-full.md).
Suppose the center root has exactly two exceptional prime divisors,
both balanced. All remaining prime divisors are full, in exactly two
projective directions. Assume Gaussian rank four. Within a full
direction the number of primes and all exponents are unrestricted.
Call a midpoint *incident* to a full direction if the three ordinary
signs agree up to simultaneous negation, so that one completion of the
midpoint gives that full direction.

**Theorem.** Under these assumptions all three conditions below are necessary.

* The two full directions have the same parity.
* At least one exceptional slot is an edge.
* Neither midpoint is incident to either full direction.

**Combined theorem.** No grid under these assumptions exists.
The first calculation below leaves ten canonical patterns. The
[half-angle calculation](two-edges.md) and [its extension](hard-edges.md)
exclude the five two-edge patterns. The [mixed calculation](mixed.md)
excludes all five patterns with a corner and an edge. In all, the
calculations cover $2240+5\cdot128+5\cdot64=3200$ signed
branches before subdividing into smaller dyadic residue classes.

The comparison is with [Long's parity obstruction][matching], which
requires three same-parity directions in the union of **all**
completions. With two midpoints the union may already have six
directions. The first condition above uses just the two actual
full directions.

## Reduction

Group all prime powers with the same full direction, giving four
coprime bases including the two exceptional prime powers. The signed
matrix and inequalities are exactly those of [§§1–2 of the
one-direction proof](one-full.md#1-normalization). The arguments there
use a prime power, as opposed to a product of several, only on the
exceptional rows. Either full row can now be switched to all minus.
The [driver](two_full.py) keeps the lexicographically first matrix
over both choices and the two independent slot exchanges. For the
remaining matrices and switches it separately enumerates every
relative sign of the individual roots at each midpoint.

The code uses three disjoint classes in order. First take the cases
of opposite full parity. Next take two corner exceptions among the
same-parity cases. Finally take any remaining case having an incident
midpoint. The degree choice is a search parameter. In each class
the proof requires an actual exclusion in every signed branch.

## Computing the functions

Use [the signed-root expansion](one-full.md#3-integral-functions-from-specified-signed-roots)
with the stated even degree $d$ between 6 and 12.
[The split calculation](split_sections.py) reduces the size of the
integer matrices. At a full row, the full constraint matrix splits
by the subset of slots having a single radical and by the parity of
the number of $y$ factors. The program checks this support property.
It suffices to form the reference constraints with all ordinary
signs negative and every leading radical sign positive. For another
choice of signs, each ordinary $x_j$ contributes an extra factor
$b_j$ and each ordinary $y_j$ contributes $-r_{ij}b_j$. The exceptional
roots are unchanged. Thus every new constraint matrix is the old
one times a diagonal matrix of signs on its columns.

Compute integer null vectors in each of the full blocks, reinsert the
missing zero coordinates and stack the results as rows of $U$. For the
midpoint matrix $M$ use integer null vectors of $M U^{\mathsf T}$ as
rows of $W$. Every stage checks all original rows in its own coordinates
by integer multiplication. Any integer combinations of $WU$ therefore
satisfy all the regularity conditions.

## An extra local uniqueness check

Use [the same real bound and lifting](one-full.md#4-small-integer-values-and-two-variable-lifting).
When a section vanishes on several of the four repeated-entry lines,
divide by their product in the local test. Indeed each primitive
linear form generates a prime ideal in the ring of formal series
over the 2-adic integers by substitution. The forms are pairwise
nonassociate. Division of homogeneous parts is integral and preserves
convergence. This deals in particular with a branch on which all
sections vanish on both axes.

In addition to the linear test one can certify isolation with higher
terms even at a singular origin. Fix $l=2$ or $3$. Take the exact
coefficients of each normalized section $G$ through degree $l$ and
of its products by monomials through degree $l-1$, truncating the
products at degree $l$. Use row Hermite normal form over the integers.
When the resulting rows with no terms below degree $l$ give a square
matrix of nonzero determinant on the $l+1$ monomials of degree $l$,
let $d'$ be the valuation of that determinant at two.

Suppose that every surviving pair is divisible by $2^h$ in both
coordinates, $2^h$ exceeds every integer bound and $h>d'$. All
sections vanish exactly. If a nonzero pair has minimum coordinate
valuation $t\ge h$, the indicated homogeneous equations hold modulo
$2^{(l+1)t}$. By the adjugate, every monomial of degree $l$ multiplied
by the determinant vanishes modulo that power. A pure power has
valuation $lt$, contradicting $d'<t$. The program uses only the
determinant of the integral row combinations, so no saturation of
the equation ideal is presumed.

## Completed finite calculation

There are 182 rank-four matrices with the first full direction fixed,
and 101 after also admitting either full direction for that choice.
Here is the census. The middle two columns are after the inequalities
and the last column counts individual root signs at both midpoints.

| Class | Canonical matrices | Matrices left | With column signs | Branches checked |
| --- | ---: | ---: | ---: | ---: |
| Opposite full parities | 54 | 7 | 34 | 224 |
| Same parity, two corners | 13 | 10 | 80 | 1,280 |
| Remaining with incidence | 24 | 15 | 120 | 736 |
| Remaining without incidence | 10 | 10 | 80 | — |

The first three lines give 2,240 branches. The calculation isolated
the origin by linear coefficients in 2,019 branches and by higher
coefficients in 10. It gave an empty residue set in 211 branches.
The maximum lifting depth was 15. In particular, for
`----/--0+/-0+-/-++-` with switch `+--+`, simultaneous division
by the repeated-entry lines eliminates two branches at depth one
that previously required higher-order isolation at depth eight.
The order of reductions and stopping depths can depend on the
lattice basis.

For reference, the ten patterns in the last row of the census are

| One corner and one edge | Two edges |
| --- | --- |
| `----/--0+/-0-+/-++-` | `----/--0+/--+0/-+-+` |
| `----/--0+/-0+-/-+-+` | `----/--0+/-+-0/-++-` |
| `----/--0+/-0++/-+-+` | `----/--0+/-+-+/-+0-` |
| `----/--++/-0-+/-+-0` | `----/--++/-+-0/-+0-` |
| `----/--++/-0-+/-+0-` | `----/--++/-+-0/-++0` |

This is the input list for further exclusions. The theorem above
does not depend on resolving any of these ten cases. Reproduce the
calculation in this directory with the [arithmetic environment of
the one-direction proof](one-full.md#5-completed-finite-calculation).

```sh
python3 two_full.py
```

The full driver checks the exact list of ten remaining patterns with
all eight switches each, and requires 2,240 certified branches with
no unresolved branch in the three classes covered here.

[matching]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/balanced-directions.md
