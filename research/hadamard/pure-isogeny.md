# Tangent pairings for classes from the base field

**Proposed lemma, 2026-12-30. AI-generated research, unrefereed.**

The two-isogeny descent can sometimes be sharpened by two
dimensions on **each** curve, using only conics over the base
field. See the [aligned calculation at 89](eighty-nine.md).

## 1. Statement

Let $K$ be a number field and let
$$
 E:\ y^2=x(x-R)(x-\bar R),\qquad R=A+B\sqrt D,
 \quad A,B,D\in K,\quad B\ne0,\quad \sqrt D\notin K .
$$
Here a bar denotes conjugation on $H=K(\sqrt D)$. Use the usual
Kummer coordinate $[x-R]$ in $H$. Call a class *pure* if it has
a representative in $K^\times$. Suppose $c,d\in K^\times$
represent two-Selmer classes. Put $t=A/B$, $n=t^2-D$.
On the covering for $c$, use coordinates $(z,u,v,w)$ over $K$,
where
$$
             c^2z^2=c(u+v\sqrt D)^2+R w^2.
$$
This means the two equations
$$
             2cuv+B w^2=0,\qquad (u-tv)^2-nv^2=c z^2 .       \tag{1}
$$
Choose $a,b\in K$ with $a^2-c b^2=n$. Such a choice exists
because the second conic has points everywhere locally and is
nonsingular, hence is soluble by Hasse–Minkowski. A point with
$v\ne0$ can be chosen by parametrization. Define
$$
 L_0=2c v-Bu+2Bw,\qquad L_w=a(u-tv)-nv-c b z.
$$
These are tangent forms to the two conics, at
$(u,v,w)=(1,-B/(2c),1)$ and $(u-tv,v,z)=(a,1,b)$.
The Cassels pairing on $E$ equals
$$
                  \boxed{\prod_P(d,L_0 L_w)_P}                 \tag{2}
$$
at places $P$ of $K$, using any local points of (1) at which
the product is nonzero.

## 2. Why both conics suffice

Over $H$ write $z_1=u+v\sqrt D$ and $z_2=u-v\sqrt D$.
As in the [tangent calculation at 65](sixty-five.md#4-a-tangent-pairing-for-the-second-row),
choose a tangent $L_2$ to the conic omitting $z_2$ and let
$L_1=\bar L_2$. Such points exist by the same local-to-global
argument. By the Cassels formula
([Fisher, Schaefer and Stoll, §4 and Theorem 6.3](https://www.mathe2.uni-bayreuth.de/stoll/papers/yoga.pdf#page=5)),
the pairing is the product over $H$ against the second tuple
$(d^2,d,d)$, hence the product of $(d,L_0 L_2)$ over $H$.
The norm formula for Hilbert symbols gives the product of
$(d,L_1L_2)$ over $K$, since $L_0^2$ drops out.

For $j=0,1,2,w$ let $D_j$ be the degree-two divisor cut out
over the tangency point of the conic omitting respectively
$z,z_1,z_2,w$. The hyperplane divisor of $L_j$ is $2D_j$.
Let $\iota_j$ denote the involution negating the omitted
coordinate. For any geometric point $P$ of the covering,
$D_j\sim(P)+(\iota_j P)$. Thus $D_1-D_2$ and $D_0-D_w$
are linearly equivalent. Indeed, after writing the first
difference using the point $\iota_2 P$ and the second using
$\iota_w P$, this follows from
$\iota_1\iota_2=\iota_0\iota_w$ in projective space.
Since $2D_2\sim2D_w$, the divisor
$D_1+D_2-D_0-D_w$ is principal. It is defined over $K$, so
a defining function may be taken over $K$ by Hilbert 90.
Consequently $(L_1L_2)/(L_0 L_w)$ is a square times a constant
over $K$. Hilbert reciprocity removes the constant. This proves
(2). Points on unused tangents are allowed by continuity on the
smooth covering.

**Only the second class needs to be pure.** For an arbitrary
first Selmer class represented by $\beta\in H^\times$, write
$N=\beta\bar\beta$. Replace the cover by
$$
          Nz^2=\beta(u+v\sqrt D)^2+R w^2.
$$
This is again a pair of quadrics over $K$. Write
$X+Y\sqrt D=\beta(u+v\sqrt D)^2$.
The projections omitting $z,w$ are respectively
$Y+B w^2=0$ and $X-tY=Nz^2$. Both conics are nonsingular.
for $\beta=c+e\sqrt D$, the binary parts
$Y=e(u^2+Dv^2)+2cuv$ and
$X-tY=(c-te)(u^2+Dv^2)+2(De-tc)uv$
have determinants $-N$ and $-nN$.
Take $L_0,L_w$ to be any tangent forms at $K$-points
of these conics. Formula (2) holds unchanged, since the
norm argument used just the second tuple $(d^2,d,d)$
and the same projective sign changes still act on the cover.

## 3. Application to an isogeny pair

Write $E'$ for the curve isogenous to $E$ by quotienting by
$(0,0)$ and $\hat\phi:E'\to E$ for the dual. For either curve
consider the vector space of square classes in $K$ lying in
its abscissa image at **every** place, with the usual conventions
at infinity and at zero. There is a natural map from the space
for $E'$ to the two-Selmer group of $E$. It sends $c$ to the
pure class $[c]$ in $H$. Indeed, if $Q\in E'(K_P)$ has
abscissa class $c$ locally, then
$$
                     \delta_E(\hat\phi Q)=[c].
$$
For $E:y^2=x(x^2+A_2x+B_2)$ the abscissa on the left minus
$R$ is $(x(Q)-A_2-2R)^2/(4x(Q))$ in the standard models.
At exceptional points the class identity follows by continuity.
Scaling either curve by a Weierstrass change of scale leaves
the square classes unchanged.

Pull back the alternating pairing by this map. The actual
abscissa image of $E'(K)$ lies in its radical, since the
Cassels pairing kills global points. A single value $-1$ on
the local space lowers the bound on the actual abscissa
dimension of $E'$ by two. With the roles reversed, a pairing
on $E'$ similarly sharpens the bound on $E$.

For checking the local spaces, the dimensions of the two
abscissa images over any odd completion sum to two. In fact
$$
 \dim E(K_P)/2E(K_P)=
 \dim E(K_P)/\hat\phi E'(K_P)+
 \dim E'(K_P)/\phi E(K_P)-
 \dim E'[\hat\phi]\left(K_P\right)/\phi(E[2]\left(K_P\right)).
$$
The left side is $\dim E[2]\left(K_P\right)$ because an open subgroup
has odd residue characteristic and is uniquely two-divisible.
The last dimension on the right is $2-\dim E[2]\left(K_P\right)$.
This proves the claim including places of split two-torsion.
At dyadic places the sum is $2+[K_P:\mathbf Q_2]$ instead.
Thus local upper bounds with the correct dimension sum are
the exact spaces.

If the two local spaces for $E,E'$ have dimensions $m,m'$,
then
$$
                 \dim\operatorname{Sel}_2(E/K)\le m+m'-1 .
$$
Indeed the norm of the Kummer class is the abscissa class,
so taking norms lands in the first space. Its kernel is pure.
An element with square norm differs from a constant by an element
of norm one, and $z/\bar z$ has class $[z\bar z]$.
For any representative $c\in K^\times$ of such a pure class,
a local point on $E$ representing it has square abscissa class,
so comes from the dual isogeny. By the formula above, $c$ agrees
with the abscissa class of its preimage after extension to the
quadratic algebra. Already over the base completion they differ
by at most $[D]$, which is the abscissa class of $(0,0)$ on
$E'$ because $A_2^2-4B_2=4B^2D$. Thus $c$ belongs to the second
space. Extension to $H$ kills at least the nontrivial class $[D]$,
giving the bound.
