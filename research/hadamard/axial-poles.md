# A smaller axial bound, including one deficient midpoint

**Proposed proof, 2026-12-30. AI-generated research, unrefereed.**

The [explicit axial bound](axial-bound.md) gives
$A^2\le10^{22}p^{104}$ in its notation. With precisely those
hypotheses we get
$$
          A^2<2^{22}p^{28},\qquad \max(B,C)<2^{23}p^{30}.
$$
At $p=7529$ the new upper bound on the two mixed blocks is below
$10^{124}$. The improvement uses the other square root of the quartic.
Its leading term at the pole has degree three. A linear multiplier
suffices to remove the pole. The same calculation gives three
bounds for a [square axis through a deficient corner](midpoint-axis.md).
For the all-full case a [fourth integral function](axial-full.md)
sharpens the first bound to $A^2<2^{18}p^7$.

## 1. Both configurations

Use the normalized phases of a proper primitive grid. Write
$\epsilon=\pm1$ for the common parity of the full rows. Orient the
two edges so that the full direction to be used as $u$ has signs
$(+,-\epsilon,+,-)$. For opposite edge signs we can exchange
$c,d$ by negating $b$. Put
$$
\begin{aligned}
 u&=Z_a Z_b^{-\epsilon} Z_c/Z_d, & x&=Z_a Z_b^{-\epsilon} Z_d/Z_c,\\
 v_0&=Z_a Z_b^\epsilon Z_c Z_d, & w_0&=Z_a Z_b^\epsilon/(Z_c Z_d).
\end{aligned}
$$
Take $(v,w)=(v_0,w_0)$ if $\epsilon=1$ and $(-w_0,-v_0)$ otherwise.
In either case assume
$$
 h^2=R_a-(R_c-R_d)/2,\qquad R_j=\Re Z_j^2,\qquad h\in\mathbf Q .
$$
A square product of the outer gcds at $1\pm a$ suffices by the
[product identity](midpoint-axis.md#1-splitting-the-contribution-of-the-exceptional-prime).
This identity gives both choices of sign and neither root can be
zero, as $\Re(Z_c Z_d)=0$ would imply $c^2=d^2$.

Let $Y,X_1,X_2$ be the products of the full blocks in the directions
of $x,v_0,w_0$ respectively. Assume $Y$ is a prime power.
Write $r$ for its phase, the quotient of a primitive Gaussian
integer of norm $Y$ by its conjugate, oriented to contribute to $Z_a$.
Here are the possibilities we address.

* In the full case all four blocks are nonempty. Let $M$ be the
  product in the remaining direction $u$ and $\lambda$ its phase.
* In the deficient case the direction of $u$ is absent among the
  full rows. There is just one other prime power $M=p^k$ in the
  center. Its row has zero index at $a$ and full magnitude
  everywhere else. Choose $\lambda$ of norm parameter $M$, so that
  it contributes with exponent one to $Z_c$. Let $\zeta=\pm1$ be
  its exponent in $Z_b$ and put $\delta=\epsilon\zeta$.

In both cases $e=M Y X_1 X_2$. By the dot products with the rows,
$$
        u=\lambda^j,\qquad x=r^4\lambda^l .
$$
The table gives our bound. In the second line invert $\lambda$ if
needed, since the two exponents before inversion are both $-\delta$.

| Configuration | $j$ | $l$ | $t$ in $Y^2<2^{22}M^t$ |
|---|---:|---:|---:|
| All full | 4 | 0 | 28 |
| Equal edge signs at $p$ | 1 | 1 | 7 |
| Opposite edge signs at $p$, $\delta=1$ | 1 | $-3$ | 16 |
| Opposite edge signs at $p$, $\delta=-1$ | 3 | $-1$ | 22 |

In every row we also have
$$
           \max(X_1,X_2)\le 2 M^{(j+|l|)/2}Y^2 .               \tag{1}
$$

## 2. A pole of order three

The two vertex equations and the axial square give
$$
\begin{aligned}
 2(uxvw-1)&=(u+x)(v-w), & 2(vw-ux)&=(u-x)(v+w),\\
 T&=h/Z_a, & T^2&=1+\frac{1/v-1/w}{2x}.
\end{aligned}
$$
Indeed, for $\epsilon=-1$ inversion of $Z_b$ changes the sign
in the second equation for $v_0,w_0$. Replacing these by
$-w_0,-v_0$ corrects it, preserving the product, difference and
difference of reciprocals. The support at $Y$ gives $u\ne\pm x$.

Use the [quartic elimination](axial-bound.md#1-a-quartic-equation).
For convenience write
$$
\begin{aligned}
 E&=u^2x^2(u+x)^2-(u-x)^2,\\
 L&=2u^2x^5+2u^3x^4-x^3+5ux^2-u^2x+u^3,\\
 D&=(4u^4+1)x^4+6u^2x^2+u^4+4,\\
 y&=(2xET^2-L)/(x-u).
\end{aligned}
$$
Then $y^2=D$ and $x^2ET^4-xLT^2+(ux^3+1)^2=0$. Thus
$$
              Z=\frac{ux^3+1}{T},\qquad
              Z^2=\frac{x}{2}\big(L-(x-u)y\big).
$$
Use the functions
$$
\begin{aligned}
 F&=4u(2x+3u),\\
 M_0&=8u^2x^4+16u^3x^3+(5u^4-2)x^2+(8u-u^5)x,\\
 H&=M_0-2y,\qquad G=FZ-H.
\end{aligned}
$$
The key cancellation is the following identity in an indeterminate $g$,
with $y^2$ replaced by $D$.
$$
\begin{aligned}
 (g+H)^2-F^2Z^2&=A(x)+B(x)y,\\
 A(x)&=(g+M_0)^2+4D-F^2 x L/2,\\
 B(x)&=-4(g+M_0)+F^2x(x-u)/2,\\
 \deg A&\le4,\qquad [x^4]A=16u^2g-7u^8-124u^4+8,\\
 \deg B&\le2,\qquad [x^2]B=8-44u^4.
\end{aligned}                                                    \tag{2}
$$
All coefficients are integral polynomials in $u,g$.
The [optional expansion check](axial_poles.gp) runs with
`gp -fq research/hadamard/axial_poles.gp`.

At the single Gaussian pole of $r$, let $m$ be the pole order
of $x$. The other three vertices are units there. Thus $T^2$
reduces to one. Choose the sign of $h$ so $T$ reduces to one.
This is the only use of the prime power hypothesis on $Y$.
Since $y/x^2$ is integral, both $FZ/x^4$ and $H/x^4$ reduce to
$8u^2$. Their sum is a unit. By (2) at $g=0$ the product
$(H-FZ)(H+FZ)$ has pole order at most $4m$, so $G$ is integral.

Set $g=G$ in (2), obtaining $A^2-DB^2=0$ at the given $x$.
This has degree at most eight. Divide by $x^8$ to see that
its coefficient at degree eight vanishes locally to order at
least $m$. That coefficient is $u^2 P$, where
$$
\begin{aligned}
 u^2P&=(16u^2G-7u^8-124u^4+8)^2-(8-44u^4)^2(1+4u^4),\\
 P&=256u^2G^2+(-224u^8-3968u^4+256)G\\
   &\qquad +49u^{14}-6008u^{10}+16144u^6-1536u^2 .
\end{aligned}                                                    \tag{3}
$$
As $u$ is a unit at this pole, $P$ has order at least $m$ as well.

## 3. Nonvanishing and height

The factor $8-44u^4$ cannot vanish since $|u|=1$. By normalization at two,
$u\equiv1\bmod4$ gives $1+4u^4\equiv5\bmod8$. This is not a square
in $\mathbf Q_2(\mathrm i)$. Indeed a root would be integral.
Its real part would be odd and its imaginary part even by
the real coordinate modulo four. Its imaginary part would
then be divisible by four by the imaginary coordinate modulo eight.
This makes the real coordinate of its square one modulo eight.
Consequently (3) gives $P\ne0$.

At the complex place, $|x|=|u|=1$ gives $|y|\le4$, $|L|\le12$,
$|Z|\le\sqrt{10}$ and $|G|\le20\sqrt{10}+48<112$. Hence
$$
                 |P|<(16\cdot112+139)^2+52^2\cdot5<2^{22}.
$$

If $u,x$ are integral locally, then so are $y,FZ,G,P$ by their
formulas. At two the factor four in $F$ clears the denominator in
$Z^2$. The only other possible denominators of $P$ are above $M$,
since the pole over $Y$ has been removed.

At any Gaussian prime over a prime power $q^k\parallel M$ give
each quantity weight equal to its negative valuation divided by $k$.
The weights of $u,x$ are either $(j,l)$ or $(-j,-l)$.
The following upper bounds use the largest monomial weight
in $D,L,Z^2,FZ-H$ and the expanded expression for $P$.

| Weights of $u,x$ | $y$ | $L$ | $Z$ | $G$ | $P$ |
|---|---:|---:|---:|---:|---:|
| $(4,0)$ | 8 | 12 | 6 | 20 | 56 |
| $(-4,0)$ | 0 | 0 | 0 | 0 | 0 |
| $(1,1)$ | 4 | 7 | 4 | 6 | 14 |
| $(-1,-1)$ | 0 | 0 | 0 | 0 | 0 |
| $(1,-3)$ | 2 | 3 | 0 | 2 | 14 |
| $(-1,3)$ | 6 | 13 | 8 | 10 | 18 |
| $(3,-1)$ | 6 | 9 | 4 | 14 | 42 |
| $(-3,1)$ | 2 | 3 | 2 | 2 | 2 |

The two weights in the last column for a configuration sum to
$2t$. As a Gaussian prime over $q$ has absolute value $\sqrt q$,
the reduced denominator of $P$ has absolute value at most $M^t$.
Its nonzero numerator is divisible by the reduced denominator
of $r^4$, of absolute value $Y^2$. This gives the table in §1.

Finally the [two quadratic eliminations](axial-bound.md#3-bounding-the-other-blocks)
give leading coefficients $\pm(u+x)-ux(u-x)$ up to signs.
Neither can vanish, since $|u+x|=|u-x|$ would imply
$u/x=\pm\mathrm i$, impossible at $Y$. The coefficients have
degree at most two separately in $u,x$. Clearing by the squares
of the reduced Gaussian denominators of $u,x$, of absolute values
$M^{j/2}$ and $M^{|l|/2}Y^2$ respectively, gives leading
coefficients of absolute value at most $4M^{j+|l|}Y^4$.
Each is divisible by the corresponding reduced denominator of
$v$ or $w$. At the full primes in $X_1,X_2$ these contribute
$X_1^2,X_2^2$ in some order, proving (1).
