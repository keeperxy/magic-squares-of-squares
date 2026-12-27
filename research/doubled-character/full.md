# Why the full row must be present

Here is a short check independent of any three-row enumeration. The
five cases treated in [the residue calculation](branches.md) require
at least one prime with row $F$, even if the other rows have arbitrary
prime support. We use $D',\beta,Z$ from [the common-phase calculation](cover.md)
with the actual signs and no rotations.

## 1. Exact pole orders of $Z$

As before measure pole orders at $P,G,Q$ in powers of $Y$. By
$Z=\bar\beta/D'$ they are exactly
$$
      m_{-1}=m_1=2,\qquad
      m_0=\begin{cases}
           0& I=1,7,\\
           1& I=4,5,6.
           \end{cases}
$$
In fact at $G$ both $U$ and $D'$ are units and
$\bar\beta=(U+U^{-1})/V-lV-m$. For $l=0$ the term $-m$ is a
unit. Otherwise $-lV$ gives the leading term since a center prime
is never 2 or 3.

At $P,Q$ the element $D'$ has a zero of order one. If $w=\pm1$
write $H_w$ for the residue of $U^w/V^2$. The
[edge equations](branches.md#2-the-equation-and-its-edges) give the
following values.

| Case $I$ | $l$ | $H_{-1}$ | $H_1$ |
|---:|---:|---:|---:|
| 1 | 0 | $1/2$ | $-1/2$ |
| 4 | 3 | 1 | 2 |
| 5 | $-1$ | 1 | $-2$ |
| 6 | 2 | 1 | 1 |
| 7 | 0 | 1 | $-1$ |

In particular $\bar\beta/V$ has nonzero residue $H_w-l$.
This proves the asserted orders.

## 2. Expressions with no poles when $F$ is absent

Each [record](full.jsonl) is $[[I,\sigma,\tau],n,k,\text{terms}]$.
The sum $P_0$ it represents has terms $[a,b,d,v]$ of the form
$$
 v\big(\Re(i^{-k}X^aY^b(D')^d)+k-1\big),
 \qquad k=0,1,\quad 0<d\le n,\quad d\equiv n\pmod2 .
$$
For the pole calculation we can ignore additive constants. In the
expression $2i^k Z^n P_0$ use the identity
$$
        Z^n(D')^{sd}=\beta^{(n-sd)/2}\bar\beta^{(n+sd)/2}
        \qquad(s=\pm1).
$$
Thus the nonconstant input terms give a Laurent polynomial in $X,Y$
alone, with coefficient $v s^k$ multiplying the right side times
$X^{sa}Y^{sb}$. At each $w$ check that its pole order is at most
$n m_w$ by the [principal-part expansion](branches.md#3-integral-expressions).
Equivalently substitute $X=\Delta(t)^2 Y^w$, $Y=1/t$ as in
[the common-phase proof](cover.md#2-checking-the-principal-parts),
and require every coefficient of $t^{-j}$ with $j>n m_w$ to vanish.
Division by $Z^n$ now proves integrality at the ray. If $F$ is
absent these are all possible denominator primes.

## 3. Contradiction at 2 and at the real place

Use the [three-angle tangent](cover.md#3-checking-the-value) with
$z_0=\beta(1,1)$ odd. For case 7 the gcd of the linear row of $H$
has valuation $k_0=1$, and otherwise $k_0=0$. Thus the tangent error
is $O_{m_0'+5-k_0}$, where $m_0'$ is the least dyadic angular
valuation and is at least three. In the notation of the
[mixed-sum test](branches.md#5-nonzero-and-divisible-at-2) require
$$
 \begin{array}{c|c|c}
  k & \text{condition} & \text{guaranteed divisor} \\ \hline
  0 & v_2(q)<\min(4,6-k_0) & 2^{5+v_2(q)} \\
  1 & v_2(\ell)<\min(5,5-k_0) & 2^{3+v_2(\ell)}
 \end{array}
$$
The same test proves nonvanishing. The [checker](full.py) finds
in each record that the guaranteed divisor exceeds
$\sum|v|+(1-k)|\sum v|$, an upper bound for $|P_0|$.
Thus the assumption that $F$ is absent is impossible.

For example, case 6 uses only the difference
$\Im(D'YX)-\Im(D'Y/X)$ up to sign. It equals
$2\Re(D'Y)\Im X$. The factors separately account for integrality.
At $G$, $X^2=1$ modulo $1/Y$ by the edge equation. At $P,Q$,
$(D'Y)^2=-1$ modulo $1/Y$ by the two leading terms of (1) in
the common-phase calculation, since $l=2$ and $H_w=1$.
These congruences cancel the poles in the other factor. The product
is nonzero since $U^2\ne1$ and $\Re(D'Y)$ is odd at 2. It is
divisible by 16 and bounded in absolute value by 2.
