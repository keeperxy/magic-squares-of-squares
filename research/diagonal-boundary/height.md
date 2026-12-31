# Using the missed sign

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

This applies the [diagonal boundary theorem](README.md) to a fixed
monomial curve. It uses the [plane-curve height argument for a shared
side](../double-boundary/height.md). Write $H$ for absolute logarithmic
Weil height, and $H^+$ for coefficient height with one adjoined.
All logarithms in this note are natural. To convert a base-two
height from the reduction, multiply it by $\log 2$.

## 1. Arithmetic data and bound

In the [common-variable setup](../double-series/README.md#1-the-common-variable-and-height-recurrence)
let $x=p^kq^\ell$ and let $X,u,v\in K=\mathbf Q(\sqrt2)$ be positive
norm-one elements supported at the two split odd primes. Their orders
at the chosen places and the opposite orders at their conjugates are
given by
$$
 \begin{array}{c|ccc}
      &X&u&v\\ \hline
  p   &g&0&2k\\
  q   &h&2\ell&0
 \end{array}
 \qquad 0<g\le k,\quad 0<h\le\ell .
$$
Assume the monomial presentation and equations (1) of the
[boundary theorem](README.md#1-statement), outside its exception (3),
with $T\in K$ and $\bar T=T/D$. Use the grid bounds
$|u^{\pm1}|,|v^{\pm1}|\le16$ at both real places. Then
$$
                 \boxed{\log x\le24(12bd)^9(1+H(\mu)).}         \tag{1}
$$
This is conditional on the monomial presentation. A bound on its
degrees and coefficient height gives an effective bound on the grid
corner by direct substitution.

## 2. Equal pole orders

At both chosen places $X,D/X,D$ have positive order, so $T^2$
reduces to one. Denote the reductions of $T$ by $\sigma,\tau$
at $p,q$ respectively. At the conjugate places $T/D$ has the
same respective reductions. They persist at every extension of
these places.

Take any component through the arithmetic point. Choose a place
where the prescriptions (2) of the boundary theorem fail. Exchange
the coordinates and primes if necessary, and use simultaneous
inversion if needed, so that the place has $U=0$ and $T=-\sigma$.
Inversion replaces $\mu$ by $1/\mu$, preserving its height,
and exchanges the chosen finite places with their conjugates.
Exchange is needed only when $c>0$.

Put $s=2a\le b$. At the chosen geometric place $U$ is a local
parameter and $V$ a unit. The order of $T+\sigma$ is at least $s$
by $T^2-1=D^2+P+Q-4D$. Take $\kappa\in\{0,1\}$ so that
$T+\sigma+\kappa U^s$ has order exactly $s$. At most one choice
can cancel the coefficient at order $s$. Thus
$$
               z=U^{-s},\qquad w=(T+\sigma+\kappa U^s)^{-1}     \tag{2}
$$
have a common pole of order $s$.

At every finite place of the arithmetic point,
$\min(|z|,|w|)\le1$. Indeed if $|z|>1$, then $U$ has positive
order at an extension of the chosen place over $p$, where the
denominator of $w$ reduces to $2\sigma$. This also ensures $w$
is defined at the arithmetic point. At every infinite place
$|z|\le16^s$ since $U^b=v$.

## 3. A plane equation of controlled height

Write $F,G$ as in the boundary theorem and take
$$
 R(U,w)=\operatorname{Res}_V
       \big(F,\ w^2G-(1-(\sigma+\kappa U^s)w)^2\big).
$$
It is nonzero, since at any root of $F$ over
$\overline{\mathbf Q(U)}$ the second polynomial has constant
coefficient $-1$ in $w$. Both input bidegrees in $U,V$ are at
most $(2b,2d)$, hence
$$
                   \deg_U R\le8bd,\qquad \deg_w R\le4d .
$$
Form the polynomial
$$
       R_1(U^s,w)=\prod_{\lambda^s=1}R(\lambda U,w),\qquad
       P_0(z,w)=z^{8bd}R_1(z^{-1},w).
$$
The first product is invariant under $U\mapsto\lambda U$.
Consequently $P_0$ is nonzero, vanishes on the image of (2), and
has total degree at most $8bd+4ds\le L=12bd$.

Put $B=4+2H(\mu)$. At each finite place the input coefficient
maxima are at most $\max(1,|m|,|m|^{-1})$. At infinity the
coefficient sums in absolute value are at most 17 times this
maximum. In the Sylvester determinant use the product of the row
maxima at finite places and the product of the row sums at infinity,
including the polynomial coefficients in each row. There are at
most $4d$ rows. The roots of unity have absolute value one, and
the global logarithmic cost of the maximum is $2H(m)=4H(\mu)$.
Thus
$$
              H^+(P_0)\le4ds(4H(\mu)+\log17)\le LB .
$$

The [plane-curve calculation, §§1–3](../double-boundary/height.md#1-the-equation-of-the-image)
now applies starting at its equation (2), with $L,B$ as here,
pole order $s\le L$ and archimedean parameter 16. In particular
$B\ge1+\log16$. The irreducible image equation divides $P_0$,
and the common pole of equal orders gives the required point at
infinity with both coordinates nonzero. It follows that
$$
                         H(z)\le40L^8 B+\log2 .
$$
This uses the geometric place on the normalization, so the
arithmetic point itself may be singular.

Finally $H(U)=H(z)/s$. At this $U$ the polynomial $F(U,V)$ in
$V$ is nonzero. For $c>0$ its constant coefficient is $1+v^2$,
and for $c=0$ its linear coefficient is $-6v$. The polynomial
root bound using coefficient maxima at finite places and sums at
infinity gives
$$
                      H(V)\le2b H(U)+4H(\mu)+\log12 .
$$
The pole contributions of $v,u$ over $p,q$ give
$$
 \log x\le H(v)+H(u)
       \le\frac{b+2bd}{s}(40L^8 B+\log2)+d(4H(\mu)+\log12).
$$
Since $(b+2bd)/s\le L/8$, $d\le L/12$, and
$B\le4(1+H(\mu))$, this proves (1).
