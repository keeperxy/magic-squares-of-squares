# Effective finiteness for a single partial diagonal

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
Use the notation and hypotheses of the
[diagonal theorem](README.md). In particular
$$
 x=p^kq^\ell,\qquad G=p^g>1,\qquad n=k/g>15 .
$$
Here $x$ is either of the two largest coefficient corner roots
and the only incident progression with a nontrivial gcd is the
diagonal, with gcd $G$. The lower bound on $n$ comes from the
[finite certificate](README.md#4-the-finite-certificates).

**Theorem.** In this case, with natural logarithms,
$$
                    \boxed{\log\log x<3000000.}
$$
In fact $G<2^{480}$ when $n\ge1024$. No bound on $p,q,k,\ell$
is assumed. This proves effective finiteness and leaves the
existence of individual solutions open.

The obstacle to a direct use of the [one-side approximation](../single-side/)
is a square root of $-1$ in the leading term at $p$. We use just
one of the two extra midpoints in the diagonal theorem. A linear
combination with its conjugate removes the unwanted term. A
power of $X$ makes the orders of the two errors positive at
**different** places. Four truncations of one series then
control both places at once.

## 1. Cancelling the term of order zero

Use $X,W,V,L,Y_i,Y_i'$ of [§§1–2](README.md#1-two-ratios-supported-at-one-prime).
Put $z=X^2$, $C=1+z$, $Y=Y_i$, $Y'=Y_i'$. Conjugation
in $K=\mathbf Q(\sqrt2)$ is denoted by a bar. For a rational
function $a(z)$ write $a^*=a(1/z)$. Divide orders at the chosen
place over $p$ by $2g$, so that
$$
              \operatorname{ord} z=1,\qquad
              \operatorname{ord} V=n .
$$
In this note $O_{\ge b}$ denotes an element of order at least
$b$ on that scale. The square root $s=\sqrt C$ is the local
series with constant term one.

For convenience the identities for $Y,Y'$ are
$$
 \begin{aligned}
 A&=1-z+V^2,\qquad B=1+(1-1/z)V^2,\qquad L^2=9V^2-AB,\\
 Y^2&=C B^2+V^2(1+1/z)(3V-L)^2-4VB(3V-L),\\
 Y'&=(3V+L)Y/B,\qquad
 \bar Y=Y'/V^3,\qquad\bar Y'=Y/V^3 .
 \end{aligned}                                                   \tag{1}
$$
The sign of $Y$ is chosen as before, with reduction one.
With
$$
 \begin{aligned}
 a&=2/C,&
 b&=(3z^3-13z^2-11z-3)/(2z C^2),\\
 c&=-2(z-1)^2(2z+1)/(z C^3),&
 d_1&=(5z+1)/C,\qquad d_2=(z-1)^3/(2z C^2),
 \end{aligned}
$$
one obtains
$$
 \begin{aligned}
  Y/s&=1+aLV+bV^2+cLV^3+O_{\ge4n-2},\\
  Y'/s&=L+d_1 V+d_2 LV^2+O_{\ge3n-1}.
 \end{aligned}                                                   \tag{2}
$$
For verification, square the first row and use
$L^2=z-1+O_{\ge2n-1}$. In $Y^2/C$ the coefficients of
$LV,V^2,LV^3$ are
$$
 4/C,\quad \frac{2C(1-1/z)+(1+1/z)(z-1)-12}{C},\quad
                   \frac{4(1-1/z)-6(1+1/z)}{C}.
$$
They equal $2a,2b+(z-1)a^2,2c+2ab$, respectively. All remaining
terms have order at least $4n-2$. The sum of the two square
roots is a unit. The second row follows on multiplying by
$(3V+L)/B$, using $d_1=3+(z-1)a$ and $d_2=b+3a-1+1/z$.

Define
$$
 D=V^{-3}(Y-aVY'),\qquad R=\frac{5z+1}{zC},\qquad
 \gamma=1-aa^*=\frac{(z-1)^2}{C^2},\qquad f=b-a d_1 .
$$
Since $c-a d_2=-R\gamma$ and $\bar D=Y'-a^*Y/V$, we have
$$
 \begin{aligned}
 D/s&=V^{-3}+ f V^{-1}-R\gamma L+O_{\ge n-2},\\
 \bar D/s&=-a^* V^{-1}+\gamma L+O_{\ge n}.
 \end{aligned}                                                   \tag{3}
$$
The combination $D+R\bar D$ cancels the two terms containing
$L$. Put
$$
             H=\frac{2C^2}{z}(D+R\bar D).
$$
It is integral away from $p$. Indeed the prefactor is invariant
under conjugation and clears every denominator in $a,R,Ra^*$
except monomials in $z$. Both $Y,Y'$ are integral there.

For signs $-,+$ put $H_-=H,\ H_+=\bar H$. Substituting (3)
gives
$$
 \begin{aligned}
 H_-&=s^{-1}(B_{-,3} V^{-3}+B_{-,1} V^{-1})+O_{\ge n-3},\\
 H_+&=s^{-1}(B_{+,3} V^{-3}+B_{+,1} V^{-1})+O_{\ge-1},
 \end{aligned}                                                   \tag{4}
$$
where
$$
 \begin{array}{ll}
 B_{-,3}=2C^3/z,&
 B_{-,1}=C(3z^3-53z^2-19z-3)/z^2,\\
 B_{+,3}=2C^2(z+5),&
 B_{+,1}=(3z^4-22z^3-188z^2-82z-15)/z .
 \end{array}
$$
Indeed the four multipliers before multiplication by $2C^3/z$
are $1,f-Ra^*,R^*,R^*f-a^*$. The remaining term in the
conjugate involves $\gamma(1-RR^*)L$, which is integral at the
chosen place before the prefactor, as $R^*=z(z+5)/C$.

## 2. A common truncation rule

Let $m\in\frac12\mathbf Z$, $0<m\le n/2$. All powers $z^m$
denote $X^{2m}$. The errors of $z^{-m}H_-$ and its conjugate
$z^m H_+$ in (4) now have orders at least $n-3-m,m-1$.
Choose a reciprocal polynomial $P$ of degree $2d$ and put
$$
       P_*=z^{-d}P(z),\qquad P(z)/s=\sum_{j\ge0}b_j z^j .
$$
For $\sigma=-1,+1$ and $r=3,1$ set
$$
 t_{\sigma,r}=rn-\sigma m,\qquad
                  Q_{\sigma,r}=z^{-d}B_{\sigma,r}P(z)/s .
$$
The $Q$ are Laurent series. We choose finite truncations
$T_{\sigma,r}$ and a positive integer $D_0$ so that $D_0P$
and all $D_0T$ have integral coefficients. For a target $l>0$
require
$$
 \begin{aligned}
 d+l&\le\min(n-3-m,m-1),\\
 \max\deg_z T_{\sigma,r}&\le t_{\sigma,r}-l,\\
 \min\deg_z(Q_{\sigma,r}-T_{\sigma,r})&\ge t_{\sigma,r}+l .
 \end{aligned}                                                   \tag{5}
$$
These degree tests mean that every exponent with nonzero
coefficient meets the indicated bound. The error coefficients
after multiplication by $D_0$ are integral at the odd prime $p$
because $1/s$ has only dyadic denominators.

Write $J_\sigma=z^{\sigma m}\sum_{r=3,1}V^{-r}T_{\sigma,r}$.
The auxiliary element is
$$
          F=D_0\big(P_* z^{-m}H_--J_- -\bar J_+\big) .
$$
By (4)–(5) the first difference $D_0(P_* z^{-m}H_- -J_-)$
has order at least $l$. Each monomial in $D_0\bar J_+$ also
has order at least $l$ by the maximum degree in (5).
The argument for $\bar F$ interchanges the signs, using
$\bar P_*=P_*$. Thus $F$ has ordinary orders at least $2gl$
at **both** places over $p$, and is integral everywhere else.
It follows that
$$
             F\ne0\quad\Longrightarrow\quad
              G^{2l}\le\sqrt{|N_{K/\mathbf Q}F|}.                 \tag{6}
$$

## 3. Moderate ratios

Suppose $15<n<1024$. Take $P=1,d=0,l=1/8$. Choose
$m\in[n/2-1,n/2]$ with either integral or half-integral
fractional part so that all four $t_{\sigma,r}$ have distance
at least $1/8$ from an integer. In fact, if $n$ and $3n$ are
both at least $1/8$ from the integers, use an integer $m$.
If $\|n\|<1/8$ then $\|3n\|<3/8$, with $\|\cdot\|$ denoting
distance to the integers. If $\|3n\|<1/8$, then $\|n\|\le3/8$,
since for $3/8<\|n\|\le1/2$ one has $\|3n\|>1/8$. Thus in
either remaining case shifting by $1/2$ works.

Truncate each $Q_{\sigma,r}$ through power $\lfloor
t_{\sigma,r}\rfloor$. This gives (5), and we can take
$D_0=2^{2\lceil4n\rceil}$ since $B_{\sigma,r}$ starts no lower
than $-2$ and $t_{\sigma,r}\le 7n/2$. Indeed the coefficient
of $z^j$ in $1/s$ has denominator dividing $4^j$.

To see that $F\ne0$ use $v_2(2)=1$. In $F/D_0$, the
untruncated algebraic term $z^{-m}H_-$ is integral at two.
All $X,V$ powers are units. In $T_{-,3}$, which truncates
$2(1+z)^{5/2}/z$, the last coefficient at index
$k_0=\lfloor 3n+m\rfloor$ has valuation
$$
             v_2\left(2\binom{5/2}{k_0+1}\right)
                  =-k_0-v_2((k_0+1)!).
$$
These valuations strictly decrease with the index. The other
three truncations use only terms of $1/s$ of index at most
$\max(3n-m,n+m)+2<k_0$. At index $j$ that valuation is
$-j-v_2(j!)$, and the Laurent multipliers are integral.
The last coefficient of $T_{-,3}$ therefore has uniquely
smallest valuation.

## 4. Four gaps for all larger ratios

Now suppose $n\ge1024$. Take
$$
 \begin{aligned}
 m&=\lfloor n/2\rfloor,& l&=n/22,&
 J&=\lceil l\rceil+4,\\
 h&=3\lceil\log_2(5n)\rceil+6,& d&=8J+h,&
 k_{\sigma,r}&=d+\lfloor t_{\sigma,r}\rfloor-J .
 \end{aligned}
$$
Write $k_0=k_{-,3}$, the largest of these four indices. We have
$$
 d\le 4n/11+46+3\lceil\log_2(5n)\rceil,\qquad
              d+l+3\le n/2,\qquad d\le0.45n .                   \tag{7}
$$
For the last two bounds one may replace the ceiling by
$\log_2(5n)+1$ and check at 1024, since the linear margins
increase faster than the logarithm. In particular the first
line of (5) holds.

Choose as the zero set $\mathcal B$ the following five blocks:
$$
        [k_{\sigma,r}+1,k_{\sigma,r}+2J]\quad
        (\sigma=\pm1,\ r=3,1),\qquad [k_0-h,k_0-1].
$$
Successive $t_{\sigma,r}$ in size differ by at least $n-2$.
Thus the blocks are positive and disjoint, with total length
$d$ and largest index below $5n$. In particular $k_0<4n$.

Apply the [Newton lemma](../side-diagonal/newton.md) with
parameter $3n$ and the following minor extension to five
blocks. In its denominator proof the sum of fractional parts
is now below five. The deficit is at most ten. Thus take
$$
 \mathcal D=\prod_{j=1}^{10}\operatorname{lcm}
      (1,\ldots,\lfloor4d/(2j-1)\rfloor)\le2^{18d}
$$
since $8\sum_{j=1}^{10}(2j-1)^{-1}<18$. The induction, size
estimate and 2-adic formula there do not depend on the number
of blocks. This gives a reciprocal $P$ of degree $2d$ with
$\mathcal D P$ integral, $b_j=0$ for $j\in\mathcal B$, and
$$
                    \|P\|_1\le(4d+1)2^{5d}\exp(3n).
$$
Use
$$
 D_0=2^{2k_0}\mathcal D,\qquad
 T_{\sigma,r}=z^{-d}B_{\sigma,r}\sum_{j=0}^{k_{\sigma,r}} b_jz^j .
$$
The multiplier $B_{\sigma,r}$ uses powers from $-2$ to $3$.
Thus the highest retained exponent is at most
$\lfloor t_{\sigma,r}\rfloor-J+3$ and the lowest omitted
nonzero exponent is at least $\lfloor t_{\sigma,r}\rfloor+J-1$.
This proves (5).

The fifth block makes $F$ nonzero. For $j\notin\mathcal B$
the [coefficient formula](../side-diagonal/newton.md) gives
$$
        v_2(b_j)=d-j-v_2(j!)+\sum_{\alpha\in\mathcal B}
                                             v_2(\alpha-j).
$$
A block of length $u$ contributes at least $v_2(u!)$ in the
sum, with equality at $j=k_0$ for both adjacent blocks.
For each of the three remaining blocks the excess there is at
most $\lceil\log_2(5n)\rceil$, by counting multiples of each
power of two. Since the sum of the five factorial valuations
is at most $v_2(d!)$, we get
$$
 \begin{aligned}
 v_2(1/b_{k_0})&\ge k_0-d-h+6>4,\\
 v_2(b_j/b_{k_0})&\ge k_0-j-h+6>4\qquad (j<k_0,\ b_j\ne0).
 \end{aligned}
$$
Indeed the last block forces $k_0-j\ge h+1$. The coefficients
of $P$ are integral at two. Moreover $v_2(1+X^2)=1$ since
$X$ has norm one and odd denominator. Its rational coordinate
is odd and its irrational coordinate even by reduction modulo
eight, so $X^2\equiv1\bmod4$. Thus $v_2(B_{-,3})=4$.
In $F/(D_0b_{k_0})$ the term involving this isolated coefficient
has valuation exactly four. Every other term has strictly
greater valuation, as $z,V$ are units at two and $H_-$ is
integral there. This proves nonvanishing.

## 5. Real sizes

Both real embeddings satisfy
$$
       |X|,|X|^{-1}<8,\qquad |V|,|V|^{-1}<6,\qquad
                       |H_-|,|H_+|<2^{36}.
$$
For the last inequality use [the real column bounds](README.md#3-reflection-size-and-order)
to get $|Y|,|Y'|<2200$ at either embedding. Then $|a|\le2$,
$|R|<68$, $2C^2/z<132$ by $X+X^{-1}<8$, and $|D|<2^{20}$
by its formula. The product bound follows.

The four Laurent multipliers each have coefficient sum at most
512. The absolute coefficients of $1/s$ are at most one, so
the sum for each $T$ is at most $512(4n+3)\|P\|_1$, in either
construction. After the shift by $z^{\sigma m}$ all powers of
$z$ in these terms have absolute exponent at most $3n+3$.
Indeed the lowest is at least $-d-m-2$ and the highest at
most $rn$, by (5). It follows at both embeddings that
$$
 |F|\le D_0\|P\|_1\left(
          2^{36}64^{d+m}+4\cdot6^3\cdot512(4n+3)64^{3n+3}
                         \right).                               \tag{8}
$$

* For $15<n<1024$ this is below $2^{32n}$ by §3,
  so (6) gives $G<2^{128n}$.
* For $n\ge1024$, by (7) we have $D_0<2^{17n}$ and
  $\|P\|_1<2^{7n}$. The parenthesis in (8) is below $2^{19n}$.
  Hence $G^{n/11}<2^{43n}$ by (6), giving $G<2^{473}$.

## 6. Bounding the whole grid

By the [diagonal factorization](../partial-diagonal/),
$q^\ell<29p^{2k}/G$, so $x<29G^{3n}$. This already gives
$\log\log x<20$ for $15<n<1024$ by §5.

For $n\ge1024$ we use the same rational projection as for
[one partial side](../single-side/height.md), with a sign
change. Write
$$
       1/X=(u+v\sqrt2)/G,\qquad X/V^2=A_0+B_0\sqrt2,\qquad
                       U=C_0\sqrt2 .
$$
Here $u,v$ are integers with $|v|<u<4G$, $v\ne0$, and
$A_0,B_0,C_0\in\mathbf Z[1/p]$. The equation
$$
 U^2=6+X^2+X^{-2}+(X^2-1)V^{-2}+(X^{-2}-1)V^2
$$
gives $U^2=4+4u^2/G^2-8v B_0/G$. Since $A_0^2=1+2B_0^2$,
$$
      (G A_0 C_0/2)^2=(2B_0^2+1)\big((G^2+u^2)/2-Gv B_0\big).
$$
The cubic has integral coefficients since $G,u$ are odd,
and three simple roots since the linear factor is nonconstant
with a real root. The square root on the left is integral away
from $p$ since its square is. Write $\mathsf h$ for the absolute
logarithmic height. Then
$\mathsf h(B_0)\ge(4k-g)\log p$ by the orders of $X/V^2$.
This is greater than $\log x$ since $x<29p^{3k}/G$ and
$p^k>29$.

Apply [Bérczes, Evertse and Győry, Theorem 2.2, equation (2.6)](https://arxiv.org/pdf/1301.7168#page=4)
with $S=\{\infty,p\}$ over the rationals, exactly as in the
[single-side height estimate](../single-side/height.md).
The joint height of 1 and the coefficients is at most
$\log(17G^2)$. With $p\le G<2^{480}$ this gives
$$
 \log\log x < \log\mathsf h(B_0)
 \le 34344\log24+540\log p+4050\log(17G^2)<3000000 .
$$
The other corner roots are below $\sqrt2 x$ and all other
squares are means of corner squares. This completes the proof.
