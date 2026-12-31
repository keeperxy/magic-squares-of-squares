# A primitive side agreeing with the diagonal, bounded diagonal ratio

**2026-12-31. Proposed computer-assisted proof, AI-generated and
unrefereed.** Use the [mixed setup](../side-diagonal/README.md#1-the-three-patterns)
at either of the two largest coefficient corners of a primitive grid
of nine distinct positive squares. Thus
$$
 x=p^k q^\ell,\qquad
 \gcd(x,z_1)=A=p^g,\quad \gcd(x,z_2)=1,\quad
 \gcd(x,z_3)=B=q^h,\qquad 0<g<k,\quad 0<h<\ell .
$$
Assume lines 2 and 3 agree. Put $m=\ell/h$ and $\nu=2m-1$.

**Theorem.** For every $k/g>1$, with natural logarithms,
$$
 \begin{array}{ll}
 1<m\le15: & B<2^{36},\quad \log\log x<8,\\
 15<m<1024: & \log B<75000,\quad \log\log x<20 .
 \end{array}
$$
Together with the [unbounded ratio estimate](../side-diagonal/unbalanced.md#2-the-primitive-side-agrees-with-the-diagonal)
this gives effective finiteness throughout this sign pattern.
It leaves existence below the bounds open.

Christian (keeperxy) suggested transferring the single-diagonal
columns to these two primes and observed that the first existing
certificate already handles $1<\nu\le3$. All seven certificates
work. For larger $m$ we put one zero directly into each of four
products of series. A fixed five-dimensional space suffices.
The only new finite calculation concerns rounding $m,3m$.

## 1. The cost at the side prime

Use $i=2,j=1,t=3$ and the
[orientation and notation](../side-diagonal/unbalanced.md#2-the-primitive-side-agrees-with-the-diagonal)
$$
 \begin{gathered}
 w_a=(\pm z_a+\sqrt2\,y_a)/x,\qquad X=w_t/w_i,\quad
 W=w_j/w_t,\quad V=XW,\quad z=X^2,\\
 \begin{array}{c|rrr|rrr}
   &w_i&w_j&w_t &X&W&V\\ \hline
 \mathfrak p&-k&-k+g&-k&0&g&g\\
 \mathfrak q&-\ell&\ell&-\ell+h&h&\nu h&2\ell .
 \end{array}
 \end{gathered}
$$
The conjugate places reverse all orders. The
[sign estimate](../side-diagonal/README.md#3-agreement-of-2-and-3)
gives $B>0.41 A^4>A^3$ since $A\ge7$.

The [eight columns](../diagonal-series/README.md#2-two-further-midpoints-with-no-denominator-at-q)
are integral at $\mathfrak p$. Indeed
$$
 U=w_i^2+w_j^2-w_t^2-3=-\bar U,\quad
 L=VU,\qquad J=1-z+V^2=w_i^{-2}(3+U),\qquad
 B_0=1-W^2+V^2 .
$$
Here $U\equiv3$ at $\mathfrak p$ by its conjugate expression,
so $J$ has order $2k$ and $B_0$ is a unit. For the two extra
midpoints $e_a=\pm2\sqrt2\,r_a/x$, $2r_a^2=z_a^2+z_t^2$,
the orders of
$$
 Y_i=B_0e_i/w_i,\quad Y_i'=VJe_iw_i,\quad
 Y_j=Je_jw_j,\quad Y_j'=VB_0e_j/w_j
$$
are at least $0,g,g,0$ respectively. This also covers their
products with one another and $L$.

The orders of $J$ at the conjugate place over $p$ and the two
places over $q$ are $-2g,0,-4\ell$, by the unique least term in
$1-z+V^2$. There is no other finite denominator. At both real
places $|X^{\pm1}|,|W^{\pm1}|<8$ and $|V^{\pm1}|<6$ by the
[corner bounds](../diagonal-series/README.md#1-two-ratios-supported-at-one-prime).
Hence
$$
      \frac{p^{2k}}{A^2q^{4\ell}}\le |\operatorname{Nm}J|<101^2,
          \qquad x<101 A B^{3m}.                              \tag{1}
$$

## 2. The seven existing intervals

For $1<\nu\le29$ use the
[finite certificates](../diagonal-series/README.md#4-the-finite-certificates)
with $q$ as the expansion prime. The column identities and the
local orders of $X,W$ are exactly those used there. For the
nonzero value modulo five, the residue list uses the norm-minus-one
elements, the corner identity and the two extra midpoints.
All still apply since $5\nmid x$. The same archimedean bounds
apply as well.

For a stored term $X^a W^b f_t$ take the smaller of $b$ and
$-b-c_t$ from the
[reflection rule](../diagonal-series/README.md#3-reflection-size-and-order),
where $(c_t)=(0,2,3,3,3,3,6,8)$ in column order.
The negative of the minimum over each row of the
[coefficient file](../diagonal-series/forms.json) is $e$ below.

| Range of $\nu$ | Order $N$ | $M$ | $e$ |
| --- | ---: | ---: | ---: |
| 1 to 3 | 4 | 1887 | 6 |
| 3 to 6 | 10 | 2681 | 5 |
| 5 to 9 | 10 | 3406 | 4 |
| 9 to 13 | 12 | 1273 | 4 |
| 13 to 17 | 14 | 15582 | 4 |
| 17 to 23 | 14 | 35489 | 4 |
| 23 to 29 | 16 | 201869 | 4 |

By §1 the rational nonzero form has order at least $-eg$ at
$p$ and at least $Nh$ at $q$. Thus
$$
              B^{N/2}<B^N/A^e<M^N ,
$$
using $e\le3N/2$ and $A^3<B$. Hence $B<201869^2<2^{36}$.
Equation (1) gives $\log\log x<8$.

## 3. One omitted coefficient per series

For $15<m<1024$ take $H_-,H_+=\bar H_-$ and the four Laurent
multipliers $B_{\sigma,r}$ of
[the cancellation formula (4)](../diagonal-series/height.md#1-cancelling-the-term-of-order-zero).
Here the expansion is at $\mathfrak q$, with orders divided by $2h$.
Thus $z,V$ have orders $1,m$. By
[the side-prime calculation](../side-diagonal/unbalanced.md#2-the-primitive-side-agrees-with-the-diagonal)
both $H_\pm$ have ordinary order at least $-3g$ at $\mathfrak p$,
and are integral off $p,q$. This step uses only $r_i$.

Set $n=\lfloor m+1/2\rfloor$, $s=\lfloor3m+1/2\rfloor$,
$b_0=\lfloor(n-2)/2\rfloor$. We will choose
$b\in\{b_0,b_0-1,b_0-2\}$ with $b\ge6$. In the order
$(-,3),(+,3),(-,1),(+,1)$ put
$$
               K_{\sigma,r}=s+b,\ s-b,\ n+b,\ n-b
$$
respectively. Thus $|K_{\sigma,r}-(rm-\sigma b)|\le1/2$.
Use an integral reciprocal Laurent polynomial
$$
 P_*=c_0+\sum_{a=1}^4 4^a c_a(z^a+z^{-a}),\qquad
   \frac{P_* B_{\sigma,r}}{\sqrt{1+z}}=
                      \sum_{j\ge-6}C_{\sigma,r,j}z^j .
$$
The checker in §4 supplies $b$ and $c_a$ with
$0<\|P_*\|_1<2^{1024}$ and $C_{\sigma,r,K_{\sigma,r}}=0$
for all four series. Let $T_{\sigma,r}$ retain the terms
strictly below $K_{\sigma,r}$. Write $j_*=s+b-1$,
$D_0=4^{j_*+2}$ and
$$
 J_\sigma=z^{\sigma b}\sum_{r=1,3} V^{-r}T_{\sigma,r},\qquad
       F=D_0\big(P_*z^{-b}H_- - J_- - \bar J_+\big).            \tag{2}
$$
Every coefficient of $D_0 T_{\sigma,r}$ is integral by §4.
The largest retained exponent is at most $rm-\sigma b-1/2$,
and the first nonzero omitted exponent is at least
$rm-\sigma b+1/2$. Also
$$
             4+1/2\le\min(m-3-b,b-1).
$$
These are exactly the
[common truncation conditions (5)](../diagonal-series/height.md#2-a-common-truncation-rule)
with radius four and target $1/2$. Hence $F$ has ordinary orders
at least $h$ at both places over $q$. Since $X$ is a unit over
$p$ and $V$ has orders $\pm g$, both orders over $p$ are
at least $-3g$. A nonzero value therefore gives
$$
                  B/A^3\le\sqrt{|\operatorname{Nm} F|}.
$$

At either real place $|H_\pm|<2^{36}$ by the
[real estimates](../diagonal-series/height.md#5-real-sizes).
Each $T_{\sigma,r}$ has coefficient sum at most
$512(j_*+7)\|P_*\|_1$ since the coefficients of
$(1+z)^{-1/2}$ have absolute value at most one. After the
shifts the absolute exponents of $z$ are at most $3072$.
Using $b\le511$ and $j_*\le3583$ gives
$$
 |F|\le 2^{7170+1024}
   \left(2^{36}64^{515}
        +4\cdot6^3\cdot512\cdot3590\cdot64^{3072}\right)<2^{27000}.
$$
Since $A^3<2B^{3/4}$, this implies $B^{1/4}<2^{27001}$,
so $\log B<75000$. Equation (1) gives $\log\log x<20$.

## 4. The finite dyadic check

Run [the integer verifier](rows.py) with Python 3.10 or later.
The verifier checks a superset of $1010\cdot3=3030$ pairs given by
$15\le n\le1024$ and $s\in\{3n-1,3n,3n+1\}$. This includes the two
unused endpoint pairs $(15,44)$ and $(1024,3073)$. It uses no candidate grids.

For a fixed numerator $B_{\sigma,r}$ let
$$
       S_j=4^{j+2}[z^j]\frac{B_{\sigma,r}}{\sqrt{1+z}} .
$$
These are integers by the smallest numerator exponent $-2$
and the coefficients $(-1)^j\binom{2j}j/4^j$ of the inverse
square root. For $j<-2$ put $S_j=0$. The coefficient
$4^{j+2} C_{\sigma,r,j}$ is the dot product of the vector $c$
with
$$
         \big(S_j,\ (16^a S_{j-a}+S_{j+a})_{a=1}^4\big).
$$
Use the four rows at their respective $K_{\sigma,r}$. The
verifier eliminates one coordinate for each independent row,
and checks the four dot products and the size bound explicitly.

Normalize the dyadic valuation by $v_2(2)=1$. All $z,V$ are
dyadic units, $H_-$ is dyadically integral, and $v_2(z-1)\ge5/2$
by [the odd-root calculation](../double-series/README.md#4-nonvanishing-even-when-1s-is-small-at-2).
Set $c'=\min(2b,24)$. For $0\le i<c'$ let
$$
            a_i=D_0 C_{-,3,j_*-i}.
$$
These integers are $4^i$ times the corresponding dot products.
All earlier terms in this truncation, and all terms in the other
three, have valuation at least $2c'$ after scaling by $D_0$,
since their indices are at most $j_*-c'$. The algebraic term in
(2) has this lower bound too.

For at least one vector at one allowed $b$ in each case the
verifier confirms
$$
  v_2\!\left(\sum_i a_i\right)<2c',\qquad
  v_2\!\left(\sum_i a_i\right)\le2+\min_i v_2(a_i).
$$
Consequently $\sum_i a_i z^{-i}$ has the same valuation as
$\sum_i a_i$, by $v_2(z-1)\ge5/2$. These are precisely the last
terms of the first truncation up to a common dyadic unit in (2).
They cannot cancel against the remaining terms, proving $F\ne0$.
