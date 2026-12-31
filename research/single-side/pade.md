# A reciprocal determinant for one partial side

Use [the trace-zero equation and notation](README.md#1-a-trace-zero-square-root-supported-at-one-prime).
Write $r=k/g$. This note gives the finite bounds for $2<r\le6$
other than $r=3$, and proves $G<10^6$ for every $r>6$.

## 1. The approximation

Let $P,Q$ here denote integral polynomials, with $P$ reciprocal
of degree $2d$, and put
$$
 p_*(s)=s^{-d}P(s),\qquad q_*(s)=s^{-d}Q(s),\qquad
 F=\delta U p_*(s)-T q_*(s)+T^{-1}q_*(1/s).
$$
Since $\bar s=1/s$ and $\bar T=1/T$, we have $\bar F=-F$.
There are no finite denominators outside $p$. Suppose
$$
 P(s)\sqrt{1+s}-Q(s)=O(s^L),\qquad \deg Q=2d+a,\quad a=0,1 .
$$
All series coefficients are integral at the chosen odd prime.
By (2) of the [main proof](README.md), the orders of the Taylor
error, square-root correction and reciprocal term are at least
$$
        2(L-d)g-2k,\qquad 2k-2(d+1)g,\qquad 2k-2(d+a)g .
$$
Consequently, for $h=\min((L-d)g-k,k-(d+1)g)>0$,
$$
                F\ne0\quad\Longrightarrow\quad
                p^{2h}\le |F|\le H,                              \tag{4}
$$
where one may always take
$$
 H=33\sum_i|P_i|64^{|i-d|}+16\sum_i|Q_i|64^{|i-d|}.
$$
Indeed $F/p^{2h}$ is integral at the two conjugate places and
elsewhere, and its conjugate is its negative. For the real estimate
use $|U|<33$, $T,T^{-1}<8$, $t^2<64$.

## 2. One row

For the finite degrees $1\le d\le14$ used below, start with
$$
 P(s)=\sum_{i=0}^d\binom di
  \frac{(2d+a+1)_i(d+a-i+1/2)_i}{(3/2)_{2i}}\,
                         s^{d-i}(1+s)^{2i},
$$
where $(b)_i$ is the rising factorial. Truncate $P(s)\sqrt{1+s}$
through degree $2d+a$ to obtain $Q$ and multiply both by the least
common denominator of all coefficients. This choice adapts the
[inverse square-root formula](../paired-pade/polynomials.md).
The [certificate](verify.py) checks by exact multiplication that
$P_0 Q_{2d+a}\ne0$ and that the error starts at $L=3d+a+1$.
Thus
$$
            h/g=\min(2d+a+1-r,\ r-d-1).
$$

When the two arguments of the minimum differ, the potential
leading terms in $F$ are
$$
 C\,T s^{L-d},\qquad E\,T^{-1}s^{-d-1},\qquad
 C=[s^L]P(s)\sqrt{1+s},\qquad E=Q_{2d+1}-P_0/2 ,
$$
with a missing coefficient interpreted as zero. Each of the two
groups has its remaining terms at least $2g$ above its indicated
order before accounting for $C,E$. In particular, if neither
coefficient is zero or divisible by $p^2$, the leading order
cannot cancel. The gap in the minimum in valuation units is at
least two, and the smaller-order coefficient costs at most one.
Thus (4) holds. The script checks this coefficient condition for
all primes $p\ge7$ in the following rows, together with the listed
strict bounds.

| $(d,a)$ | $\sqrt H$ below | Equality of the two arguments at $r$ |
| --- | ---: | ---: |
| $(1,1)$ | 1,300 | 3 |
| $(2,0)$ | 11,000 | 4 |
| $(2,1)$ | 18,000 | $9/2$ |
| $(3,0)$ | 1,000,000 | $11/2$ |
| $(3,1)$ | 6,000,000 | 6 |
| $(4,0),(4,1)$ | $10^9$ | $7,15/2$ |
| $(5,0),(5,1)$ | $10^{12}$ | $17/2,9$ |
| $(6,1)$ | $10^{18}$ | $21/2$ |

This proves the [finite bounds](README.md#3-the-finite-ranges).
To cover $6<r\le41/4$, use the following rows with (4).
Each listed lower bound $b$ gives $G^b\le p^h\le\sqrt H<10^{6b}$.

| Interval | Row | $b$ |
| --- | --- | ---: |
| $(6,13/2]$ | $(3,1)$ | $3/2$ |
| $[13/2,17/2]$ | $(4,1)$, switching to $(4,0)$ at $15/2$ | $3/2$ |
| $[17/2,10]$ | $(5,1)$, switching to $(5,0)$ at $9$ | 2 |
| $[10,41/4]$ | $(6,1)$ | 3 |

## 3. Three rows

For $7\le d\le14$ use the three rows
$$
                        (d,0),\quad(d,1),\quad(d-1,1)
$$
of §2. Form the matrix with rows
$[p_*(s),q_*(s),q_*(1/s)]$, with each row normalized by its own
degree parameter. The determinant changes sign under $s\mapsto1/s$.
Subtract $\sqrt{1+s}$ times the first column from the second in
the expansion at zero. The least exponents available in the three
columns are now
$$
                         -d,\quad 2d,\quad -d-1 .
$$
They are attained simultaneously in exactly one permutation,
using rows one, three and two in that order. All three leading
coefficients are nonzero by §2. Thus the determinant has a simple
pole at zero. Being an anti-reciprocal Laurent polynomial it is
a nonzero constant times $s-s^{-1}$. Since $|s|<1$, the three
auxiliary numbers cannot all be zero.

For $(6d-1)/4\le r\le(6d+5)/4$ all three rows have
$h/g\ge\min(2d-r,r-d-1)\ge d/2-5/4$. The certificate checks
$H^2<10^{6(2d-5)}$ for each row. Applying (4) to a nonzero one
gives $G<10^6$. These intervals cover $41/4\le r\le89/4$.

## 4. Arbitrarily large ratios

For each $d\ge15$ take the same triple of indices, now using
the [inverse square-root polynomials](../paired-pade/polynomials.md)
$P,q$ in each row. First form the determinant with these polynomials.
Here $\deg q=2d+a-1$ and $P/\sqrt{1+s}-q$ starts at degree $3d+a$
for a row indexed by $(d,a)$. The first nonzero error coefficient
and the top coefficient of $q$ are nonzero by the product formula
in §1 of that lemma. Subtract the first column divided by
$\sqrt{1+s}$ from the second. The three least exponents are now
$-d,2d-1,-d$, again attained together only in rows one, three and
two. This determinant is again a nonzero multiple of $s-s^{-1}$.

Use (4) with $Q=(1+s)q$ and clear the denominators of both
polynomials in each row. Besides the row scalars this multiplies
the determinant by $(1+s)(1+1/s)$, which is nonzero. For
$3d/2-3/4\le r\le3d/2+3/4$ the error orders $L=3d+a$ now give
$$
             h/g\ge\min(2d-1-r,r-d-1)\ge d/2-7/4
$$
in all three rows. These intervals start at $87/4$ and cover
every larger ratio.

For clarity, the real bound uses the following consequences of
§§3–5 of the polynomial lemma. For $a=0,1$ the proof of (6)
there gives $0<q(y)\le2P(y)$ for every $y>0$ by the sign of
the tail and the last-coefficient bound. The stated cutoff for
the additional case $(2,2)$ is unnecessary here. The coefficients
of both polynomials are positive. Hence for $y=|s|,|1/s|$,
$$
 \begin{aligned}
 y^{-d}|Q(\pm y)|&\le130\,y^{-d}P(y),\\
 y^{-d}P(y)&=\sum_i R_i(t+t^{-1})^{2i}
 <60(d+1)(88\cdot64/36)^d<60(d+1)157^d .
 \end{aligned}
$$
These are bounds before clearing denominators. The common
denominator in (8) of that lemma is at most $4\cdot64^d$.
The same estimates with degree parameter $d-1$ are smaller.
Consequently each auxiliary number satisfies
$$
 |F|<(33+16\cdot130)\,4\cdot60(d+1)(64\cdot157)^d
       <510000(d+1)10048^d<10^{6(d-7/2)} .
$$
The last comparison holds at $d=15$ by squaring and thereafter
by the ratio of successive terms. The lower bound in (4) for a
nonzero row yields $G<10^6$ as claimed.
