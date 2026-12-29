# Five growing widths with six center primes

**Proposed results, 2026-12-29. AI-generated and unrefereed.**
Use the [six-prime theorem](six.md) for primitive grids of Gaussian
rank three, with center root $e$. The width at $p^k\parallel e$
is the denominator of its normalized row, equivalently $k$ divided
by the gcd of the four Gaussian indices.

**Theorem.** For every fixed $K_0$ one can effectively bound $e$
for the grids with six center primes in which **either repeated
row has width at most $K_0$**. In particular a balanced repeated
row is excluded above an effective bound. Every nonfull singleton
also has width greater than $K_0$ for large enough $e$.

Together with the [exact paired](../paired-wide/) and
[exact three-weight](equality-uniform.md) results this leaves
**at most one full prime**. Alternatively this last assertion
follows from the [corner gcd condition](progressions.md).
Thus five of the six exponents tend to infinity effectively.
For any $\epsilon>0$ the product of the five corresponding
distinct primes is below $e^\epsilon$ above an effective bound.
In the absence of a full prime this holds for the whole radical.
In fact each repeated width $b$ satisfies $b=o(\log e)$
effectively, despite tending to infinity. Write the two prime
exponents as $b u,b v$. If $b\ge c\log e$ for fixed $c>0$,
the distinct integer powers $p^u,q^v$ are bounded by
$\exp(1/c)$. The ratio of their logarithms cannot approach one,
contrary to the individual shares for the repeated row.

There is an effective search with $O_\epsilon(X^\epsilon)$
candidates for **all** rank-three grids with at most six center
primes and $e\le X$. It needs no enumeration of the possible
large base prime of a full row. See §6. The estimates leave the
case of growing widths open.

The key is a stronger statement at every **fixed rational interior**
parameter. If the rows approach that model, the displacement of
the normal from the model line is negligible compared with its
displacement from the fixed point. We use the small character
of the rational point, including its nonfull rays in the arithmetic
interpolation. At a singleton just one ordinary sign at its one
prime suffices to give a strict saving.

## 1. The small character

Take either [model](six.md#2-statement-for-moving-weights) at
a fixed rational $0<\tau<1$. Write $h$ for its primitive
nonnegative integral normal, $S=\sum_j h_j$. Use the four
oriented model rows $r_i^0$, two singletons $s$ and two
repeated rows $q$, with the following multiplicities
**per orientation**. Here $o$ is the omission at $q$.
$$
 m_s=2S,\qquad m_q=4h_o,\qquad M=\sum_i m_i .
$$
The target share of $\log e$ for the **whole group** $i$ is
$m_i/M$, by substitution in the two models.

Use the actual rows $r_i$ oriented as in the model. Suppose
these are close to $r_i^0$, with the specified three exact
extremes at each repeated row, and that the actual group
shares $w_i$ are close to $m_i/M$. Use the signed roots $Z_j$
after the switches. Put
$$
 Y=Z^h,\qquad y=Y(P),\qquad z^L=y,\qquad
 \lambda_i=|h\cdot r_i|/L,\qquad
 H=\log e,\quad G=H\sum_i w_i\lambda_i .
$$
Here $P$ denotes the grid, $L$ is a fixed positive integer
divisible by every positive $h_j$, and we may choose any root
$z$. At a place above $p$ of group $i$ the absolute order
of $z$ is $k\lambda_i$, normalizing $v(p)=1$. All conjugates
have modulus one, and its absolute logarithmic height is $G/2$.
We may take $G$ larger than any fixed effective bound. Otherwise
$y$ belongs to a computable finite list of Gaussian rationals
and [fixed-curve finiteness](six.md#1-on-a-fixed-curve) applies.
The character is nonconstant by its orders on full sign curves.

**Claim.** Given any rational $\delta>0$, in sufficiently small
neighborhoods as above and for sufficiently large $e$,
$$
             \max_s\lambda_s < \delta\max_i\lambda_i .       \tag{1}
$$
The neighborhoods and height bound are effective. We prove
this without any assumption on the relative denominators of the
two repeated rows.

## 2. A connected generic fiber and its points

Use algebraically closed constants of characteristic zero.
Consider the generic fiber of $Y$ on the signed surface.
We give details of the boundary charts since strict cuts need
a different local parameter from full directions.

At an oriented strict cut let the omitted entry be $m/b$ in
lowest terms, $|m|<b$, taking $b=1$ for zero. Let $s_j$ be
the three extreme signs and set $s_o=1$. At an oriented full
vertex use all four signs $s_j$ and take $b=1,m=s_o$ for any
chosen $o$ of positive weight. Take $l\ne o$ and write
$$
 u=Z_l^{-s_l}=T^b,\qquad
 X_j=u Z_j^{s_j},\qquad X_l=1,\qquad
 X_o=T^{b-s_o m} U .
$$
For $j\ne l,o$ write $D_j=A_jD_l+B_jD_o$. As in the
[local chart](local.md#3-crossing-an-edge-or-going-to-infinity),
$$
\begin{aligned}
 X_j^2-u^4/X_j^2
   &=s_js_l A_j(1-u^4)+s_js_o B_j(X_o^2-u^4/X_o^2),\\
 Y &= U^{s_o h_o}\prod_{j\ne l,o} X_j^{s_j h_j}.
\end{aligned}                                                    \tag{2}
$$
The powers of $T$ in the second equation cancel by
$h\cdot r_i^0=0$.

At a strict cut first leave $U$ transcendental. At $T=0$
the two $X_j$ have independent signs with squares $s_js_l A_j$.
Implicit expansion embeds the surface field into
$\mathbf C(U)((T))$, since $u,X_o$ are algebraically independent
and the surface is integral of dimension two. The residue of
$Y$ is a nonzero constant times $U^{h_o}$. Thus the relative
algebraic closure of $\mathbf C(Y)$ in the surface field
injects by reduction into $\mathbf C(U)$ over that power map.
Indeed the valuation is trivial on the base and hence on its
algebraic extensions. Every nontrivial intermediate field of
the cyclic power map would supply a $d$th root of $Y$ for some
$d>1$. This cannot happen. For instance at a full sign divisor,
the order of such a root would have to be integral, and after
removing that power of an ordinary parameter its residue to the
$d$th power would be the product of the ordinary ratios to
exponents $s_j h_j$ for $j\ne l$. On the full sign curve each
ratio has simple zeros over its own offset zero where the other
ratios are units, by the three independent square roots in
[the vertex calculation](local.md#2-a-positive-vertex-and-its-ordinary-ratios).
Thus $d$ divides each $h_j$ for $j\ne l$, and the order gives
$d\mid h_l$ too. This contradicts primitivity. In characteristic
zero this proves geometric integrality of the generic fiber.

Now fix generic $Y$. At a strict cut there are $4h_o$
choices in (2) at $T=0$, all simple. The $b$ choices of
$T$ over $u$ act freely on these choices, multiplying $U$
by the inverse $(b-m)$th power of a $b$th root of unity.
Indeed $b\mid h_o$ by orthogonality. They give $4h_o/b$
points on the normalization, each of pole multiplicity $b$
for the root hyperplane. More explicitly the series at a choice
give a place with value group containing $b,b-m$, hence with
uniformizer order one in $T$. Choices at the same place differ
only by a choice of $u^{1/b}$ in its completion. This proves
the multiplicity count $m_q$.

At a full vertex the leading ratios $X_j$ at $u=0$ lie on
the degree-eight cover of the offset ratio line given by
$X_j^2=s_js_l D_j/D_l$ in leading terms. Each slot has four
points over its zero, with simple vanishing in its own frame
and independent signs for the two other ordinary ratios.
The monomial in these ratios giving $Y$ has orders $s_o h_o$
at those four points for each $o$ (change the reference slot
if necessary). It has degree $4\sum_{s_o=1}h_o=2S$. Its
generic fiber is simple. Thus we get $m_s$ points each with
$b=1$, with $u$ a parameter by implicit expansion. This also
works with one zero weight.

Choose a fixed generic linear combination $R$ of the $Z_j$
and their inverses. At each point at infinity of the generic
fiber it has pole order the maximum absolute order of the
$Z_j$, since only finitely many cancellations must be avoided.
One may take integral coefficients. Thus its pole divisor $D$
has degree $d\ge 2M$, by the four groups in both orientations.

## 3. Specialization and arithmetic charts

Let $B$ be a large fixed integer. On the smooth projective
generic fiber use a basis $\Phi$ of $\mathcal L(BD)$, of
dimension $N=Bd+1-g$ with $g$ the genus. Take jets in $T$
of $T^{Bb}\Phi$ at the listed points. Initial segments of
total length at most $Bd-2g$ are independent by Riemann–Roch.
The basis may include $1$. As in the
[fixed basis construction](../paired-wide/near-zero.md#2-a-basis-with-independent-jets),
these choices can be made over the parameter field. The
generic affine fiber is smooth by generic smoothness on the
smooth locus and avoidance of the finitely many affine nodes.
Hence the entries are polynomials in the affine signed roots
over that field. They are integral over the polynomial ring
in $R$, and after multiplication by $R^{-B}$ integral over
the polynomial ring in $1/R$, by the pole condition. Clear
all coefficient denominators in these presentations by one
common polynomial scaling in $Y$. This preserves the jets up
to common scaling at generic $Y$. At an actual grid all
archimedean values are bounded for fixed $B$. At finite places
the cost of an entry is at most
$$
                 B\max(0,-v(R))+O_B(|v(y)|+1_v),              \tag{3}
$$
where $1_v$ is supported on a fixed finite set. This follows
by using the corresponding monic equation according as $R$ or
$1/R$ is integral. At a center prime the first term is at most
$Bk$ and elsewhere zero.

Use a variable $Z$ with $Y=Z^L$ and a fixed splitting cover
of its line for all the leading coefficients in (2) and the
full-vertex lists. Use a connected component over algebraically
closed constants and a fixed number field of definition including
all end constants. At either end put $v_0=Z$ or $1/Z$, and
$\varepsilon=1$ or $-1$ respectively. At a strict cut put
$U=v_0^{\varepsilon L/(s_o h_o)}V$. At a full vertex use
exactly the slots $o$ with $\varepsilon s_o=1$ and $h_o>0$,
with the same substitution. Replace $T$ by
$T'=T/v_0^C$ for a sufficiently large fixed integer $C$.
Then (2) has simple unit solutions in $v_0,T'$ at the origin.
Indeed the terms $X_o^2,u^4/X_o^2$ both vanish there, since
at a strict cut both original $T$ exponents are positive,
and at a full vertex $U$ contains a positive power of $v_0$.
The two ordinary squares have their specified values and
the last equation for $V^{s_oh_o}$ is a unit equation with
$h_o$ simple choices. At a full vertex the counts
$4\sum_{\varepsilon s_o=1}h_o=2S$ exhaust the points.
Consequently the splitting cover is split and unramified
at both ends. Jets at generic $Z$ are rational formulas on
this cover by (2). Using $T'$ instead of $T$ and the frame
$(T')^{Bb}$ changes jets by nonzero scalars for a fixed
reference slot. At a full vertex a change of reference gives
$u'=u/X_{l'}$, an invertible parameter change. Along with
the frame change this acts by an invertible triangular matrix
on each initial jet segment. Include all these finitely many
chart choices in the specialization below.

Freeze all the needed jets at one lift of $Z=z$. The indices
used below are bounded in terms of the fixed choices. The
independences persist away from a fixed finite list of $y$
by nonvanishing minors, as in the linked basis construction.
Exclude also zeros and poles of the necessary denominators,
scalings and branch values. These exclusions are effective
by algebraic function field operations and are covered by §1.

Here are the local assignments. For $\lambda_i>0$ orient
the model row and actual row together so that the actual
pole vector $kr_i$ has $h\cdot r_i<0$ over $Z=0$.
Use the opposite orientation over $Z=\infty$.
Let $n=k\lambda_i$. In the appropriate chart
$$
            v(v_0)=n,\qquad v(T')=k/b-Cn=n l_i,
            \qquad l_i=1/(b\lambda_i)-C .                    \tag{4}
$$
For a singleton with $\lambda_i>0$ the slot of the actual
omission necessarily has $h_o>0$ and $\varepsilon s_o=1$
in this orientation, by the character and the gap. It selects
one of the two signs of a ratio of ordinary roots with equal
absolute leading multipliers. Take $l$ and one other ordinary
slot for this ratio, using the corners at an edge omission.
The two values lie in $\mu_4$ by (2). Thus at each end and
each branch of the splitting cover we need **at most half**
the $m_s$ points. In fact only $2h_o$ choices are needed.
The sign is fixed separately at the two Gaussian places and
does not depend on a further extension. At a repeated row
we use all $m_q/b$ points. Groups of rate zero need no jets.

For clarity, these assignments hold for the convergent
expansions at the actual point. Take $v(T)=k/b$ by selecting
a root of $u$. The ordinary $X_j$ are units and the last
equation of (2) makes $V$ a unit. The ordinary ratios reduce
to the indicated leading choices. At a given extension the
actual lift of $z$ uses one branch of the splitting cover at
the end, which labels all the choices of the frozen columns.
Changing $T$ by a $b$th root of unity only rescales the
local parameter. The simple solutions of (2) give all the
possible unit tuples when $v_0,T'$ are small. Outside a fixed
finite set this follows by simple root lifting with unit
Jacobian. At the finitely many bad primes take $n$ sufficiently
large and $l_i>1$. The first two unit squares then agree with
their initial squares to order at least $n$, hence the units
are close to choices of the two roots. The equation for
$V^{s_o h_o}$ then puts $V$ close to one of its finitely many
initial roots by factoring the power difference. These
neighborhoods give unique solutions by the implicit equations
once $n$ exceeds a fixed effective constant. The same exhaustion
for the parameter cover follows by evaluating its distinct
unramified end expansions, whose number equals its degree.

In these charts $v_0^{C_B}(T')^{Bb}\Phi$ has regular series
for some fixed $C_B$. The polynomial presentations give Laurent
series with bounded negative exponents in each variable and
the negative $T'$ powers cancel by the generic pole bound.
All series just used have integral coefficients away from
finitely many fixed places. At the other places the loss in
valuation is at most linear in total index plus one. For
example, after solving the invertible constant linear part
of a polynomial implicit system the recursion uses at most
linearly many fixed factors in a coefficient of a given degree,
as in the [power series estimate](../paired-wide/near-equal.md#1-the-sixteen-choices-over-the-small-power).
This also gives the exponential conjugate and common denominator
bounds for the parameter cover. One may use rational expressions
in the implicit generators, factoring off any initial Laurent
powers before univariate inversion at the ends. All constants
here are effective.

## 4. A strict saving in interpolation

Suppose (1) fails, and put $\Lambda=G/H$. Define $a_i=1$
at a repeated row and $a_i=1/2$ at a singleton. For sufficiently
close shares and rows we have for a fixed computable $0<\theta<1/10$
$$
           \sum_{\lambda_i>0}\frac{a_i m_i}{b_i l_i}
                       \le (1-4\theta)M\Lambda ,              \tag{5}
$$
where $b_i$ is the integer $b$ of the chart, fixed by the
model row regardless of the actual width. Indeed
$1/(b_i l_i)=\lambda_i(1+O(\max_j\lambda_j))$.
The saving in $\sum m_i\lambda_i$ is at least
$\delta\min_s(m_s)\max_i\lambda_i/2$, and the errors
from using $M w_i$ instead of $m_i$ can be made arbitrarily
small compared with $\max_i\lambda_i$.

Choose $B$ large after fixing $\theta$, and set
$$
 Q=\left\lfloor (1+\theta)2B/\Lambda\right\rfloor,\qquad
 A=\lceil(1+\theta/4)Q\rceil,\qquad r=\lfloor\gamma Q\rfloor
$$
for sufficiently small fixed $\gamma>0$. We can take $Q$
arbitrarily large by shrinking the row neighborhoods. On the
splitting cover take vectors of $N$ functions with poles bounded
by $A$ times the infinity fiber. At each end in its regular
frame (multiply by $Z^{-A}$ at infinity), require the contraction
with each listed frozen jet of index $j\ge0$ at group $i$ to
vanish to order
$$
                         \max(0,\lceil Q-jl_i\rceil).
$$
Use the jets of the scaled series of §3. Only bounded indices
occur since $Q/l_i=O(B)$ by the positive lower bounds on the
group shares. The particular subsets of the frozen points may
depend on the end branch.

The first $r$ Taylor coefficients of the contraction with the
**constant** column $\Phi(P)$ at the chosen lift range over
all of $\mathbf C^r$. Indeed this column is nonzero by the
scaled constant function. Apply the
[dual differential and Wronskian argument](../hadamard-intermediate/interpolation.md#3-the-dual-differential).
At a pole level $k'=1,\ldots,Q$ the allowed principal parts
belong to the span of the first $\lceil(Q-k'+1)/l_i\rceil$
jets per listed point. Pair each branch over zero with any
branch over infinity, at complementary levels $k'$ and
$Q+1-k'$. The two lists have disjoint support on the frozen
fiber since they use opposite orientations of each group.
Their combined length is at most
$$
      (Q+1)\sum_{\lambda_i>0}\frac{a_i m_i}{b_i l_i}+O_h(1)
                  \le 2BM-2g\le Bd-2g .
$$
Here (5) absorbs rounding for large $B$ and small $\Lambda$.
Thus the two spans are disjoint by §3. For the constant span
of any putative dual differential, its two intersection
dimensions sum to at most its dimension. The cited Wronskian
inequality, divided by this dimension and the cover degree,
gives $A\le Q+r+O_B(1)$, impossible for $\gamma<\theta/8$
and large $Q$. This proves surjectivity. The strict saving
allows $A>Q$ here.

## 5. The product formula

Use the [arithmetic on a fixed cover](../paired-wide/near-equal.md#4-arithmetic-on-a-fixed-cover)
with parameter $Z$, actual value $z$ and the frozen columns
just obtained. The degree of $z$ is bounded, all its conjugates
have modulus one and the frozen entries are fixed algebraic
formulas of height $O_B(1+G)$. The end coefficients through
index $O(Q)$ have logarithmic sizes and common denominator
cost $O_B(Q)$ by §3. Consequently there is a vector $F$
satisfying the conditions and some $0\le j<r$ with
$$
                 I=\Pi(z)^j\Phi(P)^{\mathsf T}
                    (\partial_j F)(P_*)\ne0,
       \qquad \partial_j f=[v^j]f(Z(1+v)).
$$
Here $P_*$ is the chosen parameter lift, and $\Pi$ is a fixed
nonzero integer polynomial clearing the divided derivatives,
chosen before $\gamma$. Exclude its zeros as before. More
explicitly one uses the integral function field basis over
the $Z$-line from the cited construction, with polynomial
multipliers of degree at most $A$ adjusted for the pole costs.
The loss in dimension is bounded. Surjectivity leaves
codimension $\gg Q$ to avoid in $O_B(Q)$ unknowns after
passage to an integral number field basis of bounded degree.
The small-vector argument there gives algebraic integer
coefficients of logarithmic sizes $O_B(Q+G)$, and the same
bound for all archimedean logarithms from above. Its proof
only uses the common denominators for this step. We detail
the losses at bad primes below.

Take a center prime of positive rate and write $n=k\lambda_i$.
At each place, in the regular frame, the contraction with the
scaled column of §3 after the divided derivative has order
at least $Qn$ at good primes. Indeed the derivative acts
diagonally by integral binomial multipliers in the Laurent
expansion in $Z$, preserving the frozen conditions even at
infinity after using the original frame. Each term of index
$m$ in $T'$ earns
$$
              n\big(\max(0,\lceil Q-ml_i\rceil)+ml_i\big)
                           \ge Qn .
$$
At a fixed bad prime with $n$ sufficiently large the same
bound holds with loss $O_B(Q+1)$. To see this, in the
regular frame the coefficient of index $a\ge0$ of the
differentiated vector has valuation at least $-C'(a+Q+1)$
by §3 and the integral basis construction. Each frozen jet
in the bounded range is integral up to a fixed loss by the
scaling in §3. For the tail the loss at jet index $m$ is
at most $C'(m+1)$ by the same series bound. Take $n>2C'+2$
and $l_i>1$, enlarging constants as necessary. Above either
required starting index the linear gain in valuation dominates
the additional loss. The starting indices are at most $Q+1$.
At the finitely many bad primes with smaller $n$ we can
instead forgo the entire gain $Qn=O_B(Q)$ at each end.
Indeed (3) and the cleared derivative polynomial bound the
cost there by $Bk+O_B(Q+1)$ since $|v(z)|$ is bounded.

Removing $(T')^{Bb}$ costs at most $Bk$ per place by (4),
and removing $v_0^{C_B}$ costs $C_B n$. The infinity frame
and derivative polynomial cost at most $(A+j\deg\Pi)n$
over the two ends together. For zero rate and outside the
center we use (3) and integrality of the cleared derivatives
at integral $z$. Summing the product formula with absolute
weights, then multiplying by two to count both Gaussian
places, yields
$$
         (2Q-A-r\deg\Pi)G-2BH\le O_B(Q+G).                  \tag{6}
$$
The finite set of bad primes costs $O_B(Q+1)$ in this sum,
independently of the grid. Choose $\gamma$ also so that
$\gamma\deg\Pi<\theta/8$. Then $2Q-A-r\deg\Pi$
exceeds $2B/\Lambda$ by a fixed positive multiple of $Q$
for large $Q$. This contradicts (6) for sufficiently large
$Q,G$, proving (1).

## 6. Consequences for widths and enumeration

Normalize the actual nonnegative normal $c$ by $c\cdot h=h\cdot h$
and put $f=c-h$. Then $L\lambda_i=|f\cdot r_i|$ for each
actual row. In particular (1) implies that both $|f\cdot s|$
for the **model** singletons are arbitrarily small compared
with $\|f\|$ as we shrink the neighborhoods above a suitable
height. This follows by adding $\|f\|\,\|r_s-s\|$ in Euclidean
norm. The common kernel of the two model singletons is the
plane of the model normals before scaling, proving the claimed
tangency.

If either repeated row is fixed at its model value, then
$f\cdot q=0$ there. The two singletons and this $q$ span
$h^\perp$ by direct inspection of both models. Thus on
$h^\perp$ their three evaluations bound $\|f\|$ up to a
computable constant, a contradiction for $f\ne0$. Equality
$f=0$ has $G=0$, already handled. A width at most $K_0$
gives a finite list of interior rational entries $u$, each
pinning $\tau=(1-u)/2$ since the error in the repeated
entry in [the six-prime theorem](six.md#2-statement-for-moving-weights)
can be made arbitrarily small. For each of these finitely
many parameters, its other rows and group shares are then
within the required neighborhoods. This proves the width
theorem. The singleton assertion follows directly since a
nonfull row of width at most $K_0$ has distance at least
$1/K_0$ from every full vertex. Two full singletons would
give exact paired weights or exact three-weight equality by
their two linear equations, as used in the introduction.

Here is an enumeration using the resulting five large widths.
Fix $K_0$ and handle the effective bounded range separately,
including the [up-to-five-prime case](README.md). Above it,
take the primes of all nonfull rows. Their product is at most
$X^{1/K_0}$ since their exponents exceed $K_0$. Enumerate
one Gaussian prime above each, or just enumerate tuples of
at most six Gaussian integers of norm product at most
$X^{1/K_0}$, with each norm at least two. There are
$O(X^{1/K_0}(1+\log X)^6)$ such tuples by dyadic subdivision
of the norms and the lattice point bound in a disk. Enumerate
the four indices per factor in absolute value at most
$\log_2 X$ and the Gaussian units of the four coordinates.
By [Gaussian factorization](../global-gaussian/two-edges.md#1-the-lift-and-a-congruence)
these choices give the full contributions $C_j$ of these
primes and units to $Z_j$ as products of powers of the ratios
to the conjugate factors.

Without a full row check the resulting point directly. With
one full row, try each sign vector $s$ and write
$Z_j=C_j U^{s_j}$ for one unknown circle point $U$. In
$a+b-c=0$, multiply the signed-root formula for the offsets
by $2\mathrm i U^2$. The result is a linear equation for
$U^4$, with coefficient
$$
           s_a C_a^{2s_a}+s_b C_b^{2s_b}-s_c C_c^{2s_c}.
$$
This is nonzero because three Gaussian rationals of modulus
one cannot sum to zero, as their ratios would include a
primitive cube root of unity. Thus only four possibilities
remain. Keep Gaussian rational roots and check all equations,
primitivity after clearing denominators, distinctness and the
requested bounds. This gives the candidate count by taking
$1/K_0<\epsilon$ and absorbing the fixed powers of $\log X$.
The constants are effective but no practical cutoff is claimed.
