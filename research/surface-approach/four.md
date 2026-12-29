# Excluding reverse degrees three and four

**2026-12-29. AI-generated proposed proof, unrefereed.** Work
over $\mathbf C$ with the [cover notation](jets.md). We use the
[progression-cover theorem][P] and [Carlson’s classification][C]
as stated. For the last step, the factor 3 in §6 of the
progression-cover theorem suffices.

**Proposition.** Let $p:Z\to V$ be finite surjective with $Z$
connected normal, étale over $V_{\rm sm}$. If
$q:Z\dashrightarrow V$ is dominant of degree at most four,
then $q=\sigma p$ for an automorphism $\sigma$ of $V$.

Here $V$ is the projective surface of the nine roots and $Z=U/G$
for a subgroup $G$ of the deck group $D$ of the full progression
cover $U$. Put $A_0=D/G$, $a=|A_0|$ and $b=\deg q$. A new map
would have $b<a$ by [§5 of the cover theorem][P]. Degrees one
and two are already excluded there and in the
[involution argument](../global-descent/reverse-double.md).
Suppose $b=3$ or $4$. In particular $a\ge4$, and $a\ge8$
when $b=4$.

## 1. Comparing two fibers

Write $X$ for the minimal resolution of $V$. Assume some
curve on $Z$ maps to a node of $V$ under $q$. There are
only finitely many such curves by generic finiteness. If
one of them maps to a point on $X$, choose among them a
curve requiring the largest number of successive point blowups
along the centers of its valuation to give divisorial center,
as in [the trace argument](jets.md#3-evaluating-a-trace-along-a-divisor).
Perform those blowups and call the last exceptional curve
$E$ on the resulting surface $X'$. No curve of $Z$ can
have center a point on $E$, since its valuation would
require at least one further blowup. Here the number counts
only blowups at the valuation's successive point centers.
If none maps to a point on $X$, take $X'=X$ and for $E$
one of the exceptional curves dominated by a curve of $Z$.
Thus $E$ has square $-1$ or $-2$, respectively, and no
curve on $Z$ maps to a point of $E$. Every traced two-form
is constant
in a trivialization along $E$ when $E^2=-2$, or vanishes
there when $E^2=-1$.

Take a resolved graph $h:Y\to Z$, $g:Y\to X'$, with $h$
factoring through the minimal resolution of $Z$. We use
canonical sections on $Z$. They pull back to regular two-forms
since the singularities are at most nodes. For a general
$x\in E$ the trace evaluation has contributions with total
length $b$, a point of multiplicity $m$ contributing the jet
of length $m$ in [§3 of the trace argument](jets.md#3-evaluating-a-trace-along-a-divisor).
Call a point moving if its $h$-image varies. There is at
least one moving point by assumption. At such a point $h$
is a local isomorphism and $p$ is étale. Its top transverse
coefficient is nonzero. The other points have fixed $h$-image
and come from exceptional curves of $h$. In coordinates, for
a local canonical frame on $Z$, the coefficient to trace is
the pulled-back section coefficient times a fixed regular
Jacobian factor on $Y$. Thus the description by finite schemes
also works at the nodes of $Z$.

First use only the invariant canonical forms, namely the
canonical cubics on $V$ pulled back by $p$. Their contributions
are supported on the scheme images under $ph$. The difference
of evaluations at two general points $x,x'$ of $E$ is zero.
If the resulting local functionals on the union of the image
schemes do not all vanish, there is a failure of cubic
interpolation in length at most eight on $V$.

Here is the exact small interpolation fact. Any such failure
has length eight and the scheme lies on a plane conic in $V$.
Indeed choose a minimal failure, of length $n$ and span
$\mathbf P^r$. By the perfect pairing argument in
[§2 of the jet calculation](jets.md#2-interpolation-of-arbitrary-schemes-of-length-at-most-33),
$h_1+h_2\le n$ and $h_3=n-1$. As $h_2>h_1=r+1$ by the
nonstopping of the Hilbert function, $r\le2$. There are no
lines on $V$ by [Carlson][C]. Thus a line section has length
at most two. A finite plane section lies in an intersection of
two quadrics of length four. Otherwise the restricted quadrics
are multiples of one irreducible conic equation. On this conic
the cubics give the complete system of degree six and interpolate
every scheme of length at most seven. This proves the fact.

Consequently there are only two possibilities.

1. The invariant local functionals cancel separately at every
   moving projected point. Sections 2–3 reduce this
   to one special case over the center line.
2. We have $b=4$ and the union of the two projected fibers has
   length eight on a conic. There is no fixed point contribution
   or even a fixed support, since that support would be counted
   in both fibers. All projected points in one fiber are distinct
   from each other as supports of different contributions, for
   the same length reason. There are finitely many conics by
   [Carlson][C], so one fixed conic contains the general moving
   points. All multiplicities are one. Indeed a jet of length
   at least two at a moving point has direction transverse to
   the moving curve by the coordinates $t=s^m,v=v$ and local
   étaleness. It cannot be contained in that conic. In this
   second possibility $E^2=-2$, since for $E^2=-1$ even a
   single fiber gives a vanishing trace and its length is at
   most four.

## 2. Detecting different sheets

The characters of $A_0$ are a subspace of the even subsets
of the eight triples. For a character $\chi$ of weight
$w=2,4,6$, use canonical sections on $Z$ given on $U$ by
$$
          F(p)\prod_{T\in\chi} L_T(u_T,v_T),
       \qquad \deg F=3-w/2 .                                    \tag{1}
$$
Here $F$ is an arbitrary polynomial of the indicated degree in
the nine roots and each $L_T$ is any binary linear form on its
block. The total degree is six. The identification with
canonical sections respects the sign action, since $6L$ on $U$
comes by pullback of $3H=K_V$ with its natural trivialization
off the branch points of the cover. In particular these sections
are $G$-invariant, descend by normality, and the deck action
of $A_0$ has character $\chi$.

We record elementary facts about the factors in (1). They apply
at general points of any moving projected curve in $V$.

* The projective binary coordinate of a triple is determined by
  its three roots, via the inverse Veronese map in the block
  formula. The projection is constant only if the entry image
  lies on a line through the vertex of that triple, the point
  where its three entries vanish. There can be at most three
  constant triples except over the center line where the
  central entry vanishes. Indeed in the dual coefficient grid
  a line containing four vertices corresponds to four grid
  triples through the same point. Four such triples must have
  the four different directions, meeting at the center.
* On a conic of $V$ at most three blocks are constant. On
  any curve with this property the evaluations in (1) span
  vector dimension at least four. For $w=2$ the quadrics in
  the roots already have rank at least four, since the curve
  is not a line. For $w=4$ at least one binary coordinate
  varies, and the linear forms on the roots have rank at
  least three. For $w=6$ at least three binary coordinates
  vary. Multiplication by a varying pencil raises the rank
  by at least one. After trivializing rationally this follows
  since a nonzero finite-dimensional vector space of functions
  cannot be stable under multiplication by a nonconstant
  function. These ranks can be computed on any one lift of
  the curve because changing sheets only multiplies an
  evaluation vector by a sign.
* The eight projective binary coordinates together separate
  points and tangent directions at these general points.
  At most one root vanishes since two zeros occur only over
  finitely many plane points. The graph joining triples
  sharing a nonzero coordinate is connected. The three
  rows and three columns already give a complete bipartite
  graph with at most one edge removed, and each diagonal
  meets it. Thus the proportionality factors on the triples
  must agree. The same argument for infinitesimal scaling
  gives the tangent assertion.

Two different sheets over a general moving point differ by
some $\delta\ne0$ in $A_0$. There are $a/2$ characters with
$\chi(\delta)=-1$. At most one has weight eight. In particular
one can always detect the difference using (1). When $a\ge8$,
either a detecting character has weight at most four, or there
are at least three different detecting characters of weight
six. In the latter case all detecting characters of weight
six together cover all eight triples. To verify
this last assertion, if the weight-eight character is
detecting, their complements together with the empty set
form a linear space, whose nonempty members all have size
two. No fixed element belongs to every nonempty member of
a linear space of dimension at least two. If the weight-eight
character is absent from the detecting set, the complements
form an affine space of size at least four consisting of pairs.
They cannot all contain a fixed element, since the sum of
three distinct such pairs would have size four. This proves
the assertion.

## 3. Cancellation on the moving support

Suppose possibility 1 of §1 holds. Over any projected moving
point $P$, the largest multiplicity must occur at least twice.
Otherwise its top jet cannot cancel. In particular every
group over $P$ has at least two members. We treat the three
possible cases. Labels may be taken on a local ordering cover.
The signs comparing sheets in one group are locally constant.

**One group, all its multiplicities one.** Let $k$ count its
members. The projected point $P$ depends rationally on $x\in E$
by uniqueness, so it moves on a rational curve, a conic.
The $k$ nonzero coefficients have sum zero in an invariant
local frame. Some character in (1) gives a nonzero signed sum.
Indeed view the coefficients as a function on $A_0$, zero off
those $k$ sheets. If all the indicated sums were zero, its
Fourier expansion could only involve the weight-eight character.
A nonzero such function is supported everywhere, whereas
$k\le b<a$.

The moving contribution for this character is therefore a
nonzero scalar times evaluation at $P$ in (1), spanning at
least four dimensions as $P$ varies. But the trace is constant
or zero, and the remaining fixed contributions span at most
two dimensions. For the latter bound there are at most two
units of remaining length. Two simple contributions have
fixed evaluations. A single double contribution above a
smooth point of $Z$ has only a value term, since the Jacobian
of $h$ vanishes along the exceptional curve. If it is above
a node of $Z$, then $p$ is locally an isomorphism there.
The contribution on invariant cubics is constant because the
moving ones cancel. These cubics span the full first-order
neighborhood at the fixed point, by the projective embedding
and a linear form that is a unit. Thus the local functional
on first jets is itself constant, including its effect on
(1). This proves the bound and the contradiction.

**One group of two double points.** Here $b=4$, $a\ge8$,
and again $P$ moves on a conic. The projected top tangent
vectors in the trace must be opposite since they cancel
on invariant cubics. A detecting character instead adds
their top terms after identifying the sheets, up to a common
nonzero factor. We obtain a nonzero first derivative term
at $P$. The difference of the evaluations at $x,x'$ cannot
vanish, as follows.

If a detecting character has weight at most four, use a root
linear form zero at $P,P'$ with nonzero derivative in the
specified direction at $P$. It exists since the secant line
is not tangent at $P$. Otherwise all defining quadrics would
contain the line, by the double zero at $P$ and simple zero
at $P'$. Use one further factor vanishing at $P'$ but not at
$P$, a root linear form for weight two or a varying binary
factor for weight four. This kills the whole jet at $P'$
and leaves a nonzero derivative at $P$. Unused factors can
be chosen nonvanishing at $P$ throughout.

In the remaining case use a detecting weight-six character
with one binary factor having nonzero derivative at $P$ in
the required direction. This is possible by §2. Choose that
factor to vanish at $P$, and use two other varying factors
to vanish at $P'$ but not at $P$, possible since at least
three vary. This gives the same contradiction.

**Two groups of two simple points.** Again $b=4$, $a\ge8$.
Write $P,Q$ for the projected pair. First suppose neither
moves over the center line. Choose a character detecting the
two sheets at $P$. In a comparison of the two fibers it
suffices to separate $P$ from $Q,P',Q'$ in (1).

For weight two or four, use a root linear form vanishing
at $Q,Q'$ but not $P$ since three distinct points of $V$
cannot be collinear. Then kill $P'$ by a second root linear
form or by a varying binary factor. If only weight-six
characters are available, choose one of them with a factor
distinguishing $P,Q$, by §2. Kill $Q$ by that factor.
Use two other factors varying along $P$ to kill $P'$ and
$Q'$ respectively while remaining nonzero at $P$. Here $x,x'$
are independent general points, so even a constant value
of a factor along $Q'$ differs from its varying value at $P$.
This contradicts the trace comparison.

Finally suppose $P$ moves over the center line. It lies
on a smooth elliptic curve $D_0\subset V$ by the description
in [§1 of the jet calculation](jets.md#1-small-linear-sections-of-the-full-cover).
Both points must move on that same curve. Otherwise $P$
is uniquely distinguished in the projected pair by its curve
and gives a nonconstant rational map $E\dashrightarrow D_0$.
The curve $D_0$ has degree four and passes simply through
sixteen nodes, four for each opposite root pair. Indeed each
of the four coordinates on the elliptic quartic has four
simple zeros. Its strict transform has square $-12$ by adjunction, and on $V$ it has
rational self-intersection $-12+16/2=-4$. The correction is
$1/2$ per simple passage through a node since the numerical
pullback adds half the exceptional curve.

The components of $p^{-1}D_0$ are disjoint, including over
the nodes. Locally at a node the cover either preserves the
node or replaces it with the smooth double cover, where
the simple branch of $D_0$ lifts to one smooth branch. Hence
a component of degree $k$ has square $-4k$ by the projection
formula. Put $B=g^*E$. The sum of the degrees over $D_0$
of the components of $h_*B$ is at least two because the
moving points over $P$ are distinct. All components of
$h_*B$ come from these groups. Indeed every curve of $Z$
mapping into $E$ dominates it by the choice in §1.
Thus
$$
     -8\ge(h_*B)^2\ge B^2=bE^2\ge-8
$$
by the negative definite exceptional intersection matrix.
Equality forces $E^2=-2$, the sum of degrees to be two
and $B=h^*h_*B$ as rational divisors. No component of
$h_*B$ can pass through a node of $Z$. Otherwise its
numerical pullback to the minimal resolution would have
coefficient $1/2$ at that node, contradicting integrality
of $B$ after pushforward to the minimal resolution. Hence
at each node of $V$ on $D_0$ all lifts are smooth points
of $Z$. The local covering degree on the curve there is two.
Thus $h_*B$ is a single component $C$ of degree two over
$D_0$. The multiplicity of $C$ in $h_*B$ is one.

In particular neither possibility in §1 can occur with
$E^2=-1$. No curve of $Z$ maps to a point on the exceptional
locus of $X$. We may henceforth apply the argument separately
to every exceptional curve of $X$ dominated by a curve of $Z$.

## 4. Six conics through one node

Consider possibility 2 of §1, with $b=4$, $X'=X$,
and four simple moving points, all projecting to a single
conic $D_0\subset V$ by $p$. As above put $B=g^*E$, so
$B^2=-8$. The conic passes simply through six nodes and has
strict transform of square $-8$ by adjunction. Thus its
square on $V$ is $-8+6/2=-5$. As in §3 the components
of $p^{-1}D_0$ are disjoint, and one of degree $k$ has
square $-5k$. All components of $h_*B$ are among them,
since no curve of $Z$ maps to a point of $E$. Hence
$$
                  -8\le(h_*B)^2=-5\sum k
$$
using the simple multiplicities. There is only one component
and its degree is one. Call it $C$. Its six points above the
nodes must themselves be nodes of $Z$, since at a smooth
lift the local degree on the curve would be two.

Let $Z_0$ be the minimal resolution of $Z$ and $h_0:Y\to Z_0$
the induced map. Write $\widetilde C$ for the strict transform
of $C$, and $R_i$ for the six exceptional curves meeting it.
We have $\widetilde C^2=-8$. Put $B_0=(h_0)_*B$. In addition
to $\widetilde C$, this divisor can only contain exceptional
curves of $Z_0\to Z$. Writing $r_i$ for their multiplicities
at the six points, we get
$$
   -8\le B_0^2\le -8+\sum_{i=1}^6 (2r_i-2r_i^2)\le -8 .
$$
Here integrality of $B_0$ matters. Equality gives
$B=h_0^*B_0$ by negative definiteness, with $r_i=0$ or $1$.
If $r_i=1$, the strict transform of $R_i$ maps to a point
of $E$, since all four sheets over $E$ are already accounted
for by $\widetilde C$. Its intersection with $B$ would be
zero, whereas $B_0R_i=1-2r_i=-1$. Thus every $r_i=0$.

We now use the map to the singular target $V$. In fact
$Z_0\dashrightarrow V$ is everywhere regular. Resolve it
by a shortest sequence of point blowups. If there is a last
blowup, its exceptional $(-1)$-curve $R$ must map onto a
curve, since otherwise the map descends across that blowup
by normality and properness of the graph. The image is a
rational curve, hence a conic $D'$ of square $-5$ on $V$.
Write $d$ for the degree on $R$ and $m$ for its multiplicity
in the pullback of $D'$, which is a rational Cartier divisor
since the surface has only nodes. At the generic point of
$D'$ this multiplicity is an integer and $md\le4$.
Projection formula gives
$$
                    -5d=(q^*D')R\ge-m ,
$$
using the resolved map in this formula. This is impossible.

Each $R_i$ meets $\widetilde C$, which maps to the node below
$E$. Hence $R_i$ must map to a curve through that node.
If it mapped to the node it would occur in $B_0$, contrary
to $r_i=0$. Each image is again a conic $D'$. The same
calculation now gives $-5d\ge-2m$, so $m\ge3$. Consequently
no two of the six curves can have the same image, since
the total degree is four.

But at most four conics of $V$ pass through a given node.
A node on a conic lies over one of $A=0,B=0$, never both,
and the signs on the two nonzero triples fix their relative
sign patterns. On the zero triple only four relative sign
patterns remain. This contradiction excludes possibility 2.

## 5. The remaining elliptic case and signs at fixed points

Suppose now that a curve of $Z$ maps to a node. Every such
curve $C$ has the form left over in §3. It lies in the smooth
locus of $Z$, projects with degree two onto an elliptic curve
over the center line, and has multiplicity one over the
exceptional curve of the target node. This last number is
the minimum order of the three vanishing roots, since the
minimal resolution of an ordinary node is the blowup of
its maximal ideal. In particular these are all odd contractions.
Curves mapping to different nodes are disjoint, since the
map from the minimal resolution of $Z$ to $V$ is regular by
the last-blowup argument in §4 and these curves avoid its
exceptional locus over $Z$.

For a target triple $T$, let $D_T$ on $U$ be the sum of
the pullbacks under $U\to Z$ of all such curves mapping to
nodes of that type. For any two types $T,T'$ the line bundle
$\mathcal O_U(D_T-D_{T'})$ is a square. Indeed the ratio of
the corresponding tangent forms pulled back from the target
has valuation parity given by $D_T-D_{T'}$, by the
[parity calculation in §4 of the cover note][P]. The map
$U\to Z$ is étale in codimension one.

Fix one source triple through the center, with block flip
$\tau$ on $U$. Every nonempty $D_T$ is $\tau$-invariant
and meets the fixed set of $\tau$ at a smooth point of
multiplicity one. To see this, every elliptic curve $D_0$
over the center line passes through nodes of the chosen
source type. A component $C$ above it passes over each such
node, and the lift to $Z$ there is smooth. Its point above
the node is fixed by the image of $\tau$ in $A_0$. The
components above $D_0$ are disjoint, so that involution
preserves $C$. All points in $U$ over the node are fixed
by $\tau$ and the map to $Z$ there is locally an isomorphism.
The curve $C$ is smooth there by the local description in
§3. No different contracted curve meets it there, since
there is just one component for this target node.

Here $b=4$ and $a\ge8$. By [§6 of the cover theorem][P],
$2^{\min(s,7)}\ge3a/b\ge6$, where $s$ counts the nonempty
types for the new map. Thus we can choose three of them,
$T,T',T''$. On the naturally linearized bundle
$\mathcal O_U(D_T-D_{T'})$ the sign of $\tau$ on the fiber
at a fixed point on $D_T$ is negative. Indeed the action on
the tangent space of $U$ at an isolated fixed point is $-I$,
and a local defining equation vanishes simply. At a fixed
point on $D_{T''}$ the sign is positive, since this point
is outside the support of $D_T-D_{T'}$.

This sign variation is impossible on an invariant square
bundle on $U$. Its square root is unique up to isomorphism
by $\operatorname{Pic}(U)[2]=0$ from [§1 of the cover note][P],
so the root is itself invariant. An isomorphism with its
pullback can be scaled to square to the identity, since
automorphisms of a line bundle are scalars. Squaring this
linearization gives positive sign at all fixed points.
Any other linearization differs by a single global sign.
This is the desired contradiction.

Thus no curve of $Z$ maps to a node. By the
[progression-cover theorem][P] the map is $\sigma p$.
This proves the proposition.

[P]: ../global-descent/progression-cover.md
[C]: https://aixiv.online/html/2612.02329v2
