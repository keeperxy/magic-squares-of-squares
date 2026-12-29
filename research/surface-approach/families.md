# Quadratic entries in degree eight

**2026-12-29. AI-generated proposed proof, unrefereed.**
The [paired case](eight.md#5-the-field-in-the-paired-case)
has two genuinely different arithmetic realizations. We construct
dense families of both types over varying totally real fields.
The constructions in §§1–3 are unconditional. Section 4 uses the
same weak Bombieri–Lang hypothesis as [the main note](README.md).

## 1. Two choices of pairs

Normalize the center root to one. Use $h=0$ for the reflection
and $h=1$ for the shifted case. Match column $j=-1,0$ on row
$i=-1$ to column $j+h$ on row $i=1$. The middle row has
entries $1-B,1,1+B$. Let $t$ be a rational parameter and write
$$
 T=t^2,\qquad
 a=\frac h2+\frac1{T-1},\qquad
 b=1-\frac h2+\frac1{T-1}.
$$
We work away from zeros of the displayed denominators and
take $t\ne0$. Introduce
$$
 \alpha^2=\frac{1+aB}{T+1},\qquad
 \beta^2=\frac{T(1-bB)}{T+1},\qquad
 \delta=2\alpha\beta,\qquad A=\delta-hB/2 .                      \tag{1}
$$
In the two matched pairs the four roots can be taken as
$$
               \alpha\pm\beta,\qquad t\alpha\pm\beta/t .           \tag{2}
$$
In each pair the minus sign gives the first row. The means of
the squares are $1-(1-h/2)B$ and $1+hB/2$, and the half
differences are both $\delta$. The two remaining entries are
$$
 L=1+(1+h/2)B-\delta,\qquad
 M=1+(1-5h/2)B+\delta .
$$

For $h=1$ this also describes the entire generic shifted
case in [§5 of the classification](eight.md#5-the-field-in-the-paired-case).
Choose $d=i$, normalize $u_0=1$, and take $t=u_1$. Constant
sign changes of the roots let us use $u_7=1,u_8=t$. The two
known means give a linear system for $\alpha^2,\beta^2$
with determinant $1/T-T\ne0$ by distinctness of the normalized
$u_j^2/d_j$. Its solution is (1). In particular $t,\beta$
and the two roots $R,S$ on the middle row are rational, with
$$
             R^2=1-B,\qquad S^2=1+B .
$$

## 2. A test for the degree and normal closure

Let $\alpha^2,\beta,B,R,S,t$ be rational with $\alpha^2$ a
nonsquare, $K=\mathbf Q(\alpha)$, and $F=K(\sqrt L,\sqrt M)$.
Put $D=\delta^2$ and let $H_L,H_M$ be the norms of $L,M$
from $K$, explicitly
$$
 H_L=(1+(1+h/2)B)^2-D,\qquad
 H_M=(1+(1-5h/2)B)^2-D,\qquad
 D=\frac{4T(1+aB)(1-bB)}{(T+1)^2}.
$$
For $h=0$ the two norms agree. Use the list $\mathcal H$
consisting of $H_L$ alone in this case, and of
$H_L,H_M,H_LH_M$ for $h=1$.

Suppose all $H\in\mathcal H$ are nonsquares in $K$, or
equivalently neither $H$ nor $H/\alpha^2$ is a square in
$\mathbf Q$. Then for $h=0$ the two conjugate entries $L,M$
are independent in $K^\times/K^{\times2}$. For $h=1$ the four
entries $L,M,\bar L,\bar M$ are independent there. Indeed
any nonzero relation among the paired classes would give
a nonzero relation fixed by conjugation, by adding its conjugate
if necessary. Every nonzero fixed relation would make one of
the indicated norms or their product a square.

Thus $F$ has degree eight, with all grid roots in $F$. For
$\beta\ne0$ the entry field contains $\delta$ and is precisely
$K$, so the root field is precisely $F$. For $h=0$ the Galois
group is dihedral of order eight as in [the paired
case](eight.md#5-the-field-in-the-paired-case). For $h=1$ the
normal closure has degree 32 and group
$$
       \big((\mathbf Z/2)^2\times(\mathbf Z/2)^2\big)
                     \rtimes\mathbf Z/2 ,
$$
where the last involution exchanges the two factors. The four
independent signs give the kernel, and conjugation lifts by
exchanging the two pairs of square roots. The original degree-eight
field is not normal.

## 3. Dense families of both types

Choose arbitrarily many distinct rational $t>2$ with
$T+1=w^2$ rationally and $v_2(t)<0$. For instance take
$t=(m^2-1)/(2m)$ with sufficiently large positive even $m$.
Keep $t$ fixed for the moment. The smooth projective model of
$$
                     z^2=(1-B^2)(1-bB)
$$
is elliptic with origin at infinity and $P=(0,1)$ a point
of infinite order. Indeed $b\ne0,\pm1$. In the coordinate
$x=1-B$ the three roots are $0,2,r=1-1/b$. The duplication law
on this cubic, independent of the constant twist, is
$$
                 x(2Q)=\frac{(x^2-2r)^2}{4x(x-2)(x-r)} .
$$
For $h=0$ we have $r=1/T$, and for $h=1$ we have
$v_2(1/b)=1$. Thus $r$ is integral at two, and $x(2P)$ has
valuation $-2$ or $-3$, respectively. Subsequently each
doubling decreases the valuation by two.

Odd multiples of $P$ have $1-B,1+B,1-bB$ all rational squares
by split cubic descent. Explicitly, on a cubic with leading
coefficient $c$ the functions $c(B-e)$ for roots $e$ give
the abscissa square-class homomorphisms after a change to
monic coordinates. Their ratios to their values at $P$ here
are the three stated functions. Odd multiples are nontorsion,
so no zero or pole intervenes. See also the
[split cubic criterion](https://arxiv.org/abs/1702.02255).
Consequently $R,S,\beta$ can be chosen rational.
There are infinitely many such $B$ tending to zero. Differences
of distinct multiples of $2P$ from a convergent subsequence in
the compact real group approach the identity, and addition of
$P$ gives the required odd multiples.

We must ensure that the fields have the claimed degrees. For
all but finitely many of the chosen $t$, the following elementary
properties hold over $\overline{\mathbf Q}$.

* The zero of $\alpha^2$ is distinct from $1,-1,1/b$.
* The quadratics in $B$ defining the distinct norms have simple
  zeros, disjoint from each other and from $1,-1,1/b,-1/a$.

For verification, these are nonvanishing conditions on rational
functions of $T$, so one specialization suffices. At $T=9$
the first zero is $-8$ or $-8/5$. For $h=0$ the norm is
$(1+B)^2-9(1+B/8)(1-9B/8)/25$. For $h=1$ the two norms are
$(1\pm3B/2)^2-9(1-25B^2/64)/25$. In each case the discriminant
is $72/25$, a nonsquare in $\mathbf Q$, and the two different
quadratics have no common zero. This also verifies the
nonvanishing at the displayed rational arguments.

On the elliptic curve each function
$\alpha^2,H,H/\alpha^2$ for $H\in\mathcal H$ therefore has
a simple zero, using an unramified value of $B$. Each double
cover obtained by adjoining the square root is geometrically
integral and ramified, so its smooth projective model has genus
at least two by Riemann–Hurwitz. Faltings' theorem leaves only
finitely many rational points on the elliptic curve where any
of those functions is a square. Deleting them gives the
hypotheses of §2.

At $B=0$ we have $|\delta|=2t/(T+1)$ strictly between zero
and one. For all sufficiently small nonzero $B$ the entries
are positive and distinct for **both** signs of $\delta$,
since the only collision slopes have $A/B$ in
$\{0,\pm1,\pm2,\pm1/2\}$ when $B\ne0$. The root fields
are totally real. Finally these families are dense in the
plane. For each of infinitely many $t$ their closures contain
a point at $B=0$ with $A=2t/(T+1)$ and a curve through that
point not contained in $B=0$. A fixed proper closed subset
cannot contain all those curves, by intersecting its components
other than $B=0$ with that line. Density lifts to $V$ because
the projection is finite and $V$ is irreducible.

The use of odd multiples near a fixed real point follows
[Long's degree-eight construction][L]. In (1) the two missing
roots are taken over a quadratic field of entries. In particular
the nonnormal example cannot result just by taking square roots
of nine rational numbers.

## 4. Why smaller normal closures cannot be dense in the shifted case

Assume weak Bombieri–Lang as in [the main result](README.md).
Suppose the shifted cycles with smaller normal closure give a
family $Z$ with dense rational points as in [the eight-point
argument](eight.md). Choose the indicated arrangement and the
constant root signs on a dense open, taking a component if needed.
The family is birational over $\mathbf Q$ to the surface
$$
       R^2=1-B,\quad S^2=1+B,\quad
       \beta^2=\frac{T(1-bB)}{T+1},\qquad h=1,\quad T=t^2 .       \tag{3}
$$
Here are details. The rational plane $P$ of the trace argument
recovers $t$ as in §1. The middle row recovers $R,S,B$.
The difference between the roots of the first pair recovers
$2\beta$, independent of the choice of point in the cycle.
Conversely these parameters determine the cycle algebraically,
by taking both
signs of $\alpha$ in (2) and both independent signs of each
remaining root. This is a rational map to the symmetric product
since the unordered set is invariant over the parameter field.
The surface (3) is geometrically integral with geometrically
integral generic fiber over $t$, by independence of the three
linear factors in $B$ over $\overline{\mathbf Q(t)}$. The
parameter image is dense since the family dominates $V$ by
its incidence, and thus has dimension at least two.

The canonical system on a smooth projective model of (3) has
a moving part. Indeed the evaluation of the traced two-forms
has rank one, with line $W_z$ recovering $t$. The [trace construction](README.md#1-tracing-two-forms)
gives global regular two-forms on this surface. Their
ratios give the map to $W_z$, which is nonconstant because
$t$ varies. In particular on a smooth model resolving this map
a canonical divisor contains a general fiber over $t$, up to
linear equivalence. To see the fiber assertion directly,
$t$ is a rational function of the projective coordinates on
the trace image. For each general value of $t$ the contraction
plane $P$ is determined by $t$ and the fixed signs. Also
the trace map cannot be generically finite on this surface
by the [general type criterion](README.md#2-two-geometric-consequences).
Its image is therefore a curve. The generic fiber of (3) over
$t$ is geometrically integral, so $\mathbf Q(t)$ is algebraically
closed in the function field of (3). The field of the trace
image is exactly $\mathbf Q(t)$. A hyperplane through a general
point of that image gives the asserted canonical divisor.

By §2 a smaller normal closure requires a rational lift to
one of the six double covers of (3) obtained by adjoining
$\sqrt H$ or $\sqrt{H/\alpha^2}$, $H\in\mathcal H$. Every
such cover ramifies on the general fiber over $t$. In fact
the simple zeros of the corresponding norm used in §3 avoid
the branch set of (3) over the $B$-line, by the same
specialization check. This proves geometric integrality and
supplies a horizontal ramification curve.

Take a smooth projective model $Y$ of a cover mapping to the
chosen smooth model of (3), by normalization and resolution.
The canonical divisor on $Y$ dominates the sum of the pullback
$G$ of a general fiber over $t$ and an effective horizontal
ramification curve $C$, by the Jacobian formula. We have
$G^2=0$ and $GC>0$. For large $n$, $nG+C$ has positive
square and positive degree against an ample divisor, hence is
big by surface Riemann–Roch. It follows that $K_Y$ is big
as well. Weak Bombieri–Lang excludes density of rational points
on $Y$. The six images of their closures cannot supply a dense
set on (3), since the maps are generically finite. One may
restrict throughout to a smooth open with nonzero radicands.
This proves the assertion about the normal closure.

[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/orbifold-and-bounded-degree.md
