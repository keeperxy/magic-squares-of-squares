# Seven distinct prime divisors for balanced diagonal offsets

**2026-12-27. Proposed proof, unrefereed.** Write $C=A+B$ and
$D=A-B$ for the diagonal offsets in coefficient order
$x_{ij}^2=E+iA+jB$, $E=e^2$. These are the edge slots in the
Gaussian convention. This strengthens the count for this special
case in [the five-prime calculation](../global-gaussian/five.md).
Unlike the [four-direction theorem](balanced-diagonals.md), it
makes **no restriction on the Gaussian rows or their number**.

**Theorem.** A primitive proper square with $E\mid CD$ has
$\omega(e)\ge7$. If equality holds, at least five distinct
Gaussian row directions occur and the allocation of primes
has one of the eight forms in §3.

## 1. Four products

Use the [phase notation and proof of (4)](balanced-diagonals.md#1-physical-phases).
Orient by making the $A$ column positive. Group the **full prime
powers of $e$**, forgetting the remaining sign in each row,
into four products as follows.

| Omitted column | $B$ positive | $B$ negative |
| --- | --- | --- |
| $C$ | $X$ | $Y$ |
| $D$ | $Z$ | $W$ |

Write $H=XZ$, $J=YW$. Each row and column of this table has a
nonempty cell. Also reversing the sign of $B$ interchanges
$X,W$ and $Y,Z$. From $C=2V_H U_J$ and $D=2U_H V_J$ we have
$$
 X^2\mid U_J,\quad W^2\mid U_H,\quad
 Y^2\mid V_H,\quad Z^2\mid V_J .
 \tag{1}
$$
In particular $X<J$, $W<H$, so $YZ>1$.

Here are two useful sets of small-support inequalities. For $n$
the number of prime divisors of $Y$,
$$
 Y^4\le
 \begin{cases}
 1&n=0,\\
 2H^n&n=1,2,\\
 H^{\min(n,4)}&n\ge3 .
 \end{cases} \tag{2}
$$
Indeed, for $\alpha_H=a+\mathrm i b$, $a^2+b^2=H$,
$$
 V_H=4ab(a-b)(a+b).
$$
Each odd prime power of $Y^2$ divides just one of these four
linear factors. Hence $Y^2$ is at most the product of the
largest $\min(n,4)$ absolute values. A single factor has
absolute value at most $\sqrt{2H}$. A pair has product at most
$\sqrt2 H$, using $|a^2-b^2|\le H$ for the pair $a-b,a+b$.
Three have product at most $H^{3/2}$ by the same inequality
or $|ab|\le H/2$ if both $a,b$ occur. Four are covered by
$|V_H|<H^2$. The analogous statement holds for $Z,J$.

The second set is
$$
 \omega(X)=1\Longrightarrow X^4<6YZ,\qquad
 \omega(X)=2\Longrightarrow X<6YZ , \tag{3}
$$
and similarly for $W$.
For $p^m\parallel X$, let $X'$ be the product within $X$ with
$D$ sign opposite to that at $p$. Then
$$
 p^{4m}<6(X')^2 YZ .
$$
This is the [order-four comparison](balanced-diagonals.md#5-a-comparison-to-order-four-times-the-prime-exponent)
without any limit on the number of directions. In detail,
use the Gaussian prime where $F_H$ has a pole of order $2m$,
and let $t$ be the $D$ sign at $p$. Then
$\operatorname{Im}F_J\equiv\pm1\bmod p^{4m}$ by (1), and
$$
 W_D^t-W_D^{-t}=2t\mathrm i(F_H+F_H^{-1})\operatorname{Im}F_J .
$$
Dividing by $F_H$, the inverse terms vanish to order $4m$.
Thus $W_D^t/F_H=(\beta/\bar\beta)^2\equiv\pm2\mathrm i$ to that
order. In this monomial the exponents on the $F$'s have absolute
values two on $X'$, one on $Y,Z$ and zero elsewhere. Therefore
$N(\beta)=(X')^2YZ$. Factoring the congruence gives
$p^{4m}\mid N(\beta-\zeta\bar\beta)$ with
$\zeta\in\{\pm1\pm\mathrm i\}$, and the latter positive norm is
strictly below $6N(\beta)$. Multiplying over one or two primes
of $X$ gives (3), since for two primes the product of their
two $X'$ is at most $X$.

## 2. A small rational inequality

Let $x,y,z,w$ denote the prime counts of $X,Y,Z,W$ respectively,
and $k=y+z\ge1$. Use logarithms to base $YZ$. Write
$$
 r=\log_{YZ}Y,\quad 1-r=\log_{YZ}Z,\quad
 u=\log_{YZ}X,\quad v=\log_{YZ}W .
$$
All primes are $1\bmod8$, so $YZ\ge17^k$ and, for $k=2$,
$YZ\ge17\cdot41$. Thus $\log_{YZ}2<\delta$ with
$$
 \delta=\begin{cases}1/9&k=2,\\1/(4k)&k\ne2.\end{cases}
$$
By (3), $u\le L_x$, $v\le L_w$, where
$$
 L_0=0,\qquad L_1=(1+3\delta)/4,\qquad L_2=1+3\delta,
 \qquad L_j=+\infty\ (j\ge3).
$$
Define $f(0,x,w)=0$. For $n>0$ put $m=\min(n,4)$ and
$\epsilon=\delta$ for $n=1,2$, zero otherwise. Set
$$
 f(n,x,w)=
 \min\left\{\frac{m(L_x+1)+\epsilon}{4+m},
             \frac{m(L_w+1)+\epsilon}{4}\right\}.
$$
By (2), $4r\le m(u+1-r)+\epsilon$ for $n=y$.
Use $u\le L_x$ and separately $u<v+r\le L_w+r$ to obtain
$r\le f(y,x,w)$. The same argument for $Z$ gives
$$
 1\le f(y,x,w)+f(z,w,x). \tag{4}
$$

For a total of at most six primes, increase $x,w$ if necessary
to sum to $6-k$. This only enlarges the right hand side of
(4). Reverse the table if necessary so $x\le w$. Here are the
maxima of the right hand side for all $0\le y\le k$, $z=k-y$,
omitting empty rows or columns, i.e. requiring
$\min(x+y,z+w,x+z,y+w)>0$. Each entry only needs up to seven
substitutions of the displayed formula.

| $k$ | $x$ | $w$ | maximum |
| ---: | ---: | ---: | ---: |
| 1 | 0 | 5 | no allocation |
| 1 | 1 | 4 | $27/64$ |
| 1 | 2 | 3 | $3/4$ |
| 2 | 0 | 4 | $1/2$ |
| 2 | 1 | 3 | $25/36$ |
| 2 | 2 | 2 | $44/45$ |
| 3 | 0 | 3 | $59/80$ |
| 3 | 1 | 2 | $27/28$ |
| 4 | 0 | 2 | $77/80$ |
| 4 | 1 | 1 | $85/96$ |
| 5 | 0 | 1 | $1501/1680$ |
| 6 | 0 | 0 | $6/7$ |

All maxima are below one, contradicting (4).

## 3. If there are exactly seven primes

The same substitution with $x+w=7-k$, up to reversal, leaves
the following allocations. For clarity the column before the
last lists **all** $y$ passing (4) for that row, prior to
applying the extra observation below. Rows with no survivor
are omitted.

| $k$ | $x$ | $w$ | $y$ passing (4) | remaining $(x,y,z,w)$ up to reversal |
| ---: | ---: | ---: | --- | --- |
| 1 | 3 | 3 | $0,1$ | $(3,0,1,3)$ |
| 2 | 2 | 3 | $0,1$ | $(2,0,2,3),(2,1,1,3)$ |
| 3 | 2 | 2 | $1,2$ | $(2,1,2,2)$ |
| 4 | 1 | 2 | $0,1,2$ | $(1,1,3,2),(1,2,2,2)$ |
| 5 | 0 | 2 | $1,2$ | $(0,1,4,2),(0,2,3,2)$ |

In the fourth row $y=0$ is impossible. Then $Z^2\mid V_W$
and $240\mid V_W$ with $\gcd(240,Z)=1$, so $\sqrt{240}Z<W$,
while $W<6Z$ by (3). Finally the [four-direction theorem](balanced-diagonals.md)
requires at least eight primes if there are at most four
directions. These necessary conditions do not prove existence
in any of the remaining cases.

## 4. A version for composite blocks

There must also be at least seven distinct labels under the
following grouping, in which the four cells remain separate.

* For a prime of $X$ retain $t$ and $\zeta$ in the proof of (3).
  Once $t$ is fixed, the same monomial and hence the same
  $\beta$ works throughout the group. Fix its choice using the
  $\alpha$'s and their conjugates as in
  [the analogous grouping for corners](axis-primes.md#4-a-version-for-composite-blocks).
  Then the fourth power of the whole block divides
  $N(\beta-\zeta\bar\beta)$.
* For a prime of $Y$ retain just the choice of linear factor
  $a,b,a-b,a+b$ in (2) divisible by its square power.
* For $W,Z$ use the reversed rule.

Counting these labels in place of primes preserves (2) and (3),
and the lower bounds for $YZ$ remain valid. Thus §2 proves the
claim. The allocation table of §3 then also applies to an
equality of seven labels. Its separate assertion about unmarked
directions uses an equality of seven **primes**.
