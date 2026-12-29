# Two remaining families with six center primes

**Proposed results, 2026-12-29. AI-generated and unrefereed.**
Use the [signed-root surface and Gaussian rows](README.md#1-what-the-prime-count-controls).
All grids are primitive with distinct positive entries and Gaussian
rank three. We count distinct rational prime divisors of the
center root $e$.

* On **any fixed proper curve** at most six primes give an
  effectively finite set. This includes any fixed normal.
* With **six primes and a varying normal**, only two families
  of configurations remain to arbitrary prescribed accuracy
  above an effective bound. There are exactly four different
  projective rows, two of which occur twice each. Both repeated
  rows omit edges. We describe their positions and shares below.

The second result leaves a moving problem. In particular effective
finiteness for each prescribed curve does not give a single bound
for an infinite list of curves.

## 1. On a fixed curve

Use [the fixed-curve argument](fixed.md) to reduce to a primitive
integral character $Z^h=\kappa\in\mu_4$ on the normalization.
As in [the reduction for five primes](README.md#4-the-fixed-curve-cases)
we can work on a geometrically irreducible curve defined over
$\mathbf Q(\mathrm i)$ and preserved by the real structure, and
switch columns to make $h$ nonnegative.

One active weight or two equal active weights are impossible. A
permutation of $(B+C,B,C,0)$ with $B,C>0$ is covered by the
[extra signs in the equality case](equality-six.md), even with
up to nine primes. In the remaining cases every omission has
positive weight, a full ray requires all weights positive, and
[every actual row occurs geometrically](local.md#5-unit-constants-and-actual-rows).
Indeed with a zero coefficient, a vanishing signed sum of the
other coefficients would be one of the cases just treated.

Thus there are at least three independent geometric rays and
[at least two are strictly intermediate](../one-wide-row/more-rows.md).
For at least four rays use [the four-ray theorem](four-six.md),
which includes the [dyadic argument on a quadratic cover](lift.md).
With exactly three rays and one balanced, use the
[seven-mark calculation](three-six.md). Two unequal active
weights permit only strictly intermediate rows, so this balanced
case has at most one zero weight as required there. With three
rays and none balanced, every grid uses all three rays and the
[three-group bound](../three-prime-bound/README.md#1-why-there-are-just-two-cases)
applies. This proves the first assertion.

In particular any **finite** list of exceptional equations on the
surface can henceforth be removed by increasing the effective
bound on $e$. A fixed nonzero integer normal gives such a list
by taking the four possibilities for $Z^h$. Indeed at a grid
all finite orders of this character vanish. It is nonconstant
on the surface since the individual column switches preserve the
surface and act nontrivially on every nonzero power of the
corresponding coordinate.

## 2. Statement for moving weights

Suppose exactly six distinct primes divide $e$. Write $c$ for
the nonnegative normal of maximum entry one after
switches, $H=\log e$, and
$$
                 w_p=v_p(e)\log(p)/H .
$$
For each rational $0<\epsilon<1/10$ one can compute a bound
such that for $e$ above it one of the following descriptions
holds, with some $0<t<1$. Allow the indicated permutations of
slots and either orientation of each row. Distances of vectors
are in the maximum norm.

**Paired weights.** The first two slots are corners and the
last two are edges. Use the model
$$
\begin{aligned}
 c_*&=(t,t,1,1),\\
 s_\pm&=(1,-1,\pm1,\mp1),\\
 q_1&=(1,1,1-2t,-1),\qquad q_2=(1,1,-1,1-2t).
\end{aligned}                                                    \tag{1}
$$
The target weights $w_p$ are $(1+t)/(2(2+t))$ for each
singleton $s_\pm$ and $1/(4(2+t))$ for **each prime** in a
pair $q_j$.

**Three active weights in the limit.** The first slot must
be an edge. Use
$$
\begin{aligned}
 c_*&=(1,t,1-t,0),\\
 s_\pm&=(-1,1,1,\pm1),\\
 q_\pm&=(1-2t,1,-1,\pm1).
\end{aligned}                                                    \tag{2}
$$
Here each singleton has target weight $1/4$ and each prime
in a pair has target weight $1/8$.

In both descriptions the conclusions are as follows.

1. $\|c-c_*\|<\epsilon\min(t,1-t)$, and each individual
   $w_p$ differs from its target by less than $\epsilon$.
2. There is one prime with row within $\epsilon$ of each $s$.
   Such a row need not be exactly full.
3. For each $q$ there are two primes with the **same** actual
   row up to reversal. The extreme slots and their signs agree
   exactly with $q$ in the chosen orientation. Its displayed
   interior entry is the actual omission, with error less than
   $4\epsilon\min(t,1-t)$ from $1-2t$. The two primes have
   opposite ordinary corner ratio signs at this edge omission.

In particular at large enough height every prime power
$p^{v_p(e)}$ is between $e^{1/12-\epsilon}$ and
$e^{1/3+\epsilon}$. The neighborhoods in (1) and (2) include
their two limiting ends through the variable $t$. The
[paired-weight result](../paired-wide/) and the
[uniform equality result](equality-uniform.md) remove the
exact model normals in (1) and (2) by increasing the bound.
The issue is approach to these models without equality.

### Further restrictions on the two families

All the following statements hold above effective bounds.
The [progression argument](progressions.md), including
[the ends of the intervals](progression-ends.md), forces
at least three distinct primes outside the center to divide
the root gcds of different outer progressions to odd orders.
At least one singleton omits a corner with odd actual gap.
The [congruences on the normal](arithmetic-outer.md) restrict
the other singleton if it is full.

The [width argument](arithmetic-widths.md) forces every
nonfull width to grow, including those of **both** pairs.
The [quantitative boundary estimate](moving-geometry.md)
bounds the relative singleton gaps by $O((\log e)^{-\eta})$
for an effective $\eta>0$. It also bounds the logarithm of
the product of all four outer gcds by $O((\log e)^{1-\eta/2})$.
A [search eliminating two groups](moving-geometry-search.md)
now takes at most $\exp(O((\log X)^{1-\eta/2}))$ candidates
for $e\le X$. Each [repeated width](moving-geometry-widths.md)
is at least a positive power of $\log\log e$, up to constants.

The [common-power argument](arithmetic-powers.md) excludes each
fixed prime divisor from the gcd of the oriented differences
of the two corner columns. On closed subintervals of $0<t<1$
a [quantitative version](moving-geometry-powers.md) forces
each prime divisor of that gcd to be at least a positive
power of $\log e$, up to constants.

There is a [limit to further splitting](moving-arithmetic.md)
by bounded-degree covers étale over the smooth affine surface.
Allowing ramification gives [eight independent square classes](moving-arithmetic-triples.md)
from the two three-term offset relations. Counting their
numerators together with the four outer gcds requires at
least ten distinct primes outside $6e$ with odd order in at
least one of those integers. If any repeated prime is not
$1\bmod24$, the minimum rises to eleven.

## 3. Away from the ends

First keep $c$ a fixed positive distance from all permutations
of $(1,1,1,1)$ and $(1,1,0,0)$. By §1 the
[boundary distribution](boundary.md#3-uniform-control-of-the-prime-distribution)
holds to any fixed precision for finitely many tests above an
effective bound. In particular the limiting distribution at
a possible limiting normal must have at most six signed orbits
of positive mass. Otherwise take disjoint nonnegative tests
around seven orbits.

The [polytope argument](boundary.md#4-counting-the-necessary-cuts)
gives at least four opposite vertex pairs with at most two full.
Each interior cut costs at least two orbits, and a corner cut
costs four. Hence there have to be exactly two full pairs
and two interior cuts, both edge omissions. To classify two
full pairs orient the two sign rows so that they agree on a
nonempty proper subset of the slots. The signed sum of weights
must vanish separately on the agreeing and disagreeing subsets.

* For a split into two pairs this gives equal weights in each
  pair. Both weights are positive and distinct in this range.
  Only the heavier slots admit interior cuts, one per slot,
  with the positions in (1). Thus the heavier pair is the edges.
* For a split into one and three the singleton weight is zero
  and the largest of the remaining three equals the sum of the
  other two. All three are positive here. Only the largest
  admits interior cuts, with the positions in (2), so it is an
  edge.

In either case take disjoint small tests about the six orbits.
Each requires one prime. Near a specified interior cut the
omission and the three extreme signs are fixed, so the exact
relation makes the two actual rows identical. The two orbits
record the opposite signs of the ordinary corner ratio.
By making the neighborhood of a model sufficiently small the
normal and the rows meet the specified errors. Tests equal to
one at the six orbits, between zero and one with disjoint
supports, give the lower weight estimates to any tolerance,
and summing gives the upper estimates. Indeed in (4) of the
[distribution calculation](boundary.md#2-a-positive-measure-from-the-relation)
each projective full pair has mass $8\sum c_j$ before
normalization, and each sign of a projective edge cut has
mass $8$ in the two models, since the omitted weight is one.
This gives the fractions in §2.

This neighborhood argument is effective. Around each limiting
normal either seven tests exclude a solution or six tests give
the assertion. Enumerate rational piecewise linear invariant
tests with rational breakpoints, disjoint supports and strict
bounds on their integrals, using rational model parameters
arbitrarily close to the desired ones. In the six-test case
require the supports to lie within the strict row tolerances
and on the indicated signed intervals for the cuts. Check
coverage of the compact range by real quantifier elimination
as in the boundary proof. Strict tolerances and the argument
above guarantee termination.

## 4. Two weights near one and two near zero

Use the [notation for this limit](pair-limit.md), ordering the
heavy weights first and writing
$$
      X=(1-c_1)/\xi,\qquad Y=c_2/\xi,\qquad Z=c_3/\xi,
      \qquad d_{\sigma\tau}/\xi=X+\sigma Y+\tau Z .
$$
Here $X,Y,Z\ge0$ have maximum one. Every sign label
$(1,-1,\sigma,\tau)$ needs at least one prime by the quarter
mass estimate there. Fix a small rational $\delta>0$. By
[the individual shares](pair-limit.md#6-the-individual-shares-with-arbitrary-support)
each label with $|d_{\sigma\tau}|/\xi>\delta$ needs at
least two primes, and four if the heavy exception is a corner.
At least two labels exceed this threshold when $\delta<1/3$
by the identity for the four differences in §1 there. Hence
exactly two do, each with a heavy **edge** exception and both
ordinary signs. Their four individual weights are as close
to $1/8$ as required. The other two labels are singletons with
weights close to $1/4$. The corresponding rows are close to
their full vertices, by taking the four disjoint tests in
the quarter mass estimate with sufficiently small supports.

Two of $X+\sigma Y+\tau Z$ must therefore be within $\delta$
of zero. Subtracting and adding these two relations shows that
$(X,Y,Z)$ is within $2\delta$ of one of
$$
                          (0,1,1),\ (1,1,0),\ (1,0,1).
$$
Indeed $X+Y+Z\ge1$ cannot be small. For the first alternative
the two substantial differences have opposite signs. Thus
both heavy slots are edges. Move the light slots to the front
and take $t=\xi$ in (1). The substantial labels are $++$ and
$--$ in the light slots. Reverse $--$ and the singleton $-+$
to get the displayed orientations. For the second alternative the two
substantial differences are positive with $\sigma=1$, so
the first heavy slot is an edge. Take $t=1-\xi$ in (2),
with the second heavy slot second. Reverse all four labels,
so the last sign in (2) is $-\tau$. The third alternative
just exchanges the two light slots.

Take $\delta$ sufficiently small compared to $\epsilon$ and
then $\xi$ sufficiently small. This gives the required relative
normal error. In each substantial label the three extreme coordinate signs
specify the actual row uniquely by the relation once the
heavy omission is chosen. Its difference in the omitted
entry from that of the model is at most
$4\|c-c_*\|/c_o$, by subtracting the two relations, where
$c_o$ tends to one. Choosing the normal tolerance with slack
gives the claimed row error. All uses of the quarter mass
and individual estimates have fixed positive tolerances.
Bounded product height and the exceptional equations were
handled in [the two-weight proof](pair-limit.md#1-four-directions-and-their-heights)
and §1 above.

## 5. All four weights near one

Use the three partitions and oriented differences $d_i$ of the
[two-slot estimate](../hadamard-intermediate/split-mass.md).
Exactly equal weights would force full rows throughout,
impossible in rank three. Denote by $x_i$ the sum of
$v_p(e)\log p$ in partition $i$, and by $g_i$ its gap
contribution. Each $x_i/H$ is arbitrarily close to $1/3$
by the boundary estimate for the three limiting vertices.
With $c_{\min}=\min c_j$,
$$
               d_i x_i\le g_i\le d_i x_i/c_{\min} .
$$
Write $d=\max d_i>0$ and $G=\sum g_i$. Thus any partition
with $d_i>\delta d$ has $g_i/G$ bounded below in terms of
$\delta>0$ for sufficiently close weights. The bounded $G$
case is [effectively finite](../hadamard-intermediate/split-mass.md#1-aggregate-heights-and-the-bounded-gap-case).

For small enough spread and large enough $G$, the
[ordinary signs](../hadamard-intermediate/root-signs.md)
force at least four primes in each such partition, and at
least six there if either positive slot is a corner.
Since the other two partitions each require a prime, just
one partition has $d_i>\delta d$ and its positive slots are
the two edges. Each edge occurs as an omission in exactly
two primes, with opposite corner ratio signs, and each
other partition has one prime. The two-slot and sign estimates
give the share $1/4+o(1)$ of this partition's gap to each of
the four primes. Since the relative gap at slot $o$ is $d/c_o$,
their shares of $H$ are therefore arbitrarily close to $1/12$.

In the slot order of (1) the main partition is
$(-1,-1,1,1)$. The other two absolute differences are
$|c_1-c_2\pm(c_3-c_4)|$ with slots now numbered from one.
Thus both within-pair differences are at most $\delta d$.
Since the maximum weight is one, taking $t=1-d/2$ gives
$\|c-c_*\|\le2\delta d$ for small $\delta$. Reverse the main
partition to get the orientations of (1). The same subtraction
as in §4 gives the row error, and the two singleton rows
approach their indicated vertices. Choose $\delta$ small
compared with $\epsilon$ and then take the spread sufficiently
small and the height sufficiently large, all effectively.

The two end neighborhoods can be fixed before applying §3
to the remaining compact set. In (1) the two repeated rows
remain distinct even as $t$ approaches one, since they omit
different slots. In (2) their opposite fourth signs distinguish
them with the second slot fixed. The singleton neighborhoods
are disjoint from one another and from the repeated rows by
the extreme coordinates. This proves §2.
