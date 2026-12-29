# The curve at a fixed product of the four phases

**2026-12-29. Proposed AI-generated proof, unrefereed.** This is a
restriction on generating further grids from a single grid. The
existence of a proper rational grid remains open.

Use the signed affine grid with center root 1. Its eight other roots
satisfy $x_j^2=1+D_j$, $y_j^2=1-D_j$ with
$(D_a,D_b,D_c,D_d)=(a,b,a+b,a-b)$. Write
$$
 Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2.
$$
This represents a point of the circle with coordinates
$((x_j+y_j)/2,(x_j-y_j)/2)$. In particular
$\Im(Z_j^2)=D_j$. In formulas over an algebraic closure, use
$\Re z=(z+z^{-1})/2$, $\Im z=(z-z^{-1})/(2\mathrm i)$
for a circle variable, with $\mathrm i^2=-1$.

**Theorem.** Fix any four signs $s_j$ and any rational circle point
$U_0$ with $U_0^4\ne1$. The curve
$$
                         \prod_j Z_j^{s_j}=U_0
$$
is geometrically irreducible. Its smooth projective model has genus
73 and geometric gonality 16. There are exactly three degree-16 maps
to the projective line up to automorphisms of the target over the
algebraic closure. Over **any fixed number field** it has only
finitely many closed points of degree at most **eleven**.

Here degree concerns the joint field of the signed roots. The proof
does not impose a rank, a height bound or any conditions on center
primes. In Gaussian rank four the hypothesis on the product is
automatic since its valuations cannot all vanish. The result prevents
an infinite family of degree at most eight obtained by keeping even
one of the eight projective vertex products fixed. It gives no
uniform list as that product varies.

## 1. A genus-one quotient

For each negative sign replace $Z_j$ by $\mathrm i/Z_j$, which
preserves the offset and gives a rational change of coordinates.
Thus we may use the all-positive product $U=\alpha+\mathrm i\beta$,
a fourth root of unity times $U_0$. Introduce
$$
 r=Z_aZ_b,\quad l=Z_a/Z_b,\quad m=Z_c/Z_d,\qquad
 R=r^2,\quad V=lm,\quad W=l/m.
$$
We use the elimination in
[the mixed-direction identity, §9](../direction-index/README.md#9-why-swapping-the-mixed-pairing-does-not-give-a-fourth-point),
keeping both circle coordinates. The four squared phases are
$rl,r/l,Um/r,U/(rm)$. Substituting these into the two offset
equations and multiplying by units gives
$$
\begin{aligned}
 P&=U\big((VW+1+W/U)R-(VW+1+UV)\big)=0,\\
 Q&=U\big((VW-1+V/U)R-(UW-VW+1)\big)=0 .
\end{aligned}                                                    \tag{1}
$$
Eliminating $R$ gives, with $x=\Im V$,
$$
  (3x-2\beta)\Re W+\Re V\Im W=-2\alpha x .                     \tag{2}
$$
Indeed $\operatorname{Res}_R(P,Q)$ is $2\mathrm iU^2VW$ times
the left side minus the right side, with the factor applied to the
entire difference. The two equations cannot both be identically
zero in $R$ for a fixed pair $(V,W)$ in the torus. This would give
$W=U^2V=-V/U^2$, inconsistent with $U^4\ne-1$ for a rational
circle point.

Intersecting the line (2) with the circle gives a double cover of
the $V$-line with radicand
$$
 F(\beta,x)=(3x-2\beta)^2+1-x^2-4\alpha^2x^2
       =(1-2\beta x)^2+4(\beta-x)^2 .
$$
The line has no identically vanishing coefficients at a fixed $V$.
The quadratic in $x$ has discriminant $-16(1-2\beta^2)^2\ne0$
and does not vanish at $\pm1$. As $x=\Im V$ is branched exactly
there, the radicand has four simple zeros and even poles. Thus
(2) is geometrically integral with smooth projective model $E$ of
genus one. For clarity, the square root is defined over the ground
field, by taking the determinant of the normal vector of the line
and the circle point $W$.

Generically (1) determines $R$ uniquely and it is nonzero and
finite. For example, neither the coefficient nor the constant
term of $P$ can vanish identically on the irreducible bidegree
$(2,2)$ relation of $V,W$. Recover $r,l$ from $r^2=R,l^2=VW$,
put $m=V/l$, and take square roots of $rl$ and $Um/r$ for
$Z_a,Z_c$. The other two phases follow from their products.
These 16 choices form one free orbit of
$$
 G=\{(\epsilon_j)\in\mu_4^4:\ \prod\epsilon_j=1,\quad
                 \epsilon_j^2\text{ independent of }j\}
$$
acting by multiplication on the phases. There are no additional
curve components over a point of (2) by the uniqueness of $R$
on the image. There are no isolated points either, since the four
torus variables satisfy just three equations. In particular $G$
is transitive on the geometric components, and since $G$ is abelian
they have the same stabilizer.

## 2. Boundary points and inertia

Homogenize using the center root $e$. Write
$L_j^+=eZ_j,L_j^-=e/Z_j$ for the two linear forms in the roots,
so $L_j^+L_j^-=e^2$. Over $e=0$ and away from zero offsets,
one form in each pair survives. Record $n_j=+1$ if $L_j^+$
survives and $-1$ otherwise. On this locus the projective surface
is smooth, with $e$ and the offset ratio $t=b/a$ as local
coordinates after choosing a local scaling. This follows by
taking square roots of the eight nonvanishing cell forms. For fixed
$t$ and $n$ there are eight points, from four sign choices modulo
simultaneous negation. Compare
[the signed boundary description](../global-gaussian/signed-boundary.md#2-positive-square-on-the-unselected-boundary).

Only $\sum n_j=0$ can occur on the closure of the fiber. No branch
can specialize to a zero offset. Indeed in that case just one pair
has both forms vanishing, giving an order of $Z_j$ strictly between
$-v(e)$ and $v(e)$ on that branch, whereas the other three orders
sum to an odd multiple of $v(e)$.

On a balanced component the product function extends as a unit.
Since $(L_j^+)^2-(L_j^-)^2=2\mathrm i D_j$ with homogeneous
offsets, its square restricts to
$\prod_{n_j=+1}D_j/\prod_{n_j=-1}D_j$. The three functions
for signs beginning with a plus, and the remaining three inverses, are
$$
 \frac{t}{1-t^2},\qquad \frac{1+t}{t(1-t)},\qquad
 \frac{1-t}{t(1+t)} .
$$
Their critical values lie off the complex unit circle. For the
first they are $\pm\mathrm i/2$, for the next two they are real
with absolute values $3\pm2\sqrt2$. Thus each takes $U^2$ at
two distinct values away from the zero offsets. At each value
exactly four of the eight points have product $U$, since changing
both root signs in a single pair negates the product. The fiber
is smooth and transverse there by the nonzero derivative. This
gives **48 distinct boundary points**.

The stabilizer of such a point in $G$ is cyclic of order four,
generated by $g_n=(\mathrm i^{n_j})_j$. Indeed the surviving
linear forms acquire factors $\epsilon_j^{n_j}$ which must all be
equal for a projective fixed point. Each $g_n$ therefore preserves
a component, hence every component by §1. The three generators
for $++--,+-+-,+--+$ generate $G$. Their common square is the
central flip $z=(-1,-1,-1,-1)$, and their images modulo $z$
are independent, as seen by their signs on the three products
$Z_aZ_b,Z_aZ_c,Z_aZ_d$. Thus there is just one geometric
component. The generic reconstruction is separable, giving
the degree-16 Galois map $C\to E$ on smooth projective models.
The torus action is free away from the boundary, so
Riemann–Hurwitz gives $2g(C)-2=48\cdot3=144$.

Write $Y=C/\langle z\rangle$ and $\pi:Y\to E$. The three
residual generators $h_i$ of the group of order eight fix 16
points each. Indeed the 48 points fixed by $z$ remain distinct,
and their inertia groups drop to order two. On $E$ there are
four branch points per generator, with reduced sum $S_i$.

The functions $R,V,W$ on $E$ correspond in that order to the
three sign vectors above. For example $V=Z_a Z_c/(Z_b Z_d)$
has orders $\pm4$ upstairs at the 16 points for its sign vector
and its negative, and order zero at the rest. The same holds for
$W$ and for $R=U Z_aZ_b/(Z_cZ_d)$. Consequently each function
has two simple poles and two simple zeros on $E$, together
forming $S_i$. Denote its degree-two pole class by $D_i$.
Then $S_i\sim2D_i$. Each class $D_i$ is rational over $\mathbb Q$:
conjugation sends the circle coordinate to its reciprocal, and
zeros and poles are linearly equivalent.

## 3. Distinguishing the three pole classes

We claim that
$$
                       8(D_i-D_j)\ne0\quad (i\ne j) .             \tag{3}
$$
First, $2(D_i-D_j)\ne0$. Indeed any two of $R,V,W$ generate
the function field of $E$. Each has degree two and they cannot
differ by a fractional linear change. If two generated the
same rational subfield, (1) would make the third rational in them. For $V,W$ this is §1. For the other pairs one can also
see the nonvanishing coefficient directly in $P$. As a polynomial
in $V$ its coefficient is $U(W(R-1)-U)$, and in $W$ it is
$U(V(R-1)+R/U)$. Simultaneous vanishing
of coefficient and constant in $P$ would constrain the two
retained variables to a finite set. In the first case
$W(R-1)=U$, $R(1+W/U)=1$, in the second
$V(R-1)=-R/U$, $R=1+UV$. Both systems have only finitely many
solutions. Thus each pair has an irreducible bidegree $(2,2)$
relation.

For each eliminated variable $T=R,V,W$ take
$\operatorname{Res}_T(P,Q)$, computed as the two-by-two
determinant of the linear coefficients and constants. In each
case the matrix of coefficients in powers $0,1,2$ of the two
remaining variables has determinant
$$
                          -2U^4(U^4-1) .                         \tag{4}
$$
For instance, eliminating $R$ gives
$$
 \begin{pmatrix}
 -2U^2&-U^3-U&-U^2\\
 -U^3+U&0&-U^3+U\\
 U^2&U^3+U&2U^2
 \end{pmatrix}.
$$
For $V$ and $W$ respectively the matrices in the remaining
coordinate and $R$ are
$$
 \begin{pmatrix}
 U^3&U^3+U&-U\\ U^4+2U^2&0&-2U^2-1\\ U^3&-U^3-U&-U
 \end{pmatrix},\qquad
 \begin{pmatrix}
 -U^3&U^3-U&-U\\ -U^4+2U^2&0&1-2U^2\\ U^3&U^3-U&U
 \end{pmatrix}.
$$
If $2D_i\sim2D_j$, pull back the binary quadratics in each
of these two projections to the same degree-four line bundle.
The two spaces of dimension three in a four-dimensional section
space intersect in at least two independent sections. Their ratio
would give a nonconstant equality of rational functions of degree
at most two in the respective projections. Cross multiplication
gives a relation of coefficient rank at most two, impossible
by (4) and uniqueness of the bidegree $(2,2)$ relation.

To pass to (3), take $x=2t/(1+t^2)$ in the double cover of §1.
Its model $y^2=(1+t^2)^2 F(\beta,2t/(1+t^2))$ reduces modulo
three to
$$
                     y^2=(1+\beta^2)(1+t^4).
$$
Here $\alpha,\beta$ are integral at three by the circle equation.
The quartic has distinct roots, giving good reduction. Its smooth
completion has four rational points. For $\beta=0$ modulo three
they lie over zero and infinity, fixed by $(t,y)\mapsto(-t,y)$.
Otherwise they lie over $\pm1$, fixed by
$(t,y)\mapsto(1/t,y/t^2)$. In each case the nonidentity
involution fixing a rational origin acts as negation. Thus the
reduced Jacobian has rational group of exponent two. Reduction is
injective on rational two-power torsion by the formal group,
which proves (3).

## 4. All minimal pencils

If a map $f$ of degree $d$ to the projective line is changed by
an automorphism $h$, then $(f,f\circ h)$ pulls the diagonal back
to a divisor of degree $2d$ containing all fixed points of $h$.
Thus every map of degree at most 16 on $C$ descends through $z$
since $48>32$. On $Y$ a map of degree below eight must likewise
descend through all three $h_i$, which is impossible since $\pi$
has degree eight. Conversely each of $Z_aZ_b,Z_aZ_c,Z_aZ_d$
has degree 16 on $C$, since its square up to a constant is a
degree-two function on $E$.

Now take a degree-eight map $f$ on $Y$ and put
$M=f^*\mathcal O(1)$. For every $h_i$ changing $f$, the
diagonal divisor consists exactly of the 16 fixed points.
Pushing its class down to $E$ gives
$$
                  2\pi_*M\sim4S_i\sim8D_i .
$$
By (3) at most one generator can change $f$. Thus $f$ descends
through two generators, giving a degree-two map on the double
cover of $E$ branched over the four remaining branch points.
This curve has genus three. It has at most one degree-two pencil,
since two distinct ones would give a birational bidegree $(2,2)$
image of arithmetic genus one. Hence the three displayed maps,
distinguished by the generator changing them, exhaust the minimal
pencils up to target automorphisms.

## 5. Points of bounded degree

Over any fixed number field suppose there are infinitely many
closed points of some degree $d\le11$. Each has a unique effective
representative of its divisor class by gonality. By
[Faltings's theorem on subvarieties of abelian varieties, as stated
in Theorem 2.5 here](https://www.math.brown.edu/ivogt/IsolatedAndParameterizedPointsOnCurves.pdf#page=6)
the image $W_d$ of the symmetric power contains a positive-dimensional
abelian translate containing infinitely many such classes. Use one
rational degree-$d$ class to identify the Picard torsor with the
Jacobian. The theorem applies directly since for $d<16$ the
Abel map embeds the symmetric power. Both the map and its
differential are injective by $h^0(D)=1$.

For each class $D$ in the translate, the sums of the effective
representatives of $D+a,D-a$ move in $|2D|$, since a divisor has
only finitely many effective subdivisors. For $d<8$ this contradicts
gonality. For $d=8$ every such moving system gives a minimal
pencil with that class, with no possible base points. This
contradicts §4 since doubling the translate gives infinitely many
classes.

For $9\le d\le11$, take $D$ represented by one of the closed
points, away from the boundary. The system $|2D|$ has no base
points. Its fixed part would be Galois invariant and supported
on the conjugates in $D$, hence would contain $D$ if nonempty,
leaving degree below the gonality. Use $2D$ and a disjoint member
to give a map of degree $2d$. It factors through $z$ by the
diagonal argument since $4d<48$. Hence $D$ is invariant under
$z$, impossible for an odd number of points off the fixed locus.
At degree ten the image
downstairs would instead give infinitely many degree-five
points on $Y$, since each ten-point orbit breaks into five pairs
under the rational central flip.

## 6. Excluding degree five on the intermediate curve

The curve $Y$ has genus 25 by Riemann–Hurwitz for $\pi$. It has
only finitely many points of degree at most four, since their lifts
have degree at most eight on $C$. If infinitely many degree-five
points existed, [Kadets and Vogt, Theorem 1.3](https://arxiv.org/pdf/2208.01067#page=2)
would give a degree-five map to a curve with infinitely many rational
points. Indeed for $d=5$ their parameters are $m=2$, $\varepsilon=2$,
so the alternative genus bound is $\max(11,10)=11$, and five is
prime. By Faltings the target has genus zero or one.

The gonality of $Y$ is eight by §4, excluding genus zero.
There is no nonconstant map of degree at most four from $Y$ to
any elliptic curve over the algebraic closure. Such a map composed
with the varying degree-two pencils on the elliptic curve would
contradict either gonality or the finite list of minimal pencils
in §4. In the equality case the pencil classes do vary since
pushforward after pullback multiplies by four on the elliptic
Picard group.

Suppose $f:Y\to B$ has degree five with $B$ elliptic. For each
generator $h_i$, the map $f-f\circ h_i$ is nonconstant since it
vanishes on the 16 fixed points and $f$ cannot factor through a
double quotient. Its degree is at least 16. The sum of the degrees
of $f-f\circ h_i$ and $f+f\circ h_i$ is 20 by the parallelogram
identity for maps to an elliptic curve (constant maps have degree
zero). Indeed on $B\times B$ the diagonal plus the antidiagonal is
linearly equivalent to twice each of the two axes taken together,
by the divisor of the difference of the two Weierstrass abscissas.
Thus $f+f\circ h_i$ is constant by the preceding paragraph.

It follows that $h_1h_2h_3$ acts through $f$ as $b\mapsto T-b$
on $B$ for some $T$. Choose a geometric fixed point on $B$.
Its fiber has odd total multiplicity, so must contain a fixed
point of $h_1h_2h_3$. But this involution acts freely by §2.
This rules out degree five on $Y$ and completes the proof.
