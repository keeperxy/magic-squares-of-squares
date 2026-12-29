# Finitely many curves from one square axial product

**2026-12-29. Proposed AI-generated proof, unrefereed.** The
reduction to a computable proper closed set uses no low-genus
classification. The original finiteness argument in §5 uses
Carlson and Faltings. The two cases of §1 now have effective proofs
by [specializing four directions of one parity](mod-three.md)
and [specializing the three-to-one split](three-to-one.md).

## 1. Results

Use the [signed convention](vertex-norms.md#1-statement) on a
primitive proper grid. All center prime powers are assumed **full**.
This means that at each $p^k\parallel e$ the pole orders of the
four phases at a Gaussian place over $p$ are $kn$ for a vector
$n\in\{\pm1\}^4$. Identify $n,-n$ to get a direction. Its parity
is the product of its four signs. A block comprises the prime
powers in one direction. No bound is placed on exponents.

**Theorem.** Suppose the product of the two outer root gcds on
one axis is square. There is a computable finite list of proper
curves and points containing the normalized grids in either case
below.

* Four directions have one parity and none the other. The two
  matching blocks have coherent signs as defined below.
* Three directions have one parity and one the other. At least
  one of the matching blocks in the majority is coherent.

Consequently there are only finitely many primitive proper grids
in these cases, using the curve theorem cited in §5. In particular
this holds with **four full center primes**, one per direction
as above, and either axial product square. The case with four
directions of a single parity improves the
[gap and counting results](../hadamard/axial-gap.md) under their
common sign hypothesis. The other product may be nonsquare of
arbitrary size. There is no restriction on the number of primes
in the blocks subject to the given coherence.

In the coefficient array $1+ia+jb$ use the square product on the
two lines with midpoints $1\pm a$, swapping $a,b$ and negating
$d=a-b$ when needed. Write
$$
 D=(R_c-R_d)/2,\qquad f_\delta=R_a+\delta D,\qquad
 u=\Re(Z_c Z_d),\qquad \delta\in\{1,-1\}.
$$
The [axial factorization](../full-parity-split/axial.md#1-a-two-class-lemma)
gives rational $h_\delta$ with $h_\delta^2=f_\delta$.
We have $f_+ f_-=u^2$ by expansion. Choose the signs to have
$h_+h_-=u$. The factors are nonzero since $Z_c Z_d=\pm\mathrm i$
would force equal absolute edge offsets.

A direction is **matching** if $n_c=-n_d$. Put $\delta=n_a n_c$.
Each prime in this direction selects a sign
$$
               h_\delta/Z_a^{n_a}\equiv\eta_p\pmod{\pi_p},
               \qquad \eta_p\in\{1,-1\},                     \tag{1}
$$
where $\pi_p$ gives the chosen orientation. See §2 for the
identity proving this. Complex conjugation gives the same sign in
the other orientation. Coherence means that $\eta_p$ is constant
within the block. It is automatic for a single prime power.
At the pole of $Z_a^{n_a}$ its ratio to $Z_a+Z_a^{-1}$ reduces
to one, so this is precisely the within-block sign in the axial
argument. Distinct blocks need not choose the same sign.

A [matrix criterion in §4](#4-a-criterion-for-arbitrary-sets-of-full-directions)
allows more directions. The new ingredient is that an axial
square separates boundary components even along **full** directions.
The obstruction for [monomial covers](../global-gaussian/runge.md)
does not apply when only one lift above a direction is selected.

## 2. Splitting on the surface

Take the smooth resolution $Y$ of the projective surface of the
nine signed roots. Write $L$ for the root hyperplane given by
zero center. We use the [signed boundary calculation](../global-gaussian/signed-boundary.md#2-positive-square-on-the-unselected-boundary)
and [Long's description of the components][Long]. There is one
strict curve $C_n$ for each oriented sign vector $n$, on which
the four $Z_j^{n_j}$ have simple poles. Its self-intersection is
$-12$ and $L\cdot C_n=4$. For each neighboring pair of vectors,
differing in one slot, four disjoint exceptional conics of square
$-2$ join the two curves. Each meets the two curves once. They
are over the four nodes where the differing slot vanishes.
These strict curves and conics form $L$, with multiplicity one.

Normalize $Y$ in the extension adjoining $h_+=\sqrt{f_+}$, with
$h_-=u/h_+$. This is a geometric double cover. Indeed at a matching
$n$ we have
$$
 f_\delta=Z_a^{2n_a}
       +\tfrac\delta2(Z_c^{-2n_c}-Z_d^{-2n_d}) .                \tag{2}
$$
Use $R_a=Z_a^{2n_a}-\mathrm i n_a a$ and
$R_l=Z_l^{-2n_l}+\mathrm i n_l D_l$ for $l=c,d$.
Choose $n_a=n_c=1$, $n_d=-1$. The automorphism
$Z_j\mapsto\mathrm i^{n_j}Z_j$ negates $f_+$ and acts trivially
on the generic points of both $C_n$ and $C_{-n}$, since the four
surviving linear forms are scaled by the same scalar at each.
A rational function squaring to $f_+$ would transform with
eigenvalue $\mathrm i$ or $-\mathrm i$. Its ratio to $Z_a$ at
$C_n$ and to $Z_a^{-1}$ at $C_{-n}$ has nonzero residue by (2),
forcing both eigenvalues. This is impossible.

The cover is étale on a neighborhood of $L$. Here are the details.
In the affine chart $f_+,f_-$ are regular. Their common zeros
require $R_a=0$, $R_c=R_d$, hence $a=\pm1,b=0$. Thus on every
prime divisor meeting the affine smooth locus, the order of $f_+$
is even by $f_+ f_-=u^2$. The exceptional curves above affine
nodes are disjoint from $L$. On every strict boundary curve one
of $f_+,f_-$ has a pole of order two, since their sum is $2R_a$
and each has pole order at most two. The same applies on each
conic with vanishing slot other than $a$. On a conic with
vanishing slot $a$, $Z_a$ is a unit at the generic point. If
$n_c=-n_d$, (2) gives a unit. Otherwise $R_c-R_d$ has a pole of
order two since $c=-d$ in the leading offsets and their signs
agree. This proves even order on all divisors through any point
of $L$. In the regular local ring one can therefore remove a
square from $f_+$ to leave a unit, proving étaleness.

Use a projective resolution $Y'$ of the normalization which leaves
this neighborhood unchanged. All calculations of the graph can
be made over the algebraic closure. Each strict curve has two
separate lifts. In a matching direction they are distinguished
by (1) using (2). For $n_c=n_d$, the leading term of $f_+$ is
that of $\mathrm i(n_a a+n_c b)$, a nonzero constant times the
square of a surviving edge phase, since the leading term of
$Z_l^{2n_l}$ is $2\mathrm i n_l D_l$. Thus it too splits
geometrically. Each conic splits by étaleness and genus zero.
Every lifted strict curve and conic retains its self-intersection
by the projection formula. We give both lifts equal weights in
every nonmatching direction, so the possible constant field
extension there causes no problem.

## 3. How the signs meet

Consider two adjacent matching curves. They differ at $b$ or $a$.
At a node over $b=0$ the two values of $\delta$ coincide and the
normalized root in (1) is the same at both ends of a lifted conic.
Indeed (2) divided by $Z_a^{2n_a}$ reduces to one all along the
conic, including the endpoints, as $a,c,d$ survive. Thus every
one of the four base conics connects equal labels.

At a node over $a=0$ the two values of $\delta$ differ.
Both ratios in (1), using the two orientations that differ at
$a$, are units reducing to signs along the conic. To see the
assertion at the endpoints as well, divide (2) by $Z_a^{2n_a}$.
Each error term is the square of a product
$Z_l^{-n_l}Z_a^{-n_a}$ for $l=c,d$. In homogeneous root
coordinates this product is the ratio of the linear forms
$e Z_a^{-n_a}$ and $e Z_l^{n_l}$, which vanishes over this node.
Their two normalized square roots have product $u$. Its value is
$1$ or $-1$ since $Z_c^{n_c}/Z_d^{n_d}$ is the ratio of two
surviving linear forms whose squares agree at this node.
Changing both root signs of slot $c$ permutes the four nodes and
reverses this ratio. Thus exactly two conics connect equal labels
and two connect opposite labels, counting downstairs.

## 4. A criterion for arbitrary sets of full directions

For each projective direction take two labels, the signs of (1)
when matching. In a nonmatching direction occupied by primes
select both labels. In a matching direction select the signs
occurring among its primes. In an empty direction select neither.
Index the rows and columns of a matrix $M$ by the **unselected**
labels of even and odd parity respectively. Start with all entries
one. Whenever the row and column both correspond to matching
directions with the same $\delta$, replace the entry by
$$
                            1+\eta\eta'.
$$
The criterion is
$$
                         \|M\|_{2\to2}>4 .                       \tag{3}
$$
Under (3) the reduction and finiteness of §1 hold, for any number
of full directions.

Indeed choose nonnegative rational vectors $x,y$ with
$$
         -\|x\|^2-\|y\|^2+\tfrac12 x^{\mathsf T} M y>0 .         \tag{4}
$$
They exist by (3), taking absolute values of unit maximizing
vectors and approximating. Average the two equal rows or columns
of each nonmatching direction in the weights, which cannot
decrease (4). Put the weights on both orientations of each
corresponding lift and zero on selected lifts. Each lifted conic
receives the average of its endpoints. This defines a rational
divisor $P$ invariant under Galois by (1).

Writing $p_i$ for the weights on oriented strict lifts, the
intersection calculation gives
$$
 P^2=-4\sum_i p_i^2 + \sum_{\text{lifted conics }ij} p_i p_j
    =8\left(-\|x\|^2-\|y\|^2+\tfrac12 x^{\mathsf T} M y\right).
$$
In fact each conic contributes $(p_i+p_j)^2/2$ in addition to
the strict self-intersections, and each lift has 16 incident
conics. Each projective pair of opposite parities has two
oriented adjacencies, with four conics each before lifting.
By §3 a pair with equal $\delta$ in the matching set contributes
eight connections per equal label and none per opposite label.
Different $\delta$ give four connections per label pair. Where
one direction is nonmatching, equal weights there give the same
total as four connections per pair. This proves the formula.

For four directions of one parity and two coherent matching
blocks, give the two unselected labels on that side weight two.
On the other side give weight one to each nonmatching label.
For each matching direction use $3/2$ on the label agreeing
with the unselected sign at the same $\delta$, and $1/2$ on
the other. Then (4) is $-8-9+18=1$. In particular $P^2=8$.
Using weight one on the entire second side would give zero.

For a three-to-one split with one coherent matching majority
block, use the two labels of the missing majority direction and
the spare label of that coherent block. On the minority side
use all six labels of the three empty directions. The resulting
$3\times6$ submatrix has entry sum 18, since each available
minority direction occurs with both labels. Hence its norm is
at least $\sqrt{18}>4$. This proves both instances of §1.
For example (3) also covers a four-to-one split when both
majority matching blocks are coherent and the minority block
is matching, coherent and has the same selected sign as the
majority block with its $\delta$. Indeed the two-by-seven
matrix has entry sum 15, greater than $4\sqrt{14}$.

## 5. Obtaining the finite list

Scale $P$ to have integral coefficients. Write $L'$ for the pullback
of $L$. For large $m$ the space of sections of $mP-3L'$ is nonzero
by surface Riemann–Roch. Its Euler characteristic has positive
quadratic term, and the Serre dual has negative intersection
with the nef $L'$ since $P\cdot L'>0$. Take a nonzero rational
section in divisor notation, a function $g$ with
$(g)+mP-3L'\ge0$. This is possible over the rationals by base
change. The function is regular over the affine chart on the
normalization, by normality and descent through the resolution.

The function $F=f_+g$ is a polynomial in the signed affine roots
and $h_+$ after clearing a constant denominator. Indeed
$$
        2f_+g=f_+\operatorname{Tr}(g)
                       +h_+\operatorname{Tr}(h_+g)
$$
using the trace of the double cover. Both traces are regular on
the normal affine base, by integrality. The order of $F$ at each
selected lift is at least one, since $f_+$ has pole order at most
two. We can compute such a nonzero polynomial by increasing degree
and rational linear algebra. Reduce $h_+^2$ to $f_+$ and reduce
the signed roots by their square equations over $\mathbf Q[a,b]$.
Test the vanishing through the constant term at the selected
lifts by the expansions below. The independence of the eight
linear radicands over $\mathbf Q(a,b)$ and the geometric double
cover in §2 let us discard zero functions exactly.

For any full prime $p^k\parallel e$, work at one of its Gaussian
places with oriented vector $n$. Put
$$
 z=Z_a^{-n_a},\qquad t=b/a,\qquad X_l=zZ_l^{n_l},
 \qquad (L_a,L_b,L_c,L_d)=(1,t,1+t,1-t).
$$
Here $z$ has order $k$, all $X_l,L_l$ are units and $X_a=1$.
The exact equations are
$$
           X_l^2-z^4/X_l^2=n_l n_a L_l(1-z^4).
$$
The series at zero have integral coefficients over the ring
$\mathbf Z[\mathrm i,1/2,t,1/(t(1-t^2))]$ with the leading
square roots adjoined. This follows recursively since $2X_l(0)$
is a unit. In a matching direction use (2) for $z h_\delta$
with leading value $\eta$ and obtain $z h_{-\delta}$ from
$z^2 u/(z h_\delta)$. In the nonmatching case the leading
square of $z h_+$ is $(1+n_a n_c t)/2$, also a unit. Use both
roots there. These finite algebras of leading roots are free
over the indicated ring. Cancellation identically on all required
geometric branches therefore persists under specialization at
$p$, including the chosen leading roots by Hensel lifting.
The integral series converge at the given $z$. This proves that
$F$ at the lifted grid has valuation at least $k$. At all primes
outside $e$, the signed roots and $h_+$ are integral, the latter
by its square equation and the odd signed roots at two.

Thus $F$ at the grid is in $e\mathbf Z$. Its archimedean value
is bounded effectively by the absolute coefficient sum weighted
by $(\sqrt2)^j$ for degree $j$, using the real signed roots and
$|h_+|\le\sqrt2$. Beyond this bound $F$ vanishes. Its norm to
the signed surface is a nonzero polynomial vanishing at all
these grids. Below the bound a finite enumeration suffices.
There are only finitely many selection patterns. This gives
the asserted computable reduction without any ineffective input.

Finally, by [Carlson's low-genus theorem][Carlson], every curve
on the signed surface containing proper grids has normalization
of genus at least two. Apply Faltings to the finitely many curves,
setting aside singular and intersection points. This last step
uses the stated theorem, including its computational inputs.
The reduction itself neither gives an effective bound on grids
on the exceptional curves nor rules out isolated grids.

[Long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/gaussian-section.md
[Carlson]: https://aixiv.online/abs/2612.02329v2
