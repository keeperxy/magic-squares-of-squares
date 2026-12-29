# When both T quotients have rank two

**2026-12-29. AI-generated proposed proof, unrefereed.** This uses
the [rank and height calculation](README.md), including the
[rank-two test](two.md), the group law on the smooth part of a
nodal cubic, and Baker–Petsche discrepancy. All logarithms are
natural. There is no assumption on the support of the center.

Put $H=\log E$, $C=|a^2-b^2|$ and
$$
 D_A=\gcd(E,A),\quad D_B=\gcd(E,B),\quad D_C=\gcd(E,C).
$$
Here $D_A$ keeps just the common powers, even when $A$ has
valuation strictly between zero and that of $E$.

**Theorem.** For any primitive proper grid the following restrictions
hold.

* If $C_{a,b}$ has rational rank two then
  $D_A<\exp(3) H^6$.
* If **both** $C_{a,b}$ and $C_{b,a}$ have rational rank two, then
  $\boxed{\log E<12000}$, with no dependence on the reduced slope.
* If only one of the two curves is known to have rank two, the
  [single-quotient argument](single.md) gives $\log E<10^6$.

These absolute cutoffs are too large for exhaustive search. They
give finite exceptions to a test on the rank of one small elliptic
curve per orientation. The proof uses a large index in a subgroup
whose points reduce to the smooth locus at multiplicative primes. Its small area per
torsion translate contradicts the local height cost there.

## 1. The axis bound

Assume $D_A>1$ and set $s=\log D_A\ge2\log5$. At each $p\mid D_A$
write $n=v_p(A)$, $w=v_p(E)$, so $n\ge2$ by the entry valuations.
On the model with abscissa $z/A$ and roots $A,\pm B$, $2R$ has
depth $n/2$ and both $S_\pm$ have depth $(n+w)/2$. Indeed these
abscissas are
$$
 A+B^2/(4A),\qquad B^2/A\pm B(B^2-A^2)/(AE).
$$
The ratio of the two latter abscissas is $-1$ modulo $p^w$,
so the ratio of their logarithms has square $-1$ modulo $p^w$.
These three points generate a torsion-free subgroup. Any
nonzero relation
$$
 m_0(2R)+rS_++tS_-=O
$$
with largest coefficient magnitude $K$ gives $D_A\le2K^2$.
If $m_0\ne0$, compare depths to obtain $p^{w/2}\mid m_0$ at
every such prime. Otherwise $p^w\mid r^2+t^2$ by the ratio.

To produce a short relation use (3) of the main note with
$N=1+\lceil4H/s\rceil\le6H/s$ and $U\ge s/2$. Its error numerator
is at most $H$, by $s\ge2\log5$, $H>24$ and $M<E$.
For any nonidentity $G$ of this group,
$$
 \widehat h(G)\ge\frac{6H}{N(N^2-1)}
              \ge\frac{s^3}{36H^2}=:\mu.
$$
Also $\widehat h(R)\le(\log M)/2+(\log9)/6$ by the duplication
bound at abscissa zero on the model with roots $a,\pm b$.
Thus the three heights are at most $2H+2$. The
[rank-two lattice bound](directional.md#2-a-short-relation-when-the-triple-is-dependent)
gives $K\le2(2H+2)/(\sqrt3\,\mu)<100(H/s)^3$, also in rank one
of the subgroup. Consequently
$$
 s\le \log(20000)+6\log H-6\log s<3+6\log H .
$$
This proves the axis bound. When $H\ge600$ we have $s<H/20$ directly:
if $s\ge H/20$ then $s\le\log(20000)+6\log20<30$, impossible.

If both orientations have rank two and $H\ge600$, the same
estimates apply to $D_B$.
Since $E=D D_A D_B D_C$ with $D<E^{7/10}$ by the rank-two test,
we obtain $\log D_C>H/5$.

## 2. A packing inequality on the smooth locus

Suppose $\Gamma$ is a rank-two subgroup of rational points on the
T quotient. Write $c$ for its free lattice covolume in the canonical
height metric and $t_0$ for its torsion order. Suppose that at a
set of odd multiplicative primes every generator reduces to the
smooth locus of the minimal Weierstrass equation, so all of
$\Gamma$ does. Put $J=\sum_p(-v_p(j))\log p/12$ on this set.
For every positive integer $N$ we have
$$
 J\le\frac{2N}{\pi}\frac{c}{t_0}
       +\frac{(\log M)/2+4.3+(\log N)/2}{N}.                   \tag{1}
$$
In fact the [Tate formula for discrepancy](https://arxiv.org/pdf/math/0507228#page=10)
has a nonnegative intersection part. Its other part is the
average over all ordered pairs, including the diagonal, of
$(-v_p(j)\log p) B_2(\{x_i-x_j\})/2$, where
$B_2(t)=t^2-t+1/6$. The $x_i$ are the component coordinates in
$\mathbf R/\mathbf Z$, obtained after at most an unramified
quadratic extension to split the node. They vanish on the [subgroup with nonsingular reduction](https://arxiv.org/pdf/math/0507228#page=8),
equivalently the points specializing to the identity component
of the Néron model. Thus the local contribution is
at least $(-v_p(j)\log p)/12$.

Some translated disk of squared radius $Nc/(\pi t_0)$ contains
at least $N$ points of $\Gamma$ counted with their torsion translates.
Indeed the mean count over translations by a fundamental
parallelogram is $N$. Choose $N$ of the points there. Their mean
pairwise squared distance is at most twice the squared radius
by the variance identity. Applying [§2 of the main note](README.md#2-a-height-cost-for-a-common-formal-subgroup)
with the discrepancy contributions above gives (1).
If $P,Q$ generate a free subgroup of index $m$ in $\Gamma$, then
$$
 c/t_0\le \sqrt{\widehat h(P)\widehat h(Q)}/m,                \tag{2}
$$
since the area spanned by $P,Q$ is $mc/t_0$.

## 3. A fixed unit at the diagonal primes

Suppose $H\ge12000$, rank two on the orientation used and
$s=\log D_C>H/5$. We also treat $H\ge10^6$ and $s\ge H/20$
under the same rank assumption on one curve. On the original
cubic both $P_\pm$ are
formal of depth $w/2$ at each $p^w\parallel E$ dividing $D_C$.
Their logarithm ratio has square $-1$ modulo $p^w$. If dependent,
the calculation of §1 with just this pair would give
$s\le\log(20000)+6\log20$, impossible. Thus they generate a
rank-two free subgroup of finite index $m$ in
$\Gamma=\langle P_+,P_-,R\rangle$.

Let $k=v_p(D_C)/2$, a positive integer by the entry valuations.
At such a prime $A,B$ are units. In the model obtained by dividing
$z,w_{\rm cubic}$ by $A^2,A^3$, respectively, the equation is
$$
 y^2=(x-1)(x^2-(B/A)^2),\qquad R=(0,B/A).
$$
Modulo $p^k$ the equation is $y^2=(x-1)^2(x+1)$ and $R$ reduces
to $(0,\pm1)$. Both $P_\pm$ reduce to the identity modulo $p^k$,
so $mR$ does too. Here we use the
[group law on the smooth locus of a Weierstrass curve](https://virtualmath1.stanford.edu/~conrad/248BPage/handouts/modularcurves.pdf#page=43),
compatible with reduction. The sections used all have smooth
reduction. Formal depth at least $k$ means equality to the
identity modulo $p^k$ by the parameter at infinity.

With $t=y/(x-1)$, the multiplicative coordinate of the nodal
smooth locus after adjoining $\sqrt2$ is
$$
 u=(t-\sqrt2)/(t+\sqrt2).
$$
Indeed $x=t^2-1$, $y=t(t^2-2)$, and for three intersections
with a line the three $u$ values multiply to one by evaluating
the line polynomial at $t=\pm\sqrt2$. Infinity maps to one.
The identity holds as a group law over $\mathbf Z[1/2,\sqrt2]$
by equality on the generic fiber, hence also after reduction.
Thus the image of $R$ is $-(1+\sqrt2)^{\pm2}$, giving
$$
 (-(1+\sqrt2)^2)^m\equiv1\pmod {\sqrt{D_C}}
             \quad\text{in }\mathbf Z[\sqrt2].
$$
With $q=1+\sqrt2$ we obtain
$$
 D_C\mid |N_{\mathbf Q(\sqrt2)/\mathbf Q}((-q^2)^m-1)|
 \le q^{2m}+q^{-2m}+2 < \exp(1) q^{2m}.                        \tag{3}
$$
The integer is nonzero and hence $m>(s-1)/(2\log q)$.

At the primes dividing $D_C$ we have multiplicative reduction,
with $-v_p(j)=2v_p(C)$ by the Legendre formula. The nodal model
is minimal since its $c_4$ is a unit. Thus $J\ge s/6$ in (1),
while (2) gives $c/t_0<2(H+1)\log q/(s-1)$.

* For $s>H/5$ and $H\ge12000$ this is less than 9. Take $N=32$
  in (1) to obtain $H/30<576/\pi+0.501H/32$, impossible.
* For $s\ge H/20$ and $H\ge10^6$ this is less than 36.
  Take $N=120$ to get $H/120\le8640/\pi+0.501H/120$,
  again impossible.

The first case completes the two-quotient proof by §1. The
second gives the diagonal bound needed for the single quotient.
