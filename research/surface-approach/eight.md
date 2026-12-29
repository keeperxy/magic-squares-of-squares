# The cycles of length eight

**2026-12-29. AI-generated proposed proof, unrefereed.** Continue
the [trace argument](README.md#1-tracing-two-forms). Suppose $Z$
is a smooth projective model of an irreducible family in
$\operatorname{Sym}^8 V$ with distinct points and dominant local
branches. Assume $Z$ is not of general type. The proof through §3
works over $\mathbf C$. For §4 assume the family is defined over
$\mathbf Q$ and its rational points are dense.

## 1. A fixed plane along the fibers

The Grassmannian map $z\mapsto W_z$ cannot be generically finite.
The [interpolation lemma](cubics.md) and [the recovery
argument](README.md#2-two-geometric-consequences) show that the
general cycle spans a $\mathbf P^3$, with exactly these eight points
in its intersection with $V$. Write $\Lambda$ for its vector span,
of dimension four. Two distinct general cycles in a fiber of the
Grassmannian map are disjoint. The intersection of their cubic spans
has dimension one, since 15 points give independent evaluations.
Thus $W_z$ itself has dimension one. In particular $\dim Z=2$.
Indeed, on a local ordering the eight evaluations on cubics are
independent. The pullbacks of the local volume forms along the
eight branches therefore span a line. Each is nonzero at a
general point by dominance, so they all have the same kernel.
The ordered incidence map to $V^8$ is generically immersive,
hence this common kernel is zero. Each branch has rank two.

Choose a generator $T=\sum_{i=1}^8 c_i p_i^3$ of $W_z$, with
each $c_i\ne0$. Let $P$ be the image of its contraction map from
quadratic forms to the vector space of roots,
$$
               q\longmapsto\sum_i c_i q(p_i)p_i .
$$
The eight points are a complete intersection of three quadrics
in $\mathbf P(\Lambda)$, so their quadratic evaluations have
rank seven. In particular $P\subset\Lambda$ has dimension at least
three. If it has dimension four then $T$ determines $\Lambda$ and
thus the cycle. This contradicts positive-dimensional fibers.
Hence $P$ has dimension three and is fixed along a general fiber.

No $p_i$ belongs to $P$. Indeed a linear form on $\Lambda$ killing
$P$ gives a nonzero relation among quadratic evaluations with
coefficients $c_i L(p_i)$. A relation on a proper subset is
impossible. On any nonempty support of size at most seven the
diagonal pairing in [§3 of the interpolation proof](cubics.md#3-the-four-space-case)
would require a projective span of dimension $s$ with
$2(s+1)\le7$ and support size simultaneously at least $2(s+1)$
and at most $2^s$. It follows that
$\mathbf P(P)\cap V=\varnothing$.

## 2. A small space of coordinatewise products

Use vector spaces in the nine root coordinates. Write $uv$ for
coordinatewise product and $AB$ for the span of all such products
of elements of two vector spaces. Let $D$ be the three-dimensional
space of entry vectors $(E+iA+kB)_{i,k}$, and use the ordinary
bilinear dot product for orthogonal complements. Thus $D^\perp$
is the space of coefficients of the six diagonal quadrics.
Put
$$
 K=D^\perp\cap(PP)^\perp,\qquad
 M=K^\perp=D+PP,\qquad b=\dim(KP).
$$
The quadrics restrict to a three-dimensional space on $\Lambda$
by the complete intersection description. On $P$ their restrictions
have no common projective zero, so have dimension at least three.
It follows that $\dim K=3$, $\dim M=6$, and every quadric in
$K$ vanishes on $\Lambda$. For any member $p$ of the cycle,
polarization gives
$$
                  pP\subset M,\qquad p\in(KP)^\perp .
$$

In fact $b\le2$. Vary the cycle on a curve in the general trace
fiber through a general cycle. Some point of the cycle varies
on a curve in $V$ meeting the open $V_0$ of the interpolation
lemma. All these points lie in $\mathbf P((KP)^\perp)$, of
dimension $8-b$. A dimension at most five is impossible by
[§1 of that lemma](cubics.md#1-removing-low-degree-curves).

Let $S$ be the support of $P$, and $T_0$ its complementary set
of cells. Choose $u\in P$ nonzero throughout $S$. Since
$\dim(uK)\le b<3$, there is a nonzero linear relation among
the entry forms indexed by $T_0$. Thus $T_0$ either has at
least four cells and the restricted entry space has rank
three, or is one collinear triple of rank two. This uses the
fact that the coefficient grid has no four collinear cells.

## 3. When the complement has rank three

The subspace of $M$ supported on $S$ has dimension three,
by projecting $M=D+PP$ to $T_0$. It must therefore equal
both $pP$ and $PP$ since $p$ has no zero coordinate and
$\dim(uP)=3$. On $S$ the three-dimensional space
$P/p$ is now closed under coordinatewise multiplication and
has full support. It is the space of functions constant on
three nonempty blocks. Indeed take a general element separating
all distinct evaluation maps and avoiding zero. Interpolation
by polynomials with zero constant term gives all the block
indicators. Write the blocks as $S_1,S_2,S_3$.

Consequently $\Lambda=P+\langle p\rangle$ consists of vectors
obtained by rescaling $p$ independently on the three blocks and
$T_0$. The eight sign choices modulo global sign are already
eight points of $V$ in this span and hence give exactly the
cycle. Also $|S|\le5$. In fact the projection of $K$ to $S$
is the annihilator of $PP$ there, of dimension $|S|-3$, so
$|S|-3=\dim(uK)\le2$.

We detail the last restriction on the blocks. On a dense open
there is one fixed partition since there are finitely many.
A canonical cubic transforms under a sign change by substitution
times the product of the nine signs. This follows by adjunction,
as the six quadrics are fixed and the ambient volume form
transforms by the determinant. Thus a monomial defines an
invariant canonical form if its exponent sum on each block
has the parity of that block's size.

The ratios of invariant canonical cubics are constant along
a general trace fiber wherever defined. In a local ordering the
eight maps are the eight sign translates of one branch, so the
trace of an invariant form is eight times its pullback by that
branch. Ratios are then read directly from the line $W_z$.
This gives the following list.

* Three singletons leave a block of size six.
* For sizes $1,1,2,5$, the product of the two singleton roots
  and any root of the block of five is invariant. Ratios recover
  the five roots up to scale, hence the projective entry vector
  by squaring and rank three. This would give finite fibers.
* For sizes $1,2,2,4$, the singleton times the square of any
  root is invariant. This again gives finite fibers.
* For sizes $1,1,3,4$ the two singletons times any of the three
  roots in the third block give the same contradiction unless
  that block is collinear.

If the cycle is the Galois orbit of one point of degree eight,
squaring now gives a rational projective entry vector. Normalize
the center to one. The sign choices show that two root ratios
within a block are rational and that a quotient across blocks
is not rational. Equivalently the squared entries have precisely
the four indicated square classes. The three ratios of classes
are independent since adjoining their square roots gives degree
eight.

## 4. When the complement is a triple

Now $T_0$ is a triple, $|S|=6$, and
$M_S=M\cap\mathbf C^S$ has dimension four, with $\mathbf C^S$
denoting vectors supported on $S$. It contains the nonzero
entry vector $d$ vanishing on $T_0$, unique up to scaling, and
$d$ is nonzero throughout $S$. The projection $K|_S$ has
dimension two because the space of relations supported on
$T_0$ has dimension one. In particular $uK=PK$ by the bound
on $b$.

Divide the restrictions of vectors of $P$ by $u$ on $S$.
The resulting three-dimensional space of functions contains
the constant function one. Each such function preserves
$K|_S$ by coordinatewise multiplication since $PK=uK$.
Thus $K|_S$ splits as the direct sum of its restrictions to
the blocks where these functions have equal values. This
follows by interpolating the projections from any separating
element. Call a block active if this restriction is nonzero.
Let $h$ count active blocks and $f$ count **cells** in the
remaining blocks. Then $h+f\ge3$. There are at most two
active blocks.

On an active block $J$ the orthogonal complement of the
restriction has dimension at least two. It contains the
restrictions of $d,u^2,up$. In dimension one, a singleton
block could not be active and on a larger block the three
vectors being proportional would force $p_j^2/d_j$ constant
over $J$. This is impossible for a general point of $V$
since no two entry forms are proportional. Summing dimensions
in $M_S=(K|_S)^\perp$ gives $2h+f\le4$. Hence $h=1$, $f=2$,
and the active block $J$ consists of four cells. On $S$,
$P$ is the direct sum of the two free coordinate axes and
the line spanned by $u|_J$.

On $J$ the two vectors $u^2,d$ are independent. Otherwise
$PP$, now of dimension three, would contain $d\in D$, against
$\dim M=6$. The two vectors therefore span the orthogonal
complement on $J$, which also contains $up$. In particular
$$
                     p|_J\in\langle u,d/u\rangle
                     \quad\text{on }J .
$$
The line on the right is fixed along the trace fiber. The
restriction to $J$ of a varying point sweeps a dense subset
of this projective line, since the four squared entry forms
have rank three and thus the projection to those four roots
is finite on the proper open. Consequently the whole line
lies on the quadric
$$
             \sum_{j\in J}\lambda_j x_j^2=0 ,
$$
where $\lambda$ is the unique relation up to scale among
the four entry forms. Moreover $u_j^2/d_j$ are pairwise
distinct on $J$, since an equality would persist for every
point on the line and cannot hold for a general point of $V$.

At a general rational cycle, $W_z$ and its contraction image
$P$ are defined over $\mathbf Q$. So the restricted line
$\langle u|_J\rangle$ has a rational generator. We can choose
$d$ rational too. The [four-cell calculation](rulings.md)
forces $T_0$ to contain the center and gives two pairs in
$J$ with opposite $d$ values and equal $u$ values up to sign.
All the generic conditions used here hold on a nonempty open
set after shrinking, and the assumed density supplies rational
cycles there.

## 5. The field in the paired case

Normalize the center root to one. The roots on $T_0$ are then
rational because all eight points agree there, by
$\Lambda=P+\langle p\rangle$ and $P|_{T_0}=0$. On $J$ write
$$
                     p_j=\alpha u_j+\beta d_j/u_j .
$$
Here $u|_J$ is chosen rational as above. The coefficient $\beta$
is rational, since moving between the normalized points changes
the four roots only by a multiple of $u|_J$. In a matched pair the
squared entries have mean $\alpha^2 u_j^2+\beta^2d_j^2/u_j^2$.
This mean is rational. Indeed the mean entry form vanishes on
the coefficient vector defining $d$, so it is in the span of the
entry forms of $T_0$. Thus $\alpha^2$ is rational and the
projective entry field is contained in $K=\mathbf Q(\alpha)$
since four entries recover the plane point. The two remaining
roots generate an extension of degree at most four over $K$.
For a conjugate cycle of degree eight, $K$ must be quadratic
and the two remaining signs must be independent over $K$.
Also $\alpha\beta\ne0$ by distinctness, so the entry field
equals $K$, and conjugation interchanges the entries of each
matched pair. The roots on $J$ are in $K$.

For a diagonal triple the pairs come from the grid reflection
in that diagonal. For a middle row they are paired in increasing
column order on two rows with the same column spacing. If the
two column sets coincide this is again a reflection. In either
reflection case the action on the four entries determines the
action on the entire grid by rank three. The two remaining entries
are exchanged. Therefore the field of the roots is Galois with
group dihedral of order eight. The two independent sign changes
are interchanged by a lift of the quadratic automorphism, which
can be chosen to exchange the two remaining roots and have
order two.

Otherwise, up to grid symmetry, the two matched pairs are
$(0,7),(1,8)$ with the labels of [the four-cell calculation](rulings.md).
We call this the shifted case. It has a different normal closure
on a dense open in the arithmetic sense of the main result.
See [the parameter calculation](families.md) for this last step.
