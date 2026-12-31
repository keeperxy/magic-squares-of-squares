# Exact simultaneous cancellation at the two diagonal fibers

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
Consider the [single-diagonal construction](README.md#2-two-further-midpoints-with-no-denominator-at-q)
with **both** extra midpoints. Keep $X$ fixed and allow arbitrary
rational functions on the resulting curve, with poles only above
$V=0,\infty$. We determine two small spaces of functions and an
obstruction to reducing the pole order in the [height argument](height.md).

* With at most simple poles at each point above those two values,
  the whole space has basis $1,V,1/V,L/V$. Neither midpoint occurs.
* With at most double poles, suppose both principal parts have
  formal expansions in $X$ without $\sqrt{-1}$, in the precise
  sense of §3. Then the function is a Laurent polynomial in $V$.

The space calculations hold over $K=\mathbf Q(\sqrt2)$ for every
$X$ in the [diagonal theorem](README.md#1-two-ratios-supported-at-one-prime),
and also over $K(X)$ with $X$ indeterminate. The second assertion
about the expansions is a **formal** obstruction. It does not
assume the independence of different square classes after arithmetic
specialization. The restriction on the polar divisor is essential.

## 1. The four square roots over $D$

Set $z=X^2$ and use
$$
 A=1-z+V^2,\qquad B=1+(1-1/z)V^2,\qquad L^2=9V^2-AB .
$$
Call the smooth projective curve of $V,L$ the base curve. The
quartic on the right has leading coefficient $1/z-1$, middle
coefficient $6+z+1/z$ and constant term $z-1$. It has four
simple roots, since for $z>0$, $z\ne1$, the quadratic in $V^2$
has roots of opposite signs. Write $F_0,F_\infty$ for the two
reduced fibers, each of size two over the algebraic closure.

Put
$$
 D=\frac{V(3V-L)}B=\frac{VA}{3V+L},\qquad u=D/V,\qquad v=V .
$$
In the grid $D=w_i^{-2}$. From $BD^2-6V^2D+AV^2=0$ one gets
$$
 (u+v)^2=R_8,\qquad (u-v)^2=R_4,\qquad
 R_a=z-1+aD+(1/z-1)D^2 .
$$
Conversely $u,v$ recover $V,L$ since $L=3V-Bu$.
The two remaining square roots $S,T$ satisfy
$$
 \begin{aligned}
 S^2=Q_i&=1+z-4D+(1+1/z)D^2,\\
 T^2=Q_j&=2z-1+2D+(2/z-1)D^2,\\
 Y_i&=BS,& Y_i'&=(3V+L)S,\\
 Y_j&=(3V+L)T,& Y_j'&=BT .
 \end{aligned}                                                    \tag{1}
$$
Indeed $S=e_i/w_i$ and $T=Ve_j/w_j$. For the latter use
$w_j^2=V^2/D$, $w_b^2=z/D$ to obtain
$$
 T^2=V^2+D^2/V^2+z+D^2/z-4D=Q_j .
$$

All four quadratics have disjoint sets of simple roots. The two
$R_a$ have real roots, none in common as their difference is
$4D$. The discriminants of $Q_i,Q_j$ are respectively
$-4(z-1)^2/z$ and $8(z-1)^2/z$. The values $z=2,1/2$ are
excluded by norm one. If $Q_j$ and $R_a$ had a common root,
subtracting $2R_a$ from $Q_j$ and then using $R_a=0$ would give
$$
 D^2-(2a-2)D+1=0,\qquad (z/D)^2-(a-2)z/D+1=0 .
$$
For $a=4$ this would make $z=3\pm2\sqrt2$ a unit, contrary
to its nonzero order above $p$. For $a=8$ it would make
$z=(7\pm4\sqrt3)(3\pm2\sqrt2)$ lie outside $K$. These exclusions
also hold identically for indeterminate $X$.

Thus the function field over $D$ is obtained by adjoining
$\sqrt{R_8},\sqrt{R_4},S,T$. Each radicand has a simple zero
away from the other three, so the degree is sixteen. In particular
on the base curve $Q_i,Q_j$ each have eight simple zeros, all
distinct, since the degree-four cover of the $D$-line is unramified
there.

## 2. Spaces with poles over $0,\infty$

Write $E_j=(V/D)T=Y_j/A$. On the base curve define two more pairs
of points by
$$
       C_B:\ B=0,\ L=-3V,\qquad C_A:\ A=0,\ L=3V .
$$
The two values of $V^2$ here are $z/(1-z)$ and $z-1$, distinct
and nonzero. The formulas for $D$ give simple zeros at $F_0,C_A$
and simple poles at $F_\infty,C_B$. Consequently $S,T$ each have
simple poles at $F_\infty,C_B$, and $E_j$ has simple poles at
$F_\infty,C_A$. Multiplication by $V/D$ just moves the poles of
$T$ from $C_B$ to $C_A$. All these pole orders are unchanged on
the full curve because the two additional covers are unramified
at these points.

The allowed polar divisor is invariant under independent sign
changes of $S,T$. Averaging with the four sign characters splits
any allowed function into separately allowed components
$$
                 f_0,\qquad f_i S,\qquad f_j T,\qquad f_{ij} S E_j ,
$$
with coefficients on the base curve. No coefficient can have a
pole hidden at a zero of its radical. Those zeros are simple on
the full curve, and a base pole there pulls back to order at least
two. The two sets of zeros are disjoint.

On the base curve the space of functions with poles bounded by
$aF_0+bF_\infty$ has basis
$$
          V^r\quad(-a\le r\le b),\qquad
          LV^r\quad(-a\le r\le b-2).
$$
Indeed splitting under $L\mapsto-L$ gives Laurent polynomial
coefficients by the same simple-zero argument, and $L$ has pole
order two at both points of $F_\infty$.

For simple poles on the full curve $f_i,f_j$ are therefore in
$\langle 1,1/V\rangle$ and must vanish at both points of $C_B$.
Since these have different $V$, both coefficients are zero.
For double poles the two coefficients lie in the six-dimensional
space for $2F_0+F_\infty$, with two independent vanishing conditions
at $C_B$ (use $1,V$). A basis for the remaining four dimensions is
$$
              B/V^2,\quad (3V+L)/V^2,\quad B/V,\quad (3V+L)/V .
$$
These functions vanish as required and are independent by their
coefficients of $L$. Thus each midpoint component for double poles
has basis $Y_m/V^2,Y_m'/V^2,Y_m/V,Y_m'/V$ for $m=i,j$.

Even for double poles $f_{ij}$ must lie in the space for $2F_0$
and vanish at all four points of $C_A,C_B$. Write it as
$(a+bV+cV^2+dL)/V^2$. The two pairs force $b+3d=b-3d=0$,
then $a+cV^2=0$ at two different values of $V^2$. This component
is always zero. Together with the base calculation this proves
the simple-pole assertion and describes the double-pole space.

## 3. Simultaneous cancellation for double poles

Work over $K(X)$. Test the negative powers of $V$ at zero for
both the function and its reflection. Reflection sends
$\sqrt2\mapsto-\sqrt2$, $X\mapsto1/X$, $V\mapsto1/V$,
$L\mapsto-L/V^2$ and $(S,T)\mapsto(S/D,T/D)$. This preserves
(1) with $D\mapsto1/D$ and interchanges $Y_m,Y_m'$ with a
factor $V^{-3}$. Write $a^*$ for reflection of a coefficient.

At zero fix
$$
 \lambda=\sqrt{z-1},\qquad s=\sqrt{1+z},\qquad t=\sqrt{2z-1}
$$
as the constant terms of $L,S,T$. Choose either sign of each
root. In $K(\sqrt{-1})((X))$, $\lambda,t$ are $\sqrt{-1}$
times real series and $s$ is real. Require that each principal
coefficient belong to $K((X))$. The three imaginary expressions
$\lambda,\lambda s,t$ are independent over $K(X)$ by the disjoint
simple zero sets of $X^2-1,1+X^2,2X^2-1$. Thus cancellation
between different components cannot help. The base terms with
$L$ disappear by testing both ends, since $L=\lambda+O(V^2)$.

Using $D=-\lambda V+O(V^2)$ in (1) gives
$$
 Y_m=h_m+\alpha_m h'_m V+O(V^2),\qquad Y_m'=h'_m+O(V),
$$
where
$$
 \begin{array}{c|ccc}
 m & h_m & h'_m & \alpha_m\\ \hline
 i & s & \lambda s & 2/(1+z)\\
 j & \lambda t & t & (5z-2)/(2z-1)
 \end{array}
$$
In particular the two $h_m$ are real and the $h'_m$ imaginary.
In a component
$$
      (aY_m+bY_m')/V^2+(cY_m+dY_m')/V
$$
the leading test for the function and its reflection forces
$b=c=0$. The next test forces $a\alpha_m+d=0$ and
$d^*\alpha_m+a^*=0$. But
$$
 1-\alpha_i\alpha_i^*=\frac{(z-1)^2}{(1+z)^2},\qquad
 1-\alpha_j\alpha_j^*=\frac{8(z^2-3z+1)}{(2z-1)(2-z)}
$$
are nonzero. Hence both midpoint components vanish. This leaves
only Laurent polynomials in $V$, as claimed.

This obstructs only **exact simultaneous cancellation** of the
imaginary principal coefficients. It leaves open cancellation
through a finite order in $X$. The bound on the maximum pole order
is sharp for the exact question. The
[$(3,1)$ example](height.md#1-cancelling-the-term-of-order-zero)
$V^{-3}(Y_i-\alpha_i VY_i')$ has a triple pole at zero and a
simple pole at infinity. The expansion above cancels its $V^{-2}$
term, its $V^{-1}$ term is real by (1), and its reflection
$Y_i'-\alpha_i^*Y_i/V$ has real principal coefficient $-\alpha_i^*s$.
