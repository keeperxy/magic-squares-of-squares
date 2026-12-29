# Two aligned curves of genus three and their marked subgroups

**2026-12-29. AI-generated proposed proofs, unrefereed.** The
existence problem remains open. The arguments here have no prime
support, exponent or height hypotheses.

Use the [four offsets and normalized phases](../endpoints/README.md#1-four-phases)
of a proper square. Thus $a,b,c=a+b,d=a-b$ are nonzero and distinct
in absolute value. Write $W_j=Z_j^2$ with $Z_j$ on the rational unit
circle, real coordinate odd at 2, and $\Im W_j=j$. Put
$$
 q_\pm=Z_a Z_b^{\pm1},\qquad l_\pm=Z_c Z_d^{\pm1},
 \qquad X_\pm=\Re(q_\pm^2).
$$

**Theorem.** For **both** $X=X_+,X_-$, the smooth projective curve
$$
 C_X:\quad u^2+v^2=1,\qquad w^2=X^2-u^2v^2
$$
has genus three and at least 56 rational points. The parameters have
distinct squares. With
$$
 E_X:\ y^2=x(x^2-x+X^2),\qquad F_X:\ y^2=x(x-1)(x-4X^2)
$$
there is a rational isogeny decomposition
$$
 J(C_X)\sim E_X^2\times F_X,\qquad
 \operatorname{rank} E_X(\mathbb Q)\ge2,\qquad
 \operatorname{rank} F_X(\mathbb Q)\ge1.
$$
Write $e$ for the primitive center root. Then

* **At least one** of the two curves has
  $\operatorname{rank} E_X(\mathbb Q)\ge3$, hence Jacobian
  rank at least seven. More precisely, [rank two on the marked
  subgroup](heights.md) requires $D^2\log D<2400\log e$, where
  $D$ is the denominator of $q_\pm$. In that rank-two case one
  edge denominator must be coprime to $D$ and the other divisible
  by $D$.
* **If $v_2(a)=v_2(b)$**, both curves have
  $\operatorname{rank} E_X(\mathbb Q)\ge3$ and
  $\operatorname{rank} F_X(\mathbb Q)\ge2$, hence **both
  Jacobians have rational rank at least eight**. This part uses
  no height estimates.
* Consider the four outer progressions in the coefficient grid
  $e^2(1+ia+jb)$. Let $L$ be the product of the four gcds of
  their integer roots. If either $L$ or $2L$ is not the area of
  a rational right triangle, **both Jacobians have rank at least
  eight**. The [area test](areas.md) gives three further necessary
  areas for either elliptic factor to have minimum marked rank.
* For [three prime divisors](blocks.md) of the center root, both
  Jacobians have rank at least eight. The proof compares points
  at the primes in an intermediate row and uses a
  [triangle of canonical heights](active.md) for two edge exceptions.
* [Two linked square-class tests](#6-the-dependence-of-the-two-tests-and-a-second-descent-coordinate)
  can raise the [bounds on both factors](#7-a-simultaneous-test-on-f).
  In particular if $1-a^2-b^2$ is nonsquare,
  at least one of the Jacobians has rank at least eight, or at
  least ten under the equal-valuation hypothesis.

The images of the displayed orbits already supply the elliptic
lower bounds. On $F_X$ their subgroup has rank at most two.

These are necessary conditions on a pair of parameters varying with
the square. The proof uses the [aligned determinant](../four-prime-endpoints/count.md#2-a-determinant-square-for-every-pair-of-directions)
in a form derived below, the [endpoint descents](../endpoints/descent.md)
and one additional small descent. The [height argument](heights.md)
also uses a formal subgroup estimate from the T quotient argument.
None of the arguments requires a Gaussian rank assumption, bounded
search or computation of Mordell–Weil generators.

## 1. The marked orbits

Fix either $q=H+iS=q_\pm$, with $q^2=X+iY$, and put $K+iL=q_\mp$.
The two numbers $2SK,2HL$ are $c,d$ in some order. Write
$$
 l_+=u+iv,\qquad l_-=U+iV,\qquad
 a=vU,\quad b=uV,\quad c=vU+uV,\quad d=vU-uV.
$$
All circle points here have odd real coordinate and imaginary
coordinate divisible by four. This follows by reduction modulo
eight for the $Z_j$ and then multiplication. The squares have real
coordinate $1\bmod32$ and imaginary coordinate divisible by eight.
None of $q_\pm,l_\pm$ lies on an axis by distinct absolute offsets.
In particular $X\ne0,\pm1,\pm1/2$, the last exclusion also following
from rationality of $Y$. We have
$$
 X_--X_+=2ab,\qquad X_+X_-=1-a^2-b^2=u^2U^2+v^2V^2.       \tag{1}
$$
The first identity and the congruence modulo 32 separate the two
values of $X^2$.

Put $t=v/u$ and take $r=V/U$ for $q_+$ or $r=-V/U$ for
$q_-$. Indeed $2SK=c$ in the first case and $2SK=d$ in the
second, and negating $r$ preserves the edge orbit. The equation
$H^2(2SK)^2+S^2(2HL)^2=Y^2$ gives
$$
 B_X:\quad X^2(t^2+r^2)-Y^2(1+t^2r^2)+2Xtr=0.            \tag{2}
$$
As a quadratic in $r$ its quarter-discriminant is
$Y^2(X^2(1+t^2)^2-t^2)$. In particular
$$
 w=\frac{(X^2-Y^2t^2)r+Xt}{Y(1+t^2)}
$$
works on $C_X$, and swapping $t,r$ works for $l_-$. The orbit with
$u+iv=q^2$ is automatic, with $w=X^2$.

Here are the checks for counting points.

* A zero of $w$ would make $1-X^2$ and $1-4X^2=(u^2-v^2)^2$
  nonzero squares, excluded by [the first pair in (2) of the endpoint proof](../endpoints/README.md#2-why-eight-types-suffice).
* The two edge orbits are distinct since $\Re(l_+^2),\Re(l_-^2)$
  differ by $2cd$ up to sign and are both $1\bmod32$.
  If an edge orbit met the automatic one, then
  $l_\sigma=\pm q_\tau^{\pm2}$, since odd real coordinates exclude
  an interchange. Squaring gives the doubled-corner relation of
  [endpoint §6](../endpoints/README.md#6-the-two-pairs).
  Its proof there uses only the angle equations and distinctness,
  so it applies to arbitrary support.
* Off the axes the coordinates cannot have equal absolute values
  since $1/2$ is not a rational square. Independent signs on $u,v,w$
  and interchange therefore give 16 points per orbit. The axes
  supply eight more.

For the ranks, write $\nu=v_2$ and set $n=\nu(Y)$. The identities
$2SK,2HL\in\{c,d\}$ and $a=vU,\ b=uV$ give
$$
 n\ge\min(\nu(a),\nu(b)),\qquad
 b_0:=\min(\nu(v),\nu(V))=\min(\nu(a),\nu(b))\le n.          \tag{3}
$$
Here $n\ge3,\ b_0\ge3$. The strict inequality $b_0<n$ holds
for both parameters exactly when $\nu(a)=\nu(b)$, since the
two $n$ values are $\nu(c),\nu(d)$.

## 2. Quotients and the edge relation on F

Over $\mathbb Q(i)$ put $z=u+iv$. Then
$16z^4w^2=z^8+(16X^2-2)z^4+1$. The eight roots are simple by the
exclusions on $X$. Riemann–Hurwitz gives genus three. The three maps
are
$$
 (u^2,uw),\qquad (v^2,vw),\qquad
 (4u^2v^2,4uv(u^2-v^2)w).
$$
They land on $E_X,E_X,F_X$ respectively. The pullbacks of
$dx/(2y)$ are $v,-u,-1$ times $du/(vw)$, hence independent.
This proves the isogeny assertion. In fact the subgroup of the
Jacobian generated by differences of the marked points has rank
$2r_E+r_F$, where $r_E,r_F$ are the respective marked ranks.
To see this take signed sums over the changes of signs of $u,v$.
The three image ordinates transform by the distinct nontrivial
characters of this four-group. Weighting by one character gives
a degree-zero divisor with image four times the chosen point on
one factor and zero on the other two. Interchange of $u,v$ gives
the same marked subgroup on both copies of $E_X$.

The last map factors through (2), using
$uv=t/(1+t^2)$, $u^2-v^2=(1-t^2)/(1+t^2)$ and the displayed $w$.
Call it $\phi:B_X\to F_X$ and take smooth projective models.
The discriminant in §1 has four simple roots, so $B_X$ has genus one.
The involution $\iota$ swapping $t,r$ has geometric fixed points.
Indeed on the diagonal its polynomial is
$-Y^2(1+t^4)+2(X^2+X)t^2$, which has four simple roots since
$(X^2+X)^2-Y^4=(1+X)^2(2X-1)\ne0$.
With a fixed point as geometric origin the nonidentity involution
is negation. A morphism of elliptic curves is a translation of a
homomorphism, so $\phi+\phi\circ\iota$ is constant.

Write $T_F=(0,0)$ and translate $\phi$ by $T_F$. Evaluate the
constant at $(0,Y/X)$, which maps under $\phi$ to $T_F$ and after
swapping has automatic abscissa $4X^2Y^2$. Thus the translated
edge images $D_+,D_-$ satisfy
$$
 D_++D_-=D_0,\qquad x(D_0)=1/Y^2,\qquad
 x(D_+)=X^2/(u^2v^2),\quad x(D_-)=X^2/(U^2V^2).            \tag{4}
$$
Here $D_0$ is a translated automatic image. Other sign choices
change the corresponding images at most by negation. The point
count therefore gives at most two free directions on $F_X$.

## 3. A rank test on F

We use the formal logarithm on an integral model at 2, extended to
the group by taking multiples. In the formal group a point with
$\nu(x)=-2h<0$ has logarithm of valuation $h$. Indeed $-x/y$ has
valuation $h$ and the invariant differential in that parameter is
even with integral coefficients, since negation negates the
parameter. Integration introduces only odd denominators. In
particular the formal group has no nonzero torsion. This argument
applies also to $E_X$ below.

By (4), $D_0$ and the shallower edge $D$ have logarithms of
valuations $n$ and $b_0$. Both points are doubles. For $D$ all
three differences of its abscissa from $0,1,4X^2$ are squares,
with square roots $X/(uv),w/(uv),X(u^2-v^2)/(uv)$ using the
appropriate edge. This is the ordinary halving criterion for a
split cubic, also obtained by the [three-root line formula](../endpoints/descent.md#descent-for-the-irreducible-cubics).
For $D_0$ take the explicit half
$$
 H_F=(2(1+X),\ \pm2Y(1+2X)).
$$
Substitution and duplication give $x(2H_F)=1/Y^2$.

In particular $D_0$ is nontorsion. Suppose now $b_0<n$.
If the two points were dependent, a coprime relation $mD_0=kD$
would have $m$ odd and $k$ even by (3). Thus $mH_F$ would lie
in $2F_X(\mathbb Q)+F_X[2](\mathbb Q)$. The descent homomorphism
$x-1$ takes the four points killed by two to the classes
$$
 1,\ -1,\ 1-4X^2,\ 4X^2-1 .
$$
At $H_F$ it takes the class $1+2X$. Modulo eight only $4X^2-1$
can match, and that would make $2X-1=1-4S^2$ square. This is
impossible since $1-S^2=H^2$ by the same endpoint descent as in
§1. This proves independence and, with (4), the exact rank of two in this case.

## 4. A descent for the automatic directions on E

Write $E=E_X$, $T=(0,0)$ and $\Delta=1-4X^2$. The endpoint
descent of §1 makes $\Delta$ nonsquare, so $E(\mathbb Q)[2]$
has order two. On the subgroup of points with square abscissa
(including $O,T$) use the homomorphism
$$
 \alpha:E(\mathbb Q)_{\rm sq}\longrightarrow
 \mathbb Q^\times/\big(\mathbb Q^{\times2}\langle\Delta\rangle\big),
 \qquad
 \alpha(x,y)=[2x-1+2y/\sqrt{x}],\quad
 \alpha(T)=[2X-1],\quad \alpha(O)=1.                           \tag{5}
$$
Indeed on $E':y'^2=x'((x'+1)^2-4X^2)$ a lift has
$x'=2x-1\pm2y/\sqrt{x}$ and $y'=2\sqrt{x}\,x'$ up to sign.
The dual two-isogeny has abscissa $y'^2/(4x'^2)$, and the two
lifts of $T$ have abscissas $-1\pm2X$. Taking the abscissa
square class upstairs gives (5) since the kernel point has class
$\Delta$. These are the [usual two-isogeny formulas](../endpoints/descent.md#curves-with-rational-two-torsion).

Use
$$
 P=(1,X),\qquad R=(1+Y,1+Y).
$$
The axes give $P,T$ up to signs. The automatic orbit gives
$P+T$ and $2R$ up to signs, since their abscissas are $X^2,Y^2$.
Here $1+Y=(H+S)^2$. We claim that the three classes
$$
 \alpha(T)=[2X-1],\quad \alpha(P)=[1+2X],\quad
 \alpha(R)=[(1+2H)(1+2S)]                                  \tag{6}
$$
are independent. Choose $H\equiv1\bmod4$ by negating $q$ if
necessary. Their representatives are $1,3,3\bmod8$, respectively,
and $\Delta\equiv5\bmod8$. Thus no product can have the ordinary
square class of $\Delta$. The first representative is nonsquare
by §3. It remains to exclude ordinary squares
$$
 (2H-1)(1+2S),\qquad (2H-1)(1-2S),                           \tag{7}
$$
obtained by multiplying the last two classes with or without the
first and using $1+2X=(2H-1)(2H+1)$.

Suppose $(1\pm2S)/(2H-1)=z^2$ and set $f=2H-1$.
Then $(f+1)^2+(z^2 f-1)^2=4$. The discriminant requires
$$
 3z^4-2z^2+3=g^2 .
$$
Thus $(3z^2,3zg)$ lies on $y^2=x(x^2-2x+9)$. Its only nonzero
rational abscissa is 3, as checked below. But $z^2=1$ would give
$H\mp S=1$, contrary to $HS\ne0$. This proves (6). Consequently
the subgroup generated by $P,R,T$
has rank two. Its quotient by doubles has dimension at least
three and its rational two-torsion has dimension one.

**Small descent.** In the [two-isogeny notation](../endpoints/descent.md#curves-with-rational-two-torsion)
the abscissa classes on $E(-2,9)$ are contained in $\{1,3\}$
by positivity. Its dual $E(4,-32)$ scales to $E(1,-2)$.
On the latter the class $-2$ occurs and $-1$ would require
$-r^4+r^2s^2+2s^4$ square for coprime integers $r,s$.
This is $3$ or $2\bmod4$ with one even, and $2\bmod8$ with
both odd. Hence the second image has order two and the rank
is zero. Good reduction counts at 5 and 7 are 4 and 12 by
direct substitution. The points $O,(0,0),(3,\pm6)$ exhaust
the resulting torsion bound.

## 5. The extra direction on E

For either edge $(u,v,w)$ put
$$
 A=(u^2,uw),\qquad B=(v^2,vw).
$$
Let $\Lambda$ be generated by $P,R,T$ and the two edge pairs
$A,B$. All their abscissas are squares. Adjoining $R$ instead
of just $2R$ does not change rank. By (5), using opposite signs
of the square roots for the two points,
$$
 \alpha(A)=[u^2-v^2+2w],\qquad
 \alpha(B)=[-(u^2-v^2+2w)].
$$
Since $\alpha(P)\alpha(T)=[-\Delta]=[-1]$, we have
$$
 W=A+B+P+T\ \in\ker\alpha .                                \tag{8}
$$

Suppose first $b_0<n$. We show that for the shallower edge
this kernel element survives
in $\Lambda/2\Lambda$. All logarithms in what follows are at 2.
Duplication gives $x(2P)=Y^4/(4X^2)$ and translation by $T$
sends $x$ to $X^2/x$. Thus $2P+T$ and $2R+T$ have formal
depths $2n-1,n$ respectively. Consequently
$$
 \nu(\log P)=2n-2,\qquad \nu(\log R)=n-1.
$$
For an edge write $b_1=\nu(v)$. The point $B+T$ has depth $b_1$.
One of $A\pm P$ has depth $2b_1-1$, since the abscissa difference
is $-v^2$ and one choice of ordinate difference has valuation one
(both ordinates are odd). The squared chord slope then dominates
all integral terms of the new abscissa. In particular
$$
 \nu(\log B)=b_1,\qquad
 \nu(\log A)\ge\min(2b_1-1,2n-2).
$$
Every logarithm in $\Lambda$ thus has valuation at least $b_0$
by (3), whereas $\nu(\log W)=b_0$ when $b_1=b_0$. This proves
$W\notin 2\Lambda$.

The target of (5) has exponent two. By (8) and the nonzero class
just proved,
$$
 1+\operatorname{rank}\Lambda=\dim_{\mathbb F_2}\Lambda/2\Lambda
 \ge 1+\dim_{\mathbb F_2}\alpha(\Lambda).
$$
Here the equality uses $\Lambda[2]=\{O,T\}$. In particular the
following refinement holds. In the target of (5) modulo the three
classes (6), let $j_X$ be the dimension spanned by the two classes
$$
 [u^2-v^2+2w_+],\qquad [U^2-V^2+2w_-]
$$
from §1. The sign of either $w$ is immaterial because the two
choices multiply to $\Delta$. Then
$$
 \boxed{\quad \operatorname{rank}\Lambda\ge3+j_X,\qquad
 \operatorname{rank}J(C_X)(\mathbb Q)\ge8+2j_X.\quad}
$$
Here both boxed bounds assume $b_0<n$.
The proof of rank three only needs the shallower edge. A single
extra orbit on a curve with parameter $X+iY=q^2$ therefore
suffices for both basic rank bounds whenever its even coordinate
has valuation less than $\nu(Y)$.

## 6. The dependence of the two tests and a second descent coordinate

Return to arbitrary valuations. Set $\epsilon=1$ if $b_0<n$
and $\epsilon=0$ otherwise. The two classes defining $j_X$
always coincide in the indicated quotient, so $j_X\le1$. A different class can add one more rank.
Write
$$
 M=\Re W_a,\qquad N=\Re W_b,\qquad z=uU,\qquad p=vV.
$$
For $X=X_+$ define $\kappa_X=[X(M-p)(N-p)]$ in the ordinary
rational square-class group. For $X=X_-$ change $p$ to $-p$.
Write $k_X=0$ for the trivial class and $k_X=1$ otherwise.
We will prove
$$
 \boxed{\quad \operatorname{rank}\Lambda\ge2+\epsilon+j_X+k_X,\qquad
 \kappa_{X_+}\kappa_{X_-}=[1-a^2-b^2].\quad}                \tag{9}
$$
In particular, if $1-a^2-b^2$ is nonsquare, at least one
parameter has $k_X=1$. The product in (9) follows from (1),
$M^2-p^2=u^2$ and $N^2-p^2=U^2$.

It suffices to do the calculation with $X=X_+=MN-ab$.
Replacing $b$ by $-b$ inverts $Z_b$, interchanges $Z_c,Z_d$
and negates $V$, so gives the other case. Using $D$ locally for the real coordinate
of $W_d$, put
$$
 C=z-p,\qquad D=z+p,\qquad Z=D+M+N,\qquad g=1+2X.
$$
Take the two edges in the order $l_+,l_-$ and use subscripts
$1,2$ on the points of §5. We can choose
$$
 w_1=Mz-Np,\qquad w_2=Nz-Mp .
$$
Indeed $X=MN-zp$, so
$X^2-w_1^2=(M^2-p^2)(N^2-z^2)=u^2v^2$, and likewise for $w_2$.
The lifts of $A_i$ in §5 have abscissas
$$
 \begin{aligned}
 \delta_1&=u^2-v^2+2w_1=Z(C+M-N),\\
 \delta_2&=U^2-V^2+2w_2=Z(C-M+N).
 \end{aligned}
$$
For example $CD=u^2U^2-v^2V^2$ and $M^2-N^2=b^2-a^2$.
Now
$$
 \delta_1\delta_2=Z^2(2X-1),\qquad
 g=Z(M+N-D),\qquad
 \delta_1+g=2Z(M-p),\quad \delta_2+g=2Z(N-p).              \tag{10}
$$
This proves the assertion about $j_X$.

On the same domain as (5), take both descent coordinates upstairs,
$$
 \chi(Q)=([x'],[x'+g])\pmod{\langle([\Delta],[g])\rangle}.
$$
These are the two ordinary abscissa homomorphisms on $E'$ at
the roots $0,-g$, with the usual derivative class at the root
itself and class one at infinity. The quotient removes the choice
of lift. Projection to the first coordinate modulo $\Delta$ is
$\alpha$. A pair $(1,\xi)$ vanishes in this target precisely for
$\xi=1$ since $\Delta$ is nonsquare.

The point $A_1+A_2+T$ has image $(1,\kappa_X)$, by (10) and the
lift $x'(T)=2X-1$ with $x'(T)+g=4X$. We claim also
$$
 \chi(B_1+A_2+P)=\chi(B_2+A_1+P)=1 .                       \tag{11}
$$
For the first sum use the lifts $-\delta_1,\delta_2,g$ as abscissas.
Their product has class $\Delta$, so divide the second product
by $g$. Using $g-\delta_1=2Z(N-z)$, what remains is the class
$$
 [2(N-z)(N-p)]=[2(N+z)(N+p)].
$$
Indeed $N^2-z^2=v^2$ and $N^2-p^2=U^2$. Set
$J=(N+z)(N+p)$. Then
$$
 (J+vU)^2=2J(N^2+zp+vU)=2J(1+b)(1+d).
$$
All factors on the right are nonzero and the last two are squares
from the original grid. This proves the first equality of (11).
For the second interchange the two edges and $a,b$ and use
$(1+a)(1-d)$.

When $b_0<n$, choose in (11) the $B_i$ of the shallower edge. The sum has
logarithm of valuation $b_0$ by §5, so it survives in
$\Lambda/2\Lambda$. The dimension argument of §5 therefore gives
$$
 \operatorname{rank}\Lambda\ \ge\
 \dim_{\mathbb F_2}\chi(\Lambda)-1+\epsilon
 \ \ge\ 2+\epsilon+j_X+k_X .
$$
This proves (9). For a direct test one may retain the entire middle
dimension. By (11) it is enough to use $P,R,T,A_1,A_2$. In
particular, dependence of the two first-coordinate tests is
compatible with two additional ranks from the full descent.

## 7. A simultaneous test on F

Either $k_X=1$ or $j_X=1$ forces the marked rank on
$F_X$ to be two. Here are the details and a slightly finer test.

For $D_+$ in (4) a half $L_1$ has
$$
 x(L_1)=\frac{2X(X+w_1)}{v^2},\qquad
 x(L_1)-1=\frac{(X+w_1)(w_1+X(u^2-v^2))}{u^2v^2}.
$$
These follow by using the three square roots of §3 in the
halving formula, taking the abscissa to be the product of the
first plus the second and the first plus the third. The ordinate
sign can be adjusted. Write $L_2$ for the analogous half of $D_-$.

We claim
$$
 [x(L_i)]=\kappa_X,\qquad [x(L_i)-1]=[g\delta_i].            \tag{12}
$$
For the first equality $X+w_1=(M-p)(N+z)$ in the notation of
§6, and $2(N+z)(N+p)$ is square by (11), with $N+p,N-p$
of the same class. Interchange edges for $L_2$. For the second,
substitute $\delta_1=u^2-v^2+2w_1$ to get
$$
 x(L_1)-1=\frac{g(\delta_1+2X-1)^2}{4v^2\delta_1}.
$$
The same argument works on the other edge.

Suppose the marked rank is one. By §3 we must have $b_0=n$.
For either edge a coprime relation $mD_0=kD_i$ (here $D_i$
denotes the corresponding signed edge of (4)) then has $k$ odd
by the logarithm valuations. Thus $mH_F-kL_i$ is killed by two.
The abscissa classes on $F_X[2]$ are trivial, and $x(H_F)=4H^2$.
Hence $\kappa_X=1$. The $x-1$ classes on $F_X[2]$ are generated
by $-1,\Delta$, and $x(H_F)-1=g$. Therefore both $\delta_i$
lie in the ordinary square-class span of $-1,\Delta,g$, which
implies $j_X=0$ by (6). More precisely, for the edge of depth
$n$ one needs $[g\delta_i]=[g]$ modulo $-1,\Delta$ and for the
deeper edge one needs $[g\delta_i]=1$ in the same quotient,
since the parity of $m$ is determined by the depth.

One can read the $\kappa$ condition without the descent coordinates.
For both choices of sign,
$$
 (X+w_1\pm uv)^2=2(X+w_1)(X\pm uv).
$$
All factors are nonzero by §1. Hence $[1\pm uv/X]=\kappa_X$,
and similarly $[1\pm UV/X]=\kappa_X$. Thus rank one on the
marked subgroup of $F_X$ forces **all four** numbers to be squares.
In particular, by (9), if $1-a^2-b^2$ is nonsquare, **the same
parameter** has both the extra rank from $k_X$ on $E_X$ and
rank two on the marked subgroup of $F_X$.

There is also a compatibility condition when both marked ranks
are minimal ($r_E=2,r_F=1$). The edge whose denominator is coprime
to the denominator of $q$ must then be the **deeper** one at 2.
Indeed [the odd-index argument](heights.md#1-choosing-an-edge)
gives $[\delta_i]=[g]$ modulo $\Delta$ for the coprime edge.
The shallower edge would have $[\delta_i]=1$ modulo $-1,\Delta$
by the rank-one test. These are incompatible by the calculation
at $H_F$ in §3.
