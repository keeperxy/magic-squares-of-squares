# Two fixed relations cannot persist on a curve of grids

Use the cubic of [the five-point construction](README.md#1-points-and-a-short-relation).
The two parameters for this note are
$$
 \rho=B/A,\qquad q=B/E.
$$
On $y^2=(x-1)(x^2-\rho^2)$ we have
$$
 x(P_\tau)=\tau q,\qquad x(S_\tau)=\rho^2+\tau q(\rho^2-1),
 \qquad R=(0,\rho),\qquad T=(1,0),\qquad \tau=\pm1.
$$
Write $\Lambda=\langle P_\pm,S_\pm\rangle$ and
$\Gamma=\Lambda+\mathbf ZR$. Signs of individual ordinates may be
chosen freely when discussing ranks.

**Theorem.** Fix two linearly independent integer relations on the
five ordered points. Only finitely many primitive proper grids
satisfy both, allowing any choices of signs.

**Curve exclusion.** More generally, let $\rho,q$ be nonzero
functions on a smooth complete complex curve, with
$\rho^2\ne1$ in its function field and at least one of the
two functions nonconstant. Require each of $q,q/\rho$ that is
constant to belong to $\mathbf Q\cap(0,1)$. Over any finite
extension on which the five points are defined, their rank is
at least four. In particular this rules out a relation curve
through even one grid tuple in the [resultant argument](height.md).

Consider the algebraic parameter space of the two parameters and
four ordinates, removing the singular cubics and zero parameters.
The relations are algebraic there by the group law. The ratio pair
determines a unique primitive grid of entries if one exists, since
$\gcd(E,A,B)=1$. If there were infinitely many, an irreducible
component of their complex Zariski closure would have positive
dimension and the grid tuples on it would be dense. It has
dimension at most two by the finite projection to $(\rho,q)$.
In dimension two it dominates parameter space and we may restrict
to a curve with constant generic $\rho$ and varying $q$.
Consequently the curve exclusion implies the theorem. Both
relations would continue to hold after passing to the smooth
complete model and a finite cover if needed. In dimension one any constant
among $q,q/\rho$ must be rational and in $(0,1)$ by the grid
tuples. In dimension two neither is constant on the chosen curve.

We now prove the curve exclusion. Assume for contradiction
that $\operatorname{rank}\Gamma\le3$.
At a place write $v$ for the order of vanishing, allowing
Puiseux series after extension. Formal depth in any of our
integral cubic models is the order of the parameter $-x/y$
at infinity. Its logarithm preserves depth and leading term
in residue characteristic zero. A rational linear combination
of two formal points of the same depth whose leading logarithms
are in ratio $\mathrm i$ has that exact depth unless both
coefficients vanish. Formal points have no nonzero torsion.
At a nodal fiber we also use the group law on the smooth locus,
as in the [diagonal reduction calculation](../slope-obstruction/paired.md#3-a-fixed-unit-at-the-diagonal-primes).
For a formal point in the rational span of formal points and
a smooth point with nontorsion specialization, the coefficient
of the latter must vanish. All rational-span assertions here
mean equations after clearing denominators and killing torsion.

## 1. Poles of $q$ with finite $\rho$

Suppose $q$ is nonconstant. Choose a pole, set $t=1/q$ and
$w=v(t)>0$. First suppose $\rho$ tends to a finite value
$\rho_0\notin\{0,1,-1\}$. Put $\delta=\rho^2-1$ and
$\delta_0=\rho_0^2-1$. The four moving points are formal.
After choosing signs and square roots their logarithms are
$$
\begin{aligned}
 p_+&=\sqrt t(1+t/6+O(t^2)),&
 p_-&=\mathrm i\sqrt t(1-t/6+O(t^2)),\\
 s_+&=\sqrt{t/\delta}
 \left(1+\frac{1-3\rho^2}{6\delta}t+O(t^2)\right),&
 s_-&=\mathrm i\sqrt{t/\delta}
 \left(1-\frac{1-3\rho^2}{6\delta}t+O(t^2)\right).
\end{aligned}
$$
Indeed the integral of the invariant differential at infinity
is, up to sign, $x^{-1/2}(1+1/(6x)+O(x^{-2}))$.
The estimates hold with the varying $\rho$ in their coefficients.

A rational relation among the four leading terms requires
$c=1/\sqrt{\delta_0}\in\mathbf Q(\mathrm i)$. Then $R$
specializes to a nontorsion point by the
[Gaussian specialization lemma](division.md#1-a-specialization-over-the-gaussian-field)
with $\xi=1/c$. Thus $\Lambda$ has rank at most two.
Write $c=u+\mathrm i v_0$ with $u,v_0\in\mathbf Q$.
The leading terms force the exact logarithm relations
$s_+=u p_++v_0p_-$, $s_-=-v_0p_++u p_-$.
Comparing $s_++\mathrm i s_-$ with
$\bar c(p_++\mathrm i p_-)$ gives
$$
 (1-3\rho_0^2)c^3=\bar c,\qquad 2c^3+3c+\bar c=0 .
$$
The real and imaginary parts require
$u(u^2-3v_0^2+2)=v_0(3u^2-v_0^2+1)=0$.
The only nonzero solutions are $\pm\mathrm i$, giving
$\rho_0=0$, a contradiction.

If $\rho\to0$, set $b_0=v(\rho)>0$. The $P_\tau$ have depth
$w/2$ with logarithm ratio tending to $\mathrm i$ up to sign.
Choose $S_{-\tau}$ on the branch near $P_\tau$. Their abscissa
difference is $\rho^2(1-\tau q)$. The logarithm of the difference
of the points is asymptotic to this abscissa difference divided by
twice the ordinate of $P_\tau$, by the integral of $dx/(2y)$.
Thus the two differences have depth $2b_0+w/2$, with squared
logarithm ratio tending to $-1$. The distinct depths give rank
at least four.

The [nodal calculation](node.md) rules out the remaining
finite limits $\rho_0=\pm1$ at a pole of $q$.

## 2. A simultaneous pole

Now $\rho$ has a pole. Set $\alpha=1/\rho$, $n=v(\alpha)>0$,
and use the good model with $X=\alpha x$,
$$
 Y^2=(X-\alpha)(X^2-1).
$$
Write $\lambda=\alpha q$. We have
$$
 X(P_\tau)=\tau\lambda,\qquad
 X(S_\tau)=(1+\tau q(1-\alpha^2))/\alpha.
$$
The two $S_\tau$ have depth $(n+w)/2$ with leading logarithms
in ratio $\pm\mathrm i$. Also $2R$ has depth $n/2$ by (1)
of the main note. These three points are independent.

If $n>w$, translating $P_+$ by the branch at $\alpha$ gives
abscissa $\alpha+(\alpha^2-1)/(\lambda-\alpha)$ and depth
$(n-w)/2$. This gives a fourth independent point. If $n<w$
then $P_\pm$ have depth $(w-n)/2$ with leading ratio
$\pm\mathrm i$, giving four independent moving points.

Hence $n=w$. Write exact relations with a common nonzero
multiplier
$$
 mP_\tau=k_\tau(2R)+a_\tau S_++b_\tau S_- .
$$
Modulo $\alpha$ the curve is $Y^2=X(X^2-1)$ and
$P_-\equiv\pm I P_+$ for $I(X,Y)=(-X,\mathrm iY)$.
Indeed the squared ordinate ratio is $-(q+1)/(q-1)$, congruent
to $-1$ modulo $\alpha$. The ordinates are integral, and
choosing the sign gives the asserted absolute precision even
if they vanish at the special fiber. The same congruence holds
for $mP_\pm$. Since the differential at the origin of $I$ acts
by $\mathrm i$, comparison at depth $n/2$ gives
$k_-=\pm\mathrm i k_+$, so $k_\pm=0$. We have proved
$$
 \operatorname{rank}\Lambda=2 .                              \tag{1}
$$

## 3. The second parameter cannot have a pole

Every pole of $q$ has now been shown to be a pole of $\rho$
of the same order. Thus $\lambda=q/\rho$ can have a pole
only at a zero of $\rho$. The [opposite-fiber calculation](axis.md)
shows that at a zero of $\rho$ with $q$ finite and $\lambda$
having a pole, (1) is impossible. Consequently $\lambda$ is
constant and belongs to $\mathbf Q\cap(0,1)$.
At a simultaneous pole, the relations in §2 then specialize
to $mP_\pm=O$ on $Y^2=X(X^2-1)$ with $X(P_+)=\lambda$.

No torsion point on this last curve has rational abscissa in
$(0,1)$. At two a negative abscissa valuation already places
the point in the torsion-free formal group, by the even invariant
differential series. For a nonzero integral rational abscissa
$X\ne\pm1$ at two,
$$
 X(2P)=(X^2+1)^2/(4X(X^2-1))
$$
has negative valuation. For a unit $X$ use $v_2(X^2-1)\ge3$
and $v_2(X^2+1)=1$. This is the desired contradiction.

## 4. Constant $q$

If $q$ is constant, it lies in $(0,1)$ and $\rho$ is nonconstant.
Work at any zero of $\rho$ with $b_0=v(\rho)>0$.
The point $2R+T$ has depth $b_0$ by its abscissa $4/\rho^2-3$.
The two differences $S_{-\tau}-P_\tau$ on nearby branches have
depth $2b_0$ and are independent by the expansion in
[§1 of the opposite-fiber calculation](axis.md#1-two-nearby-branches).
Indeed the ratio of their logarithms has nonzero linear
coefficient in $\rho^2$ when $q$ is constant. The three formal
points already have rank three. Both $P_\pm$ would have torsion
specializations in the nodal smooth group, contradicted by the
two traces $2\mp4/q$ computed there. This completes the proof.
