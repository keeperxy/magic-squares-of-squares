# A degree obstruction on the full progression cover

**2026-12-29. AI-generated proposed proof, unrefereed.** Work over
$\mathbf C$. We use [the progression-cover note][P], including its
description of the full cover, and [Carlson's low-genus
classification][C]. These inputs are taken as stated. The argument
here does not require the arithmetic assumption of the main note.

Let $p:Z\to V$ be finite surjective with $Z$ connected normal,
étale over $V_{\rm sm}$, and $q:Z\dashrightarrow V$ dominant.
Put $a=\deg p$, $b=\deg q$. Let $s$ count the distinct triples
at which some divisor on $Z$ maps to a node with odd minimum
order of the three vanishing roots, in the normalization of
[§4 of the cover note][P]. Put $l=2^{\min(s,7)}$.

**Proposition.** If $q$ is not $\sigma p$ for an automorphism
$\sigma$ of $V$, then
$$
                        l b \ \ge\ 17a .
$$
In particular $s\ge5$ and $b\ge17a/128$. For example a dominant
rational map from the full progression cover to $V$ has degree
at least 17. The result strengthens the factor 3 in
[§6 of the cover note][P]. It does not exclude all such maps.

We first prove the geometric assertion underlying this bound.
Write $U\subset\mathbf P^{15}$ for the full progression cover,
$L=\mathcal O_U(1)$ and $D$ for its deck group over $V$.
As in [§§1–3 of the cover note][P], $U$ is smooth, simply
connected, cut out by quadrics and nondegenerate, with
$K_U=6L$. The group $D$ consists of the eight block flips
modulo simultaneous negation. A nonidentity stabilizer occurs
only at a point with one zero block, and consists of the flip
of that block and the identity.

## 1. Small linear sections of the full cover

There are no integral curves of geometric genus at most one
on $U$. Indeed their images in $V$ would have geometric genus
at most one. By [Carlson][C] the only candidates are the
conics over $A=0$ or $B=0$ and the elliptic curves over $E=0$.
A conic has six points at which a whole triple vanishes, two
for each of three different triples. This follows by writing
the three independent roots on it as $x,y,z$ with
$x^2+z^2=2y^2$. The three zero sets on this conic are disjoint
and simple. At each such point the corresponding block lift
is ramified with index two, by the quadratic block formula.
If a component of the normalized lift has degree $k$ over the
conic, Riemann–Hurwitz gives $2g-2=-2k+6k/2=k>0$.
On a component over $E=0$ the center root is identically zero,
and the two roots in each opposite pair are proportional by
a factor $\pm\sqrt{-1}$. Upon choosing one from each pair the
squared coordinates are proportional to $A,B,A+B,A-B$.
Each root has simple zeros on this smooth curve since the
four branch values on the line are different. At such a
zero the corresponding triple through the center vanishes
with minimum order one. Again the lift ramifies. This suffices
for the elliptic case by Riemann–Hurwitz.

In particular no curve on $U$ spans a projective space of
dimension at most three. In dimension $r\le3$ a curve component
of the intersection has degree at most $2^{r-1}$ by successive
general quadric cuts. Castelnuovo's bound then gives genus at
most one. In dimension four every nondegenerate integral curve
on $U$ has degree at least six, by the same genus bound at
degree five.

For an integral curve $C$ spanning a $k$-space with $4\le k\le6$
we will use
$$
 h_2(C)\ge 2k+3,\qquad h_3(C)\ge 17\ \text{if }k=4,             \tag{1}
$$
where $h_j$ is its homogeneous Hilbert function. Indeed
$\deg C\ge k+2$ by Castelnuovo. A general hyperplane cuts
points in linear general position in $\mathbf P^{k-1}$
by the uniform position principle in characteristic zero.
Any $k+2$ of them impose independent conditions on quadrics
by separating each point with two hyperplanes. The same holds
for cubics. The first differences of the curve's Hilbert
function dominate these ranks by taking the quotient by the
hyperplane equation and then saturating. This proves (1).
See [Harris's lectures][H] for the curve results.

## 2. Interpolation of arbitrary schemes of length at most 33

**Lemma.** For every zero-dimensional scheme $\Gamma\subset U$
of length at most 33 the restriction of ambient sextics to
$\Gamma$ is surjective. In particular canonical sections on
$U$ separate all these schemes.

Suppose otherwise and take a subscheme of minimum length $n$
for which interpolation fails. Continue to call it $\Gamma$.
Work in its span $\mathbf P^r$ and trivialize forms on an
affine chart containing it. In $R=H^0(\Gamma,\mathcal O_\Gamma)$
let $V_j$ be the image of degree $j$ forms, $h_j=\dim V_j$.
Let $\lambda$ be a nonzero functional killing $V_6$. The
pairing $(v,w)\mapsto\lambda(vw)$ on $R$ is perfect. Its
radical is an ideal in the kernel of $\lambda$ and a nonzero
such ideal would give failure on a strictly shorter scheme.
Also $h_6=n-1$ since a subscheme of length $n-1$ imposes
independent conditions. We have
$$
 h_1=r+1,\qquad h_j+h_{6-j}\le n,\qquad
 h_3\le16,\qquad \Delta h_6\ge r .                              \tag{2}
$$

For clarity, we spell out a small Hilbert function constraint.
The first differences $\Delta h_j$ are the Hilbert function
after factoring by a general linear nonzerodivisor. For each
$j\ge2$ the ideal in that quotient generated by the equations
of degrees at most $j$ has projective zero locus of dimension
at most zero. Indeed it includes the restrictions of the
quadrics of $U$ to a general hyperplane of the span, and
$U\cap\mathbf P^r$ has dimension at most one if $r<15$.
Here $r=15$ is already impossible by $h_3\le16$, since the
differences cannot stop before reaching $n>h_6$.

If $\Delta h_j\le2j$, $j\ge2$, then
$\Delta h_{j+1}\le\Delta h_j$. To see this, apply
[Macaulay's growth theorem and Gotzmann persistence][G].
For a value at most $j$ the Macaulay bound does not increase.
For a value $j+1+e$ with $0\le e\le j-1$ the bound is
$j+2+e$ by the binomial expansion. Equality would also be
attained for the ideal truncated at generation degree $j$,
since the quotient by that ideal has the same value in degree
$j$ and cannot be smaller in degree $j+1$. Persistence would
then give linear growth forever, contradicting the dimension
bound. Once the value is at most $2j$ the nonincrease thus
continues in all higher degrees.

By (2) we have
$$
 \Delta h_3\ge\min(r,7),\qquad \Delta h_2\ge\min(r,5).
$$
For $r\ge7$ this gives $h_3\ge 1+7+5+7=20$, impossible.
For $r\le6$ the quadrics through $\Gamma$ must have a curve
in their base locus. Otherwise $r$ general ones cut out a
finite complete intersection containing $\Gamma$, and forms
of degree $r$ already interpolate the complete intersection
by its Hilbert series $(1+t)^r/(1-t)$. The case of a point
is immediate.

Take an integral curve $C$ in that base locus. It lies on $U$
and its span has dimension $k\ge4$. For $r=5,6$ we have
$h_2\le16-r\le11$. If $k=r$, (1) contradicts this. If
$k<r$ a linear form vanishing on $C$ but not on $\Gamma$,
times a linear form that is a unit on $\Gamma$, shows that
$h_2\ge h_2(C)+1\ge12$, again impossible.

There remains $r=4$. Here $\Delta h_2,\Delta h_3\ge4$,
so $n\ge2h_3\ge26$. The cubics through $\Gamma$ must also
have a curve in their base locus. Otherwise cut first with
three general quadrics through $\Gamma$, giving a pure curve
of degree eight, then with a general cubic through $\Gamma$.
This would give $n\le24$. Any curve in the cubic base locus
lies on $U$ and spans $\mathbf P^4$, so (1) gives $h_3\ge17$.
This final contradiction proves the lemma.

## 3. Evaluating a trace along a divisor

Let $f:U\dashrightarrow X$ be dominant of degree $c$, with
$X$ a smooth projective surface. Trace gives a linear map
$$
     \operatorname{Tr}_f:H^0(U,K_U)\longrightarrow H^0(X,K_X)
$$
by summing over inverse branches as in [the main note](README.md#1-tracing-two-forms).
Resolve the graph by $h:Y\to U$ birational and $g:Y\to X$
generically finite. We need the following two facts.

* At a general point $x$ of any prime divisor $E$ on $X$,
  evaluation of $\operatorname{Tr}_f$ in a local frame is a
  functional on $H^0(U,K_U)$ supported on a scheme of length
  at most $c$ in $U$.
* If some curve $C$ on $U$ maps dominantly to $E$, the
  functional has a nonzero local contribution at a varying
  point of $C$. Its support there can be taken disjoint
  from the supports over another general point of $E$.

Indeed $g$ is finite over a neighborhood of a general $x$.
Near each $y\in g^{-1}(x)$ take analytic coordinates in which
$g$ reads $t=s^m$, $v=v$, with $E$ given by $t=0$.
This is possible off finitely many points because the reduced
component above $E$ is generically étale along $E$ and a local
unit has an analytic $m$-th root. Write
$h^*\omega=F(s,v)\,ds\wedge dv$. Its contribution at $x$ in
the frame $dt\wedge dv$ is
$$
             [s^{m-1}] F(s,v(x)).
$$
In fact the trace sums $F/(m s^{m-1})$ over the $m$ inverse
branches. This coefficient depends only on restriction of
$\omega$ to the scheme-theoretic image under $h$ of
$(s^m,v-v(x))$, of length at most $m$. The local sum of
the lengths before taking images is $c$. These finite jets
are algebraic, equivalently one may use completed local rings.

At a general point of the strict transform of $C$ the map
$h$ is a local isomorphism, so the indicated coefficient is
a nonzero functional on the length-$m$ local scheme. No other
point of the fiber has the same $h$-image there. Points over
the exceptional locus of $h$ contribute only at a fixed finite
set of images in $U$. This proves both facts.

It follows that for $c\le33$ no curve on $U$ can map to a
**point** on $X$. Indeed its valuation restricts to a
divisorial valuation on $\mathbf C(X)$ since the extension
of fields is finite and the residue extension is algebraic,
so its residue field still has transcendence degree one.
By the surface theory of divisorial valuations, after point
blowups $X'\to X$ the curve dominates an exceptional prime
on $X'$. Every global two-form of $X'$ is pulled back from
$X$ and vanishes on that prime by the Jacobian formula.
The trace to $X'$ would evaluate to zero there. This is
impossible by the two facts just proved and the interpolation
lemma, applied to the support of a single fiber.

For $c\le16$ a curve on $U$ cannot even map dominantly to a
smooth rational $(-2)$-curve $E$ on $X$. By adjunction
$K_X|_E$ is trivial, hence every traced two-form evaluates
to a constant in a fixed trivialization along $E$. Subtract
the two evaluation functionals at two general points of $E$,
using this trivialization. The result vanishes on every
canonical section but has a nonzero local contribution at a
varying point of the source curve. The union of the two support
schemes has length at most $2c\le32$, contradicting the same
lemma. The argument allows arbitrary overlap at the fixed
images of exceptional curves.

## 4. Application to the progression cover

Let $D_1\le D$ be generated by the flips of the $s$ types
from the proposition. The only relation between the eight
flips is their total product, so $|D_1|=l$. By
[§6 of the cover note][P] the composite $U\to Z\dashrightarrow V$
lifts rationally to $U/D_1$, with degree $c=lb/a$.
This uses only the parity of the tangent forms, purity on
$U$ and simple connectedness. The quotient has at worst
ordinary nodes, by the stabilizer description above.

If $c\le16$, apply §3 with $X$ the minimal resolution of
$U/D_1$. No divisor on $U$ maps to a node of the quotient,
since its image in $X$ would be either a point or a rational
$(-2)$-curve. Thus the lifted map reaches the smooth locus
of the quotient off finitely many source points. Pull back
the cover $U\to U/D_1$ there. It is étale there, and purity
and simple connectedness give a further lift to a dominant
rational self-map of $U$. As in [§§3–4 of the cover note][P]
this is an automorphism descending through $U\to V$. This
forces $q=\sigma p$, proving the proposition by contraposition.
Finally a new map has $b<a$ by [§5 of that note][P],
so $l>17$ and $s\ge5$.

[P]: ../global-descent/progression-cover.md
[C]: https://aixiv.online/html/2612.02329v2
[H]: https://staff.math.su.se/shapiro/UIUC/curvesHarris.pdf
[G]: https://bpb-us-e2.wpmucdn.com/sites.uci.edu/dist/7/2283/files/2015/09/Hilbert-polynomials-and-module-generating-degrees.pdf#page=3
