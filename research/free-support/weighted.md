# A uniform effective lower bound on weight outside four directions

**2026-12-29. Proposed AI-generated proof, unrefereed.** The proof
uses the two finite calculations at three, and in the two-to-two
case [Long's endpoint obstruction][Long]. There is no assumption
on Gaussian rank, on the number of primes or on the magnitudes
of the intermediate indices in the main theorem.

## 1. Statement

Use the [signed primitive grid](vertex-norms.md#1-statement) with
center root $e$. Suppose the product of the two opposite outer
root gcds on the axis with midpoints $1\pm a$ is square. The
[axial double cover](full-labels.md#2-a-product-identity) therefore
has a rational lift with $h_+h_-=\Re(Z_c Z_d)$. We may interchange
the axes throughout by exchanging $a,b$ and negating $d$.

Use the [lifted boundary graph](intermediate.md#2-a-lifted-graph-and-its-local-orders)
on this one cover. Each full direction is a sign vector up to
reversal and has two geometric lifts per orientation. When
$n_c=-n_d$ the direction is matching. Distinguish the two
lifts there by the sign of $h_\delta/Z_a^{n_a}$, with
$\delta=n_a n_c$. The two lifts of a nonmatching direction
will always be treated together.

Fix four distinct directions. Select both lifts of each except
where a single sign is specified below. Use both orientations.

* **Four of one parity.** Specify one sign at each of the two
  matching directions.
* **Three of one parity and one of the other.** Specify one
  sign at one matching majority direction.
* **Two of each parity.** Specify one sign at one matching
  direction among the four. The statement here requires such
  a direction to exist.

For each $p^k\parallel e$ distribute weight $k\log p$ according
to the position of its lifted row on the graph. In a full row assign the entire
weight to its lifted vertex. In a nonfull row write the pole vector
divided by $k$ as $\alpha n+(1-\alpha)n'$, where $n,n'$ agree
in three slots and differ in the exceptional slot. Assign fractions
$\alpha,1-\alpha$ of the weight to the two endpoints of the
**actual lifted interval**. This includes the equal split at a
zero index. At a matching endpoint $n$ of a nonfull interval,
$h_\delta/Z_a^{n_a}$ still reduces to its sign. Indeed in
[the square identity](axial-boundary.md#2-splitting-on-the-surface)
each correction after division by $Z_a^{2n_a}$ has positive
order. It contains two different slots and only one slot can
fail to have the prescribed full order. This applies also at
the farther endpoint. Complex conjugation pairs the orientations
with equal signs.

Write $E_{\rm out}$ for the sum assigned to unselected lifts.
The total assigned weight is $\log e$.

**Theorem.** There is an effective absolute constant $C$ such that
$$
                       E_{\rm out}\ge (\log e)/30000-C .               \tag{1}
$$
In particular exact support in any one of these patterns is
effectively finite. In the three-to-one case this admits all
three intervals joining the minority to the majority directions,
with arbitrary mixtures of full, balanced and intermediate rows,
subject to the one prescribed sign. The [full-row version](three-to-one.md)
is the vertex case. For this three-to-one pattern a separate
[integer argument](../axial-mixed/intermediate.md) now rules out
$E_{\rm out}=0$ at every height. Inequality (1) also controls
positive weight outside the pattern.

**Corollary for four primes.** Suppose all four outer gcds are
squares and at most four distinct primes divide $e$. At each
$p^k\parallel e$ let $m_p$ denote the smallest absolute Gaussian
index in its row. There is an effective $C'$ with
$$
                 \sum_{p^k\parallel e}(k-m_p)\log p
                     \ge (\log e)/15000-C'.                          \tag{2}
$$
Thus the product of the four central pair gcds is at least a
positive effective constant times $e^{1/15000}$. Indeed the
[local index spectrum](../prime-support/block-balance.md#3-exact-local-valuation-spectrum)
gives $p$-order $k-|m|$ in a central pair gcd for index $m$.
The common divisor of the two integer roots is the common
divisor at odd primes of the two coordinates of $eZ_j$, whose
Gaussian orders at the conjugate places are $k\pm m$.
Only the smallest magnitude can contribute.

With just one square axial product, (2) holds if some choice
of nearest endpoints avoids both patterns below, using the
axis of that product. Ties at a zero index may be broken
separately for each prime.

* The four nonmatching directions occur.
* Three directions of one parity occur. The two nonmatching
  directions each have one prime, and the matching one has
  two primes of opposite signs on the cover.

In particular (2) holds with just one square axial product
when the nearest directions have rank four or there are at
most three primes. Indeed both exceptional patterns need four
primes, and the four nonmatching directions satisfy $n_c=n_d$.
These are the same exceptional patterns as in the
[one-axis separation](one-axis.md#1-statement). Here the
conclusion is effective even on the exceptional curves of
that separation, provided the two patterns are avoided.

To prove this choose nearest endpoints. With four different
directions there is one prime per direction. In the four-to-zero
and three-to-one cases the required signs are automatic. In
the two-to-two case a matching direction exists unless the
first exception occurs.

With exactly three directions of one parity, a matching
direction occurs among them. If any such direction has a
common sign, use that sign and complete to a three-to-one
set by adding a direction of the opposite parity. Otherwise
each matching direction requires two primes of opposite signs,
forcing the second exception. In all remaining cases there
are at most two directions per parity and at most three in
total. Some parity has at most one direction. Add a vacant
matching direction of that parity for the specified sign and
complete to a two-to-two set.

If both axes are available, interchanging axes exchanges
matching and nonmatching directions and changes the parity
of every direction. Thus the first exception becomes four
matching directions, and in the second the two singletons
become matching. In every required case all chosen nearest
endpoints are therefore selected.
The total weight assigned to the farther endpoints is exactly
half the left side of (2). Apply (1).

## 2. Positive boundary divisors and the height comparison

For four directions of one parity use the weights in
[the first specialization](mod-three.md#3-specialization-preserves-the-boundary-restriction).
For three to one use [the second weights](three-to-one.md#3-specialization-and-connectedness).
For two to two put the parity of the spare sign first, and
use the second construction with **five** rows and **four**
columns. Here the available rows comprise two whole directions
and one spare, and the columns two whole directions. All row
sums are four. The column sums are five apart from at most one
pair $4,6$. Thus $MM^{\mathsf T}\mathbf1\ge20\mathbf1$ by the
same calculation as there. This again gives positive
intersections with every strict component. In each pattern
put the endpoint average on each conic.

Write $P$ for this divisor. Its role is in specialization.
For the height calculation use a divisor $H$ with the **same
support**, still taking averages at conics, and simpler weights
at the unselected vertices. The selected weights remain zero.
Let $L$ be the pulled-back root hyperplane, $L^2=128$. The
[intersection formula](axial-boundary.md#4-a-criterion-for-arbitrary-sets-of-full-directions)
gives the table.

| Pattern | Unselected weights on first side | On second side | $H^2$ | $H\cdot L$ |
| --- | --- | --- | --- | --- |
| Four to zero | $2$ | As for $P$ with the factor $17/18$ omitted | 8 | 96 |
| Three to one | $3/2$ | $1$ | 6 | 84 |
| Two to two | $1$ | $1$ | 8 | 72 |

Let $g$ be linear on each interval with these vertex weights.
We have
$$
         \sum_{p^k\parallel e} k\log p\,g(x_p)
                         \le 2 E_{\rm out},
$$
where $x_p$ is the actual graph position.

Put $\eta=1/15000$. Apply the
[section inequality](intermediate.md#3-section-inequality)
on this single cover to $g-\eta$. Indeed $H-\eta L$ has
positive square and positive intersection with $L$ by the
table. This gives (1) off a computable proper equation.
Work on the lifted surface before taking the norm. Decompose
the equation geometrically and handle isolated and singular
points directly. On any remaining curve $T$ meeting the affine
chart the intersections with $P$ and $H$ are either both
positive or both zero.

**Uniform degree comparison.** If $h=H\cdot T>0$ and
$d=L\cdot T>0$, then $h>\eta d$. To prove it, work in
characteristic zero on the normalization of the axial double
cover over the fully resolved signed surface. In addition
to the [boundary description](mod-three.md#3-specialization-preserves-the-boundary-restriction)
we need the [canonical class of the resolution](../surface-approach/cubics.md#1-removing-low-degree-curves),
three times the root hyperplane. The only possible branch
curves of this double cover are among the disjoint exceptional
conics over affine nodes, since $f_+$ has even order elsewhere
by [the axial calculation](axial-boundary.md#2-splitting-on-the-surface).
After removing squares in the local rings the cover is smooth,
locally étale or given by a simple square root of one parameter
times a unit. The ramification curves $R_i$ have square $-1$
since $2R_i$ pulls back a curve of square $-2$ under a double
cover. They are orthogonal to $H,L$. The canonical class
upstairs is $3L+\sum R_i$ by the ramification formula.

Use the strict transform of $T$, with $m_i=T\cdot R_i\ge0$.
Adjunction and nonnegative arithmetic genus give
$$
  T_0=T+\sum m_iR_i,\qquad
  T_0^2=T^2+\sum m_i^2\ge -2-3d+\sum(m_i^2-m_i)\ge-2-3d .
$$
If $0<h\le\eta d$, project $T_0$ onto the span of $H,L$.
The orthogonal complement is negative definite by the Hodge
index theorem. Inverting the two-by-two intersection matrix,
with $b=H\cdot L$, gives
$$
 T_0^2\le -\frac{H^2d^2-2bhd+128h^2}{b^2-128H^2}
               \le -d^2/1051 .
$$
For the last inequality use each row of the table and
$(H^2-2b/15000)/(b^2-128H^2)\ge1/1051$.
Thus $d\le3153$ by integrality. But $4H$ is integral,
so $h\ge1/4>3153/15000$, a contradiction.

It follows that for each curve with $P\cdot T>0$ the divisor
$H-\eta L$ still has positive degree on its normalization.
A sufficiently divisible large multiple of the restricted
divisor has a nonzero section $f$ by curve Riemann–Roch. It is
regular away from the boundary. The same product formula gives
(1) away from the finitely many zeros of this section.

Here are details on effectiveness in the last step. Work over
a number field defining the normalization, the morphism and the
section. At a chart with boundary equations $t_i$ and integral
coefficients $a_i$ of the multiple, $f\prod t_i^{a_i}$ is regular
on the inverse image chart. For a finite place these functions
are bounded by computable denominator constants, one almost
everywhere, using projective coordinates on the normalization
as in the [boundary section proof](../four-prime-curves/boundary.md#1-functions-on-the-boundary).
One can also take a monic equation over the affine chart of
$T$ since normalization is finite there. Clear constant
denominators in these equations and the chart cover. At each
center prime choose an integral boundary chart containing the
reduction of the point before evaluating the monic equations.
The chart gives the orders of the $t_i$ by linear interpolation,
including the lifted labels. Thus the local pole bound divided by
the multiplier is $k(g(x_p)-\eta)$ up to these constants.
At other places use the monic equation for $f$ over the affine
signed-root ring restricted to the curve. This bounds all
remaining contributions including the archimedean ones.
The constants can be combined over the finite lists of curves,
points and patterns. It remains to rule out $P\cdot T=0$
for curves containing a proper grid with the indicated axial lift.

## 3. Curves of degree zero against the boundary divisor

Such a curve avoids every unselected strict component and every
positive-weight conic in characteristic zero. It may now meet
a conic whose **two** endpoints are selected. The specialization
argument of [the three-to-one proof](three-to-one.md#3-specialization-and-connectedness)
applies verbatim with these zero-weight conics allowed. The
generic degree against $P$ is zero, which is all that argument
uses about the generic curve. Its conclusion about the support
of the special cycle holds above **every odd prime**. The four
slopes of the boundary stay distinct, the eight affine linear
radicands stay distinct, and the splitting and gluing use only
units and divisions by two on the boundary charts. At primes
dividing the center the grid still gives a section of the proper
model by the valuative criterion, though it can meet the boundary.

**Two to two.** For clarity in this case, to use connectedness
above a center prime one needs an affine component of the special
fiber. Such a component always exists. The total degree against
$L$ is positive by flatness, the strict components cannot occur
by positivity against $P$, and every conic has degree zero
against $L$. Connectedness then excludes all positive-weight
conic components exactly as in the cited proof. Thus every
specialization of the grid lies outside the support of $P$.
In particular at each center prime its full direction or both
endpoints of its nonfull row belong to the two-to-two set.
This contradicts [Long's balanced-directions theorem][Long],
which includes intermediate rows.

**Three to one.** The special-fiber proof at three still works.
The two certified functions have values in $\mathbf F_3$ at
the grid specialization since all their arguments are rational
and integral at three. The [norm gcd calculation](three-to-one.md#6-certificate-specification-and-verification)
checks all nine pairs of constants, including when some of
the four $R_j$ differ modulo three. It follows as there that
the degree $m$ against the minority parity divisor is half
the degree $d_0$ against $L$.

It remains to check $m\le d_0/4$ on the generic curve with
possible contacts on the intervals. At any boundary branch
let $k$ be its local hyperplane multiplicity, and write its
normalized pole vector as $\alpha s+(1-\alpha)s_j$ with $s$
the minority direction and $s_j$ the majority neighbor
differing in slot $j$. Allow $\alpha=0,1$. This is precisely
the boundary chart rule, and the local minority degree is
$k\alpha$ by the midpoint coefficient. Of the [three forms](three-to-one.md#2-two-degrees-on-a-fixed-curve)
the one omitting $j$ has order at least $2k$. Each other form
has order at least $2k(2\alpha-1)$ by using the inverse phase
sum with the signs of $s$. Thus their product has order at
least $2k(4\alpha-1)$. It is regular on the affine chart and
nonzero at a proper grid. Summing these bounds proves
$4m\le d_0$, the required contradiction.

**Four of one parity.** All conics have positive weight.
The [modulo-three certificate](mod-three.md#5-the-finite-certificate)
therefore applies as soon as its functions separate the affine
specialization locally. In addition to
[the four expansions there](mod-three.md#6-the-four-affine-expansions)
we must check the following possibilities. Write
$D=(R_c-R_d)/2$ and $w=(R_c+R_d)/2$ as there.
At a grid modulo three $a=b=0$ and $R_j=\pm1$. Since
$R_a\pm D=p_\pm^2$, if $D=0$ then $R_a=1$, $w=\pm1$
and $R_b=\pm1$. The old four quadratic expansions still apply
after replacing $b$ by $-b$ if needed and changing the sign of
$\sigma$ if needed. Indeed $w$ is multiplied by its residue
sign in both $2UV=-ab/w$ and $\sigma=\epsilon R_b U w/r$,
and $W=w^2+a^2$ is unchanged. The sign of $R_b$ only affects
$\sigma$.

If $D\ne0$, one of $p_+,p_-$ vanishes and the other is a unit.
Then $R_a=-1$, $w=A=r=W=\sigma=0$ and $V=\pm1$ at the point.
Even at $r=0$, the identity $\sigma=\pm\epsilon R_b U C(Z_c/Z_d)$
from [the regularity calculation](mod-three.md) applies, where
$C(Z)=(Z+Z^{-1})/2$.
The affine cover is smooth there since the nonzero radical
locally defines the cover by an étale equation. The parameters
$a,b$ are regular. Their linear terms are detected by $A,V$.
In fact $2A\Im Z_a=a$ with $\Im Z_a$ a unit, where the
imaginary part denotes the usual linear combination of signed
roots. Also
$$
             r^2=R_a^2-D^2=b^2+O((a,b)^3).
$$
Hence $r$ has linear term $\pm b$ and
$dr=4V\,dV$ at $A=0$. The variable $W$ has zero differential.
At $A=0,V=1,W=\sigma=0$ the three polynomials of that certificate
have derivative matrix in $A,V,\sigma$
$$
                 \begin{pmatrix}0&1&2\\2&1&1\\2&0&0\end{pmatrix},
$$
as checked in [the same verifier](verify.py). It is invertible.
Simultaneous negation of $A,V,\sigma$ covers $V=-1$. Thus
the three functions detect both independent differentials,
and again no special curve through this point can have all
three functions constant. This finishes (1).

[Long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/balanced-directions.md
