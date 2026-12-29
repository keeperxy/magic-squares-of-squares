# An explicit height bound for all primitive squares

**Proposed result, 2026-12-29. AI-generated and unrefereed.**
Let $z$ be the nine integer roots of a $3\times3$ magic square of
pairwise distinct squares, divided by their common gcd. Let $e$ be the
absolute center root. With natural logs,

$$
        \log e\ \le\ \log\max_i |z_i|\ <\ A(5,8886).
$$

Here $A$ is [mathlib's Ackermann function][ack]. There are no restrictions
on the prime divisors, the Gaussian rank or the signs of the roots.
The bound gives a finite search in principle. Even the much smaller
[three-prime bound](../three-prime-bound/) is far beyond practical reach.
Neither bound determines whether a solution exists.

[Lavault's preprint][preprint] proves qualitative finiteness. His
proof applies Bombieri–Lang to put the points on finitely many
curves, then bounds points on each curve. It does not specify those
curves. Our main argument keeps the low-genus exclusion and uses the
[dimension induction][induction] inside the **same pinned arithmetic
library**. Each cut can depend on the point. Its coefficients are
controlled relative to the height of that point. This removes the
need to find a covering equation or to estimate the genus and height
of a projected exceptional curve.

## The two parameters

In the [Lucas order][lucas] the squares of the roots read

$$
 \begin{pmatrix}
 z_3^2&z_5^2&z_4^2\\
 z_7^2&z_0^2&z_8^2\\
 z_2^2&z_6^2&z_1^2
 \end{pmatrix}.
$$

Put $x_i=z_i/z_0$, $u=x_1$ and $v=x_2$. Distinctness implies that
no root vanishes. The six remaining squares in order are

$$
 2-u^2,\quad 2-v^2,\quad u^2+v^2-1,\quad 3-u^2-v^2,\quad
 1+u^2-v^2,\quad 1-u^2+v^2.
$$

Thus every coordinate, including $1,u,v$, satisfies a monic quadratic
equation over the two corners. [SmallEquations.lean](SmallEquations.lean)
checks a size bound of seven in the arithmetic library's convention.
The two corner values at a particular rational point can satisfy
additional relations.

## Why every positive-dimensional case has a form ratio

The [induction criterion][criterion] tests models over $\mathbb Q$
whose coordinates generate their function field $K$ and specialize
to our given point. It tests only sufficiently generic specializations
at specified levels of the scale $\mathcal S(t)=A(5,t)$. We take
both the initial constant set and the boundary to be empty.

1. [GenericLucas.lean](GenericLucas.lean) uses genericity to lift the
   nine small equations from the point to $K$. Merely passing through
   the point would not suffice. The open conditions of distinct squares
   and nonvanishing follow by specialization in the opposite direction.
2. If the dimension exceeds one, the field is algebraic over the two
   corners by the equations, so the dimension is two and the corners
   are algebraically independent. With
   $\omega=du\wedge dv/(x_3x_4x_5x_6x_7x_8)$, the forms
   $\omega,u\omega,v\omega$ are regular by
   [Lavault's calculation][regular]. Their ratios give both parameters.
   [CanonicalSurface.lean](CanonicalSurface.lean) checks this with the
   canonical system of degree one.
3. In dimension one, base change to $\overline{\mathbb Q}$ and take a
   geometric component. [CurveModel.lean](CurveModel.lean) realizes
   the field via a component of the six quadratic equations above an
   irreducible plane relation between the two corners. Distinctness
   excludes the degenerate loci. [CanonicalCurve.lean](CanonicalCurve.lean)
   applies [the Carlson genus argument][genus], identifies the two
   definitions of genus using [Riemann–Roch][bridge], and descends
   bigness of the canonical system. This allows curves that split
   over an extension of $\mathbb Q$.

In both dimensions [HeightInduction.lean](HeightInduction.lean)
converts bigness to a nonconstant ratio at the levels required by
the criterion. The use of the degree-one system here is important.
A merely qualitative assertion about eventual pluricanonical maps
would leave the size of the forms uncontrolled.

## Converting the induction into a number

Write $h$ for the affine logarithmic height of $x$. Over $\mathbb Q$
the discriminant error is one, and with no boundary the prime count
is zero. We start at level $9$, sufficient for the nine coordinates
and their equations. The [general dimension estimate][estimate]
would spend $4000\cdot3^2$ more levels. [TwoCuts.lean](TwoCuts.lean)
specializes its proof to the two parameters of this chart. We use a
gap $g_d$ between a starting level $t$ and a final level $u$ with
$d$ free coordinates. We need to rule out the following simultaneous
conditions.

* $h\ge\mathcal S(u)$.
* All coordinates are small polynomial roots at level $t$ over the
  free coordinates and numbers of height at most $h/\mathcal S(u)$.

For zero free coordinates the elementary height sum gives the
contradiction for $g_0=12$. With one more free coordinate, a relation
at level $t+3430$ would remove one coordinate at cost ten. Otherwise
the model has a form ratio. The arithmetic estimate then supplies a
relation on one side of a cut at $t+p$. The two sides can use the
same lower-dimensional argument if we choose
$$
 p=\max(3310,1860+10+g_d),\qquad
 g_{d+1}=\max(3430+10+g_d,\ p+33+10+g_d+60).
$$
Hence $g_1=3452$ and $g_2=8877$. The two corner parameters and
the monic equations satisfy the second condition at $t=9$. The first
must fail at $u=9+8877=8886$.

[RationalHeight.lean](RationalHeight.lean) proves that the projective
logarithmic height of the roots is at most $h$ and equals
$\log\max_i|z_i|$ for a primitive integral vector.
[GridBound.lean](GridBound.lean) applies the result to the original
row order. [GlobalSlices.lean](low-memory/GlobalSlices.lean) supplies
both properties of Carlson's family needed for the curve case.

## What has been checked

On 2026-12-29 Lean 4.36.0 checked the rational and primitive integer
theorems with the [smaller replay](low-memory/). This includes
`RegularFamily` and `Elimination` for the same family from
[Lavault's development][pinned]. Neither remains as a hypothesis.
Both final declarations depend only on `propext`, `Classical.choice`
and `Quot.sound`. The [verification record](verification.md#completed-replay)
gives the exact statements, commands and scope of this check.

The [finite criterion](verification.md#an-exact-finite-criterion) goes
one step further. For either [open problem in the specification](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Spec.lean#L59),
Lean checked equivalence to a single Boolean search over three root
indices below $3^{A(5,8886)}$. These are the two top corners and
the center. The other six entries are determined by the line sums.

A [second argument](surface.md) uses the public effective
Bombieri–Lang and plane Mordell statements. It gives the weaker
$A(8,10)$ bound. Its exceptional-curve argument is written
mathematics. The direct proof above does not depend on it.

The [independent verification record][mit] for the arithmetic
library concerns its formal statements and proofs. It does not
validate the interpretation of those statements or these new
applications. Both external formalizations are unrefereed.

[ack]: https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Computability/Ackermann.lean
[preprint]: https://hexagonmath.org/pdf/2612.08411v1
[mit]: https://math.mit.edu/~drew/abc-lean/
[pinned]: https://github.com/ALavault/mss-finiteness-lean/tree/5096afc1b46c1eb26b5489617e1581ce94b22da0
[lucas]: https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/ConditionalFiniteness.lean#L60
[regular]: https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/Finiteness/Regularity9Proj.lean
[genus]: https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/Finiteness/Jalon4.lean
[bridge]: https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/paper/finiteness_unconditional/stage2_pkg/UnconditionalFiniteness/BridgeMordell.lean
[induction]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/GeneralType/BigPairs/DimensionInduction.lean
[criterion]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/GeneralType/BigPairs/DimensionInduction.lean#L276
[estimate]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/GeneralType/BigPairs/DimensionInduction.lean#L343
