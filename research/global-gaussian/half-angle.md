# More boundary labels from rational half angles

**AI-generated working proof, 2026-12-27.** The refinement below
applies at arbitrary Gaussian rank. The height deductions allow an
uncomputed exceptional polynomial and bounded height. No such restriction
is needed for the square roots or the number of boundary components.

Use the notation of [the intermediate exponent inequality](interior.md).
Write $g_j$ for the gcd of the two integer roots in slot $j$ and put
$J=\{j:g_j\text{ is a square}\}$. In particular an ordinary slot at
every center prime belongs to $J$. We refine the signed node orbits of
[Long's fourfold calculation][fourfold] on one common finite cover.
The refinement changes the contribution of edge exceptions even when
all the exponents are one.

## 1. Statement

Let $o$ be a signed orbit with exceptional slot $j$, the three ordinary
Gaussian signs $r_l$, and multipliers $m_l$ from
[the offset table](midpoint.md#1-signs-and-prime-powers). Define
$h_o$ as follows.

* At an edge exception, $h_o=1$ if both corners are in $J$ and zero
  otherwise.
* At a corner exception, partition $J\setminus\{j\}$ by the two
  signs $r_l m_l$. For each nonempty group of size $c$ add $c-1$
  to $h_o$. In particular $h_o\ge1$ when all three ordinary slots
  are in $J$.

The rule is independent of the simultaneous orientation. The orbit
has $2^{h_o}$ possible additional labels, one of which is selected
by each prime after making consistent global square-root choices.
Let $o'$ range over the resulting refined labels, and keep the original
$d_o=1$ for corners and $2$ for edges.

**Theorem.** For every $\epsilon>0$, outside a fixed proper equation
in the normalized offsets and bounded height, we have
$$
 \boxed{\displaystyle
 \sum_{i<j} M_{ij}^2+\frac{A^2}3+
 \sum_o \frac{16\cdot2^{h_o}}{d_o}
   \sum_{o'\mid o}\ \sum_{p,q\in o'} w_pw_q
             (1-|t_p-t_q|-t_pt_q)\le1+\epsilon .} \tag{1}
$$
This strengthens the [intermediate exponent theorem](interior.md).
The kernel is positive semidefinite by its decomposition there into
sums of products of functions. Applying Cauchy–Schwarz to the sum of
the label vectors shows the refinement cannot decrease the left side.
In particular a prime alone in an old orbit incurs the full extra
factor $2^{h_o}$.

**Four primes.** If the two corner gcds are squares and $e$ has four
distinct prime divisors, let $r_{(i)}$ be the four absolute exceptional
indices divided by their prime exponents, in increasing order, taking
one on full rows. Outside the same kind of exception for each fixed
tolerance, we obtain up to that tolerance
$$
 r_{(2)}\ge\frac57,\qquad
 r_{(3)}\ge\frac{8\sqrt{42}-3}{57},\qquad
 r_{(4)}\ge\frac3{\sqrt{11}} . \tag{2}
$$
This includes all four-prime cases where only edge slots have exceptions.
For example if two indices are at most half the corresponding exponents,
the left side of (1) is at least $1+9/37$. There is no assumption on
the relative sizes of the four primes.

## 2. A rational cover and its restrictions to the conics

Use the signed roots $1\bmod4$. The norm-one phases
$z_l=(x_l+y_l+\mathrm i(x_l-y_l))/2$ in center-one units have no
nonzero finite orders away from the center. For $p^k\parallel e$ the
absolute order is $k-v_p(g_l)$. Hence for $l,u\in J$, all Gaussian
prime orders of $z_l/z_u$ are even. There is a square root in
$\mathbf Q(\mathrm i)$ of norm one. Indeed factor using powers of
$\pi/\bar\pi$ of odd real part. Each is $1\bmod2$ in the Gaussian
ring at two, as is each $z_l$, by the choice of cell signs. The
remaining unit is $\pm1$, a square. Thus for a fixed base slot in
$J$ we may choose rational real and imaginary parts of the square
roots of the ratios to every other slot in $J$.

On the surface use the identical equations with variables on the
norm-one circle. This gives a cover defined over $\mathbf Q$.
Over $\mathbf C$ the square classes of the $z_l$ are independent,
by the [full-line field calculation](runge.md#3-units-and-covers)
applied with $m=4$ and $m=2$ on the phase surface ($z_l^2=W_l$).
Thus the cover is geometrically integral of degree $2^{|J|-1}$ when
$J$ is nonempty. Use the trivial cover when $|J|\le1$. Any forest
of pairs of slots in $J$ gives an intermediate cover of degree two
to the power of its number of edges. Indeed incidence vectors of a
forest are independent modulo two by successive removal of leaves.
One may take either sign of each exponent in a ratio, since this
only changes the square root by a monomial in the original phases.

Fix a conic over a signed node $o$, with a choice of orientation $r$.
For ordinary slots $l,u$ with unit-magnitude multipliers consider
$$
 R= z_l^{-r_l}/z_u^{-r_u}.
$$
The numerator and denominator have the same polar factor. Before
normalization by the center, both corresponding linear forms in the
roots are units at the node. Their ratio is therefore invertible in
a neighborhood of the entire conic, including its two crossings with
the strict curves. Its restriction to the conic is the constant
$$
 R_0=\frac{(1-\mathrm i r_l)b_l\sqrt{m_l}}
            {(1-\mathrm i r_u)b_u\sqrt{m_u}},
 \qquad b_l,b_u=\pm1,
 \qquad R_0^2=r_l r_u m_l m_u .
$$
This follows by substituting $y_l/x_l=-\mathrm i r_l$ and the
analogous ratio for $u$ at the node. At a corner exception, two
slots in the same group of §1 give $R_0=\pm1$, whose roots are in
the field $\mathbf Q(\mathrm i)$ of the node. At an edge exception,
the pair of corners gives $R_0\in\{1,-1,\mathrm i,-\mathrm i\}$,
whose roots are in the node field
$\mathbf Q(\mathrm i,\sqrt2)$.

Take a tree on each group of ordinary slots in the corner case, or
the pair of corners in the edge case when allowed. In this intermediate
cover all $h_o$ square roots give étale equations near the conic.
Their restrictions split into $2^{h_o}$ disjoint copies of the conic,
each defined over its original field. Every copy has square $-2$,
since the pullback is reduced and the copies are disjoint and map
isomorphically to the base conic. The signed Galois orbit therefore
splits into $2^{h_o}$ orbits of the old cardinality. A rational lifted
grid at a prime in $o$ selects just one new orbit. The local parameters
and all subsequent crossing orders are unchanged since the map is
étale there. These assertions also hold in the integral charts at
the center primes, where two and the leading ratios are units.

## 3. Combining different intermediate covers

For each signed orbit use the intermediate cover just constructed.
In general these are different. Pull their divisors back to one
smooth projective model of the common cover dominating the finitely
many models used for the height estimate. Resolve the graphs of the
maps if necessary. Divide intersection numbers there by the degree
of the common cover over the base. This keeps the old classes unchanged.
The new orbit classes over distinct base orbits are mutually orthogonal
because their supports project to disjoint conics. Orthogonality to
the pullbacks of the $V_S$ and $L$ follows by projection. For one
base orbit the normalized intersections of its refined classes are
the intersections on its own intermediate cover divided by $2^{h_o}$.
The same is true of the total pullbacks from successive crossing
blowups.

Consequently the reciprocal factors in the Riemann–Roch estimate of
[the intermediate exponent proof](interior.md#2-intersections-at-successive-blowups)
are multiplied by $2^{h_o}$ on the refined labels. Heights on the
common cover of the pulled-back divisors are the heights on the
intermediate covers up to bounded terms. The geometric maps are
finite over the affine smooth locus, where the grid points in question
lie. The same proof by finite strict separations and then the uniform
tail bound gives (1), with a tail error at most $128/(N+1)$ after
$N$ generations. Only finitely many $J$ and label choices occur. One
can take products of the resulting proper equations after projecting
to the offset plane.

When the two corner gcds are squares, every diagonal coefficient
$16\cdot 2^{h_o}/d_o$ is at least 16. In the proof of
[the four-prime thresholds](interior.md#4-consequences-for-four-prime-divisors)
replace $12-4r^2$ by $20-12r^2$. The discriminants for two and three
indices at most $r$ are then
$16(r+1)(7r-5)/3$ and $16(57r^2+6r-47)/9$. For four indices
the lower bound for the excess above one is $3-11r^2/3$.
For two indices and $r=1/2$ the quadratic is
$(37x^2-22x+4)/3$, of minimum $9/37$. This proves (2).

The proof uses splitting over specified conics only. At a generic
full sign curve even this cover has a single divisor above it, as
in [the Runge obstruction](runge.md). Thus the extra labels give
no improvement on an entirely ordinary center.

[fourfold]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/fourfold.md

## 4. Integer-valued functions on the common cover

The same splitting gives a version of the
[signed boundary degree argument](signed-boundary.md) with a larger
range of allowed supports. Assume here that all rows are full or
balanced. Use the same $J$ at all primes. Fix the selected full
directions and the selected refined orbits $o'$, counting each just
once. Let $n,h$ be the numbers of unselected projective directions of
the two parities. If
$$
 D_{\rm cov}=\sum_{o'\ {\rm selected}} d_o\,2^{-h_o}
       < \frac{2nh(nh-4)}{nh+n+h}, \tag{3}
$$
there is a nonconstant rational function $f$ on the common cover,
regular over the affine signed-root surface, such that at **every**
compatible grid with the indicated lift
$$
                 f(P)\in e\mathbf Z,\qquad |f(P)|\le B
$$
for a fixed constant $B$. Here the right side of (3) must be defined
and positive. In particular, if every center prime is a balanced edge exception,
**up to fifteen distinct refined orbits** suffice for this conclusion,
irrespective of rank or prime multiplicity. On the original signed
surface the same uniform criterion allowed seven edge orbits.
With full directions distributed as $2+1$ by parity the criterion
allows two further refined edge orbits if both corner gcds are squares.

As in the degree argument this gives finitely many proper equations
on the offsets at all heights. The construction in this section does
not give a numerical degree or solve the equations. Unlike (1), the
statement has no exceptional set or tolerance.

To prove this, start with the divisor in
[the intersection formula](signed-boundary.md#2-positive-square-on-the-unselected-boundary)
with all conic coefficients initially equal to their adjacent average.
Pull it back to the common smooth model of §3. For each selected
refined orbit subtract that average times the pullback of its orbit
of conics from its own intermediate cover. This removes exactly the
marked portion of the old conic coefficient because that intermediate
cover is split and étale there. The initial divisor is orthogonal
to every conic, so its normalized square changes by the sum of the
individual penalties, each divided by $2^{h_o}$. Thus (3) gives an
effective divisor $P_*$ of positive square and positive intersection
with the nef pullback $L_*$ of the root hyperplane. It has coefficient
zero on all selected strict components and selected conic sheets.
For a sufficiently large integer $b$, Riemann–Roch gives a nonzero
rational section of $bP_*-L_*$ over $\mathbf Q$. Indeed the Euler
characteristic has positive quadratic term and the Serre dual has
negative intersection with $L_*$. Call the section $f$ in divisor
notation. All its poles are over the boundary. Its order at a generic
divisor over a selected component is at least the ramification index
over that component, by $(f)+bP_*-L_*\ge0$. This also forces
nonconstancy when the support is nonempty, which we can assume for
a proper grid.

Here is a way to handle denominators and possible ramification from
the *other* intermediate covers. For each selected orbit take the
intermediate field used for that orbit in §2. For a selected full
direction use the base signed-root field instead. In each case form
$$
                 \prod_{\tau}(X-f^\tau)
                  =X^l+c_1X^{l-1}+\cdots+c_l
$$
over the subgroup of the common cover fixing this field. The
coefficients are regular over the affine chart by normality and
finite descent. They vanish to order at least $j$ for $c_j$ at the
chosen conic copy or strict curve. Indeed every conjugate has the
stated ramified lower bound at every divisor above it, and downstairs
the valuation is divided by the ramification index. No relation
between lift choices at distinct primes is used here beyond the
existence of the one global lift.

Over the affine chart the intermediate cover is given by adjoining
square roots of invertible phases, with their norm-one equations over
$\mathbf Q$. It is étale there. Thus each $c_j$ is a polynomial over
$\mathbf Q$ in the affine coordinates. Replace $f$ by one integer
multiple to clear all coefficient denominators simultaneously,
including those in an affine polynomial for $f$ itself. At a full
prime the usual signed-root expansion now gives $v_p(c_j)\ge jk$.
At a midpoint the intermediate coordinates can be taken to be square
roots of the ratios $R$ in §2. These involve only ordinary slots.
The expansions are the chosen roots of $R_0$ times power series
obtained by taking square roots of units with constant term one.
All their coefficients specialize integrally at the odd center prime,
since the multipliers are units and $2$ is invertible. Vanishing
through order $j-1$ is an identity of functions of the exceptional
roots, so the [same expansion argument](one-full.md#3-integral-functions-from-specified-signed-roots)
again gives $v_p(c_j)\ge jk$. The monic equation implies
$v_p(f)\ge k$, since otherwise its leading term has strictly smallest
valuation. Away from the center all affine coordinates are integral,
including the real and imaginary parts of the chosen square roots.
At two this last fact follows from the factorization by odd norm
Gaussian factors in §2. This proves divisibility by $e$.

Finally the real signed roots are bounded by $\sqrt2$ and all
the extra coordinates belong to unit circles. The fixed affine
polynomial therefore has a uniform real bound. Norms of the finitely
many functions $f-c$ for integers $|c|\le B$ then give proper equations
on the offset plane, since the common cover is integral and finite
over that plane on the affine chart.

## 5. More compulsory prime divisors with an elliptic relation

As in [the rigidity consequence](interior.md#5-a-rigidity-consequence-at-arbitrary-prime-support),
let $c$ be a vector of Euclidean length one in the kernel of the
canonical-height Gram matrix of the eight elliptic marks.
Fix $\delta>0$ and $0<\tau<1$. Outside a fixed proper equation and
bounded height, the following assertions hold for each central
progression $I$ with $|c_I|\ge\delta$.

* If $I$ omits an edge and the two corner gcds are squares, at least
  **16 distinct primes** have exceptional slot $I$ and $|t_p|<\tau$.
* If $I$ omits a corner and all three other gcds are squares, at least
  **40 distinct primes** have exceptional slot $I$ and $|t_p|<\tau$.

The counts add for distinct contributing progressions. They do
not require the prime exponents to be bounded. In comparison the
unrefined orbit counts in [Long, (7)][fourfold] are 8 and 16.

Here are the details. On a common model for the marks and the
half-angle cover, each class used in the refinement over a conic
is perpendicular to the pullbacks of the pairwise polarization
classes. Indeed a curve over a point of the original signed
resolution carries only constant marks. Over a conic only that
progression's mark can have positive degree. Both statements follow
by projection since the mark divisors are numerically pullbacks of
the hyperplane minus the conics of their progression. Pairing with
a constant map has degree zero by translation invariance of degree.
This proves the required orthogonality also for the conic sheets
and all their subsequent crossings.

Write $l_{o'}=\sum_{p\in o'}w_p(1-|t_p|)$,
$l_o=\sum_{o'\mid o}l_{o'}$, $n_I=16/d_o$, and let $\bar l_I$
be the mean of the $l_o$ over $o$ in $I$. Refining the conics adds
exactly
$$
          n_I\sum_{o\mid I} 2^{h_o}
                    \sum_{o'\mid o}(l_{o'}-2^{-h_o}l_o)^2
$$
to the old conic term for $I$, before the nonnegative crossing
contribution. The normalized Frobenius defect of the marks already
costs at least one, with excess the squared distance of the normalized
Gram matrix from $1-cc^{\mathsf T}$ with $1$ the identity matrix.
Thus, by [Long, (7)][fourfold] and the extra orthogonal terms,
both the displayed variance and
$n_I\sum_{o\mid I}(l_o-\bar l_I)^2$ are at most $\epsilon$
after the usual exclusions. Here and below a fixed smaller tolerance
in the height inequalities absorbs bounded height errors.
The mark of $I$ has normalized height $1-c_I^2+O(\sqrt\epsilon)$,
so the pencil identity gives $n_I\bar l_I=c_I^2+O(\sqrt\epsilon)$.
Consequently
$$
               l_{o'}=\frac{c_I^2}{n_I2^{h_o}}+O(\sqrt\epsilon).
$$
All constants here are absolute. If only primes with $|t_p|\ge\tau$
occur in a label, then
$l_{o'}\le\Delta_I/\tau\le\sqrt\epsilon/\tau$ by
[the new crossing estimate](interior.md#5-a-rigidity-consequence-at-arbitrary-prime-support).
For sufficiently small fixed $\epsilon$ this is impossible.

For an edge the 8 old orbits each split into two. For a corner
there are four old orbits of signed leading roots for each of the
four projective ordinary sign triples. For just one triple all three
$r_lm_l$ agree, giving four sheets. The other three triples give
two sheets each. Hence the number of labels is $4(4+3\cdot2)=40$,
and each prime can account for only one label.
