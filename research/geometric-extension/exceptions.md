# Which curves can affect the simultaneous rank bounds?

**2026-12-31. AI-generated proposed proof, unrefereed.**
This note uses the published height theorems of Ge and
Silverman. It is independent of the low-genus classification
proposed for the magic-square surface and of any general
finiteness assumption for rational grids.

Let $U$ be the open parameter plane with $\rho,T$ finite,
all $b_{ij}=-i-j\rho$ distinct and $T$ different from each
$b_{ij}$. For an algebraic parameter set
$$
 L=\mathbf Q\big(\rho,T,\,\sqrt{T-b_{ij}}:i,j=-1,0,1\big).
$$
Let $J_\rho,J_\rho^+$ be the [two normalized slope
Jacobians](monodromy.md). For each [family of copies](amplification.md#1-which-points-are-compared)
use its $k$ marked point classes on the representative
Jacobian and, for the two T families, also the respective
infinity section. Let $r_F$ be the rank of these points
modulo torsion and $k_F$ the number of copies. Define
$$
 w_m=\sum_{F\text{ of size }m} k_F r_F ,
$$
where size $m$ counts the cells in a single subset.

**Theorem.** Apart from finitely many horizontal curves
specified in §1 and a set of bounded absolute height, every
algebraic parameter in $U$ satisfies
$$
 \begin{aligned}
 w_4&\ge342,\qquad w_3+w_4\ge526,\\
 r_F&\ge k_F\qquad(m\ge5).
 \end{aligned}                                                       \tag{1}
$$
Consequently
$$
 \operatorname{rank}J_\rho(L)\ge523,\qquad
 \operatorname{rank}J_\rho^+(L)\ge894 .
$$
With any fixed bound on $[\mathbf Q(\rho,T):\mathbf Q]$
the bounded-height exception becomes finite. In particular the
assertion is nonvacuous on the Zariski-dense set of rational
parameter pairs, for which $[L:\mathbf Q]\le512$. This statement
allows algebraic roots. For rational grids, use the rational
twists and the stronger local bounds in [the rank calculation](amplification.md)
to get $535$ and $906$ over $\mathbf Q$ with the same exceptions.

## 1. A generic-rank test defining the curves

On each irreducible horizontal curve $\Gamma\subset U$ over
$\overline{\mathbf Q}$, take its normalization and a finite
cover giving the nine roots. Use the following ranks over
the function field.

* For all families except the eight collinear triples compute
  the rank of the indicated points modulo torsion.
* On those triples pass to a further finite cover giving the
  square roots of the steps and use the constant model
  $\mathcal E:y^2=x^3-x$. Compute rank modulo **constant maps**.
  The kernel consists of integer combinations of maps to
  $\mathcal E$ which have degree zero.

These ranks are unchanged on further finite covers or by
choosing another lift. The root signs only change the individual
point signs up to torsion. On each isotrivial family the same
scaling applies to all its copies.

Take exactly the curves where (1) fails for these function-field
ranks. There are only finitely many. Indeed the counting in
[§2 of the rank calculation](amplification.md#2-counting-copies-and-the-possible-single-loss)
works verbatim with constants allowed on the eight triples.
Failure requires one of the following configurations.

* A moving relation in a family of dimension at least two.
* Two independent moving relations in the elliptic families.
* A moving elliptic relation and a further relation expressing
  a nonzero multiple of one infinity section in terms of the
  moving points of its own T family.

Each configuration puts the lifted curve in a quotient of
dimension at least two at a point constant modulo torsion.
For the last case append only the infinity section used there.
Thus every curve in this test occurs in the finite collection
from [§3 of the relative theorem](relative.md#3-an-intrinsic-description-of-the-exceptional-curves).

Conversely on each of the finitely many horizontal curves
in that collection which passes (1), the specialized ranks
are at least these function-field ranks away from a set of
bounded height. For the nonconstant families the geometric
constant part vanishes by [monodromy](monodromy.md). Apply
[Silverman's specialization theorem](https://swc-math.github.io/aws/2024/2024SilvermanLecture4Slides.pdf#page=2)
on the fixed normalized covering curve. Injectivity preserves
independence modulo torsion by clearing the torsion order.
For the constant families the same assertion follows from
the ratio of heights on a fixed curve. After division by
a degree-one height on the base, the height pairing tends
to the degree pairing, by polarization. This latter matrix
is positive semidefinite and rational. Its real kernel has
a rational basis and hence consists exactly of the span
of the constant combinations. A positive definite principal
minor of full rank modulo constants stays positive definite
for sufficiently large height. This is the argument of
[the joint calculation, equation (4)](joint.md#3-the-exceptional-curves-for-the-two-triples).
The heights of $\rho,T$ are bounded above by a linear function
of the chosen base height. There are only finitely many fixed
covers in this step, so the exceptional height remains bounded.

The finitely many smooth slopes possibly omitted in setting up
the relative theorem cost no curves in (1). At each fixed slope
the nine roots over $\overline{\mathbf Q}(T)$ have independent
square classes. Each moving map is nonconstant, and the maps
in a family have distinct sign characters, hence are independent
modulo constants. Indeed a constant combination is fixed by
the sign group. Projecting onto any of its nontrivial characters
by a signed sum would make the corresponding map torsion.
The preceding degree-pairing argument works for any fixed
abelian variety using a symmetric ample divisor. It gives
all moving ranks there, which suffice even if one ignores
the infinity sections. This completes the proof of (1).

## 2. A direct test at the nine lines

Here is a sufficient test to discard a proposed exceptional
curve without computing any Jacobian ranks. On the normalization
of its projective closure count the labels $a$ for which
$T-b_a$ has a zero of **odd** order at a place with finite
slope and nine distinct labels. If at least eight labels
pass, (1) holds generically, with the stronger values
$$
 r_F=k_F+1\ \text{on both T families},\qquad
 r_F=k_F\ \text{on every other family}.                       \tag{2}
$$

At such a place all other cell functions are units. The sign
group on the root cover contains the individual sign change
for this cell by inertia. This persists on adjoining the
square roots of the steps since these are units there.
The resulting characters in each family are nontrivial
and pairwise distinct. Indeed all subsets in a family have
the same size, so two different ones differ at at least
two labels. Both infinity sections have trivial character
and are generically nontorsion by [the relative calculation](relative.md#2-verification-of-the-period-dimensions).

Each marked class itself is nontorsion over this function
field. Every subset contains a passing cell. At its indicated
zero the point specializes to a branch and hence the class
to two-torsion in the smooth Jacobian. If the class were
torsion its double would vanish identically, since finite
torsion in characteristic zero is étale on the smooth family.
But doubling a class $[P-W]$ based at a branch gives
$[P-\iota P]$ for the hyperelliptic involution $\iota$.
If this vanishes, $P=\iota P$ by injectivity of the Abel
map in positive genus. This contradicts the generic
nonbranch condition. On a collinear triple the same
specialization shows directly that the normalized map to
$\mathcal E$ is nonconstant. Its abscissa reaches a branch
at the chosen zero and is generically off the branches.
Projecting by the individual characters as in §1 therefore
proves (2).

For instance the line $T=20+5\rho$ passes at all nine labels.
The nine simple zeros $-(20+i)/(5+j)$ are distinct, all
less than $-2$, and no two grid labels can collide there.
Thus for **all but finitely many rational** $\rho$ on this
line, the ranks over $L$ are at least $531$ and $902$,
respectively, gaining four copies on each T family.
This follows by applying the fixed-curve specialization
argument to (2). Taking $0<\rho<1/2$ gives infinitely many
actual positive, distinct algebraic grids on this line.

## 3. Extra restrictions for infinitely many rational grids

For the rational-grid consequence one may further discard
curves by the following independent genus test. Let $g_0$
be the genus of the normalization of $\Gamma$. At **all**
places, including bad slopes and poles, count once each place
where the nine orders of $T-b_a$ do not have identical parity.
Write $s$ for this count. Only
$$
 (g_0=0,\ s\le4)\qquad\text{or}\qquad (g_0=1,\ s=0)            \tag{3}
$$
could support infinitely many rational grids.

Indeed the projective nine-root surface above $\Gamma$
adjoins the square roots of the ratios $(T-b_a)/T$.
On any normalized component of degree $d$ this is a
multiquadratic cover with ramification index two precisely
at the $s$ places. Locally over $\mathbf C$ units have
square roots and the valuation parity determines the
square class. By Riemann–Hurwitz its genus $g$ satisfies
$$
 2g-2=d(2g_0-2+s/2).
$$
Outside (3), Faltings on each component over a field of
definition leaves only finitely many rational points.
The degree of each component over the parameter curve is also
controlled. For $g_0=0$ the parity vectors of the eight ratios
are supported on $s$ places and have even weight. Over
$\mathbf C(\mathbf P^1)$ parity determines the square class
since degree-zero divisors are principal. Hence the space of
the eight square classes has dimension at most
$\max(0,s-1)\le3$, giving $d\le8$. For $g_0=1$ with $s=0$,
sending a class with even divisor to the class of half its
divisor injects this space into $\operatorname{Pic}^0[2]$.
The kernel is trivial because the constants are algebraically
closed. Thus $d\le4$ in this case. In particular, at least
five of the eight independent square-class conditions of
the ambient parameter plane must become redundant on any
possible exceptional curve supporting infinitely many grids.

Thus the rational rank bounds require the additional
[curve hypothesis](relative.md#4-rational-grids-and-the-additional-curve-hypothesis)
only for the finitely many horizontal curves simultaneously
failing (1) generically and satisfying (3). The test specifies
these curves intrinsically. It supplies no upper bound on
their plane degrees or algorithm for listing all of them.

## 4. No parameter line survives the genus test

On a vertical line in $U$ the nine distinct labels give
nine distinct branch points, so $s=9$.
On a horizontal line $T=c+d\rho$ meeting $U$, all nine
cell functions are nonzero linear forms in homogeneous
coordinates on the slope line after clearing the common
denominator. Each zero, including at infinity, contributes
to $s$ unless all nine vanish there, which is impossible.
Distinct zeros correspond exactly to the distinct unoriented
lines from $P=(-c,-d)$ to the nine cells $(i,j)$ in the
coefficient plane. Here $P$ is not a cell since the line
meets $U$.

Suppose these nine cells lie on at most four lines through
$P$. At least one line contains three cells. Such lines are
the three rows, three columns and two long diagonals. Any
two are parallel or meet at a cell, so exactly one can pass
through $P$. The remaining six cells must occur in three
pairs on the other lines.

If the triple is a row, each pair joins the two remaining
rows. Projection from $P$ between them induces an affine
bijection of $\{-1,0,1\}$, whose slope must be $1$ or $-1$.
The slope is the ratio of the signed distances of the two
rows from the first. It cannot be $1$, and $-1$ requires
the first row to be the middle one. Then the bijection
$x\mapsto 2P_x-x$ forces $P_x=0$, making $P$ a cell.
Columns are identical by transposition.

For a diagonal use symmetry to take $P=(a,a)$.
The six other cells give the following values of
$(i+j-2a)/(i-j)$, constant precisely along each line
through $P$ other than the diagonal,
$$
 \pm a,\qquad \pm(1-2a),\qquad \pm(1+2a).
$$
Three distinct values occurring twice would form a
three-element set invariant under negation, hence contain
zero. But $a=0$ makes $P$ a cell and $a=\pm1/2$ gives
five distinct values. Thus $s\ge5$ on every such parameter
line, proving the claim.
