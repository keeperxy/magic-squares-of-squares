# A bounded index for the fifth point

Use (1)–(3) of the [main note](README.md). In particular
$H\ge10^4$, $\operatorname{rank}\Lambda=\operatorname{rank}\Gamma=3$
and the relation has coefficients bounded by $64$.

**Claim.** There is an even positive $m<10^{26}$ with $mR\in\Lambda$.

By the [earlier slope bound](../slope-obstruction/three.md#3-large-center-relative-to-slope),
$E<(8M)^{12}$, hence $\log M>H/13$.
We shall produce an even integer $L\le 16384$ and a set of primes
where **all** of $L\Gamma$ has one of the following properties.

* It lies in formal neighborhoods of depths $d_p$ with
  $\sum d_p\log p>H/1000$.
* It has nonsingular reduction at multiplicative primes with
  $\sum(-v_p(j))\log p/12>H/1000$.

Depth is measured on an integral semistable model after extension,
with $v_p(p)=1$. Write $w=v_p(E)$ and use $v_p(0)=+\infty$.
Whenever $w>0$ the prime is at least five and $h$ is a unit.
In (1) of the main note the symbol $x$ denotes the coordinate
with roots $1,\pm \rho$. Throughout, membership in the smooth
locus on a nodal cubic includes the point at infinity.

## 1. The two diagonals when $rs(t-u)(t+u)\ne0$

Use $C=|a^2-b^2|\ge M$. For odd $p^n\parallel C$ the node is
at $x=1$, $-v_p(j)=2n$, and $R$ reduces to a smooth point.

If $w=0$ then both $S_\pm+T$ have nonsingular reduction, since
$x(S_\pm+T)-1=\mp E/(B\pm E)$ has valuation at most zero.
At most one of $P_\pm$ reduces to the node. By (3), one of
$2|r|,2|s|$ therefore puts all five points in the smooth subgroup.

If $w>0$ then $P_\pm$ are formal and
$x(S_\pm)-1=(\rho^2-1)(1\pm B/E)$ has valuation $n-w$.
When $n\le w$ both are smooth. Otherwise put $d=n-w>0$.
The two ordinates have valuation $d$ since the other root meeting
$1$ is at distance of valuation $n>d$. Their leading squares
agree since $x(S_+)-1$ and $x(S_-)-1$ have opposite leading terms.
Choose $\eta=\pm1$ so the ordinate difference of $S_+,\eta S_-$
has valuation greater than $d$. The abscissa difference has valuation
$d$, so the sum reduces to $x=-1$. Modulo the smooth subgroup
we have $S_-\equiv-\eta S_+$, hence $(t-\eta u)S_+\equiv O$.
One of $2|t-u|,2|t+u|$ works.

At $p=2$ count only $n=v_2(C)>6$. In the equation
$y^2=z(z^2+2z+1-\rho^2)$ with $z=x-1$, put
$z=v^2 X$, $y=v^3Y+\sqrt2 z$, $v=2\sqrt2$. This gives
$$
 Y^2+XY=X^3+(1-\rho^2)X/v^4 .
$$
It is split nodal with $-v_2(j)=2(n-6)$. The original abscissas
of $R,P_\pm,S_\pm+T$ are divisible by eight, so the new ones have
valuation $-3$. Any even multiplier works here.

Partitioning by the at most four indicated multipliers gives
a set of the required weight, as quantified in §4.

## 2. The single branch when $rs(t-u)(t+u)=0$ and $b=M$

For odd $p^n\parallel b$ the node is at $x=0$ and $-v_p(j)=2n$.
The point $2R$ reduces to a smooth point. If $w=0$, the original
abscissas of $P_\pm,S_\pm$ are of valuation at least $n$.
Translation by the branch at $\rho$ sends $x$ to
$\rho+2\rho(\rho-1)/(x-\rho)$, of valuation at most zero
or the point at infinity. Doubling therefore puts all these
points in the smooth subgroup. If $w\ge n$ the four points
are already smooth by their abscissas.

Suppose $0<w<n$. Write $d=n-w$. By
[the two deep differences](../slope-obstruction/single.md#1-two-deep-points-and-their-logarithms)
and the [unequal-valuation calculation](../slope-obstruction/single.md#3-unequal-valuations)
there are signs $\epsilon_\tau,\eta=\pm1$ with
$$
 V_\tau=S_{-\tau}-\epsilon_\tau P_\tau,\qquad
 Z=P_++\eta P_--T
$$
of exact formal depths $n+w$ and $d$, respectively. The squared
logarithm ratio of the two $V_\tau$ equals
$(E-B)/(E+B)$ up to a relative error of valuation at least
$n+w$, and therefore differs from $1$ at valuation $d$.
In particular $V_+\ne\pm V_-$.

Set
$$
 k_+=r+\epsilon_+u,\qquad k_-=s+\epsilon_-t,\qquad
 z_0=k_+-\eta k_- .
$$
Modulo the smooth subgroup, (3) gives $z_0P_+\equiv O$.
In fact $z_0\ne0$. Otherwise
$k_+(Z+T)=-tV_--uV_+$, and doubling gives
$v_p(k_+)\ge n+w-d=2w$ by the formal logarithm.
Since $w\ge2$ and $p^{2w}\ge625>128$, both $k_\pm$ vanish.
Then $tV_-+uV_+=O$. If $rs=0$ one of $t,u$ must be zero,
and otherwise $t=\pm u$. Both possibilities contradict the exact
depths or the logarithm ratio.

Thus $2|z_0|$ puts all five points in the smooth subgroup,
with at most eight possible multipliers, each at most $512$.
For the earlier cases any of these works, or use two if the
last case never occurs.

At $p=2$ count only $n=v_2(b)>3$. The change
$x=4X$, $y=8Y+4\mathrm i X$ gives
$$
 Y^2+\mathrm i XY=X^3-\rho^2X/16+\rho^2/64
$$
with split nodal reduction and $-v_2(j)=2(n-3)$.
The original abscissas of all five points have valuation at least
$n+3$. The ordinates have valuation $n$, so the tangent slopes
have valuation at least two. The doubled abscissas are units in
the original model, hence formal in the new one.

## 3. The double branch when $rs(t-u)(t+u)=0$ and $a=M$

Set $\alpha=a/b$. Use $X=\alpha x$ over an extension, so that
$$
 Y^2=(X-\alpha)(X^2-1),\quad X(R)=0,\quad
 X(P_\tau)=\tau\alpha q,\quad
 X(S_\sigma)=\frac{1+\sigma q(1-\alpha^2)}{\alpha},
 \qquad q=B/E .
$$

For odd $p^n\parallel a$ the curve has good reduction. We work
modulo elements of valuation at least $n/2$. Reducing to the
identity in this quotient of the valuation ring means exactly
formal depth at least $n/2$. The reduced curve is
$Y^2=X(X^2-1)$ with automorphism
$I(X,Y)=(-X,\mathrm iY)$ satisfying $I^2=[-1]$.
The point $R$ reduces to the branch at zero.

If $w>0$, both $S_\pm$ have depth $(n+w)/2$ and
$P_-\equiv\pm I(P_+)$. Indeed the squared ordinate ratio is
$-(q+1)/(q-1)$, congruent to $-1$ with precision $w$.
If $w\le n$ the ordinates have valuation at least $(n-w)/2$.
Thus their absolute precision after choosing the sign is at least
$(n+w)/2$. When $w>n$ use the projective coordinates
$[X/Y:1:1/Y]$, whose outside entries have positive valuations
and the same relative precision $w$. Relation (3) and its image
under $I$ give $(r^2+s^2)P_\pm\equiv O$. Here
$L=2(r^2+s^2)$ works.

If $w=0$ the two $P_\pm$ reduce to the branch at zero.
At least one $S_\sigma$ has depth $n/2$, and if both do, take
$L=2$. If the other $S_{-\sigma}$ has nonzero coefficient
in (3), take twice its absolute value.

It remains to consider an omitted $S_{-\sigma}$ of depth less
than $n/2$. Then $tu=0$, so $rs=0$ by the hypothesis of this
section. We have a primitive relation
$$
 kP_\tau+jS_\sigma=O,\qquad kj\ne0 .
$$
Here $d=v_p(1-\sigma q)>0$, and $p\ge5$ since $24\mid h$.
Put $d'=\min(n,d)$. Translation by the branch at $\alpha$
sends $X(P_\tau)$ to
$\alpha+(\alpha^2-1)/(\alpha(\tau q-1))$.
The translated point and $S_\sigma$ are both formal of depth
at least $n/2$. Doubling the relation kills the translation.
The ratio of their squared logarithms is
$$
 (1-\tau q)(1+\sigma q)(1+O(p^n)).
$$
Indeed on this integral model the squared logarithm agrees with
$1/X$ to relative precision $n$ at depth $n/2$, even when $n=1$.
For $p\ge5$, $2k(n/2)-v_p(2k+1)\ge n$ for $k\ge1$.
Consequently $p^{d'}$ divides $j^2$ if $\tau=\sigma$,
and $j^2-4k^2$ otherwise. The latter integer is nonzero.
Equality would force $|k|=1$, $|j|=2$ by primitivity, whereas
$P_\tau$ reduces to the branch and $S_\sigma$ to the identity
over the residue field. There is just one possible pair of
nonzero coefficients in this case, so the total loss
$\sum d'\log p$ is at most $\log(5\cdot64^2)$.
For $d<n$ the other $S_{-\sigma}$ has depth $(n-d)/2$.
Keep this smaller common depth for $2\Gamma$ and omit primes
with $d\ge n$.

At $p=2$ use $n=v_2(a)>2$. The two $S_\pm$ have depth $n/2$.
For $R,P_\pm$ the ordinate valuations are $n/2$ and the tangent
numerators are units, so doubling gives abscissas of valuation
$-2-n$. These depths are preserved or improved on passing to
a semistable minimal model over an extension. In the change
$X=v^2 X'+\kappa$, $v_2(v)\ge0$ by minimality of the new
discriminant, and $12\kappa=v^2 b_2'-b_2$ is integral by
[Silverman, Table 3.1](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=63).
Thus $v_2(\kappa)\ge-2$, sufficient for all the indicated
abscissas.

## 4. Packing in dimension three

In §§1–2 at most eight multipliers suffice to partition the primes.
A largest part has smooth-locus weight at least
$$
 \frac{2(\log M-6\log 2)}{8\cdot12}>H/1000 .
$$
In §3 the possible multipliers are $2$, $2(r^2+s^2)$ and twice
the absolute values of the nonzero members of $t,u$.
Some part has common depth weight at least
$$
 \frac{\log M-2\log 2-\log(5\cdot64^2)}{2\cdot4}>H/1000 .
$$
Every chosen multiplier is even and at most $16384$.

Take $N=2000$ distinct points in $L\Gamma$. By the
[formal discrepancy inequality](../slope-obstruction/README.md#2-a-height-cost-for-a-common-formal-subgroup)
or its [smooth-locus version](../slope-obstruction/paired.md#2-a-packing-inequality-on-the-smooth-locus),
the mean squared height distance over ordered pairs exceeds
$(1-1/N)H/1000-0.501H/N>H/2000$.
These local discrepancy formulas also apply at two on the
semistable models above. They use the formal parameter or the
Tate component and do not need a logarithm at two.
In the real height space a ball of squared radius $H/4000$
therefore contains fewer than $N$ points counted with torsion,
by the identity expressing mean squared pairwise distance as
twice the mean squared distance from the barycenter.

Let $c$ be the free lattice covolume of $L\Gamma$ and $t_0$
its torsion order. Averaging the point count over translates of the
ball by a fundamental domain gives
$$
 \frac c{t_0}>\frac{4\pi}{3N}(H/4000)^{3/2}>10^{-9}H^{3/2}.
$$
Three independent moving points multiplied by $L$ span a
sublattice of $L\Lambda$ of covolume at most $L^3 H^{3/2}$.
As $L\Lambda$ is torsion-free, $[L\Gamma:L\Lambda]<10^9 L^3$.
Take $m=L[L\Gamma:L\Lambda]<10^{26}$. This proves the claim.
