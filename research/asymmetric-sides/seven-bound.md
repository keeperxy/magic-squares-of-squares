# An absolute bound for both partial side gcds using seven roots

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the seven distinct positive integers of
[the asymmetric sides argument](README.md#1-separating-the-two-supports).
Thus $x=p^kq^\ell$, $A=p^g=\gcd(x,z_1)$,
$B=q^h=\gcd(x,z_2)$, the primes are distinct,
$0<g<k$, $0<h<\ell$, and
$$
      x^2+z_i^2=2y_i^2,\qquad z_1^2+z_2^2=x^2+z_3^2,
                    \qquad z_3<x.
$$
Order the sides with $A\ge B$. We prove
$$
                         A<2^{32768}.                           \tag{1}
$$
The [explicit height argument](direct-height.md) uses (1) to
bound the entire septuple. The proof of (1)
uses elementary inequalities and finite linear algebra.
It needs neither of the remaining two midpoint conditions.

## 1. Inputs and notation

Use $K=\mathbf Q(\sqrt2)$ and
$$
       \rho=2k/g-1,\quad \sigma=2\ell/h-1,\quad
       a=\log_2 A,\quad b=\log_2 B,\quad L=32768 .
$$
Suppose $a\ge L$. The [partial-side proof](https://github.com/keeperxy/magic-squares-of-squares/blob/6101056faf5845b8a087b61ba11d508fbbcd9243/research/progression-extension/partial.md)
uses only these seven roots and the facts in §1 of the cited
asymmetric-sides argument. Thus $\rho,\sigma\ge2$,
$$
                     2A^4<5B^\sigma,\qquad 2B^4<5A^\rho.       \tag{2}
$$
As in the cited argument use $X=w_1/w_2$, $u=1/(w_1w_3)$,
$v=w_2/w_3$, so
$$
               (1+X^2)(u^2+v^2)=1+6Xuv+X^2u^2v^2.             \tag{3}
$$
All three coordinates have norm one and both real absolute
values less than 8 by the [real bounds](numerical.md#1-the-discriminant-triple). The only possible finite orders are at
places over $p,q$. For two changes the orders divided by $g,h$
at the respective chosen places are
$$
                      (1,\rho,0),\qquad (1,0,\sigma).
$$
For one change the first triple is $(\rho,1,0)$ and $2B^4<5A$,
whence $b/a<3/10$. The other two places have negated orders.

We use the following bounds from §§1–2 of the
[numerical Padé estimates](numerical.md), with
$C_1=2^{32}$ so the elementary real estimate there is valid
already for $d\ge2$. Indeed $416\cdot240(d+1)12672^d<2^{32d}$
at $d=2$, and the ratio of successive left sides is at most
$12672\cdot4/3$. For the discriminant triple with
$d=\lfloor\rho/3\rfloor\ge2$,
$$
     (\rho/3-5)a \le J b+32(\rho/3+1),\qquad
 J=\begin{cases}1&\text{one change},\\ 2\rho/3+3&\text{two changes}.
 \end{cases}                                                   \tag{4}
$$
For two changes the one-sided height recurrence there gives,
for each integer $m\ge1$,
$$
   \sigma b\le(1+1/m)(\rho a+3)+(m+1)(a+b+7),                  \tag{5}
$$
and likewise with the two sides exchanged. Also
$(\rho-1)a<26+2(\sigma+1)b$. In fact
$(1+X^2)v^2-1=u(6Xv-(1+X^2-X^2v^2)u)$ has orders
$(1+\rho)g,-2g$ above $p$ and $0,-2(1+\sigma)h$
above $q$. It is integral elsewhere, and both real absolute
values are below $2^{13}$. Take its norm.

## 2. Initial reduction

For one change (4) and $b/a<3/10$ contradict $\rho\ge20$.
For two changes suppose $\rho\ge256$. Then (4) gives
$b/a>0.46$, and (5) with $m=12$, in both directions, gives
$$
                 0.828\rho a<\sigma b<1.186\rho a .
$$
Choose $n\equiv2\pmod4$ with $|n-\rho/2|\le2$. The
function $f_n(\lambda)=\min(2\lambda,4n,8n-\lambda)-(7n+2)/2$
of [the four-row bound](boundary.md) satisfies
$$
       f_n(\rho)>0.218\rho,\qquad
       f_n(\sigma)>\min(2\sigma-1.782\rho,0,2.21\rho-\sigma).
$$
Indeed $n\in[\rho/2-2,\rho/2+2]$. It follows that
$$
 f_n(\rho)a+f_n(\sigma)b>
       (0.218+\min(1.656-1.782,0,2.21\cdot0.46-1.186))\rho a
               >0.048\rho a .
$$
This contradicts the upper bound $116n<59\rho$.

The remaining cases use [the PARI/GP verifier](seven_bound.gp).
For reproducibility its full run uses
`gp -fq -s256M seven_bound.gp`. The success line reads
`verified 269 matrices, largest row count 744`.
All ranks are computed over the prime field of order 65537.
No assumption on the actual primes $p,q$ at this auxiliary
prime is required.

## 3. The principle of the rank tests

Each system below has dyadic coefficients. We prescribe zero
on every indicated row except for one or two distinguished
rows. Full row rank modulo 65537 implies full rational row
rank. After multiplying each row by the indicated power of
two, choose a nonsingular square submatrix of size $t$.
Prescribe right hand side one on the distinguished rows of
the **scaled** system and zero on all others. Cramer's rule,
multiplied by the determinant $D_0$, gives integral coefficients,
with all unused columns zero. Each distinguished coefficient
of the original series is $D_0$ times a power of two. In
particular its order at either odd prime is that of $D_0$.

Write $\ell_2(n)=\lfloor\log_2 n\rfloor+1$ for positive integers.
If the entries of scaled row $i$ are at most $2^{d_i}$ in
absolute value with $d_i\ge0$, both $|D_0|$ and the integer
coefficients are bounded by $2^c$, where
$$
                          c=\sum_i(d_i+\ell_2(t)).
$$
This follows by bounding each determinant term and using
$t!\le t^t$. Each matrix is specified by its generating
functions below. In every case the chosen branch has constant
term one, the other root has different residue at the odd
prime, and the dyadic series converge since the expansion
variables have positive order.

## 4. Two changes, a common branch

For two changes order the two slopes temporarily as
$\lambda=\min(\rho,\sigma)$ and $\Lambda=\max(\rho,\sigma)$.
Starting at $R=2$, use intervals $[R,R+w]$ with
$w=\max(1,\lfloor R/24\rfloor)$, replacing $R$ by $R+w$
until reaching 256. They cover $\lambda<256$.
When $R=2$ put $T=4$. Here $\Lambda\le4$ is impossible,
since (2) would imply $16a<\rho\sigma a+2(4+\sigma)$
with $\rho\sigma\le12$.

For $R\ge3$ put
$$
 g_0=\lceil R/12\rceil,\quad h_0=R-g_0,\quad D=3h_0,\quad
 l=\lfloor D/2\rfloor+1,\quad H=l+D-R+1,\quad T=2H-D-g_0 .
$$
Suppose $\Lambda\le T$. Use the coordinates of
[the common branch](boundary.md#1-a-common-local-branch),
here denoted by $x_0,Z,Y$ to distinguish $x_0$ from $X$ in (3).
At both chosen places $x_0,Z$ have normalized orders $1,\tau$
with $\tau=\rho,\sigma$ respectively. Put
$$
 S=(1+x_0^2)^{-1/2},\quad C=1+3x_0+x_0^2,\qquad
                     Y=S(1+CZ)+O(Z^2).
$$
We have $\bar Y=Y/Z$, $\bar Z=1/Z$, $\bar x_0=1/x_0$.
Take $B_0$ on the $l$ columns $x_0^i+x_0^{D-i}$ for
$0\le i<l$, let $A_0$ be minus the truncation of $SB_0$
through degree $D$, and use
$$
   F=A_0+B_0Y+A_0^* Z,\qquad P^*=x_0^D P(1/x_0).
$$
Then $x_0^D Z\bar F=F$. Use the following $l$ rows.

* Take the coefficients of $SB_0$ at degrees $D+1,\ldots,H-1$.
* Take the coefficients of $CSB_0+A_0^*$ at degrees
  $0,\ldots,R-1$, distinguishing degree $h_0$.

At degree $j$ the row multipliers are $2^j$ and $2^{D-j}$
respectively. They suffice since $D\ge2R$ and the coefficients
of $S$ at degree $i$ have denominator dividing $2^i$.
The unscaled entries are bounded by 12. The verifier takes
$$
     c=H+\sum_{j=D+1}^{H-1} j+\sum_{j=0}^{R-1}(D-j)
                                           +l(4+\ell_2(l)).
$$
The extra $H$ covers multiplication of the whole form by
$2^H$ to make $A_0$ integral. The new coefficients of $A_0$
are bounded by $2l\,2^c$ by convolution.

The order of $F$ at either place is at least
$\min(H,h_0+\tau,2\tau)$, so that of $F\bar F$ is at
least $g_0$, by the definitions of $D,T$ and $\tau\ge R$.
At the smaller slope the distinguished term of weight
$h_0+\lambda$ precedes all remaining terms by at least $g_0$,
using $H\ge h_0+R+w+g_0$. Thus if $F=0$, the corresponding
prime power raised to $g_0$ divides $D_0$. If this is the
smaller gcd $B$, then $\sigma\le\rho$ and the norm estimate
following (5) gives $b>a/5$ for $R\ge3$, and $b>a/3$ for
$R\ge8$. Indeed $b/a>(\sigma-1-26/L)/(2\sigma+2)$ in this case. The verifier checks $5c<g_0L$ for $R<8$ and
$3c<g_0L$ otherwise, a contradiction.

If $F\ne0$, its real absolute values are at most $2^{c+3D+40}$
by $|x_0|<6$, $|Z|<36$, $|Y|<32$ and
$2l(37(D+1)+32)<2^{40}$. Since all other finite orders are
nonnegative, the norm would give $g_0a\le2(c+3D+40)$,
which the verifier checks is below $g_0L$.

## 5. Two changes, the small rectangles

It remains here to handle $T\le\Lambda\le39$. The verifier
checks this can occur only for $R\le10$, then covers these
intervals by the 14 entries in `smallcases`. Each entry
$(r,s,t,D,N,M)$ uses $[r,r+1]\times[s,t]$ for
$(\lambda,\Lambda)$. Interchange the two coordinates $u,v$
of (3), and their associated places, to put the smaller slope
first. We may choose independent signs of $u,v$ and adjust
the sign of $X$ to preserve (3), so $v$ reduces to 1 at the
first place and $u$ to 1 at the second.

Use all columns
$$
           X^i u^j v^k +X^{D-i}u^{N-j}v^{M-k}
$$
for $0\le i\le D$, $0\le j\le N$, $0\le k\le M$,
taking one per complementary pair. Their linear combination
$F$ satisfies $F=X^D u^N v^M\bar F$. Set
$$
       H=\lceil(D+N(r+1)+1)/2\rceil,\qquad
       J=\lceil(D+Mt+1)/2\rceil .
$$
In the first expansion solve (3) for $v$ in $X,u$. Take
all coefficients of $X^i u^j$ with $i+rj\le H$,
distinguishing $(H,0)$. At the second place take all
coefficients of $X^i v^j$ with $i+sj\le J$,
distinguishing $(J,0)$. The program obtains the first
series by equating coefficients in (3) successively in $u$,
starting with $v(X,0)=(1+X^2)^{-1/2}$, and uses the same
series for the second by symmetry.

A row $(i,j)$ has multiplier $2^{i+j}$. Indeed the first
series is
$$
 \frac{3Xu+\sqrt{1+X^2+(6X^2-1-X^4)u^2+X^2(1+X^2)u^4}}
      {1+X^2-X^2u^2}.
$$
Each nonconstant term under the radical has total degree at
least two, so the binomial denominators suffice, also in all
products. At $|X|=|u|=1/4$ the absolute coefficient sum
weighted by these radii is less than 2. In fact the nonconstant
part under the radical has absolute weighted sum below $1/6$,
so the radical contributes at most $6/5$ and the reciprocal
denominator at most $1/(1-1/16-1/256)$. Thus the verifier uses
$d_i=3(i+j)+M+2$ at the first place and $3(i+j)+N+2$
at the second.

The two distinguished terms are isolated with gap at least
one at their respective places. If $F=0$ then $A$ divides
$D_0$. If $F\ne0$, the two normalized orders of $F\bar F$
are at least one, since $2H-D-N\lambda\ge1$ and
$2J-D-M\Lambda\ge1$. The real absolute values of $F$ are
at most $2^{c+3(D+N+M)+16}$ using the bound of 8 on the
coordinates and fewer than $2^{14}$ selected columns.
Both alternatives contradict $a\ge L$ by the verifier.

## 6. One-place systems for the remaining ranges

For one change we now have $2\le\rho<20$. For two changes
$\Lambda\ge T_0=\max(T,39)$. By (5) in the reverse direction
with $m=2$, $\rho\le\tfrac32(\sigma+3/L)+3(2+7/L)$.
The program verifies that replacing $\sigma$ on the right
by $R+w$ gives a value below $T_0$, so $\rho=\lambda$
and $\sigma=\Lambda$.

The verifier subdivides the intervals for $\rho$ into rational
subintervals $[r,r+\eta]$, with the subdivisions and integer
$N$ specified in `main`. For two changes (5) gives
$$
 \frac ba\le \theta=
       \min_{1\le m\le16}
       \frac{(1+1/m)(r+\eta+3/L)+(m+1)(1+7/L)}{T_0-m-1}.
$$
For one change take $\theta=3/10$.

Use $V=\pm((1+X^2-X^2u^2)v-3Xu)$, with the sign reducing to
one at $p$. Set $(U,z,e)=(X^2,u^2,1)$ for two changes and
$(u^2,X^2,-1)$ for one change. By (3),
$$
    V^2=1+eU+(-e+6U-eU^2)z+U(e+U)z^2,\qquad
                   \bar V=-V/(Uz).
$$
The normalized orders at $p$ of $U,z$ are $2,2\rho$ in
both cases. At $q$ they are $(2,0)$ for two changes and
$(0,2)$ for one. The quantity $V$ is integral there.

Set $H=\lfloor Nr-1/2\rfloor$. Use the rows $(i,k)$ for
the coefficients of $z^iU^k$ in the square-root expansion
of a form $F$, with
$$
     0\le i\le N,\quad 0\le k<h_i,\qquad
       h_i=\lceil H+1/2-ri\rceil.
$$
In particular $h_0=H+1$ and $h_N=0$. Let
$t=\sum h_i$, $d=\lceil(2t-N-1)/(2N+1)\rceil$.
The columns are
$$
   V^b\big(z^l U^j+(-1)^b z^{N-b-l} U^{d-b-j}\big),
   \quad b=0,1,\quad 0\le l\le N-b,\quad0\le j\le d-b,
$$
taking one per complementary pair. Here $b$ in the column
index is unrelated to $\log_2 B$. Then $F=U^d z^N\bar F$.

The multiplier at $(i,k)$ is $4^{i+k}$ by the binomial
series. To bound coefficients, the coefficient of $z^i$ in
the square root is
$$
   \sum_{l=\lceil i/2\rceil}^{i}
     \binom{1/2}l\binom l{i-l}
     (-e+6U-eU^2)^{2l-i}(eU)^{i-l}
     (1+eU)^{1/2-2l+i}.
$$
Through degree $H$ its coefficients have absolute values at
most $(N+1)2^N8^N(H+N+1)^N$, by the binomial theorem.
Consequently the program uses
$$
   c=\sum_{i=0}^N h_i
    \big(h_i-1+2i+6N+2N\ell_2(H+N+1)+\ell_2(t)+2\big).
$$
Set $g_1=\lfloor(\lfloor c/L\rfloor+1)/2\rfloor+1$ and
$H_0=H-g_1+1$. Distinguish the row $(0,H_0)$. The other
surviving terms have normalized order at least $2H+1$,
because $k+ri\ge H+1/2$ outside the system, also for $i>N$.
If $F=0$ this gives $A^{2g_1-1}\mid D_0$, impossible since
$c<(2g_1-1)L$.

If $F\ne0$, its norm has normalized order at least
$2(2H_0-d-N\rho)$ at $p$ and at least $-2J$ at $q$,
where $J=d$ for two changes and $J=N$ for one.
It is integral elsewhere. At both real embeddings,
$|U|,|z|<64$ and $|V|<2^{13}$ by the expression
for $V^2$, whose absolute value is at most
$65+(1+6\cdot64+64^2)64+64\cdot65\cdot64^2$. Thus
$$
   \big(2H_0-d-N(r+\eta)-J\theta\big)a
                         \le c+6d+6N+16+\ell_2(t).
$$
The program checks that the left side with $a=L$ is already
larger than the right. This last contradiction proves (1).
