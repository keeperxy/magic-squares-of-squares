# A corner cannot carry the coefficient two in a relation of type 1112

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [same notation](edge-1112.md) for a primitive proper grid.
We exclude every relation $\prod_j W_j^{h_j}=1$ with absolute
coefficients $1,1,1,2$ and the coefficient of magnitude two on
a corner. Together with [the edge result](edge-1112.md) this
excludes type 1112 at arbitrary support and arbitrary intermediate
indices.

## 1. The angle equation

Write $\alpha,\beta$ for the corner angles after taking the signs
of their two coefficients into account, with the coefficient two
on $\alpha$. Choose the signs of the edge angles $\gamma,\delta$
so that their sines are $\sin\alpha+\sin\beta$ and
$\sin\alpha-\sin\beta$, in a suitable order. The relation reads
$$
          2\alpha+\beta\pm\gamma\pm\delta\equiv0\pmod{2\pi}.
$$
Take $Y=\beta/2$ if the edge signs in this relation agree,
and $Y=\beta/2+\pi/2$ otherwise. Set $\phi=\alpha+Y$.
As in [the edge calculation](edge-1112.md#1-a-rational-parameter),
the sum and difference formulas, now with the factors of two
reversed, give
$$
             \frac{\sin^2\alpha}{\sin^2\phi}
             +\frac{\sin^2\beta}{\cos^2\phi}=1 .
$$
Indeed $\cos(2\phi)$ is $\cos(\gamma+\delta)$ or
$-\cos(\gamma-\delta)$ respectively. Neither denominator can
vanish since both corner offsets are nonzero.

Put $y=\tan Y$, $T=y^2$, $r=\tan\phi/y$. The same substitution
as in the edge calculation gives
$$
 F(T)=r^2(1-4r^2)T^2-(3r^2-2r+1)T+2r-1=0.                     \tag{1}
$$
In particular $r\ne0,1/2,-1/2$ and both $T,1+T$ are nonzero
rational squares. The discriminant of (1) is
$$
  (r+1)(32r^4-39r^3+19r^2-5r+1)=\frac{xG(x)}{16},
   \qquad x=2r+2,                                            \tag{2}
$$
where $G(x)=16x^4-167x^3+656x^2-1152x+768$.
The quartic in $r$ is positive. Subtracting
$32(r^2-39r/64)^2$ leaves $911r^2/128-5r+1>0$.
Also $r=-1$ would give $-3(T+1)^2=0$, so $x>0$.

## 2. Odd prime orders

Write $c=2r-1=x-3$. If $r$ has a pole at any odd prime, put
$a=v(r)<0$ and $t=v(T)$. The orders of the three terms of (1)
are $2(2a+t)$, at least $2a+t$, and $a$. Thus $2(2a+t)=a$,
which implies $4\mid a$ since $t$ is even.

At an odd prime other than three where $v(x)>0$ we have
$r\equiv-1$. Express (1) in $1+T$. The leading coefficient is
a unit, the linear coefficient vanishes at $r=-1$ and the constant
term is $4r^2(1-r^2)$. It follows that
$2v(1+T)=v(r+1)$, a multiple of four. Indeed $T$ is integral
and reduces to $-1$, so the linear term has order strictly larger
than the constant term.

At an odd prime other than three where $v(c)>0$, the leading
and constant coefficients in (1) have order $v(c)$, and the
linear coefficient is a unit. Hence $v(T)=\pm v(c)$, forcing
even $v(c)$. We have shown
$$
   4\mid v_p(x),\qquad 2\mid v_p(c)\quad(p\nmid6).             \tag{3}
$$

## 3. The dyadic alternatives

Use $v=v_2$, $a=v(r)$, $t=v(T)$ and $s=v(r^2T)=2a+t$.
For equal edge signs $s,t\ge4$. For opposite signs $s,t\le-4$.
This uses $v(\tan\alpha)\ge3$ just as in the
[edge proof](edge-1112.md#2-two-dyadic-alternatives).

In either case $a=-1$. Indeed if $a\ge0$ the constant term has
strictly smallest order for $t>0$, and the quadratic term of
order $s+t$ does for $t<0$. If $a\le-2$ the orders are
$2s+2,s,a+1$, with the minimum attained just once.
Thus the middle term has order $t-2$. Also
$\tan\alpha=(r-1)y/(1+rT)$, so in the case $t<0$ its order is
$-t/2$ and $t\le-6$.

For $t>0$, (1) gives $v(c)=t-2$ and $c$ has square class three
over $\mathbf Q_2$. In fact
$$
   \frac{c}{r^2 T}=3+\frac{1-2r}{r^2}-(1-4r^2)T
                        \equiv3\pmod8 .
$$
For $t<0$ the quadratic and linear terms must have equal orders.
Thus $v(c)+v(2r+1)=-t$, with one summand one and the other
at least five. If $v(c)\ge5$, then
$$
  (1-4r^2)T=3+\frac{1-2r}{r^2}-\frac{c}{r^2 T}
         \equiv3\pmod8,\qquad (2r+1)/2\equiv1\pmod8.
$$
This gives $[c]=[-6]$ locally. If $v(2r+1)\ge5$, then
$c=-2+(2r+1)$ gives $[c]=[-2]$ locally.

By (3) the same square classes hold over the rationals, since the
eight classes supported on $-1,2,3$ have distinct dyadic images.
In the first two alternatives write $c=3w^2$ or $c=-6w^2$.
Then $x=3(1+w^2)$ or $x=3(1-2w^2)$ is odd, with order one at
three. Indeed a pole of $w$ there would give a pole of $r$ of odd
order, contrary to §2, and neither parenthesis vanishes modulo
three for an integral $w$. Thus $x=3z^4$ by (3) and positivity,
giving
$$
     z^4-1=w^2\qquad\text{or}\qquad 1-z^4=2w^2 .
$$
The first is impossible by [the curve $E(0,-1)$](../endpoints/descent.md#curves-with-rational-two-torsion)
at $(z^2,zw)$. The second gives $(2/z^2,4w/z^3)$ on $E(0,-4)$.
By the same isogeny formula the latter curve has rank zero.
Its abscissa image has size at most four, and the dual $E(0,16)$
admits only the trivial class. Class two would require
$N^2=2u^4+8v^4$ for a primitive pair, impossible modulo eight
or sixteen. Both reductions at three and five have order four,
so the rational points are exhausted by two-torsion. Here
$zw\ne0$.

Only the third alternative remains. Now $x\equiv1\bmod 32$, so
$x$ is a rational square by (3), positivity and its dyadic class.
Equation (2) also gives a square. Thus
$$
     x,\quad (3-x)/2,\quad G(x)\quad\text{are rational squares},
     \qquad v_2(x-1)\ge5 .                                  \tag{4}
$$
We will force $x=1$, excluded in §1.

## 4. A quartic field and the rank bound

Take the totally complex quartic field
$$
 K=\mathbf Q(a_0),\qquad a_0^4-a_0^3+2a_0^2-4a_0+4=0,
 \qquad b=\frac{-a_0^3-2a_0^2-8a_0+44}{16}.
$$
We have $G(b)=0$, $\mathrm N(b)=48$,
$\mathrm N(1-b)=121/16$ and $\mathrm N(3-b)=3/16$.
The [certificate](corner_1112.gp) uses the same
[local square-class and rank method](edge-1112.md#4-checking-the-rank-bounds)
as for the edge. Here are the details needed in this field.

The discriminant is 2292. The pairs $(e,f)$ above two are
$(1,1),(3,1)$, and above three they are $(2,1),(1,2)$.
Write $S$ for these four places in this order. The Minkowski
bound $(4!/4^4)(4/\pi)^2\sqrt{2292}$ is below eight.
Five and seven are inert. The two places of norm two and the
place of norm three have explicit generators in the list below.
This proves class number one. The space of classes with even
orders away from $S$ thus has dimension six. Take the list
$$
 \begin{gathered}
  -1,\quad (-3a_0^3-a_0^2-6a_0+6)/2,\quad a_0-1,
    \quad(-a_0^3-a_0^2-2a_0)/2,\\
  (a_0^3-a_0^2+2a_0-2)/2,\quad a_0^3+a_0-3.
 \end{gathered}
$$
The certificate checks integrality and norms $1,1,2,2,3,9$,
and checks rank six on localization at the dyadic places together.

We claim that $(x-b)/(1-b)$ is a square in $K$.
At odd primes $b$ generates the integers locally. Indeed $16b$
is integral, and $\operatorname{disc}G=2^{16}\cdot3\cdot191$
differs from the field discriminant only by a power of two.
Both $x-b$ and $1-b$ have square norms by (4). As in
[the cubic field calculation](edge-1112.md#3-a-square-class-over-a-cubic-field),
their orders are even at all places over odd primes.
The dyadic orders of $1-b$ are $-4,0$ respectively, so
$1+(x-1)/(1-b)$ is a square at both dyadic places by (4).
The claimed square follows by injectivity.

Put $C=-2(1-b)$. We now have a point $P$ with $X=Cx$ on
$$
          E:\quad Y^2=X(X-3C)(X-bC).
$$
Indeed the right side equals
$C^4 x\big((3-x)/2\big)\big((x-b)/(1-b)\big)$.
There is also the reference point $P_0=(C,C^2)$.

The two Kummer factors $X,X-3C$ have even orders off $S$.
The only extra prime to consider is eleven, where $C$ has
orders two and zero and $b,3-b$ are units. Scaling by the square
of a uniformizer at the former place gives three roots with
unit differences. Thus we again have twelve binary coefficients.
Besides the three two-torsion abscissas use
$(-a_0-5)/64$ at the first dyadic place and
$-5,3a_0-4,-a_0-3$ at the second. The three roots alone suffice
at the two places above three. The script checks the local
ordinates and the full local image dimensions $3,5,2,2$.
The combined conditions leave dimension three, giving
$\operatorname{rank} E(K)\le1$.

## 5. Formal comparison

Work at the cubic place over two and use integral orders, so
$v(2)=3$, $v(b)=8$ and $v(C)=3$. The model is integral there.
Write $z=-X/Y$ as in
[the formal argument for the edge](edge-1112.md#5-formal-comparison).
At depth $d=v(z)\ge9$, a nonzero integer multiplier $m$ changes
the depth by $3v_2(m)$ and
$$
     z([m]Q)/(m z(Q))\equiv1\pmod {\mathfrak p^{15}}.        \tag{5}
$$
This follows by factoring $m$ into an odd part and doublings.
The odd multiplication series has relative error of order at
least $2d$ and doubling has relative error of order at least
$2d-3$. In particular these points have infinite order.

Let $\Delta=x-1\ne0$, $v(\Delta)\ge15$. Choose the sign of
$P$ so that $Y=C^2 u$ with $u$ close to one, where
$$
 u^2=(1+\Delta)(1-\Delta/2)(1+\Delta/(1-b)).
$$
The right hand side is one modulo $\mathfrak p^{12}$, so
$v(u-1)\ge9$ and $v(u+1)=3$. Put
$u_0=(1+\Delta)\sqrt{1-\Delta/2}$ with the square root in
$\mathbf Q_2$ close to one. Then $v(u^2-u_0^2)\ge23$, hence
$v(u-u_0)\ge20$.

The chord through $P,-P_0$ has slope $m=C(u+1)/\Delta$ of
order $-d=6-v(\Delta)\le-9$. For $D=P-P_0$ we have
$$
  X(D)=m^2+C(1+b-\Delta),\qquad
  z(D)=\frac1m\left(1-\frac{C+C^2/m}{X(D)}\right)^{-1}.
$$
Thus $v(z(D))=d$ and the unit
$$
         \frac{2C z(D)}{\Delta}
       \equiv\frac{2}{u+1}
       \equiv\frac{2}{u_0+1}\pmod {\mathfrak p^{17}}           \tag{6}
$$
is congruent to a rational dyadic unit. The correction inside the
parentheses has order at least $3+2d$, and replacing $u$ by $u_0$
costs at most three orders of precision.

In contrast, the certificate checks that $Q=8P_0$ has depth nine
and
$$
             v\left(\frac{2Cz(Q)}{32}-11\right)=11 .
$$
No rational dyadic number can approximate this unit to order
twelve, because nonzero rational differences have order divisible
by three. By (5) the same distinction holds for all nonzero
multiples, using $m\Delta$ and $32m$ respectively in the two
normalizations. The two infinite-order points $D,Q$ must have
equal nonzero multiples by the rank bound. Their normalizing
denominators would then differ by a rational unit factor, a
contradiction.

Run `gp -fq corner_1112.gp` for the finite arithmetic.
