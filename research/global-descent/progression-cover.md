# Rigidity of correspondences from the progression cover

**2026-12-27. Proposed theorem, unrefereed.** Work over $\mathbb C$.
The input on the fundamental group is [Mynka, Theorem 5 and §10][M],
also calculated for this surface by [Long][L]. The argument below
determines the automorphisms of the full cover and applies them to
multivalued transformations. It does not use a finiteness conjecture
or theorem for rational points.

Write $V\subset\mathbf P^8$ for the surface with coordinates $x_{ij}$
such that $x_{ij}^2=E+iA+jB$, $i,j\in\{-1,0,1\}$. This is the
coefficient grid, a rearrangement of the entries of a magic square.
Each of its eight lines (three rows, three columns, two diagonals)
gives an arithmetic progression of squares. Write $H=\mathcal O_V(1)$.

## Result

Let $p:Z\to V$ be finite surjective with $Z$ normal and connected,
étale over the smooth locus of $V$. Let $q:Z\dashrightarrow V$ be
dominant. Put $a=\deg p$, $b=\deg q$.

* If $q$ contracts no curve to a node of $V$, then $q=\sigma p$ for
  some $\sigma\in\operatorname{Aut}(V)$. In particular this holds if
  $q$ is finite, **without any ramification hypothesis on $q$**.
* More precisely, if $q\ne\sigma p$ for all $\sigma$, then
  $3\le b<a$, and at some prime divisor of $Z$ mapping to a node
  the three vanishing root coordinates have **odd minimum order**.
  Orders here are taken after a common local rescaling so the minimum
  over all nine coordinates is zero.
* Thus a finite correspondence between two copies of $V$ that is
  étale over $V_{\rm sm}$ on one side after normalization gives only
  the usual symmetries on the other. On an irreducible reduced graph
  it has bidegree $(1,1)$. For a rational correspondence with first
  field extension unramified in codimension one, use the normalization
  of $V$ in that extension as $Z$. Purity gives the same hypothesis on
  $p$. A genuine new correspondence of this kind must have $a\ge4$,
  since $a$ divides 128. Its second projection cannot be cyclic Galois
  by [the cyclic quotient argument](reverse-cyclic.md). More
  generally [the sign-group argument](reverse-signs.md) also
  excludes a Galois second projection if its group acts by sign
  changes downstairs through the first projection.

By [Auel–Singer, Theorem 1][AS], the automorphisms of $V$ are the
projective sign changes and the eight grid symmetries. On squaring
the roots, the signs disappear. No composition of correspondences in
the first case can change the primitive square up to symmetry. The
assertion includes arbitrary twists of the covers because it is
geometric. It requires étaleness over the **entire** smooth locus
on the first side, including smooth collision and zero divisors.
An algorithm that chooses new factors arithmetically need not have
this property or even define an algebraic correspondence.

## 1. The full cover and its half-hyperplane bundle

We recall the model from [Mynka, §10.1][M]. For each line $T$ in
the coefficient grid introduce a block $(u_T,v_T)$ of two variables.
Replace its three consecutive root coordinates by

$$
 (u_T^2+2u_Tv_T-v_T^2,\quad u_T^2+v_T^2,\quad
   u_T^2-2u_Tv_T-v_T^2).
 \tag{1}
$$

In $\mathbf P^{15}$ equate all expressions for the same cell. Call
the resulting surface $U$ and its projection to the roots $\pi$.
Indeed, the eight progression identities on the squared entries
give exactly the required plane. The row and column identities make
the entries bilinear in $i,j$, and a diagonal kills the $ij$ term.
The block formula is an invertible linear change of
$(u_T^2,u_Tv_T,v_T^2)$. In particular the block is zero exactly when
all three of its roots vanish. There is no common base point.

Here are details on the compactification, which matter for using
automorphisms. The map $\pi$ is finite by projectivity and finite
fibers. In a neighborhood where a root is nonzero, set it equal to
one downstairs. Upstairs this fixes the common scaling up to sign,
which can be fixed locally by choosing a nonzero coordinate in a
block. At any nonzero block the remaining choice is étale of degree
two by the Veronese parametrization. The sign group is

$$
 D=\{\pm1\}^8/\langle(-1,\ldots,-1)\rangle .
$$

There are 32 nodes per line $T$ where the three roots on $T$ vanish,
and the other six are nonzero with all projective sign choices.
These are the only singularities. The other roots lift locally
étale, leaving the ordinary cone $x^2+z^2=2y^2$ in those three
roots ([Auel–Singer, §1][AS]). The missing block in (1) replaces
this cone by the smooth plane with quotient by simultaneous negation.
Thus $U$ is smooth everywhere. Monodromy around these nodes gives
each individual block flip, so the cover over $V_{\rm sm}$ is
connected of degree 128. By [Mynka, Theorem 5][M] it is the universal
cover there. Restoring the finitely many missing points leaves $U$
simply connected.

Put $L=\mathcal O_U(1)$. In additive notation,

$$
 2L=\pi^*H,\qquad K_U=\pi^*K_V=3\pi^*H=6L.
 \tag{2}
$$

The first equality follows from (1), the second from étaleness off
a finite set and the third from adjunction for the complete
intersection of six quadrics. The Picard group of $U$ is torsion-free
by simple connectedness and the Kummer sequence. Hence every
automorphism preserves $L$.

## 2. Completeness of the sixteen linear coordinates

The full group $\widetilde D=\{\pm1\}^8$ acts on $L$ by its usual
linearization. Its diagonal involution acts by $-1$ on sections.
Thus all characters of $H^0(U,L)$ correspond to **odd** subsets
$S$ of the eight blocks. For an eigensection $s$, the square $s^2$
descends to a section of $H$, by (2) with the induced linearization
and the finite quotient. Such a section is a linear combination of
the nine roots, since $V$ is a complete intersection.

At a node belonging to $T\in S$, the $T$ flip fixes every point
above the node and acts trivially on the fiber of $L$, since the
whole $T$ block vanishes and the other blocks are unchanged.
Therefore $s^2$ vanishes at all 32 such nodes. The six remaining
root signs vary independently up to simultaneous negation, so only
the three roots of $T$ may occur in this linear combination.
For $|S|\ge3$ the intersection of the allowed supports has at most
one cell. No single root is the square of a section upstairs up to
a nonzero constant. The divisor of that root is reduced at a general
point over its cell line (the root is a local coordinate there),
and $\pi$ is étale there. Consequently $s=0$ for $|S|\ge3$.

For $S=\{T\}$ the sections $u_T,v_T$ are independent. The product
$s u_T$ descends and lies in the same three-dimensional span as
above, which by (1) is spanned by $u_T^2,u_Tv_T,v_T^2$. The
coefficient of $v_T^2$ is zero by evaluation at a point with
$u_T=0$, $v_T\ne0$. Such points exist because the cone directions
on $T$ run over the whole projective conic. Equivalently one can
first prescribe the three squared values $(1,1,1)$ on $T$ and
choose the root signs $(-1,1,-1)$. Dividing by $u_T$ now puts $s$
in the span of $u_T,v_T$. This proves $h^0(U,L)=16$ and gives
linear normality of the displayed embedding.

## 3. Recovering the blocks from the quadrics

Let $W$ be the 16-dimensional coordinate vector space, decomposed
as $\bigoplus_T W_T$ into the eight two-dimensional blocks. Let
$I_2$ be the space of quadrics containing $U$, viewed as symmetric
bilinear forms on $W$.

Every form in $I_2$ is block diagonal. In fact a mixed term between
two different blocks $T,T'$ has its own character of $\widetilde D$.
It would have to vanish separately. But $U\dashrightarrow
\mathbf P(W_T)\times\mathbf P(W_{T'})$ is dominant. After taking
the squared root ratios on each triple this map induces the two
pencils in the $(E:A:B)$ plane through the distinct vertices
belonging to $T,T'$. Two such pencils are independent, and each map
from a block direction to a squared ratio is nonconstant. Thus no
nonzero bilinear mixed term vanishes. Within the eight diagonal
blocks the 24 binary quadrics span exactly the nine pulled-back
roots by (1). In particular $\dim I_2=15$.

Define a subspace intrinsic to $I_2$ by

$$
 \mathcal A=\{M\in\operatorname{End}(W):
      Q(Mx,y)=Q(x,My)\quad\text{for every } Q\in I_2,\ x,y\in W\}.
$$

It consists exactly of scalar matrices on each block, with arbitrary
independent scalars. To see the off-diagonal vanishing, fix distinct
$T,T'$ and choose a cell of $T$ outside $T'$. It belongs also to a
third block $T''$, since every cell lies on at least two lines. Use
the quadric equating that cell in $T$ and $T''$. It has zero
$T'$ block and invertible $T$ block (the three determinants in (1)
are $-2,1,-2$). Taking $x\in W_{T'}$, $y\in W_T$ forces
$M_{T,T'}=0$. On $W_T$ the three cell forms span all symmetric
binary matrices. A matrix self-adjoint for all of them is scalar,
as seen first with the two coordinate squares and then their
mixed product. The converse follows from block diagonality.

Thus $\mathcal A$ is an algebra whose primitive idempotents project
onto the eight blocks. Every projective linear automorphism of $U$
normalizes $\mathcal A$ and permutes these idempotents. By §§1–2
this applies to every automorphism of $U$. It follows that **every
automorphism normalizes $D$** and descends through $\pi$. Conversely
every automorphism of $V$ lifts on its smooth locus by universality,
and the lift extends by normalization in the corresponding function
field. We obtain an exact sequence

$$
 1\longrightarrow D\longrightarrow\operatorname{Aut}(U)
 \longrightarrow\operatorname{Aut}(V)\longrightarrow1.
$$

In particular the geometric order upstairs is $128\cdot2048=262144$.
No splitting of this sequence is needed.

## 4. Lifting a correspondence

By universality and normalization $Z=U/G$ for a subgroup $G$ of $D$.
Let $r:U\to Z$ be this quotient and put $f=q r$. The map $r$ is
étale in codimension one. If $q$ contracts no divisor to a node,
$f$ gives a map to $V_{\rm sm}$ off a finite set and therefore
lifts to a dominant rational map $U\dashrightarrow U$ by simple
connectedness. Algebraically, pull back the cover, use purity on
$U$, and take any component of the split finite étale cover.

The same lifting conclusion holds if every contraction to a node
has even minimum order as in the result. For consecutive roots
$x,y,z$ put

$$
 F_T=(2y+x+z)/4,\qquad F'_T=(2y-x-z)/4,\qquad
 F_T F'_T=((x-z)/4)^2 .
$$

These forms in (1) are $u_T^2,v_T^2$. The field of the cover is
obtained by adjoining the seven square roots of $F_T/F_{T_0}$
for a reference line $T_0$. At any divisorial valuation, normalize
the nine pulled-back roots as in the result and let $m_T$ be the
minimum order on $T$. After dividing that triple by a uniformizer
to power $m_T$, at least one of its two tangent forms is a unit.
Otherwise the product identity would make all three roots vanish
in the residue field. Hence both original forms have order
$m_T\bmod 2$. At most one $m_T$ is positive, and then the point
is a node belonging to $T$. If all such orders are even, every
pulled-back ratio has even order everywhere on $U$. Each square
root therefore gives a split cover by purity and simple
connectedness. This proves the asserted rational lift also in
this case.

Every dominant rational self-map of $U$ is an automorphism. For
completeness, pullback on $H^0(U,K_U)$ is injective by dominance in
characteristic zero and extension across isolated indeterminacy,
hence invertible. The canonical map embeds $U$ by (2). On the dense
open where the Jacobian is nonzero, this embedding intertwines
the rational map with the induced projective transformation.
The latter preserves the closed image. This is the canonical-map
argument used for $V$ in [Long's Auel–Singer audit][LA].
Now §3 descends the lift to $\sigma\in\operatorname{Aut}(V)$, so
$q r=\sigma\pi=\sigma p r$, proving $q=\sigma p$.

## 5. Degree loss for any exception

Resolve the source indeterminacy of $f:U\dashrightarrow V$ and lift
its target to the minimal resolution of $V$, obtaining a smooth
surface $Y$ with maps $h:Y\to U$ birational and $g:Y\to V$.
Write $P=h^*\pi^*H$, $Q=g^*H$. Both are big and nef. The resolution
of the nodes is crepant. By ramification and (2),

$$
 K_Y=3P+E=3Q+R,
$$

where $E$ is effective and $h$-exceptional and $R$ effective.
Intersecting with $P$ gives $P\cdot Q\le P^2$. The Hodge index
theorem implies $Q^2\le P^2$, hence $b\le a$ since
$\deg g=128b/a$. At equality $Q$ and $P$ are numerically equal.
No strict transform of a curve on $U$ then has $Q$-degree zero
because $\pi$ is finite. Thus $f$ and $q$ cannot contract a divisor,
and §4 applies. Finally $b=1$ makes $Z$ birational to $V$.
The intermediate quotient $Z$ has only smooth points and ordinary
nodes by the local description in §1. Its resolution has canonical
volume $a K_V^2$, while birational invariance gives $K_V^2>0$.
Hence $a=1$ and equality holds. This proves the claims except for
$b=2$, excluded separately by [the involution calculation](reverse-double.md).

## 6. Many different node types must be hit

For a new map let $s$ be the number of **distinct grid triples**
arising from odd minimum orders on divisors of $Z$ as in §4.
Then
$$
 \boxed{\quad 2^{\min(s,7)} b\ \ge\ 3a .\quad}
$$
For example a second projection of degree three from the full
cover would need odd contractions of at least seven of the eight
types.

Indeed let $D_1\le D$ be generated by the $s$ corresponding block
flips. Its order is $l=2^{\min(s,7)}$, since their only relation
in the full set is the sum of all eight. As $r$ is étale in
codimension one, these are also the possible odd types on $U$.
The ratio calculation of §4 shows that the pullback by $f$ of
every quadratic subextension of $U/D_1\to V$ has even valuations
everywhere on $U$. Its defining product of tangent-form ratios
has even exponent at each of those $s$ blocks. Thus $f$ lifts
rationally to $U/D_1$ by purity and simple connectedness.
The degree of the lift is $c=bl/a$.

We have $c<l$. The case $c=1$ contradicts the different canonical
volumes $576\cdot128$ and $576\cdot128/l$. If $c=2$, then
$l\ge4$ and the lift yields an involution of $U$ with quotient
birational to $U/D_1$. Write $R$ for the fixed divisor. The
[double-cover formulas](reverse-double.md#1-numerical-constraints)
give
$$
 K_U R/128\ge 320-8(112-4t')/l,
$$
where $t'$ counts the active triples of $U/D_1\to V$. For
$l\ge8$ this is at least 208. For $l=4$ the two generators
kill exactly two triples, so $t'=6$ and the bound is 144.

On the other hand $K_U R/128\le96$. A deck transformation fixes
no curve. For a nontrivial automorphism induced downstairs the
[fixed-curve calculation](reverse-double.md#2-fixed-curves-downstairs)
gives at most 48 except for a single cell flip. A lift of that
flip can fix at most half the sheets over its cell line by
[the commutator calculation](reverse-double.md#3-the-four-sheeted-case).
Indeed its commutator with another cell flip on a common triple
is the corresponding block flip, nontrivial on $U$. To see this,
on the shared binary block the two lifts are reflections whose
product has symmetric square with eigenvalues $-1,-1,1$ and
determinant one on the binary block. Its square is $-I$. All
other blocks commute. Thus the bound of 192 for the whole cell
line is at least halved. This contradiction proves $c\ge3$.

## Boundary of the result

The proof rules out new values everywhere on the closed graphs of
the symmetries, including exceptional inputs. It does not rule out
a map of smaller second degree with an odd contraction, a cover
branched along a divisor on the first side, or a construction that
works on an arithmetic subset only. In particular it supplies no
argument that a hypothetical solution actually forces infinitely
many primitive solutions.

[M]: https://aixiv.online/pdf/2612.04758#page=26
[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/progression-covers.md
[LA]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/audits/auel-singer.md
[AS]: https://arxiv.org/pdf/2609.09351v1
