# Additional primes with different orientations

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

We allow exceptions to the common orientation in the
[multiple-prime theorem](README.md). In particular the three
lines through the corner may have **three or four distinct
order patterns**, up to reversing all signs in one row of
orders. This extension still assumes that the diagonal gcd
contains every prime to a strictly partial exponent.

## 1. A small additional factor

Suppose $x=PQR$, where $P,Q,R$ are pairwise coprime and
$P,Q>1$. Write $G_P,G_Q$ for the parts of the diagonal gcd
supported on $P,Q$, and $G_0=G_PG_Q$. On the primes of
$P,Q$ assume (1) of the [multiple-prime theorem](README.md)
with $\lambda=1$ on $P$ and $\lambda=-1$ on $Q$. Assume
one class (2) per factor, and
$$
 \omega_p=\rho\quad(p\mid P),\qquad
 \omega_p=\sigma\quad(p\mid Q),\qquad
 \min(\rho,\sigma)\ge10^{14}.
$$
There is no comparison hypothesis on $\rho$ and $\sigma$.

**Corollary.** If $R\le G_0^{3/10}$, then
$$
                    \log_2 G_0<10^{11}.
$$
There are effectively only finitely many such grids. Above
$R$ any number of primes, either orientation of either primitive
line relative to the diagonal, arbitrary midpoint signs and
arbitrary strictly partial exponents are allowed.

**Any prescribed pair of prime powers.** If $P,Q$ are powers
of distinct primes, the numerical hypotheses of the corollary
alone suffice in the stated diagonal setting. There is no
orientation or midpoint sign condition on them. The remaining
factor $R$ may still be composite.

Indeed, suppose the two primitive lines have the same relative
orientation at the primes of $P$ and $Q$. Choose the places
so that $w_i$ has order $-k_p$, and invert $w_j$ if necessary
so that $u$ is a unit at both primes. Even without any
orientation of the diagonal we have
$\operatorname{ord}X\in\{g_p,2k_p-g_p\}$. By (5) of the
[main argument](README.md#2-two-signs-at-each-end),
$$
            u^2+1=z+6D+(1/z-1)D^2-v^2
$$
has order at least $2g_p$ there, since
$\operatorname{ord}D=\operatorname{ord}v=2k_p$.
The trace $u+u^{-1}$ is rational, with denominator dividing
$R^2$ by the orders of $u$ above the other primes. Thus
$$
          G_0^2\mid R^2(u+u^{-1})\in\mathbf Z_{>0},\qquad
          G_0^2<32R^2\le32G_0^{3/5},
$$
impossible since $G_0\ge49$.

Consequently the primitive lines have different relative
orientations at those primes. The two signs of the primitive
lines relative to the diagonal identify each pattern with a
vertex of $\{1,-1\}^2$. The two vertices have different products
of coordinates, hence agree in exactly one coordinate. Taking
that common primitive line as $i$, and reversing its sign if
necessary, gives the orientations in the corollary, with the
sign of $w_j$ chosen to have $\lambda=1$ on $P$. Each prime
power is automatically a single class.

## 2. A weighted criterion for arbitrary exceptional sets

Let $\Pi_0\subseteq\Pi$ be a nonempty set on which the
orientation (1) holds. Use its classes only, with at most two
sign pairs per $\lambda$, and let $S$ be the sum of the
reciprocal class minima for these primes only. Assume
$\omega_p\ge10^{14}$ for $p\in\Pi_0$. At every other prime
choose the place where $w_i$ has order $-k_p$. Write
$$
 \begin{gathered}
   g_p'=\operatorname{ord}_{\mathfrak p}X
             \in\{g_p,2k_p-g_p\},\qquad
   G_0=\prod_{p\in\Pi_0}p^{g_p},\qquad H=\log_2G_0,\\
   E_0=\sum_{p\notin\Pi_0}g_p'\log_2 p,\qquad
   \Omega=2\log_2 x/H .
 \end{gathered}
$$
The sum here and below is over primes of $x$. The order is
$2k_p-g_p$ when the diagonal and $w_i$ have opposite orientations.

**Proposition.** The bound $H<10^{11}$ and effective finiteness
hold whenever
$$
                       S\Omega+3.3 E_0/H\le4.04 .                \tag{1}
$$

Use the same fixed curve, parameter curve and marked lists as in
[§§3–4 of the theorem](README.md#3-the-fixed-curve-and-its-marked-points),
using only $\Pi_0$ to define the classes and weights. The identities
on the curves are independent of the order patterns. In the
[arithmetic proof](arithmetic.md) take
$$
            b_*=G_0\prod_{p\notin\Pi_0}p^{g_p'},\qquad
            a_*=b_*X,\qquad H'=\log_2 b_*=H+E_0 .
$$
The two numbers are integral and the coefficient and real bounds
hold with $H'$ in place of $H$. In particular the upper bound
(4) there becomes $2^{29}N+2^{45}H'$.

At an exceptional prime the four $W_i$ are all integral at the
chosen place by their arithmetic definitions. Conjugation shows
that their orders at the opposite place are at least $-2k_p$.
Hence each entry of the row (6) has order at least $-2Lk_p$
at both places by its exponent range. After clearing as in
[§4](arithmetic.md#4-the-nonzero-value) the scalar part of
each term is integral at the chosen place. At the opposite
place it has order at least $-(T+8k)g_p'$ for derivative
index $k<r$. Indeed $Q_I^2=\Delta_I$ has degree $2d_I$ and
the polynomial multiplying $Q_I$ has degree at most
$T-d_I+8k$. The additional constants in the coefficient algebra
are integral. This proves the local bounds without imposing any
vanishing conditions at these primes.

With the same parameters $N,T,r$ as in the main proof the
product formula now gives
$$
   (2N-T-8r-1946-2L\Omega)H-(T+8r)E_0
                       \le 2^{30}N+2^{46}H'.
$$
Here the frame cost includes **all** primes of $x$. By (1),
$$
  2L\Omega+(T+8r)E_0/H
       \le \frac{2(N+1)}{7.6}\left(S\Omega+3.3 E_0/H\right)
       <1.064(N+1)
$$
since $0.79+8/128<6.6/7.6$. Thus the left side of the product
bound exceeds $0.08NH$. We have $H'<2.3H$ and $N>10^{16}$,
so $H<10^{11}$. As $g_p'>0$ for every exceptional prime, the
bound on $b_*$ also bounds the entire prime support of $x$.
The [fixed quartic argument](README.md#5-effective-finiteness)
then proves effective finiteness.

## 3. Proof of the corollary

In this section use natural logarithms. Put
$$
  H_0=\log G_0,\qquad T_1=2\log P,\qquad T_2=2\log Q,
                    \qquad T_0=T_1+T_2 .
$$
We have $T_0\ge10^{14}H_0$, $2\log R\le0.6H_0$ and
$E_0/H\le0.6$. For absolute logarithmic Weil heights,
$$
 \begin{aligned}
  h(X)&\le0.8H_0+\log16,\\
  0\le h(v)-T_1/2&\le0.3H_0+\log16,\qquad
  0\le h(u)-T_2/2\le0.3H_0+\log16 .
 \end{aligned}
$$
These follow by summing the orders at the split primes and using
the bounds at infinity.

The [symmetric biquadratic recurrence](../double-series/README.md#1-the-common-variable-and-height-recurrence)
depends only on the diagonal equation and these heights.
In particular, with $n=10000$ and
$8h(X)+\log432\le25H_0$ since $G_0\ge7$, it gives
$$
        |h(v)-h(u)|\le h(v)/n+(n+1)25H_0/2 .
$$
Consequently $|T_1-T_2|<0.0002T_0$ and
$$
             H_0=T_1/\rho+T_2/\sigma\ge0.4999T_0 S .
$$
It follows that $S\Omega=S(T_0+2\log R)/H_0<2.001$.
Adding $3.3 E_0/H\le1.98$ proves (1) and hence the corollary.
