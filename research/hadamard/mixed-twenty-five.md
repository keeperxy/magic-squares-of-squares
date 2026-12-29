# The mixed case at a vertex of denominator twenty-five

**Proposed computer-assisted proof, 2026-12-29. AI-generated research, unrefereed.**

**Theorem.** Under the hypotheses of [the two square tests at
twenty-five](twenty-five.md), replacing $m/l\equiv7\bmod25$ by
$5\nmid N$, the only possibility is $l=0$.

**Grid consequence.** No vertex of a primitive magic square of
nine distinct positive squares has least denominator twenty-five.

Here are two features of the proof. A simultaneous division by
two is detected at a single place of a degree-eight field. The
first local class that survives all the division tests is then
excluded by a product of Hilbert symbols on two tangent lines.

Use [the certificate](mixed_twenty_five.gp) in a fresh session,
e.g. `gp -fq -s64M research/hadamard/mixed_twenty_five.gp`.
The calculation works in PARI/GP 2.17.3 and 2.19.1. All auxiliary
points and the Hilbert witness are supplied explicitly. No class group
calculation is required.

## 1. The four individual factors

Suppose $l\ne0$. Replace both $m,l$ by their negatives if necessary
so $m\equiv1\bmod4$. Then $4\mid l$ and $m-\mathrm il$ is a
Gaussian square by primitive Pythagorean parametrization.
We have $5\mid ml$ since $5\nmid N$. Use
$J=527$, $h=47,1297$, $d_{47}=1781$, $d_{1297}=4469$ and
$A_h$ as in [the quadratic factor calculation](twenty-five.md#1-the-quadratic-factors).
Now
$$
      [A_{47}]=[A_{1297}]=[527]
$$
in the respective quadratic fields. Here is the change in the
local tests. The factors are nonsquare units at five, giving
$e=1$ in the notation there. At seventeen, at the prime where
$h+25\sqrt{d_h}$ has order two, the residue of $A_h/17$ is
$31(m^2-l^2)$, a nonsquare. Thus $f=1$ from the first field
and $a=0$ from the second. The signs in both classes are positive
by reducing modulo four. At thirty-one the corresponding unit
part $A_{1297}/31\equiv17(m^2-l^2)$ must have the character
of seventeen. Since $-1$ is a nonsquare, this gives $31\mid l$.
The same unit test with $A_{47}/31$ then excludes thirteen from
its class because thirteen is a nonsquare modulo thirty-one.

Use $h=47$, $d=1781$ from now on. Repeat
[the rational descent](twenty-five.md#2-a-rational-descent) with
$D=h^2+4J^2=625d$, $r=l/m$ and reference value $r_0=0$.
Choose the sign of the ordinate giving rational square abscissa.
The reference $(0,J)$ maps to infinity. The required abscissa
image on the isogenous curve $y^2=x(x^2+J^2D)$ is
$\{1,d\}$ modulo squares. Indeed the orders at two and five
are even. At thirty-one the negative unit part of $J^2D$
is nonsquare, so the order of $x$ is even there as well.
This leaves the classes $17^u13^v137^w$. If $u=1$, the tie
at seventeen forces $x/17\equiv\pm3$, both nonsquares,
whereas thirteen and 137 are squares. Thus $u=0$. At thirteen
the coefficient has order one, with nonsquare unit part.
The dominant terms give unit character $(-1)^v$ for $x$.
Since $137\equiv7$ is a nonsquare, $w=v$.

Take the cyclic quartic $F=\mathbf Q(a)$ with
$$
      (1-a^2)^2+(2h/J)a(1-a^2)-4a^2=0,\qquad
      b=(1+a)/(1-a).
$$
The [adjacent factor argument](twenty-five.md#3-two-adjacent-factors-over-a-cyclic-quartic)
now gives $[(r-a)(r-b)]=[ab]$ in $F$. At the reference point
at infinity on the cubic, the function $X-X(T)$ in the argument
has leading coefficient one in the parameter $-X/V$, so the
same square-class calculation applies there.
Consequently
$$
                 c=[m-l/a]=[m-l/b]
$$
is invariant under $\operatorname{Gal}(F/\mathbf Q)$.

The field data used below are verified in the certificate.
The prime at two is unique, with ramification degree two, and
$\pi_F=a-1$ is a uniformizer. Indeed $a\equiv1$ in the residue
field and $\pi_F^2/2=a(h+25\sqrt d)/(2J)-\pi_F$ is a unit.
Thus $m-l/a\equiv m-l\bmod\pi_F^5$, and the latter is locally
square since it is $1\bmod4$ and $F$ contains the unramified
quadratic subfield $\mathbf Q_2(\sqrt d)$.

The invariant class $c$ has a rational representative. If it is
nontrivial, its quadratic extension is Galois over $\mathbf Q$
with central kernel of order two. The decomposition group at
two is a complement since the unique dyadic place splits in
the extension. This gives a direct product and proves the assertion.
Outside $2,5,13,17,31,137$ all roots are units and at least two
have different residues. Indeed equality of $a$ and $-1/a$
would force $h^2+4J^2$ to vanish modulo the prime. Thus some
conjugate of $m-l/a$ is a unit. At seventeen and thirty-one
use one of the two unit roots, from the embedding where
$h+25\sqrt d$ has order two. Here $J(a-1/a)=h+25\sqrt d$ and
$17\cdot31\mid ml$.

At five the roots all reduce to three. Hence $m-l/a$ is a
square unit there, by reducing $m-\mathrm il$ using
$\mathrm i=2$. This leaves a rational class supported on
$-1,2,13,137$. The only rational classes trivial at the dyadic
place of $F$ are $1,d$ locally, since the local extension is
cyclic quartic with this unique quadratic subfield. Thus the
sign is positive and two absent. Since $d=13\cdot137$ is a
square in $F$, and thirteen is a nonsquare at the split prime
five, this proves $c=1$.

## 2. An elliptic curve over a field of degree eight

In $H=F(\mathrm i)$ put
$$
 z=\frac{m+\mathrm il}{m-\mathrm il},\qquad
 \alpha=\frac{1+\mathrm ia}{1-\mathrm ia},\qquad
 A=(1-\alpha)(1-\mathrm i\alpha)(1+\alpha).
$$
The quotient $(z-\alpha)/(1-\alpha)=(m-l/a)/(m-\mathrm il)$
is square. The same holds for $\mathrm i\alpha,-\alpha$
by using $b,-1/a$. We obtain points $P,P_0$ with abscissas
$Az,A$ respectively on
$$
       E:\quad y^2=\prod_{j=1}^3(x-R_j),\qquad
       (R_1,R_2,R_3)=A(\alpha,\mathrm i\alpha,-\alpha).
$$
The sign of $P$ will be chosen locally, and $P_0=(A,A^2)$.
Use the full Kummer map $\delta=(\delta_1,\delta_2)$ on
$E(H)/2E(H)$, with $\delta_j=[x-R_j]$. At a zero use the
class of the derivative and at infinity use the trivial class.
We also use $\delta_3=\delta_1\delta_2$. These assertions
about descent follow from the chord law and the usual halving
formula for a cubic with three rational roots.

At the unique dyadic place $v$, normalize the order by
$v(\pi)=1$ for $\pi=1+\mathrm i$, so $v(2)=2$. Use the integral
model
$$
 X=(x-R_1)/4,\qquad Y=y/8,\qquad
 Y^2=g(X)=X(X-d_0)(X-g_0),
 \qquad d_0=(R_2-R_1)/4,\quad g_0=(R_3-R_1)/4 .
$$
Here $v(A)=3$, $v(d_0)=0$, $v(g_0)=1$, and both coordinates
$X_0,Y_0$ of $P_0$ are units. In the formal group with
$t=-X/Y$,
$$
 X=t^{-2}+d_0+g_0-d_0g_0t^2+O(t^4),\qquad
 [2]t=2\{t+(d_0+g_0)t^3+O(t^5)\}.                         \tag{1}
$$
The first expansion follows from $1/t^2=X-d_0-g_0+d_0g_0/X$.
The second follows by doubling. All coefficients of doubling
are divisible by two since negation is $t\mapsto-t$ and hence
the identity modulo two. In particular doubling maps the disk
$v(t)\ge k$ bijectively to $v(t)\ge k+2$ for every $k\ge1$
by inversion of the integral series in braces.
For $v(t)\ge1$, the two Kummer classes are
$$
       [1+(d_0+g_0)t^2],\quad [1+g_0t^2].                     \tag{2}
$$
Indeed terms of order at least five after clearing $t^{-2}$
do not affect a unit square class by Hensel's lemma.

## 3. Detecting global halves locally

**Claim.** $E(H)/2E(H)\to E(H_v)/2E(H_v)$ is injective.

Take the set $S$ of 25 places above $2,5,13,17,31,137$.
It contains the support of all differences $R_i-R_j$.
Thus all Kummer coordinates have even orders off $S$, by the
cubic equation. Localization at $S$ is injective on the
square classes with this support condition. To see it, use
the [invariant class argument](twenty-five.md#4-rank-over-the-cyclic-quartic).
The Galois group of $H/\mathbf Q$ has order eight, the dyadic
place is unique and the discriminant is $2^8 13^6 137^6$.
Any nontrivial localization kernel would contain a nontrivial
rational class supported on $-1,2,13,137$. The classes $-1,d$
are trivial and $\sqrt2$ cannot belong to $H_v$ since together
with $\mathrm i$ it would give a totally ramified subfield of
degree four. Five splits completely, excluding thirteen as
before.

The local square-class spaces have total dimension
$10+24\cdot2=58$. The sum of the local Hilbert pairings is
nondegenerate. A global image is totally isotropic by
reciprocity, so the global dimension is at most 29.
The certificate verifies 29 independent classes directly by
ideal factorization and local square-class bits, choosing them
from eight supplied elements and their Galois conjugates. At odd places
use order parity and unit character. At two use order parity
and unit classes modulo $\pi^5$. Thus the computed basis is
complete.

At each odd place the three root differences have a common
order $k$. For even $k$, translation and scaling give distinct
roots modulo the prime, so each Kummer coordinate has even order.
For odd $k$ use the two independent classes of $T_1,T_2$,
where $T_i=(R_i,0)$. These give the full images since the
local dimension is two. At two the dimension is ten. These
dimensions follow from the local group formula, using the
two-dimensional rational two-torsion and adding the local
degree at two.

To span the dyadic image the certificate uses $T_1,T_2,P_0$,
eight formal samples from (2) and two more affine samples.
Specifically let $\omega=(1+\sqrt d)/2$ with the sign given
by $J(a-1/a)=h+25\sqrt d$, and
$w=(a-1-\pi\omega)/\pi^2$. The formal samples use
$t=\pi^j w^k$, $1\le j\le2$, $0\le k\le3$. The two
extra abscissas in the integral model are
$d_0+w^2+\pi w^8$ and $g_0+w+\pi w^9$.
The script checks square ordinates locally and rank ten.

Intersecting all local restrictions on two copies of the
29-dimensional global space leaves dimension four. Its dyadic
projection has rank four, proving the claim. In particular,
if a global point has a prescribed local half, that half is
global. Indeed a global half exists by the claim, and the two
halves differ by a global point of order dividing two.

## 4. A single class after division

Put $n=v_2(r)\ge2$ in $\mathbf Q$ and $r=2^n\rho$.
The abscissa difference in the integral model is
$$
       \Delta=X-X_0=\frac{\mathrm i A r}{2(1-\mathrm i r)},
       \qquad v(\Delta)=2n+1.
$$
Since $g'(X_0)$ is a unit, choose the sign of $Y$ so
$v(Y+Y_0)=2$ and $v(Y-Y_0)=2n-1$. The chord for $P-P_0$
has slope of order $1-2n$. Hence its formal parameter has
order $2n-1$. Divide $P-P_0$ on this disk by $2^{n-1}$
using (1), obtaining a local point $Q$ with parameter of
order one. By §3 every successive half is global. In
particular $Q\in E(H)$.

The following computation needs only $t(Q)\bmod\pi^5$.
Define
$$
 q=8\mathrm i\,g'(X_0)2^n\rho/A^3,\qquad
 s=\frac{4\mathrm i\rho}{A(1+q-q^2)}.
$$
Then
$$
              t(Q)\equiv s-(d_0+g_0)s^3\pmod{\pi^5}.         \tag{3}
$$
In detail, $(g(X)-g(X_0))/(4Y_0^2)\equiv q\bmod\pi^4$
by the formula for $\Delta$. Writing $Y/Y_0=1+2u$ gives
$u+u^2\equiv q\bmod\pi^4$ with $v(u)\ge1$,
so $u\equiv q-q^2\bmod\pi^4$. The parameter of $P-P_0$
is the reciprocal chord slope up to relative error of order at
least six, by the addition law. Dividing by $2^{n-1}$ now
gives $s\bmod\pi^5$. In (1) only the first doubling contributes
a cubic term to this precision, proving (3).

It suffices to take $n=2,3,4$ and $\rho=\pm1$ in (3).
Indeed $v(q)=2n-3$, so $n=4$ represents all larger values,
and only $\rho$ modulo four matters.
For (2) only $t(Q)\bmod\pi^3$ is needed. Its possibilities
up to sign are $4\mathrm i/A$ and $(4\mathrm i/A)(1+q_2)$
where $q_2$ uses $(n,\rho)=(2,1)$. Both give the same Kummer
class.

The certificate supplies three constants $D_1,D_2,D_3$ in
the first three columns of `constants()`. All columns use
the basis $1,\alpha,\alpha^2,\alpha^3$ followed by its
multiples by $\mathrm i$. The script verifies even orders
off $S$, square product and membership of the first two
classes in the global four-dimensional subspace of §3.
Their dyadic values agree with (2) in both cases. Injectivity
on that subspace proves
$$
                \delta_j(Q)=[D_j],\qquad j=1,2,3.              \tag{4}
$$

## 5. The tangent product

By (4) there is a global point above $Q$ on the intersection
$\mathcal D$ of the two projective quadrics
$$
          D_a s_a^2-D_b s_b^2=(R_b-R_a)w^2,\qquad
          (a,b)=(2,3),(1,2).                                   \tag{5}
$$
In this section $a,b$ are indices. With $w=1$ the projection
to $E$ has $x=R_i+D_i s_i^2$ and
$y=\sqrt{D_1D_2D_3}\,s_1s_2s_3$.
For $j=1,3$ omit coordinate $j$ and write $a,b$ for the
remaining pair in (5). The certificate supplies points
$(u_j,v_j,w_j)$ on the two individual conics, respectively
columns four through six and seven through nine of the matrix
in `constants()`. Set
$$
 L_j=D_a u_j s_a-D_b v_j s_b-(R_b-R_a)w_j w,\qquad
                f=L_1L_3 .
$$
We take the square class of $f$, independent of the scaling
of the coordinates. We may suppose $f\ne0$ at the global lift,
allowing its projection to be $Q$ or $-Q$. Indeed all three
$s_i$ are nonzero since $Q$ is nontorsion by (1). Each tangent
line vanishes at just one point of its conic and so excludes
at most two of the eight sign choices.

**Local variation lemma.** Over a completion $K$ of $H$, let
$B,B'$ be two points of $\mathcal D(K)$ where $f\ne0$.
There exists $M\in E(K)$ with
$$
    2M=P(B)-P(B'),\qquad [f(B)/f(B')]=\delta_2(M),           \tag{6}
$$
where $P$ denotes projection.

Here is a proof. Over an algebraic closure, a map from $E$
to $\mathcal D$ in the affine chart $w=1$ is given by
$$
     s_i=\frac{(x-R_i)^2-(R_i-R_j)(R_i-R_k)}
                  {2y\sqrt{D_i}},\qquad \{i,j,k\}=\{1,2,3\}.
$$
Choose the square root signs compatibly with the projection.
The map composes with projection to doubling by the doubling
formula. The intersection (5) is smooth by the distinct branch
values, and the projection has degree four. Thus the map is
an isomorphism of smooth projective curves. Equivalently,
the four generic preimages of a point under projection are
accounted for by its four halves, since translating by $T_i$
keeps $s_i$ and negates the other two coordinates by the
addition law. This also shows that Galois conjugation changes
the isomorphism only by a translation. With a local point
chosen as origin we can therefore identify $\mathcal D$ with
$E$ over $K$, and projection on differences is doubling.

Let $H_j$ denote the divisor class of a fiber of the map
forgetting $s_j$. The involution reversing $s_j$ is
$M\mapsto C_j-M$ in the identification just made, since it
negates projection and the discrepancy in the sum of the two
points is constant. Thus $H_j$ corresponds to a pair of
points of sum $C_j$. Composing the involutions for $1,3$
is translation by $T_2$, so $H_1-H_3$ corresponds to $T_2$.
The divisor of $L_1/L_3$ is twice the difference of the two
fibers through the supplied conic points. Hence on $E$ this
ratio is a constant times $(x-R_2)$ times a square by the chord
law. Taking the ratio of its values gives (6), including the
usual derivative and infinity conventions. This proves the lemma.

## 6. The Hilbert obstruction

For the fixed global lift the product over all places of the
Hilbert symbols $(\eta,f)$ must be one, where the certificate
uses
$$
 \eta=-871+
 \left(-\frac{6851}5+\frac{611}{10}\mathrm i\right)(\alpha-\alpha^3)
 +\left(\frac{1222}{25}+\frac{27404}{25}\mathrm i\right)\alpha^2 .
$$
This is integral with norm $5^4 13^8 17^4 31^4$.
There are no real places.

**Odd places outside $S$.** All root differences and $\eta$
are units. If $v(D_i)=2e_i$ use the locally rescaled coordinates
$s_i'=\varpi^{e_i}s_i$, where $\varpi$ is a uniformizer.
The two conics now have unit coefficients. Choose the simultaneous
coordinates primitive. On either conic the projected triple
is primitive too, by (5). The value of the polar form between
two primitive points on such a conic has even order.
Indeed its order is zero if the two reductions are distinct.
If they agree, choose a third point on the conic with distinct
reduction, possible by smoothness and the residue field conic
having at least four points. In the Gram determinant of the
three isotropic vectors the product of their three pairings
times two is a unit times the square of the coordinate determinant.
This gives the assertion.

Consequently
$$
    v(f)\equiv\sum_{j=1,3}
       \min\{v(u_j)+e_a,v(v_j)+e_b,v(w_j)\}\pmod2,
$$
where $a,b$ are as in (5). Any scaling of the simultaneous
coordinates contributes twice the same order. Only the support
of the $D_i$ and the two gcd ideals of the supplied conic
points needs checking. The routine `extras()` implements this
calculation, using the character of $\eta$ at each such place.

**Odd places in $S$.** The element $\eta$ is locally square
except at six places above seventeen and thirty-one. At those
places the root differences have odd order. The second Kummer
coordinates of $T_1,T_3$ pair trivially with $\eta$ as checked
in the certificate. By §3 these points generate the local
quotient by doubling, so (6) makes the symbol independent of
the lift. It suffices to evaluate it over the torsion point
$T_i$ with $v(D_i)$ even. The other two orders are odd. The
routine `testlift` verifies that the three required square
roots exist, then evaluates both tangents. The product at all
odd places, including those outside $S$, is $+1$.

**The dyadic place.** For each of the six representatives
in (3) take $t$ with the computed residue modulo $\pi^5$
and form
$$
             X_* = t^{-2}+d_0+g_0-t^2 d_0g_0.
$$
This is the abscissa of a local point $Q_*$ whose parameter
agrees up to sign with $t(Q)\bmod\pi^5$. Indeed the script
checks
$$
     v\left(t^2(X_*-d_0-g_0+d_0g_0/X_*)-1\right)\ge6 ,
$$
so the unit has a square root congruent to one modulo
$\pi^4$. Points with matching parameters modulo $\pi^5$
differ by a point of the formal disk of depth at least five,
hence by four times a local point by (1).

Apply (6) to the global lift and any local lift above $\pm Q_*$.
The resulting $M$ belongs to
$2E(H_v)+E[2]$ or to a translate of this set by $Q$, depending
on signs. The certificate checks that $\eta$ pairs trivially
with the second Kummer coordinates of $T_1,T_3$ and with $D_2$.
Thus the symbol at the global lift must equal the symbol at
the chosen local lift.

For precision, `sqroot` supplies approximations to each
nonzero root with absolute error of order at least 20.
After removing the valuation it uses Hensel's lemma, requiring
a residual order at least $20+v(2)-v(z)/2$ for the unit
square root of an input $z$. The routine `evalboth` checks
that each resulting tangent error has order strictly greater
than the order of the tangent value plus $2v(2)$. This certifies
the square class of each product. The routine tries all eight
sign choices.

The result is $-1$ at the dyadic place for all six representatives.
The global product would be $-1$, contrary to Hilbert reciprocity.
This finishes the theorem.

## 7. The vertex

Use the [grid reduction at twenty-five](twenty-five.md#6-the-grid-consequence)
with the deficient slot at $b$. The aligned case is excluded
there. In the mixed case $s_c=-s_d$ and the equal orders of
$Z_c,Z_d$ at five cancel in $C+\mathrm iD=Z_c^{s_c}Z_d^{s_d}$.
Thus the primitive Pythagorean representation of its square
root has $5\nmid N$. The two square tests hold as before,
so the theorem gives $l=0$. Then the edge product is one,
forcing $Z_c=Z_d$ and hence $c=d$. This contradicts distinctness
of the entries.
