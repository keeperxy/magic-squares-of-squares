# An explicit upper bound on the two mixed blocks

**2026-12-29. Proposed proof, AI-generated and unrefereed.** This
makes the [fixed-vertex effective bound](../free-support/effective.md)
numerical in one of the Hadamard configurations. The identities
can be checked by polynomial expansion.

Use the [Hadamard orientation](README.md#1-orientation) with the
four block products and vertices named as follows.

| Row | Block | Vertex |
|---|---|---|
| $+-+-$ | $p$ | $u$ |
| $+--+$ | $A$ | $x$ |
| $++++$ | $B$ | $v$ |
| $++--$ | $C$ | $w$ |

All blocks are nonempty. The letter $p$ denotes a whole block,
possibly composite. Assume
$$
                   h^2=R_a-(R_c-R_d)/2
$$
for some rational $h$, where $R_j=\Re Z_j^2$. If $A$ is a prime
power, then
$$
          A^2\le 10^{22}p^{104},\qquad \max(B,C)\le 2p^2 A^2.       \tag{1}
$$
In particular at $p=7529$ we have $A<10^{215}$ and
$\max(B,C)<10^{445}$. Neither mixed block needs to be a prime power.

The square hypothesis follows if the two outer progressions with
midpoints $1\pm a$ have gcd 1. To see it, write $X_j,Y_j$ for
the signed integer roots at normalized offsets $\pm j$. The two
Gaussian integers
$$
 \frac{X_c+X_d+\mathrm i(X_c-X_d)}2,\qquad
 \frac{Y_c+Y_d+\mathrm i(Y_c-Y_d)}2
$$
are primitive, with odd real part, and norms $X_a^2,Y_a^2$.
Indeed a common factor of either pair of coordinates divides
the corresponding midpoint root as well. Each is a Gaussian
square by unique factorization, since a unit with odd real part
is itself a square. Both positive hypotenuses are $1\bmod4$,
so the signed roots $X_a,Y_a$ are positive. If the product of
the two displayed integers is $(r+\mathrm i s)^2$, then
$(r-s)^2=X_aY_a-(X_cY_c-X_dY_d)/2$, giving $h=(r-s)/e$.

## 1. A quartic equation

In the Gaussian rationals the four vertices lie on the unit
circle. Their reduced Gaussian denominators have absolute values
$p^2,A^2,B^2,C^2$, respectively. Indeed for a primitive odd-norm
Gaussian parameter $\alpha$ the numerator and denominator of
$(\alpha/\bar\alpha)^4$ are coprime. The four supports are disjoint,
so $u\ne\pm x$. Expanding the products and using the offset relations
$c+d=2a$ and $c-d=2b$ gives
$$
 2(uxvw-1)=(u+x)(v-w),\qquad 2(vw-ux)=(u-x)(v+w).                \tag{2}
$$
For instance, the first right side is
$Z_a^2(Z_c^2+Z_d^2-Z_c^{-2}-Z_d^{-2})=2(Z_a^4-1)$.

Put $T=h/Z_a$ and $f=1/(vw)$. The axial square gives
$$
 T^2=1+\frac{1/v-1/w}{2x}=\frac{x^2+f}{x(u+x)}.                  \tag{3}
$$
Indeed $h^2=Z_a^2-(Z_c^2-Z_d^{-2})/2$, and the second equality
uses (2). At each Gaussian pole of $x$ the quantities $u,v,w$ are
units. Thus $T$ reduces to a sign. For $A$ a prime power there
is a single pole, and we choose the sign of $h$ to give $+1$.
The same proof works whenever this choice is simultaneous.

Define
$$
\begin{aligned}
 E&=u^2x^2(u+x)^2-(u-x)^2,\\
 L&=2u^2x^5+2u^3x^4-x^3+5ux^2-u^2x+u^3,\\
 D&=(4u^4+1)x^4+6u^2x^2+u^4+4.
\end{aligned}
$$
Eliminating $v+w,v-w$ from (2) gives
$$
 (1-fux)^2(u+x)^2-(ux-f)^2(u-x)^2-f(u^2-x^2)^2=0.
$$
Substituting $f=x(u+x)T^2-x^2$ and cancelling $(u+x)^2$ gives
$$
 x^2 E T^4-x L T^2+(ux^3+1)^2=0 .
$$
Since $L^2-4E(ux^3+1)^2=(x-u)^2D$, it follows that
$$
             y=(2xET^2-L)/(x-u),\qquad y^2=D.                    \tag{4}
$$

## 2. Removing the pole

Set $c_0=10u^4+4$, $j_0=u(3u^4+10)$ and
$$
 F=64u^2x(c_0 x+j_0)E,\qquad S=2048u^4x(c_0 x+j_0)^2 E.
$$
Thus $(FT)^2=S(L+(x-u)y)$. Use the following two polynomials.
$$
\begin{aligned}
 M_0={}&(640u^8+256u^4)x^6+(1152u^9+1024u^5)x^5\\
 &+(528u^{10}+576u^6-192u^2)x^4+(32u^{11}+1600u^7+128u^3)x^3\\
 &+(3u^{12}-158u^8+1248u^4-16)x^2+(-3u^{13}+508u^9-224u^5)x,\\
 M_1={}&(160u^6+64u^2)x^2+(-32u^7+128u^3)x-124u^8-160u^4-16 .
\end{aligned}
$$
Write $M=M_0+M_1 y$. The choice comes from matching the positive
powers of $x$ in $FT$ at $T\equiv1$. The linear multiplier
$c_0x+j_0$ cancels a term proportional to $y/x$. The following
polynomial checks suffice to verify the match. The coefficients
of $x^6$ in $F,M_0$ coincide, and
$$
 \deg_x(M_0^2+M_1^2 D-SL)\le6,\qquad
 \deg_x(2M_0M_1-S(x-u))\le4.                                     \tag{5}
$$
An [optional PARI/GP check](axial_bound.gp) expands these identities.

We claim $G=FT-M$ is integral at a pole of $x$ where $T\equiv1$,
even if $c_0$ vanishes modulo the prime. Put $z=1/x$, $Y=z^2y$,
so $Y^2=z^4D$ is integral there. In the formal series ring in $z$
with this monic relation on $Y$, form the square root
$$
 P^2=z^{10}\,2048u^4 x E(L+(x-u)y),\qquad P(0)=64u^4.
$$
The right side is a polynomial in $z,Y$ after substitution. Each
coefficient of $P$ lies in the span of $1,Y$ over the local
integers, since the recursion divides only by $128u^4$, a unit at
the odd prime. The actual value of $z^5\,64u^2xET$ agrees with
this root through order five, by squaring and comparing the
constant terms, whose sum is a unit.

By (5) the squares of $(c_0+j_0 z)P$ and $z^6M$ agree modulo
$z^6$. Both have constant term $64u^4c_0$. This term is nonzero
in the field since $|u|=1$. Comparing coefficients over the
field gives equality through order five, and the coefficients
already lie in the local integers. This proves $z^6G$ is
divisible by $z^6$ locally, as claimed.

At any place with $x$ integral, (4) and the formulas for $(FT)^2$
and $M$ control the denominator of $G$. Give $u$ weight 1, $y$
weight 2 and $x$ weight zero. Then $D$ has degree at most 4 in
$u$, $M$ has weight at most 13, and $(FT)^2$ has weight at most
21. Therefore if $d_u$ is a reduced Gaussian denominator of $u$,
then $d_u^{13}G$ is a Gaussian integer. The coefficient sums in
absolute value for $F,M_0,M_1$ are $9856,8288,684$. Since
$|T|\le\sqrt2$ and $|y|\le4$, we have $|G|<30000$.

## 3. Bounding the other blocks

Fix the values of $G,u$ and now treat $x$ as an indeterminate.
The actual value of $x$ is a root of
$$
 \left((G+M_0)^2+M_1^2D-SL\right)^2
            -D\left(2(G+M_0)M_1-S(x-u)\right)^2.               \tag{6}
$$
This polynomial is nonzero. Near $x=0$ it is the product over
the two branches $y=\pm\sqrt D$ of
$(G+M_0+M_1y)^2-S(L+(x-u)y)$. Indeed $D(0)=u^4+4\ne0$.
On each branch the term $S(L+(x-u)y)$ has a simple zero there,
since $j_0\ne0$, $E(0)=-u^2$ and $u^3-u y(0)\ne0$. It cannot
agree identically with a square.

Giving $G$ weight 13, the weight of (6) is at most 52. Multiply
by $d_u^{52}$ to clear all denominators. Before this multiplication
every coefficient has absolute value below $10^{22}$. For example,
use coefficient sums with $|u|=1$, $|G|<30000$ and weight 4 for
each $y$, since replacing $y^2$ by $D$ costs at most 16. The sum
for the product is at most
$$
 \left((30000+8288+4\cdot684)^2+
          2048\cdot27^2\cdot8\cdot(12+8)\right)^2<10^{22}.
$$
The reduced Gaussian denominator of $x$ divides the nonzero
leading coefficient of the cleared polynomial. Its absolute
value therefore satisfies $A^2\le10^{22}p^{104}$.

Finally eliminate either $v$ or $w$ from (2). After dividing by
2, the respective quadratics for $w,v$ have leading coefficients
$$
 -(u+x)-ux(u-x),\qquad (u+x)-ux(u-x).
$$
Neither vanishes, since $|u+x|=|u-x|$ would imply $u/x=\pm\mathrm i$,
contrary to disjoint nonempty supports. Their absolute values are
at most 4. Clear the denominators of the quadratics by $d_u^2 d_x^2$
and apply the same divisibility argument. This gives
$\max(B^2,C^2)\le4p^4 A^4$, proving (1).
