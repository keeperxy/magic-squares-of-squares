# Multiple prime factors on one partial diagonal

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

The [two-prime argument](../diagonal-jets/) uses one of the two
remaining midpoints. Using **both** gives two independent sign
coordinates at the boundary. This allows up to four local classes
and arbitrarily many primes in a class. The
[complementary-level refinement](complementary.md) handles up to
six classes, including all midpoint signs for up to five primes
under its ratio condition. A [weighted exception](exceptions.md)
allows additional primes with either orientation of the original
three lines.

## 1. Statement

Let $x$ be one of the two largest [coefficient corners](../progression-extension/)
in a primitive magic square of nine distinct positive squares. Let
$z_i,z_j$ be its neighbors, $z_t<x$ its opposite, and write
$$
 \begin{gathered}
   x^2+z_a^2=2y_a^2\quad(a=i,j,t),\qquad
   z_i^2+z_j^2=x^2+z_t^2,\qquad
   z_a^2+z_t^2=2r_a^2\quad(a=i,j),\\
   x=\prod_{p\in\Pi}p^{k_p},\qquad
   G=\gcd(x,z_t)=\prod_{p\in\Pi}p^{g_p},\qquad 0<g_p<k_p .
 \end{gathered}
$$
Thus every prime of $x$ occurs partially in the diagonal gcd.
The [corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner)
give $\gcd(x,z_i z_j)=1$. The primes are odd and split in
$K=\mathbf Q(\sqrt2)$.

For $a=i,j,t$ put $w_a=(\pm z_a+\sqrt2 y_a)/x$ of norm $-1$.
We impose a common orientation. After labeling the neighbors
and choosing the signs, at one place $\mathfrak p$ above each
$p\in\Pi$ assume
$$
      \operatorname{ord}_{\mathfrak p}(w_i,w_j,w_t)
                =(-k_p,\lambda_p k_p,-k_p+g_p),
                   \qquad\lambda_p\in\{1,-1\}.                  \tag{1}
$$
Orders are normalized by $\operatorname{ord}_{\mathfrak p}p=1$.
In other words, one primitive line and the diagonal have agreeing
signs at every prime. The third line may change orientation.

Put
$$
 \begin{gathered}
 X=w_t/w_i,\qquad z=X^2,\qquad u=1/(w_iw_j),\qquad
 v=w_j/w_i,\qquad D=uv=w_i^{-2},\\
 W_1=u+v,\quad W_2=u-v,\quad
 W_3=2\sqrt2\,r_i/(xw_i),\quad W_4=2\sqrt2\,r_j/(xw_i).
 \end{gathered}
$$
Define the local class of $p$ to be
$$
        (\lambda_p,\epsilon_p,\eta_p),\qquad
        \epsilon_p=W_3\bmod\mathfrak p,\qquad
        \eta_p=W_1W_4\bmod\mathfrak p .                         \tag{2}
$$
The last two coordinates are also signs by (5) below.
Let $\mathscr C$ be the set of occurring classes. Define
$$
 \omega_p=2k_p/g_p,\qquad \omega_C=\min_{p\in C}\omega_p,\qquad
 S=\sum_{C\in\mathscr C}\frac1{\omega_C},\qquad
 \bar\omega=\frac{2\log x}{\log G}.
$$
Here $\bar\omega$ is the average of $\omega_p$ weighted by
$g_p\log p$.

**Theorem.** Suppose that for each $\lambda$ at most two
different pairs $(\epsilon,\eta)$ occur. If
$$
             \min_p\omega_p\ge10^{14},\qquad
                         S\bar\omega\le4.04,                    \tag{3}
$$
then
$$
                         \boxed{\log_2 G<10^{11}.}              \tag{4}
$$
Only finitely many primitive grids meet these hypotheses, and
the finiteness is effective. The bound leaves individual grids
open.

The hypotheses give the following regimes.

* With two classes of arbitrary cardinalities the second inequality
  of (3) holds whenever $\max\omega_p/\min\omega_p\le2$.
* With three classes the spread can be as large as $4/3$.
  In particular if $x$ has three distinct prime factors and
  (1) holds, there is **no further sign restriction**. Both
  values of $\lambda$ must occur, as shown below, so each group
  contains at most two primes.
* Four classes are allowed when there are two pairs for each
  $\lambda$. Here a spread up to $1.01$ suffices.

These are sufficient spread conditions only. The weighted
criterion (3) also allows much larger spreads. For example with
two classes and a common ratio $\omega_C$ within each, write
$T_C=\sum_{p\in C}2k_p\log p$. If
$1/2\le T_1/T_2\le2$ then
$S\bar\omega=(1/\omega_1+1/\omega_2)(T_1+T_2)/
(T_1/\omega_1+T_2/\omega_2)\le3$, regardless of the ratio
$\omega_1/\omega_2$.

## 2. Two signs at each end

All $w_a$ are units off $\Pi$ at finite places. Each $w_a$ and
its inverse are positive below $\sqrt2+\sqrt3$ in the chosen
real embedding. The four elements $X,u,v,D$ have norm one,
and the first three and their inverses are below 16 at the
real places. At $\mathfrak p$ we have
$\operatorname{ord}X=g_p$, $\operatorname{ord}D=2k_p$.
For $\lambda_p=1$ the orders of $(u,v)$ are $(0,2k_p)$ and
for $\lambda_p=-1$ they are $(2k_p,0)$.

The [diagonal identities](../diagonal-jets/README.md#1-the-common-parameter)
and the additional midpoint give
$$
 \begin{aligned}
 W_1^2&=z-1+8D+(1/z-1)D^2,\\
 W_2^2&=z-1+4D+(1/z-1)D^2,\\
 W_3^2&=z+1-4D+(1/z+1)D^2,\\
 W_4^2&=2z-1+2D+(2/z-1)D^2 .
 \end{aligned}                                                   \tag{5}
$$
Indeed $W_4^2=u^2+v^2+z+D^2/z-4D$. At every $\mathfrak p$
we have $W_2/W_1\equiv\lambda_p$, $W_1^2\equiv W_4^2\equiv-1$
and $W_3^2\equiv1$, proving the assertions about (2).
Conjugation sends $W_j$ to $W_j/D$ except that $W_2$ goes to
$-W_2/D$. At $\bar{\mathfrak p}$ the three reductions for the
scaled roots $W_j/D$ are therefore $(-\lambda_p,\epsilon_p,\eta_p)$.

If all $\lambda_p$ were the same, invert $w_j$ if necessary
to make every $\lambda_p=1$. Then $u$ is a totally positive
unit, and $u^2+1$ has order at least $2g_p$ at every
$\mathfrak p$ by (5). At the conjugate place the same follows
from $\bar u=1/u$. Hence $G^4$ divides its norm. Yet
$(1+u^2)(1+u^{-2})=2+u^2+u^{-2}<514$, whereas $G\ge7$.
This proves that both orientations occur.

## 3. The fixed curve and its marked points

Replace $D$ by $s$ in (5), with $X$ fixed at its arithmetic
value. The four quadratics have eight distinct simple nonzero
roots. For the first three see the
[degree-eight curve](../diagonal-jets/README.md#2-a-complete-linear-series-on-the-fixed-curve).
The fourth has discriminant $8(z+1/z-2)>0$ and nonzero extreme
coefficients since $z$ is not $2$ or $1/2$. Subtracting twice
the first polynomial from the fourth gives $s^2-14s+1$,
irreducible over $K$. A common root would make the first
polynomial proportional to this quadratic and give $z=1/z$.
Subtracting twice the second gives $s^2-6s+1$. At a common
root the second equation then implies $z+s^2/z=2s$, so $z=s$
is a unit, also impossible. The third polynomial has no real
root.

The smooth projective model has degree 16 over $s$ by the
independent square classes. It has genus 17 by Riemann–Hurwitz,
with inertia two over the eight branch values. Write $E_0,E_\infty$
for its reduced fibers at zero and infinity, each with 16 points.
For $L=128$ the basis of $L(E_0+E_\infty)$ is
$$
        s^a\prod_{j\in I} W_j,\qquad
        I\subseteq\{1,2,3,4\},\qquad -L\le a\le L-|I| .         \tag{6}
$$
These functions are independent, have the indicated pole bound,
and number $d=32L-16=4080$ as required by Riemann–Roch. Write
$c$ for this row evaluated at the actual point. It contains one,
is integral away from $\Pi$ and has real absolute values below
$2^{2000}$ by (5) and $|D^{\pm1}|<256$.

Use $t=s$ or $1/s$ at the two ends and multiply (6) by $t^L$.
The resulting Taylor coefficient lists at the 32 points have
independent initial segments whenever their total length is
at most 4063. Indeed removing the jet divisor leaves degree at
least $4096-4063=33>2g-2$.

Use the following separate parameter curve over $K$:
$$
 \begin{aligned}
 E^2&=1+M^2,\\
 F^2&=(1-2M^2)(1-M^2),\\
 J^2&=(2-M^2)(1-M^2).
 \end{aligned}                                                   \tag{7}
$$
Here and below we take the smooth projective model.
Each radical has a simple zero not shared with either other
radical. The degree over $M$ is eight. The eight branch values
have inertia two, including the shared zeros at $M=\pm1$,
since over the algebraic closure all units of a formal series
ring have square roots. The genus is nine. The fibers at zero
and infinity are split over $K$.

Fix any lift $P$ of $M=X$ on (7). This is unramified by the
orders of $X$. At a point $x_0$ of (7) above zero write
$\delta_1,\delta_2$ for the values of $E,F$ there. At a point
$x_0$ above infinity use the values of $E/M,J/M^2$ instead.
They are signs. In each fiber the omitted radical has leading
value $\pm\sqrt2$. Take $R_j=W_j$ at zero and $R_j=W_j/s$ at
infinity on the fixed curve. For each $x_0$ and each class
$(\lambda,\epsilon,\eta)$ mark the two points given by the
following constant data, allowing both signs for $R_1(0)$.

| end | $R_2(0)/R_1(0)$ | $R_3(0)$ | $R_1(0)R_4(0)$ |
|---|---:|---|---|
| zero | $\lambda$ | $\epsilon\delta_1 E(P)$ | $\eta\delta_2 F(P)$ |
| infinity | $-\lambda$ | $\epsilon\delta_1 E(P)/X$ | $\eta\delta_2 J(P)/X^2$ |

The table agrees with (5). In particular the last column at
infinity squares to $(1/z-1)(2/z-1)$. Its entries are fixed
when the interpolation variable varies.

## 4. Pairing the branches and interpolation

For a given $\lambda$ with two sign pairs, their quotient
forbids one nonidentity translation in $\{1,-1\}^2$ if we
want the translated set to miss the original. Singletons
forbid no nonidentity translation. Thus at most two of the
three nonidentity translations are forbidden by the two values
of $\lambda$. Pick one of the others. At each end it pairs the
eight branches $x_0$ by translating $(\delta_1,\delta_2)$ and
keeping the omitted radical sign fixed. **Within each pair
all marked points are distinct.** This also holds on combining
a pair over zero with a pair over infinity.

Set
$$
   N=\lfloor 7.6L/S\rfloor,\qquad T=\lfloor0.79N\rfloor,
   \qquad r=\lfloor N/128\rfloor,\qquad m=\lfloor0.49N\rfloor.
$$
By (3) and $|\mathscr C|\le4$ we have $N>10^{16}$.
Let $Z_\infty$ denote the reduced fiber of (7) at infinity.
Use $d$-component columns $f$ with poles bounded by $T Z_\infty$.
For each branch $x_0$ and class $C$, take both marked lists
from §3. For the row of index $j$ in either list impose order
at least $a_{Cj}=\lceil N-j\omega_C\rceil$ on its contraction
with $f$, using $M^{-T}f$ at infinity. Only positive weights
are imposed.

At level $k=1,\ldots,N$ a list contributes
$\lceil(N-k+1)/\omega_C\rceil$ rows of weight at least $k$.
A pair therefore uses fewer than
$$
                  4(NS+4)\le4(972.8+4)<4063
$$
rows. At the highest $m$ levels a combined group of four uses
fewer than $8(0.49NS+4)<4063$. Thus all rows in each indicated
group are independent.

By the [dual differential argument](../diagonal-jets/interpolation.md#3-a-dual-differential-and-its-wronskian)
the first $r$ Taylor coefficients of $cf$ at $P$ range freely.
For detail, failure of surjectivity would give a nonzero
differential in a minimal constant subspace of dimension
$1\le w\le4080$. At a given level each group of independent
rows costs at most $w$ in the sum of dimensions of intersections
with that subspace. There are eight pairs per level, reduced
to four combined groups at the top $m$ levels. The Wronskian
comparison on the genus-nine curve, with 16 end points and $P$,
therefore gives
$$
  8Tw\le rw+(8N-4m)w+17w(w-1)/2+8w(w+1).
$$
This implies $T\le N-m/2+r/8+8500$, a contradiction.
In particular this argument needs independence only within
the specified groups.

The [arithmetic calculation](arithmetic.md) now proves (4).

## 5. Effective finiteness

The bound (4) gives finitely many $G$, hence finitely many
prime supports $\Pi$. Also $GX$ is integral with both real
absolute values below $16G$, giving finitely many $X$.
For each $X$ use the diagonal quartic in
[the two-prime height argument](../double-series/README.md#5-bounding-the-full-corner).
It has four simple roots, and $u,v$ are integral off the places
above $\Pi$. The [effective reduction to an $S$-unit equation](../hadamard-intermediate/uniform.md#6-the-bounded-gap-case)
for that quartic gives finitely many $v$, and each gives at
most two $u$ by (5). The finite orders of $D=uv$ recover all
$k_p$. This bounds $x$ effectively. The remaining roots are
bounded in terms of $x$ by the corner inequalities.
