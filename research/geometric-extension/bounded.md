# Two bounded relations when the center shares large factors

Use (1) of the [main note](README.md), and put
$$
 C=|a^2-b^2|,\quad D_A=\gcd(E,a),\quad D_B=\gcd(E,b),
 \quad D_C=\gcd(E,C),\quad C_*=\prod_{p\mid D_C}p^{v_p(C)}.
$$
Thus $E=D D_A D_B D_C$. Write $w=v_p(E)$ at each prime.
The five points $R,P_\pm,S_\pm$ have canonical heights at most
$H$ by the [height comparison](../slope-obstruction/README.md#1-four-points-and-a-two-torsion-translation)
and the [bound for $R$](../slope-obstruction/paired.md#1-the-axis-bound).

**Proposition.** Assume $H\ge10^{55}$, $D<E^{11/20}$ and
$\operatorname{rank}\Gamma\le3$. The five points satisfy
two linearly independent integer relations with all coefficients
of absolute value at most $10^9$.

The proof uses that large collections of multiplicative primes
still impose a height cost when bounded combinations lie close to
the identity component. They need not all belong to that component.

## 1. Quantitative packing

For $N$ distinct rational points the mean pairwise height of
differences, with the diagonal, is bounded below by the chosen
local contributions minus $0.501H/N$ in all applications below
($N\le20000$). At formal depths $d_p$ the contribution is at
least $(1-1/N)\sum d_p\log p$. At multiplicative primes where
the points are smooth it is at least
$J=\sum(-v_p(j))\log p/12$. These are the
[formal](../slope-obstruction/README.md#2-a-height-cost-for-a-common-formal-subgroup)
and [multiplicative](../slope-obstruction/paired.md#2-a-packing-inequality-on-the-smooth-locus)
forms of Baker–Petsche discrepancy.

For a subgroup of rank $k\in\{1,2,3\}$ with one of these common
bounds, suppose the lower bound exceeds $2r^2 H$.
A ball of radius $r\sqrt H$ in the real height space contains
fewer than $N$ points, counting torsion, by the variance identity.
If $c$ is the free lattice covolume and $t_0$ the torsion order,
averaging over translates gives
$$
 \frac{c}{t_0 H^{k/2}}>\frac{\omega_k r^k}{N},
 \qquad \omega_1=2,\quad\omega_2=\pi,\quad\omega_3=4\pi/3.       \tag{1}
$$
For $k=0$ we have $t_0<N$ by the same discrepancy bound.
In a dependent tuple spanning the subgroup take a basis over
$\mathbf Q$ modulo torsion and one additional point.
Using signed $k$-row minors in a lattice basis and multiplying
by $t_0$ gives an exact relation. A minor involving points of
height at most $L_i^2H$ yields coefficient at most
$$
 \frac{N}{\omega_k r^k}\prod_{i\text{ in minor}} L_i .          \tag{2}
$$
For $k=0$ use the bound $N$.
Using the same basis and different extra points gives independent
relations. In particular four points each of height at most $4H$
in the smooth subgroup at primes with
$\sum (-v_p(j))\log p\ge 2H/1000$ admit a nontrivial relation
with coefficients below $10^{12}$ in absolute value.
Take $N=20000$, $r^2=1/20000$.

We also need a variant for the five individual generators $Q_i$.
At a set of odd multiplicative primes put $2n=-v_p(j)$ and
write $\chi_p$ for the Tate component in $\mathbf R/\mathbf Z$.
Use $\|\cdot\|$ for distance to zero in this circle.
Suppose some integers $L_i\ge1$ have $\prod L_i\le144$ and
$$
 \sum n\log p\ge0.096H,\qquad
 \sum 2n\log p\,\max_i\|\chi_p(L_iQ_i)\|\le10^{22}.           \tag{3}
$$
Then there are two independent relations as in the proposition.
Here is a direct count.

Choose a rational basis among the five modulo torsion, of size
$k\le3$, and add any one further generator. Form all sums of
these $k+1$ points with coefficients in $\{0,\ldots,M_0\}$
restricted to multiples of the respective $L_i$, where $M_0=10^9$.
There are at least $M_0^{k+1}/144$ coefficient choices.
For any $N=100$ distinct resulting points, the multiplicative
discrepancy bound still gives a mean pairwise height greater than
$0.01H$. Indeed the component term of each ordered pair, including
the diagonal, uses $B_2(x)/2$ with $B_2(x)=x^2-x+1/6$ on
$[0,1]$. The loss from the value at zero is at most
$\|x\|/2$. By (3) the total loss is at most
$2M_0\cdot10^{22}$, leaving
$$
 0.096H/6-2M_0\cdot10^{22}-0.501H/100>0.01H .
$$
Consequently every ball of radius $0.07\sqrt H$ contains fewer
than 100 distinct points.

For the uniform independent choices of coefficients the expected
squared distance from the barycenter is at most
$4(M_0^2+2M_0\max L_i)H/12$, by summing their variances.
At least half of the choices lie within radius $M_0\sqrt H$.
If all sums were distinct, integrating the count in the small
balls over the larger ball enlarged by $0.07\sqrt H$ gives
$$
 M_0^{k+1}/288
 \le 100(1+M_0/0.07)^k
 \le 100(15M_0)^k ,
$$
which fails even at $k=3$. The case $k=0$ is immediate by
counting at the single location. Two equal sums give a relation
and its coefficient on the extra point must be nonzero by
independence of the basis. Two choices of extra point prove
the assertion.

At the odd primes used below, two roots of the minimal cubic
are at distance of valuation $n$ and the other differences are
units, giving $-v_p(j)=2n$. If an abscissa has distance of
valuation $0<d<n$ from both colliding roots then
$$
 \|\chi_p(Q)\|=d/(2n).                                        \tag{4}
$$
Indeed on the [Tate model](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=455)
take the parameter $u$ with $0\le v_p(u)\le n$, using inversion.
For $0<v_p(u)<n$ the term $u/(1-u)^2$ in the abscissa series
has strictly least valuation. For $v_p(u)=n$ the abscissa has
valuation at least $n$, as do those of the two colliding
two-torsion points with parameters $\pm\sqrt{q_{\rm Tate}}$.
The case $v_p(u)=0$ is smooth. Differences of abscissas are
preserved up to a unit between the two minimal equations over
a splitting extension, proving (4).

## 2. The single branch when $\log D_B\ge0.12H$

Use the primes $p\mid D_B$, all at least five, with
$n=v_p(b)$, and the model with roots $1,\pm\rho$.
We will verify (3) with all $L_i=2$.
The point $2R$ always has smooth reduction. If $n\le w$ the
other four points are smooth by their abscissas.

If $n>w$ put $d=n-w$. All four moving abscissas have
valuation $d$. Choose the three signs of
[§2 of the index argument](index.md)
so that
$$
 W=2R-T,\quad Z=P_++\eta P_--T,\quad
 V_\tau=S_{-\tau}-\epsilon_\tau P_\tau
$$
are formal of depths $n,d,n+w,n+w$, respectively.
The squared logarithm ratio of the last two differs from one
at exact valuation $d$.

Partition these primes by the eight possible sign patterns,
discarding classes of weight $\sum n\log p<H/1000$.
On any remaining class the four displayed points are smooth,
of heights at most $4H$. By (2) take an exact relation with
coefficients of magnitude below $10^{12}$.
If the coefficient of $Z$ is nonzero, formal depths force it
to be divisible by $p^w$ at every prime in the class. If it
is zero and the coefficient of $W$ is nonzero, the same
divisibility holds for that coefficient. Otherwise two nonzero
coefficients $r,s$ on $V_+,V_-$ give
$p^d\mid r^2-s^2\ne0$ by the exact ratio.
Hence in each class
$\sum\min(w,d)\log p<100$.
By (4) the component cost $2n\|\chi_p(2Q_i)\|$ is at most
$2\min(w,d)$. The retained primes have weight at least
$(0.12-0.008)H$, proving (3).

## 3. The diagonal when $\log C_*\ge0.10H$

Use $p\mid D_C$, $n=v_p(C)$, so $R$ is smooth and
$P_\pm$ are formal of depth $w/2$ with squared logarithm ratio
$-1$ modulo $p^w$. Take $L_i=12$ on the two $S$ points and
one on the other three. If $n\le w$ all five points are smooth.

For $n>w$ choose $\rho'=\pm\rho$ with $\rho'\equiv1\bmod p$.
Put $T'=(-\rho',0)$, $d=n-w$ and choose $\eta=\pm1$ so that
$$
 U=S_++\eta S_--T'
$$
is formal of depth $e\ge\min(d,w)$, with equality if $d<w$.
Indeed (2) of the [nodal calculation](node.md)
applies over the local field with $t=E/B$ and
$\delta=\rho^2-1$, using the indicated choice of ordinates
up to a common sign. The power series there are integral at
$p\ge5$. Translation by $T'$ gives the depth assertion.
Allow $e=+\infty$ for the identity.

Partition by the two choices of $\rho'$ and two choices of
$\eta$, discarding classes of weight $\sum n\log p<H/1000$.
For each remaining class the four smooth points $U,P_\pm,R$
have heights at most $4H$, so by (2) we have an exact relation
$$
 mU=rP_++sP_-+kR,\qquad
 \max(|m|,|r|,|s|,|k|)<10^{12} .
$$
For either $S$ point, (4) gives
$$
 2n\|\chi_p(12S_\tau)\|
 \le\min(12d,12w,8|d-w/2|).                                   \tag{5}
$$
Indeed the distances from $12d$ to $0,12n,4n$ give these bounds.

If $k\ne0$, then $kR$ has formal depth at least
$\min(d,w/2)$. Reduction modulo this power of $p$ gives the
nodal cubic and the fixed unit $\ell=-(1+\sqrt2)^2$ for
$R$ up to inversion. By the
[fixed-unit calculation](../slope-obstruction/paired.md#3-a-fixed-unit-at-the-diagonal-primes)
$$
 \sum\min(d,w)\log p
 \le 2\log |N_{\mathbf Q(\sqrt2)/\mathbf Q}(\ell^k-1)|
 < 10^{13}.
$$
The norm is nonzero. Thus (5) gives the needed small total cost.

Suppose $k=0$, $(r,s)\ne(0,0)$. Put $b_p=v_p(r^2+s^2)$.
If $m=0$ or $U=O$ the logarithm ratio gives $w\le b_p$.
Otherwise compare logarithms to obtain
$$
 v_p(m)+e=w/2+\nu_p,\qquad
 \nu_p\ge0,\qquad \min(\nu_p,w)\le b_p .
$$
For $d\ge w$ we have $\nu_p\ge w/2$.
For $d<w$ we have $e=d$, hence
$|d-w/2|\le v_p(m)+\nu_p$.
In all cases (5) is bounded by
$24b_p+8v_p(\max(1,|m|))$, whose sum with weights $\log p$
is below $2000$.

Finally, when $k=r=s=0$ one has $m\ne0$ and $U=O$ by
formal injectivity. Translation by $T'$ gives
$q^2=\rho'(\rho'+2)/(\rho'^2-1)$ as in the nodal calculation.
Since $p\ge5$, $n=2w$. Thus $12S_\tau$ is smooth by (4).
The retained primes in all cases have total weight at least
$0.096H$, and the component cost satisfies (3).

## 4. Large overlap with the double branch

There remains $\log D_B<0.12H$, $\log C_*<0.10H$.
Thus $\log D_A>0.23H$. Since $C\ge M\ge D_A$, primes
$p\mid C$ with $w=0$ have total weight above $0.13H$.

At every such odd prime, $R,S_\pm+T$ are smooth, as is at
least one of $P_\pm$. At two use the semistable equation in
[§1 of the index argument](index.md) when $v_2(C)>6$ and
discard the first six powers. The same points are smooth there.
Choosing a common sign $\tau$ retains multiplicative weight
$J\ge(0.13H-6\log2)/12>0.01H$. The four points
$R,S_++T,S_-+T,P_\tau$ have heights at most $H$.
In (1) take $N=125$, $r^2=1/400$. By (2) there is a relation
with coefficients of magnitude below $250000$. Doubling gives
$$
 mP_\tau=k(2R)+sS_++uS_-,
 \qquad |m|,|k|,|s|,|u|\le500000 .                            \tag{6}
$$

For $p\mid D_A$ take $n=v_p(a)$ and the good model with
$X=(a/b)x$. The points $2R,S_\pm$ are formal of depths
$n/2,(n+w)/2,(n+w)/2$, respectively. The squared logarithm
ratio in the last pair equals $-1$ modulo $p^w$.
Thus $m\ne0$ by [the axis comparison](../slope-obstruction/paired.md#1-the-axis-bound).
More precisely, a nontrivial relation among $2R,S_\pm$ with
coefficient bound $K$ requires $D_A\le2K^2$.
This excludes even $K=10^{10}$ here.

If $n>w$, translating $P_\tau$ by the branch at $a/b$ gives
depth $(n-w)/2$, so (6) after doubling requires
$v_p(m)\ge w/2$. If $n<w$ and $w-n<n/2$, $P_\tau$ has depth
$(w-n)/2$, hence $v_p(m)>n/4$. These two sets together have
weight $\sum\min(n,w)\log p\le4\log|m|$.

At the remaining primes with $n<w$ and $w-n\ge n/2$
the whole group $2\Gamma$ has formal depth at least $n/4$.
If their weight $\sum n\log p$ is at least $0.01H$,
apply (1) with $N=500$, $r^2=1/1600$ to $2\Gamma$.
Its depth weight is at least $H/400$.
By (2) two independent relations on the doubled generators
give two on the originals of coefficient magnitude below
$16\cdot 500\cdot1600^{3/2}/(4\pi/3)<10^9$.

Otherwise $n=w$ on a set of weight above $0.219H$.
There (6) puts $mP_\tau$ at depth at least $n/2$.
The congruence $P_{-\tau}\equiv\pm I P_\tau$ modulo
elements of valuation at least $n/2$ on the reduced curve,
from [§3 of the index argument](index.md), puts
$mP_{-\tau}$ at the same minimum depth.
The subgroup generated by $2R,S_\pm,mP_{-\tau}$ has depth
weight above $0.1095H$. Use (1) with $N=12$, $r^2=0.028$.
The first three generators are independent by the axis
comparison applied to (2) for their own subgroup.
The relation from (2) on the four generators therefore has
nonzero coefficient on $mP_{-\tau}$. After restoring $R$
and $P_{-\tau}$ its coefficient magnitudes are at most
$$
 \frac{12}{(4\pi/3)(0.028)^{3/2}}\,2|m|<10^9 .
$$
Together with (6) this proves the proposition.
