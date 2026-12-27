# A degree obstruction in the split case

**AI-generated working calculation, 2026-12-27.** The proof is
computer assisted, exact and unrefereed. This concerns the method
of constructing bounded integers. It gives no existence claim
about grids.

Take the remaining four patterns in the [three-direction calculation](three-full.md),
each with one balanced edge. Use the ring of the eight signed roots
of $1\pm a,1\pm b,1\pm(a+b),1\pm(a-b)$ over the rationals. Degree
is ordinary total degree in those roots. Require nonnegative orders
along both orientations of every full row and both orientations
of **one** marked orbit at the edge row. The orders are at generic
points. In particular we allow a separate polynomial for each
choice of signs and mark. The ring on a further cover may be larger.

**Theorem.** In all four cases every such polynomial of degree at
most 23 is constant as a function on the signed-root surface.
The following dimensions are modulo constants, through degree 24.

| Pattern | Dimension |
| --- | ---: |
| `----/---+/--+-/-+-0` | 0 |
| `----/---+/-+--/-+0+` | 1 |
| `----/---+/-+--/-++0` | 1 |
| `----/--0+/-+--/-+++` | 4 |

The exclusions in [the three-direction calculation](three-full.md)
used degrees at most 18. The distinction here is proved by
linear algebra on the entire indicated space of functions.

## 1. Why the constraints are necessary

Use [the signed-root expansion](one-full.md#3-integral-functions-from-specified-signed-roots)
in the coordinates obtained after switching the individual roots.
All marks at a single edge are equivalent by negating both roots
of one corner. Take the leading corner signs $1,-1$. No mark is
needed at a full row. The root changes preserve the degree.

The monomials used in the expansion are a basis. Each square of a
root can be replaced by its radicand with degree two assigned to
$a,b$. Conversely the offsets themselves are squares minus one.
Independence of the squarefree masks follows since the eight distinct
linear radicands have independent classes modulo squares over the
rational function field. The system splits by parity of total degree.
At a full row the parity of each power of $T$ is fixed by that of
the original degree. At an edge row one must also account for the
degree of the omitted-root mask, which is held separate.

At the full row the remaining radicals are from $h,1+h,1-h$, with
independent square classes over the field of rational functions
in $h$ with Gaussian rational coefficients. The extra mask bit for
the constant multiplier 1 is determined by the power parity and
the other bits. At the edge the four masks in the omitted roots
are independent over $\mathbf Q(\mathrm i,\sqrt2)(h)$ by the
same argument with $1+h,1-h$. Requiring both choices of sign
of $\sqrt2$ and both conjugate orientations justifies separation
of the scalar coefficients on $1,\mathrm i,\sqrt2,\mathrm i\sqrt2$.
Thus every negative coefficient imposed by the program must vanish.
Sampling a necessary identity at finitely many admissible values is
sufficient to obtain an upper bound on the dimension.

## 2. Certificate

For speed the [arithmetic driver](low_degree.py) computes the same
principal parts with integer coefficients from the start. At a given
sample write $D_j=L_j/T^2+E_j$ as in the signed-root expansion.
Set $B$ to the least common multiple of the nonzero $|L_j|$,
$C=4B$. Use $CT^2$ in place of $T^2$ in the unit series. For
$k\ge1$ the coefficient of degree $k$ in $(1+4vX)^{1/2}$ is
$$
     2(-1)^{k-1}\binom{2k-2}{k-1}v^k/k .
$$
Here $v=(E_j\pm1)B/L_j$ is integral. For an original pole bound
$m$ on the monomial, multiply by $C^{\lfloor(d-m)/2\rfloor}$
as well. The combined scaling on the coefficient of $T^l$ is then
$C^{\lfloor(d+l)/2\rfloor}$ independent of the monomial.

Reduce each matrix modulo 10007. The full conditions split into
[the usual blocks](two-full.md#computing-the-functions). Restrict
the edge equations to the direct sum of the kernels of these blocks
and compute the remaining nullity. The products using unsigned
64-bit integers are exact before reduction by the checked bound on
each dot product. Reduction modulo a prime gives an **upper** bound
on the rational dimension. The nonconstant monomials and nullities
are as follows, in the order of the theorem.

| Degree and parity | Monomials | After full rows | After the edge |
| --- | ---: | ---: | --- |
| Even through 22 | 7,071 | 581 | covered by degree 24 in the first case, then 0, 0, 0 |
| Odd through 23 | 7,760 | 360 | 0, 0, 0, 0 |
| Even through 24 | 8,479 | 725 | 0, 1, 1, 4 |

The [coefficient file](degree24.txt) supplies the six rows attaining
the last upper bounds. Each line starts with its pattern, then the
8,479 integral coefficients in the order of `terms(24)` in
[the section code](sections.py). They are for the normalized columns
and the leading corner signs $1,-1$. To obtain any other choice
apply the same sign changes as in [the lifting construction](mixed.md#integral-functions).
The coefficients were found by solving the full blocks over the
rationals and then imposing the remaining edge conditions, as in
[the split calculation](two-full.md#computing-the-functions).

The driver checks linear independence and every negative coefficient
at the prescribed samples over the integers. This proves regularity
of these particular functions. For completeness, after removing
the radical masks in the full expansion and clearing the denominators
by $\prod L_j^{12}$, each coefficient has degree at most 48 in
$h$. An offset power or an original pair of equal leading radicals
uses part of the degree allowance in its slot. Equivalently, writing
$r_j$ for the exponent of $L_j$ from an offset or a paired radical,
and $k_j$ for the unit-series index in that slot, one gets exponents
$12+r_j-k_j\ge0$. For a fixed mask $M$ and power $T^l$ the sum of
these exponents is $48-(l+|M|)/2$. Here $L_1=1$ and its exponent
is at least $12-\sum_j k_j$. Since
$\sum_j r_j\le12$ and $l+|M|=2\sum_j(k_j-r_j)$, the remaining
degree is at most 48. We use 52 distinct nonexceptional samples.
At an omitted edge each coefficient has degree at most 12 in the
omitted offset, as every occurrence of $h$ takes at least one
index in the ordinary series or the expansion of an offset power.
The 13 samples suffice there.

## 3. Vanishing along the selected boundary

The stricter construction in [the signed-boundary argument](signed-boundary.md)
requires strictly positive order on every selected component. In
particular, additive constants must be included when checking its
possibility. The driver also evaluates the coefficients of $T^0$ of
the supplied vectors and of the constant function 1, with the same
common row scaling. For the last three patterns the respective
ranks are 2, 2 and 5. Thus no nonzero function in the spaces just
determined vanishes along the entire selected boundary. In the first
pattern this follows already from the dimension.

The same conclusion holds through degree 26. Here are the further
modular nullity bounds, obtained as in §2.

| Degree and parity | Monomials | After full rows | After the edge |
| --- | ---: | ---: | --- |
| Odd through 25 | 9,232 | 480 | 0, 0, 0, 0 |
| Even through 26 | 10,015 | 885 | 0, 1, 5, 4 |

In particular the first pattern admits **no nonconstant function
even with nonnegative orders** through degree 26. In the second
and fourth, the upper bounds agree with the dimensions attained
in degree 24, so their spaces have not grown.

For the third pattern take the 885-dimensional modular kernel of the
negative full conditions. Append one column for the constant and
impose the edge conditions including $T^0$. The resulting matrix
has rank 886 modulo 10007. This proves the assertion even without
adding the $T^0$ conditions at full rows in this pattern.

To reproduce the rank certificates and integer identities use the
[section arithmetic environment](two-edges.md#5-completed-exclusions)
and run `python3 low_degree.py`. The bound does not address
cancellation at particular residue values, new regular functions
on a cover, or a method bounding nonintegral values via a product
formula.
