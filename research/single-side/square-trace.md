# The square numerator of the half-trace

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the hypotheses and notation of the [single-side theorem](README.md).
Write $t=(u+v\sqrt2)/G$, so $u/G=(t+t^{-1})/2$ and $v>0$.

**Proposition.** The integer $u$ cannot be a square. In particular
$G=7$ requires $(u,v)=(11,6)$. There is no upper bound on $k$
in this argument.

By the [generator description](README.md#4-a-finite-norm-obstruction),
$u+v\sqrt2=(r+h\sqrt2)^2$ with $r,h$ integers. We may take
$r,h>0$. The coordinates $u,v$ are coprime by primitivity at $p$,
so $\gcd(r,h)=1$. If $u=d_0^2$, then
$$
 G=|r^2-2h^2|=|d_0-2h|(d_0+2h).
$$
The factors are coprime since $d_0$ is odd and coprime to $h$.
Thus $|d_0-2h|=1$ and $G=d_0+2h$. Since $d_0^2<4G$,
$(G-1)^2<16G$ and the only possible split prime powers
are 7 and 17. For 17 the odd choice $d_0=9$ is already too
large. For 7 we obtain $d_0=3$ and $(u,v)=(9,4)$.
Conversely the full list at $G=7$ follows by checking
$7<u<28$ and $u^2-2v^2=49$ with $\gcd(u,v)=1$.

Henceforth $p=G=7$, $k\ge7$ by the single-side theorem, and
$$
 c=\frac{3\sqrt2}{1+2\sqrt2}=\frac{12-3\sqrt2}{7},
 \qquad c^2=1+t^{-2},\qquad c\bar c=18/7 .
$$
Use the place over 7 where $t$ has a pole, with valuation $\nu(7)=1$.
Then $\nu(c)=0$, $\nu(\bar c)=-1$, $\nu(T)=-2k$,
$\nu(w_i)=-k$ and $\nu(w_j)=k$.

## 1. The matching line is the other side

Here $\epsilon=1$ and $s=t^{-2}$. Choose a sign of $U$ in
[equation (1)](README.md#1-a-trace-zero-square-root-supported-at-one-prime)
so $\nu(U+cT)=-2k$. The difference $U^2-c^2T^2$ has valuation
$-2$. Thus
$$
                         L=U-cT+\bar c/T
$$
has valuation at least $2k-2$. This element is trace-zero and
integral away from 7, so $L/7^{2k-2}$ is an algebraic integer.
Yet $|L|<33+8(c+\bar c)<61$ at both real places.
Therefore $L=0$. Squaring $U=cT-\bar c/T$ would give
$6-s-s^{-1}=-2c\bar c$, impossible since the left side is
$68/49$ and the right side is negative.

## 2. The matching line is the diagonal

Here $\epsilon=-1$ and $s=-t^{-2}$. Use the midpoint $r_0$ with
$2r_0^2=z_b^2+z_i^2$, and set
$$
 E=2\sqrt2 r_0/x,\qquad R=cw_i-\bar c/w_i\in\mathbb Q.
$$
Since $w_b=w_i/t$, the midpoint gives
$$
 E^2=c^2w_i^2+\bar c^2/w_i^2-4
     =R^2+2c\bar c-4.
$$
Choose $F=R\pm E$ to have valuation $-k$. Indeed $R$ has
valuation $-k$, and the two choices have product
$4-2c\bar c=-8/7$. Consequently
$$
 \nu(\bar F)=k-1,\qquad
 F-2cw_i=-\bar F-2\bar c/w_i,\qquad
 \nu(F-2cw_i)\ge k-1.                                      \tag{1}
$$

At the place over $q$ where $w_i$ and $w_j$ both have order
$-\ell$, the element $R$ has order $-\ell$ because $c,\bar c$
are units there. Thus $F$ has order $-\ell$ or $\ell$ there
and the opposite order at the conjugate place. Define
$$
 d=\begin{cases}
 F/w_i &\text{in the first case},\\
 Fw_j  &\text{in the second case}.
 \end{cases}
$$
The orders at $q$ cancel, $7d$ is integral at both places over 7,
and $d$ is integral everywhere else. Also $N(d)=8/7$.
As $w_a,w_a^{-1}<13/4$ and $|E|<4$, both real absolute values
of $d$ are below $(13/4)(4+(13/4)(24/7))<50$.

In the first case (1) gives $\nu(d-2c)\ge2k-1$. The nonzero
integer $N(7(d-2c))$ is then divisible by $7^{2k}$, yet has
absolute value below $(7\cdot56)^2$. Nonvanishing follows
from $N(d)\ne4N(c)$.

In the second case $\nu(d-2c\sigma^2)\ge2k-1$ by (1). The two
formulas for $3\pm U$ in the main note give, for $V=1/T$,
$$
 \sigma^4(1+s-V^2)-6\epsilon\sigma^2 V
              =1-(1+s^{-1})V^2.
$$
Since $\nu(V)=2k$ and $\nu(\sigma)=0$,
$\nu((1+s)\sigma^4-1)\ge2k$. Hence
$$
 D=(1+s)d^2-4c^2,\qquad \nu(D)\ge2k-1,\qquad \nu(\bar D)\ge-4 .
$$
The element $D$ cannot vanish since $N(1+s)<0$.
Its rational norm is integral away from 7 and thus has absolute
value at least $7^{2k-5}$. But $1<t^2<5$ gives
$$
 |N(D)|<(50^2+8)(4\cdot50^2+24)<7^9 .
$$
This contradicts $k\ge7$ and completes the proof.
