# Explicit height bounds for a dependent elliptic pair

**2026-12-27. Proposed proof, unrefereed.** This is an effective
version of one part of [the height argument](height-specialization.md).
It does not use a generic-rank computation, a Picard-number result
or a finiteness theorem. There are no unspecified constants or
exceptional slopes.

Write $E=e^2$, $A=hu$, $B=hv$ as in [the combined theorem](README.md)
and put $M=\max(|u|,|v|)$, $D=4M$. Then $D\ge12$ since the nine
labels are distinct. All heights below are logarithmic. Use
$H=\log E$, $L=\log D$ and $t=-E/h$. Primitivity and positivity
give $h(t)=H$, with $h(\cdot)$ the absolute projective height.

**Theorem.** For a proper primitive square one has
$$
 \begin{aligned}
 E\ge D^{42}&\quad\Longrightarrow\quad
      \operatorname{rank}J(\mathbb Q)\ge440,\\
 E\ge D^{90}&\quad\Longrightarrow\quad
      \operatorname{rank}J(\mathbb Q)\ge448.
 \end{aligned}
$$
In the first range, any two moving points from two distinct copies
of a quartet shape are independent on the common elliptic curve.
In the second range this holds also for the two moving points on
each elliptic quotient of a repeated symmetric sextet shape.
The points use branch origins as in
[the lists of factors](height-specialization.md#1-lists-of-points).

In particular a slope with **even one** repeated quartet of rank
at most one has a fixed explicit upper bound $(4M)^{42}$ on the
central entry, independently of the rank of the full Jacobian.

## 1. Height comparison on an integral cubic

Use $W:y^2=x(x+U)(x+V)$ with nonzero distinct integers $U,V$ and
$$
 |U|,|V|,|U-V|\le B^2,\qquad B\ge12 .
$$
Here $B$ is a local bound, unrelated to the original step.
For $Z\in W(\mathbb Q)$ write $N(Z)=2\widehat h(Z)$ for twice
the canonical height, using the usual abscissa normalization.
The following deliberately loose bounds suffice:
$$
 h(x(Z))-7\log B\ \le\ N(Z)\ \le\ h(x(Z))+3\log B. \tag{1}
$$
The abscissa of the identity is the point at infinity.

To verify (1) use primitive projective coordinates $[X:Y]$ with
$Y\ge0$ and take $X_i=X,X+UY,X+VY$ for $i=0,1,2$.
Put $A_0=\max_i|X_i|$ and let $A_1$ be the second largest absolute
value. Then $Y\le2A_1$ by distinctness of the three coefficients
of $Y$, and $A_0\le(1+2B^2)A_1$. As in
[the central elliptic calculation](central-elliptic.md#2-elementary-height-bounds)
the three unreduced new numerators under doubling are
$(X_i X_j+X_i X_k-X_j X_k)^2$ for the three choices of $i$.
The largest lies between $A_0^2 A_1^2$ and $9A_0^4$ by adding two
unsquared expressions, and the canceled gcd divides
$4(UV(U-V))^2$ by the same pair-product argument. This requires
no sign restriction on the $X_i$. Thus the next primitive maximum
lies between $A_0^4/B^{18}$ and $9A_0^4$, since
$4B^{12}(1+2B^2)^2\le B^{18}$. Telescoping gives
$$
 \log A_0-6\log B\le N(Z)\le\log A_0+\tfrac13\log9 .
$$
Now $A_0$ lies between $\max(|X|,Y)/2$ and
$(1+B^2)\max(|X|,Y)$, proving (1).

## 2. A nonzero inverse equation

Consider any two copies in one of the indicated families. Let
$P_1,P_2$ be their moving points on the same cubic. Their abscissas
$x_1(t),x_2(t)$ are rational functions over $\mathbb Q$ of degree
one for the quartets and degree two for the sextets. Write
$z=x(P_1\pm P_2)$ for either choice of sign. The chord formula,
including the limiting cases by homogenization, gives
$$
 \begin{aligned}
 0={}&(x_1-z)^2x_2^2
   -2\big((x_1+z)(x_1z+UV)+2(U+V)x_1z\big)x_2\\
   &+(x_1z-UV)^2 .
 \end{aligned} \tag{2}
$$

Hold $z$ fixed and substitute the two functions of an indeterminate
$T$ for $x_1,x_2$. After clearing denominators the polynomial in
$T$ is **not identically zero**. In the field of the signed slope
curve, the two moving points have distinct sign characters. More
explicitly their ordinates are, up to rational functions of $T$,
products of the roots over the two distinct subsets. For the
sextet quotients multiplication by a centered linear factor does
not change that character. An individual sign change negates one
point and fixes the other. If (2) held identically, its two
projective roots in $z$ would include the constant $z$, so one of
the two functions $x(P_1\pm P_2)$ would be constant. The sum or
difference itself would be constant since the abscissa fibers are
finite. Applying the sign change forces twice a moving point to be
constant, impossible. This also handles $z=\infty$.

For an integral polynomial write its norm for the sum of absolute
coefficients. The norm is submultiplicative. Suppose the numerator
and denominator polynomials for each $x_i(T)$ have norms at most
$C$. The norm of the trihomogenization of (2) is at most
$$
 4+2\big(2(1+B^4)+4B^2\big)+(1+B^4)^2\le2B^8 .
$$
Use primitive coordinates of $z$, whose sizes are at most
$\exp(h(z))$. The rational-root theorem on the resulting nonzero
integer polynomial gives
$$
 H\le\log(2 B^8 C^4)+2h(z) . \tag{3}
$$
Indeed $t$ is nonzero and both its numerator and denominator divide
nonzero coefficients after stripping any power of $T$.

## 3. Quartets

Use the four labels $\alpha,\beta,\gamma,\delta$ of the first
subset in the original grid $iu+jv$, up to the harmless choice
of signs in the label convention. Any difference of labels is
at most $D$ in absolute value. In
[the quartet transformation](near-progression.md#1-a-local-condition-on-a-rank-one-quartet)
put $p=\beta-\alpha,q=\gamma-\alpha,r=\delta-\alpha$.
Then $U=q(r-p), V=p(r-q)$, $U-V=r(q-p)$, so take $B=D$.

Bringing either copy to these same labels gives an abscissa
$$
 x_j(T)=pq-\frac{pqr}{\lambda_j(T-\alpha_j)} ,
$$
where $\alpha_j$ is a label of its original subset and
$\lambda_j\in\{\pm1,\pm2,\pm1/2\}$ by the sizes of the grid
shapes. This includes the five-copy box family. Clearing the
denominator of $\lambda_j$ gives an integral linear-fractional
matrix of row norms at most $4D^3$. Its adjugate satisfies the
same bound, directly from $|\alpha_j|\le D/2$. Consequently
$$
 |h(x_j(t))-H|\le4L,\qquad H-11L\le N(P_j)\le H+7L
$$
by (1). In (3) take $C=4D^3$, so $2B^8C^4\le D^{23}$.
Another application of (1) yields, for **both** signs,
$$
 H\le37L+2 N(P_1\pm P_2). \tag{4}
$$
If the pair were dependent, the smaller value of $N(P_1\pm P_2)$
would be $(\sqrt{N(P_1)}-\sqrt{N(P_2)})^2$, by quadraticity on
the real height line. For $H\ge42L$ this is at most
$(\sqrt{49}-\sqrt{31})^2L<5L/2$, since the gap between the upper
and lower square roots decreases with $H$. This contradicts (4).

## 4. Symmetric sextets

The repeated symmetric sextets are two adjacent full rows or two
adjacent full columns. Each family has two copies, translations
of each other. Let $c_j$ be the sum of opposite labels in copy
$j$, of absolute value at most $D$. Doubling the centered labels
gives three pairs $\pm r_i$, $|r_i|\le D$ by the difference
bound. Put $Z_j(T)=(2T-c_j)^2$ and $a_i=r_i^2$.
The first quotient is the cubic with roots the three $a_i$, so
take $x_j=Z_j-a_1$. The second is the monic quartic with roots
$0,a_1,a_2,a_3$. Use branch origin 0, giving
$x_j=a_1a_2-a_1a_2a_3/Z_j$. The coefficients in §1 for both
models satisfy its bounds with $B=D^2$.

Now $|h(Z_j(t))-2H|\le4L$ by the linear-fractional comparison
before squaring. For either transformation of $Z_j$ the matrix
and adjugate row norms are at most $D^7$. Thus
$$
 |h(x_j(t))-2H|\le11L,\qquad
 2H-25L\le N(P_j)\le2H+17L .
$$
Directly from the two displayed transformations all polynomial
norms for $x_j$ are at most
$D^4(D+2)^2+D^6\le D^7$. Even using $C=D^9$ in (3) gives
$$
 H\le81L+2N(P_1\pm P_2).
$$
For $H\ge90L$ dependence would make the smaller squared length at
most $(\sqrt{197}-\sqrt{155})^2 L<9L/2$, again impossible.

## 5. Counting

Only five of the 126 quartets occur singly by
[the shape count](height-specialization.md#1-lists-of-points).
Thus the first range adds 121 to the [local bound of 318](slope-rank.md),
which counted just one rank per quartet. The
[central elliptic result](central-elliptic.md) adds one more on
the central octic, giving 440. In the second range the four
symmetric sextets in the repeated families each have two elliptic
factors of rank at least two. The local count had only two per
sextet. This adds eight, giving 448. These are separate counts
from the [all-height proof](README.md), so its increased quartets
are not added a second time.
