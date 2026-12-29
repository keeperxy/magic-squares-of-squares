# A sign change in every minimal family with zero trace

**2026-12-29. AI-generated proposed proof, unrefereed.** Work over
$\mathbf C$ in the [setting of the trace argument](README.md#1-tracing-two-forms).

**Proposition.** Suppose a family of sets of sixteen distinct points
has identically zero trace on holomorphic two-forms and all local
branches dominate $V$. After restricting to an irreducible family,
at least one individual root sign change preserves the general
set. In particular any degree-16 dominant rational map from $V$
to a surface of geometric genus zero factors through forgetting
a root. If exactly one individual sign change preserves the
general set, the other eight cells split into two quartets and
the set is a fiber of two quadric rulings as described in §2.

## 1. The pencil

At a general parameter, contract the trace with a general
tangent bivector. This gives a cubic dependency with full
support. By [interpolation](cubics.md) the points span
$\mathbf P(\Lambda)=\mathbf P^4$ and are the complete
intersection of four quadrics there. The six-dimensional
space of diagonal quadrics defining $V$ therefore contains a
pencil vanishing identically on $\Lambda$.

Every member of the pencil is singular, since a nondegenerate
quadratic space of dimension nine cannot have a totally isotropic
subspace of dimension five. The product of its nine diagonal
coefficients vanishes identically, so some coefficient vanishes
on the entire pencil. Let $m$ count these missing coordinates
and $J$ be the other coordinates. We have $1\le m\le4$.
Indeed a pencil of relations among the entry forms requires
at least five cells, by rank three on any four of them and rank
at least two on any three.

On projection to $J$ the image of $\Lambda$ has vector dimension
at most $\lfloor(9-m)/2\rfloor$, by using a general member of
the pencil. It has dimension at least $5-m$. For $m=1,2$ the
bounds agree. For $m=3,4$ the upper bound exceeds the lower
by one. We exclude that extra dimension.

For $m=3$, a projected plane would lie in two of the three
independent quadrics of the six-root surface. It therefore
cuts out a plane conic through a general point of that surface.
For $m=4$, a projected line would lie in both quadrics of
the five-root surface. Neither is possible. Indeed each
projected surface is an integral complete intersection with
at most ordinary nodes by the same argument as for $V$.
The six-root surface has trivial canonical bundle on its
resolution, so strict transforms of lines and integral conics
have square $-2$. On the five-root surface the canonical class
is minus the hyperplane class, so lines have square $-1$.
There are only finitely many of the indicated curves by the
[negative-curve argument](cubics.md#1-removing-low-degree-curves).
A reducible or double conic would give a line. The projected
points are general since the forgetful projection is dominant.

Thus $\Lambda$ contains the coordinate axes of all missing
coordinates. Flipping any of those roots preserves $\Lambda$
and its intersection with $V$, which consists of just the
sixteen points. The indices are fixed on a dense open since
there are only finitely many choices. For a map to a surface
of geometric genus zero, its fiber cycle has zero trace and
invariance of general fibers gives the stated factorization
on function fields.

## 2. Exactly one single flip

Now $m=1$. The projected vector space $W$ on the eight other
cells has dimension four. Take a nonsingular diagonal member
$Q$ of the projected pencil and another generator $Q'$.
Then $W=W^{\perp_Q}$ and $Q^{-1}Q'$ preserves $W$ by
isotropy for $Q'$. Thus $W$ is a direct sum over the coordinate
blocks on which the diagonal ratio is constant. On each block
its dimension is half the block size, since isotropy gives
the upper bounds and their sum must be attained. There are
at least two blocks and all their sizes are even.

If there are two blocks, a separate nonzero relation on each
is obtained by canceling the other. Thus each has size at
least three, hence the split is four plus four. Each relation
is unique up to scaling and has full support. On each quartet
the projected line is a ruling line of the smooth quadric
given by that relation. The product of the two ruling maps on
$V$ has exactly the given set as the fiber at these two
lines. Indeed membership in the lines puts the point in
$\mathbf P(\Lambda)$, and the general points avoid the loci
where a quartet vanishes. The two rulings can be fixed on a
dense open because the partitions and ruling choices are finite.

Three blocks would have sizes $2,2,4$. For each block $I$ let
$L_I$ be the sum of its entry forms weighted by the diagonal
coefficients of $Q$. The two pencil relations say both
$\sum L_I=0$ and $\sum t_I L_I=0$ for the three distinct
ratios $t_I$. Thus the $L_I$ are all proportional. On a
two-cell block this form is nonzero. Its projective class
is therefore the intersection point of the two fixed dual
lines spanned by the two pairs of cells. Those lines are
different since no four cells are collinear. But a point of
the cycle satisfies $L_I(E,A,B)=0$ for each block by the
orthogonal splitting of $W$. This would put a general point
on a fixed line of the entry plane.

Finally in four blocks of size two the cycle must be the full
sign orbit of these four pairs and the missing singleton,
modulo global sign. The canonical cubic given by the cube
of the singleton root is invariant under this group by the
adjunction multiplier in [the sign argument](eight.md#3-when-the-complement-has-rank-three).
Its trace is sixteen times its pullback by one dominant
branch and cannot vanish. This completes the proof.
