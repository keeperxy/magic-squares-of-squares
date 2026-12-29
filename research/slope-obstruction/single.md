# An absolute height bound from one T quotient of rank two

**2026-12-29. AI-generated proposed proof, unrefereed.** This uses
the [main note](README.md), the [two small primes](two.md) and
the [axis estimate and smooth-locus packing inequality](paired.md).
It does not require the other T quotient to have low rank.

**Theorem.** For any primitive proper grid,
$$
 \operatorname{rank} C_{a,b}(\mathbf Q)\le2
       \quad\Longrightarrow\quad \boxed{\log E<10^6} .
$$
The slope and the support of the center are unrestricted. This
gives a finite exception range, far beyond practical enumeration.

Suppose $H=\log E\ge10^6$ and the rank is at most two.
The rank is two by the main note. With $D_A,D_B,D_C$ as in
the paired calculation we have
$$
 E=D D_A D_B D_C,\qquad
 \log D<0.7H,\quad \log D_A<0.01H,\quad \log D_C<0.05H.
$$
The first bound uses [the rank-two test](two.md), the second
and third use [§§1 and 3 of the paired calculation](paired.md).
Hence $\log D_B>0.24H$. We will bound this last part by comparing
its two valuations prime by prime.

## 1. Two deep points and their logarithms

For $p\mid D_B$ put $n=v_p(B)$, $w=v_p(E)$, $b_p=\min(n,w)$.
Then $p\ge5$, $A$ is a unit and $n,w\ge2$. A set of these primes
will have weight $s=\sum b_p\log p$.
Write $W=2R-T$, of formal depth $n$. At each prime we may
choose signs $\epsilon_\tau$ separately for $\tau=\pm1$ so that
$$
 V_\tau=S_{-\tau}-\epsilon_\tau P_\tau,\quad
 v_p(\log_p V_\tau)=n+(w+s_\tau)/2,\quad
 s_\tau=v_p(E-\tau B).                                       \tag{1}
$$
In the formal parameter normalization $-z/w_{\rm cubic}$, more
precisely,
$$
 (\log_p V_\tau)^2
   =\frac{B^2 E(\tau B-E)}{4A^4(A^2-E^2)}
                 (1+O(p^{n+b_p})).                            \tag{2}
$$
Here $O(p^j)$ means an element of $p^j\mathbf Z_p$.

Indeed set $x=\tau A^2B/E$, the abscissa of $P_\tau$. The
abscissa of $S_{-\tau}$ differs from $x$ by
$\delta=B^2(1-\tau B/E)$. Now
$$
 v_p(\delta/(x-A^2))=2n,\qquad
 v_p(\delta/(x\pm AB))=n+s_\tau.
$$
So the ratios of the squared ordinates are one modulo $p^{n+b_p}$.
Choose the sign so the ordinates of the two points being subtracted
agree to that relative precision. The slope used to subtract them
is thus twice the ordinate at $x$ divided by $\delta$, up to sign
and the indicated relative error. Its inverse square is
$$
 \frac{\delta^2}{4(x-A^2)(x^2-A^2B^2)}(1+O(p^{n+b_p})),
$$
as in (2). It has valuation $2n+w+s_\tau$. In computing the new
abscissa the other terms have valuation at least $\min(0,n-w)$,
hence relative valuation at least $n+b_p$. The formal logarithm
squared equals the reciprocal abscissa to this precision by
[§2 of the main note](README.md#2-a-height-cost-for-a-common-formal-subgroup).
This proves (1) and (2), and also shows that $V_\tau$ is nonzero.

## 2. A bound for formal relations

On a nonempty set of primes with fixed chosen signs, take any
three of our points that are formal on the set, each at depth
at least one and of height at most $4(H+1)$. Their group is
torsion-free. For every nonzero point in it the argument of
[§1 of the paired calculation](paired.md#1-the-axis-bound) with
$U\ge\log5$, $N=1+\lceil4H/\log5\rceil$ gives height at least
$(\log5)^3/(36H^2)$. In detail, the error numerator is at most
$H$, and $(N-1)U\ge 4H$. Thus a nontrivial integer relation
exists with coefficients of magnitude at most
$$
 K=100H^3
$$
by the same area estimate. This also applies to a dependent
pair alone. The bound on initial heights holds for $W$ and
$V_\tau$ by the main height bound and triangle inequality.

If $s\ge H/1000$, then $W,V_+$ are independent. Indeed any
short relation between them would have nonzero coefficient at
$W$ divisible by $\prod p^{b_p}$, by (1). But
$\log K<s$. This also works if just $\epsilon_+$ is fixed.

## 3. Unequal valuations

We show that the primes with $n\ne w$ have total weight less
than $0.008H$.

**When $n>w$**, put $d=n-w$. For one sign $\eta$ the point
$$
 Z=P_++\eta P_--T
$$
has formal depth exactly $d$. Indeed the two initial abscissas
are $x,-x$ with $v_p(x)=d$, and both ordinates have valuation
$d$. Their squares differ by $2x(x^2-A^2B^2)$ of valuation
$3d$. Choose the sign so their difference has valuation $2d$.
The chord slope $\lambda$ then has valuation $d$. The abscissa
of the sum is $A^2+\lambda^2$ and translating by $T$ gives
depth $d$ as claimed.

Group these primes by the two signs $\eta,\epsilon_+$.
If any group has weight $s\ge H/1000$ take a short relation
$mZ=rW+tV_+$ by §2. Here $m\ne0$ by independence, and $Z$ has
height at most $4(H+1)$. The right side has depth at least $n$.
Thus $v_p(m)\ge n-d=w$ at every prime in the group, impossible
since $s>\log K$.

**When $n<w$**, put $d=w-n\ge2$, and group by the two signs
$\epsilon_+,\epsilon_-$. Again suppose a group has $s\ge H/1000$.
Now $P_+$ has depth $d/2$. Short relations from §2 give
$$
 mP_+=rW+tV_+,\qquad jW+kV_++lV_-=O
$$
with $m\ne0$. At each prime
$$
 2v_p(m)+d\ge2n,\qquad p^n\mid j .
$$
Thus $j=0$ and $k,l$ are both nonzero. Square the relation in
formal logarithms and use (2), canceling its common prefactor.
Since $s_+=s_-=n$ we obtain
$$
 k^2(1-E/B)\equiv l^2(-1-E/B)\pmod {p^{2n}} .
$$
Therefore $v_p(k^2+l^2)\ge\min(d,2n)$. The two inequalities
give $2n\le 2v_p(m)+v_p(k^2+l^2)$, so
$2s\le\log(2K^4)$, impossible for $H\ge10^6$. There are at
most four groups in each case, proving the total bound.

## 4. Equal valuations

The set $\mathcal P$ of remaining primes $n=w$ has weight
$s>0.232H$. Fix a subset $\mathcal P_0$ of weight $s_0>0.058H$
with **both** signs $\epsilon_\tau$ constant. Use these choices
to define the two rational points $V_+,V_-$.
In the model obtained by scaling by $A^2,A^3$,
$$
 y^2=(x-1)(x^2-(B/A)^2),\qquad x(P_\pm)=\pm B/E ,
$$
both $P_\pm$ reduce to smooth points at every prime in $\mathcal P$
since their abscissas are units. The curve has multiplicative
reduction with $-v_p(j)=2n$, by the unit $c_4$ and the Legendre
formula. The group
$$
 \Gamma=\langle W,V_+,V_-,P_+,P_-\rangle
$$
lies in the smooth locus on **all** of $\mathcal P$. Indeed
changing a sign in $V_\tau$ changes it by $\pm2P_\tau$,
also smooth. By §2, $W,V_+$ generate a free subgroup of finite
index $m$ in $\Gamma$. Apply [the packing inequality](paired.md#2-a-packing-inequality-on-the-smooth-locus)
on $\mathcal P$ with $N=27$. It gives
$$
 \frac{0.232H}{6}<\frac{s}{6}\le
 \frac{54}{\pi}\frac{c}{t_0}+\frac{0.501H}{27},
 \qquad c/t_0>0.00116 H .                                      \tag{3}
$$
In a basis of the free quotient of $\Gamma$, each of the
three pair determinants of $W,V_+,V_-$ multiplied by the
torsion order $t_0$ is bounded in absolute value by
$4(H+1)t_0/c<3500$. For $W,V_+$ this absolute value is $m$,
and using all three signed values gives a relation
$jW+kV_++lV_-=O$ with $|l|=m$. Multiplication by $t_0$
ensures equality in the group. By (1), $j$ is divisible by
$\prod_{\mathcal P_0}p^n>3500$. Thus $j=0$ and $k,l$ are both
nonzero. By (2), after squaring in formal logarithms we have
$$
 k^2(1-E/B)\equiv l^2(-1-E/B)\pmod {p^n}
                   \quad(p\in\mathcal P_0).                     \tag{4}
$$
Indeed $E/B$ is a unit, so dividing the two approximations
by the same prefactor and by $B$ gives integral expressions
even if one vanishes modulo $p$.

Now $mP_+$ reduces to the identity modulo $p^n$ on $\mathcal P_0$
by (1) and the depth of $W$. Modulo this power the cubic is
$y^2=x^2(x-1)$. Adjoin $\mathrm i^2=-1$ and put
$t=y/(\mathrm i x)$, $u=(t-1)/(t+1)$. This is the multiplicative
coordinate by the same line calculation as in
[the diagonal case](paired.md#3-a-fixed-unit-at-the-diagonal-primes),
now with $x=1-t^2$. Both $t-1$ and $t+1$ are units for $P_+$
since $x$ is. Its parameter $u$ therefore satisfies
$$
 u^m=1,\qquad 2-u-u^{-1}=4E/B\pmod {p^n},
$$
and $u-1$ is a unit. In particular $m>1$.
By (4), the Laurent polynomial
$$
 G(X)=4(k^2+l^2)-(k^2-l^2)(2-X-X^{-1})
$$
vanishes at $u$ modulo $p^n$.

Put $F_m(X)=1+X+\cdots+X^{m-1}$, so $F_m(u)=0$ modulo $p^n$.
In the free $\mathbf Z$-module $\mathbf Z[X]/(F_m)$ the class
of $X$ is a unit. The determinant of multiplication by $G$
is the integer
$$
 L=\prod_{\zeta^m=1,\ \zeta\ne1}G(\zeta).
$$
At a complex root of unity $0\le2-\zeta-\zeta^{-1}\le4$.
Hence each factor is positive and at most $8\cdot3500^2$,
using $kl\ne0$. By the adjugate identity this determinant belongs
to the ideal generated by $G$. Evaluating at $u$ gives $p^n\mid L$
for every prime of $\mathcal P_0$. Consequently
$$
 58000\le0.058H<s_0\le\log L
       <m\log(8\cdot3500^2).
$$
But $m\le\sqrt{(2H+2)(4H+4)}\, t_0/c<2500$ by (3)
and the heights of $W,V_+$. Thus the right side is below
$47000$. This contradiction proves the theorem.
