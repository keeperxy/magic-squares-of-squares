# Eliminating the slope by the fixed section

We use the [main note](README.md), in particular (3)–(4) and
$mR\in\Lambda$ for some even $m\ge2$.

## 1. A specialization over the Gaussian field

**Lemma.** Let $\xi\in\mathbf Q(\mathrm i)$, $\xi\ne0$, and
$\tau^2=1+\xi^2\ne0$. On
$$
 Y^2=(X-1)(X^2-\tau^2)
$$
the point $R_\tau=(0,\tau)$ has infinite order, even if
$\tau\notin\mathbf Q(\mathrm i)$.

Let $T=(1,0)$. We have
$X(2R_\tau)=1+\tau^2/4$ and $X(2R_\tau+T)=4/\tau^2-3$.
Consider any finite place over $p$, normalizing $v(p)=1$, and
put $\sigma=v(\tau^2)$. Use integral cubic models over finite
extensions as needed. The formal logarithm on an integral model
is injective at depths greater than $1/(p-1)$, by the integral
power series for the invariant differential. At two it is injective
at every positive depth on the models used here, since the series
in $-X/Y$ is even and integration only divides by odd integers.

Suppose $R_\tau$ is torsion. For odd $p$ and $\sigma>0$,
$2R_\tau+T$ has formal depth $\sigma/2$. For $\sigma<0$,
use the model with roots $1/\tau,\pm1$ by dividing $X$ by $\tau$.
Then $2R_\tau$ has depth $-\sigma/4$.
At odd primes $\sigma$ is integral and any negative value is
even because $\tau^2=1+\xi^2$. Therefore only $p=3$ can support
a nonzero $\sigma$, with values $1,-2$.

At two the same scaling for $\sigma<0$ gives positive depth.
For $0\le\sigma<2$ the abscissa of $2R_\tau$ has negative
valuation, and for $\sigma>2$ that of $2R_\tau+T$ does.
Thus $\sigma=2$. Since three is inert in the Gaussian field,
$$
 \tau^2=4\cdot3^k\eta,\qquad k\in\{-2,0,1\},\quad
 \eta\in\{1,-1,\mathrm i,-\mathrm i\}.
$$
None has $\tau^2-1$ a Gaussian square. For $\eta=\pm1$ the
possible absolute values $5/9,13/9,3,5,11,13$ are rational
nonsquares. For $\eta=\pm\mathrm i$ the possible norms
$97/81,17,145$ are rational nonsquares. This proves the lemma.

## 2. Division at $R$

On the model $Y^2=(X-a)(X^2-b^2)$ the point $R$ has coordinates
$(0,b\sqrt a)$ up to sign. Write $\psi_m$ for the
[division polynomial](https://www.math.ens.psl.eu/~obenoist/refs/Silverman.pdf#page=123)
and put $W=\psi_2(R)^2=4ab^2$. Let $J_m$ be $\psi_m(R)$ for
odd $m$ and $\psi_m(R)/\psi_2(R)$ for even $m$.
The usual recursions give
$$
\begin{aligned}
 J_1=J_2&=1,\qquad J_3=-4a^2b^2-b^4,\qquad
 J_4=2b^4(b^2-4a^2),\\
 J_{2k+1}&=W^{2[k\ {\rm even}]}J_{k+2}J_k^3
       -W^{2[k\ {\rm odd}]}J_{k-1}J_{k+1}^3 &&(k\ge2),\\
 J_{2k}&=J_k(J_{k+2}J_{k-1}^2-J_{k-2}J_{k+1}^2) &&(k\ge3).
\end{aligned}
$$
In particular $J_m$ is homogeneous in $a,b$ of degree $d_m$
equal to $(m^2-1)/2$ for odd $m$ or $(m^2-4)/2$ for even $m$.
It has only even powers of both variables. For $m\ge3$ its
coefficient one-norm is at most $2^{4d_m-1}$ by induction.
Each product has at least two factors of index at least three,
counting multiplicities, or contains $W^2$ with norm $16$ and
degree six. The two units of slack in the exponent cover addition.
For even $m$ we obtain an integral homogeneous polynomial $F_m$ with
$$
 \psi_m(R)^2=aF_m(a^2,b^2),\qquad
 F_m(a^2,b^2)=4b^2J_m^2,\qquad
 \deg F_m=(m^2-2)/2,\qquad \|F_m\|_1\le2^{4m^2+2}.
$$
At each $p^l\parallel D$, $mR\in\Lambda$ is formal of depth at
least $l/2$ or the identity. The numerator of the multiplication
formula $X(mR)=\phi_m(R)/\psi_m(R)^2$ is integral at the selected
point. Consequently
$$
 p^l\mid aF_m(a^2,b^2).                                         \tag{5}
$$
The same conclusion holds if $\psi_m(R)=0$.

## 3. The two signs and the degenerate cases

Put $c=r+\mathrm i s$, $d_\epsilon=t+\epsilon\mathrm i u$,
$e_\epsilon=c^2+d_\epsilon^2$ and $N(z)=z\bar z$.
If $e_\epsilon\ne0$ define
$$
 B_\epsilon=F_m(c^2,e_\epsilon)\in\mathbf Z[\mathrm i].
$$
It is nonzero by §1 applied to $\xi=d_\epsilon/c$ after scaling
the cubic with $a=c$, $b^2=e_\epsilon$ by $c$. The two arguments
have absolute values at most $16384$, and hence
$\log N(B_\epsilon)\le20m^2$ by §2.

Fix $p^l\parallel D$ and use the sign of (4), evaluating
Gaussian numbers via $\mathrm i\mapsto i_p$.
If $e_\epsilon\ne0$, (4), (5) and homogeneity give
$$
 l\le v_p(a)+v_p(N(B_\epsilon)).
$$
Indeed when $a$ is a unit multiply the two arguments of
$B_\epsilon$ by $a^2$ and use (4) to replace them by
$c^2(a^2,b^2)$, and use the analogous scaling by $b^2$ if
$b$ is a unit. If $p\mid a$, (4) itself gives
$\min(l,2v_p(a))\le2v_p(N(c))$ since $b$ is a unit.
Thus we may replace the loss $v_p(a)$ in the inequality by
$2v_p(N(c))$.

If $e_\epsilon=0$ then (4) gives
$l\le2v_p(N(c))+2v_p(b)$. To bound the loss when $p\mid b$,
put $n=v_p(b)$ and $w=v_p(E)=n+l$. Define
$V_\tau=S_{-\tau}-\epsilon_\tau P_\tau$ with the local signs
of the [deep-difference calculation](../slope-obstruction/single.md#1-two-deep-points-and-their-logarithms).
Here the model of that calculation only differs by units from
the one in §2. The $V_\tau$ have depth $2n+l/2$ and the $P_\tau$
have depth $l/2$. Put $k_+=r+\epsilon_+u$, $k_-=s+\epsilon_-t$.
Relation (3) reads
$$
 k_+P_++k_-P_-=-tV_--uV_+ .
$$
If at least one $k_\pm$ is nonzero, divide in formal logarithms
by the first $P$ logarithm. The squared ratio of the two
$P$ logarithms is $-1$ modulo $p^l$, giving
$p^{\min(l,2n)}\mid k_+^2+k_-^2$.
If both coefficients vanish, use the two $V$ logarithms instead.
Their squared ratio is $-1$ modulo $p^{\min(l,2n)}$ by (2) of the
same deep-difference calculation, since $v_p(E/B)=l$.
Thus $p^{\min(l,2n)}\mid t^2+u^2$ in this case.

Let $K$ be the product of $t^2+u^2$ and all nonzero integers
$(r\pm u)^2+(s\pm t)^2$ for the four choices of signs. Then
$\min(l,2v_p(b))\le v_p(K)$ in the zero-sign case.
Combining all primes and both cases,
$$
 \log D\le 2\log N(c)+\log K+
 \sum_{\epsilon:\ e_\epsilon\ne0}\log N(B_\epsilon)
 \le 100+40m^2
$$
since $N(c)\le8192$ and $K\le32768^5$.
