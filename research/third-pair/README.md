# Two different side gcds at one third of their orders

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the four coefficient corners of a primitive magic square of nine
distinct positive integer squares. Write their roots in increasing
order as $a<b<c<d$. Take $x=c$ or $d$, write $z_1,z_2$ for the
two neighboring corner roots, $z_3$ for the opposite one, and
$y_i$ for the midpoint roots from $x$. Thus
$$
 x^2+z_i^2=2y_i^2,\qquad z_1^2+z_2^2=x^2+z_3^2,\qquad
 G_i=\gcd(x,z_i,y_i).
$$

**Theorem.** For powers $A,B$ of two distinct primes with
$A,B>1$ it is impossible to have
$$
               x=(AB)^3,\qquad G_1=A,\quad G_2=B.
$$
The proof needs none of the two remaining midpoints between $z_3$
and its neighbors. It uses the primitive corner facts in
[the signed norm argument](../progression-extension/README.md#2-a-signed-norm-at-a-corner).
There is no height or prime bound.

[Christian (keeperxy)](https://github.com/keeperxy) supplied the
two sign contradictions, the reduction using $w_2/w_1$ and
$w_1w_2$, and the unit restriction for exponent three in our
2026-12-31 correspondence. He also obtained the genus-four rank
bound with a different set of local witnesses. Here we give the
paired-point argument over the residue field at three, with the
[full calculation](rational-pair.md) and an
[exact PARI/GP certificate](verify.gp). Run it from the repository
root.

~~~sh
gp -fq -s 160M research/third-pair/verify.gp
~~~

For exponents five and seven the same signs give the paired
curves of §3 using the [additional unit argument](units.md).
For exponent five [the genus-eight proof](../fifth-pair/)
determines all rational points. For exponent seven the
[rational directions](../seventh-directions/) and
[local images](../seventh-pair/) concern the curve itself.
The
[uniform separation theorem](../paired-pade/separation.md)
excludes equal shares in the grid without requiring a separate
rational-point calculation for each exponent. For the curves
themselves, [Runge's method with the other two midpoints](../pair-runge/)
gives an explicit height bound for arbitrary exponents and up to
seven distinct denominator primes.

## 1. Signs at the two primes

Write $x=M^n$, $M=AB$, $A=p^a$, $B=q^b$, $P=A^n$, $Q=B^n$,
with $n=3,5,7$. Assume $G_1=A,G_2=B$. The corner facts give
$G_3=1$, odd roots, $p,q\equiv\pm1\bmod8$, $M\ge119$,
$z_3<x$ and $z_i<\sqrt2 x$. Put
$$
 Z_i=\pm z_i,\qquad w_i=(Z_i+\sqrt2 y_i)/x,\qquad
 \lambda=1+\sqrt2 .
$$
Each $w_i$ is positive of norm $-1$ and flipping its sign choice
inverts it. Its orders at the two places over $p$ have magnitudes
$v_p(x/G_i)$ and opposite signs, and likewise at $q$. It is a
unit elsewhere. Orient all three to have positive orders at a
fixed place over $p$.

Consider the pair of lines 2 and 3. Write
$$
 x^2 w_2/w_3=U_0+\sqrt2 V_0,\qquad
 U_0=2y_2y_3-Z_2Z_3,\qquad V_0=Z_2y_3-Z_3y_2.
$$
Then $P^2B$ divides both coefficients. At $p$ the orders of $w_2$
and $w_3$ agree, and $B$ divides both coordinates of line 2.
If the signs of their orders also agree at $q$, the common divisor
can be increased to $P^2Q^2/B$ by taking the difference of the
two orders there. Let $D$ denote the applicable divisor, and
put $U=U_0/D$, $V=V_0/D$, $T=x^2/D$. We have
$$
                   U^2-2V^2=T^2,\qquad T<U<4T.
$$
Indeed $w_2/w_3\ne1$ by distinctness. Also
$2y_2 y_3+z_2z_3<(\sqrt6+\sqrt2)x^2$.

The identity
$$
             2(Z_2y_3+Z_3y_2)V_0=x^2(x^2-z_1^2)
$$
shows $A^2\mid V$. The parenthesis is a $p$-unit since the signed
ratios on lines 2 and 3 agree modulo $p$. Hence $A^4$ divides
one of $(U\pm T)/2$, since $p\nmid T$, and
$$
             A^4<5T/2\le5Q^2/(2B).
$$
In the case of agreement at $q$ we have $T=B$. The symmetric
inequality $B^4<5P^2/(2A)$ always holds by aligning lines 1 and
3 at $q$ for that argument. Together with $A^4<5B/2$ this gives
$A^{17-2n}<(5/2)^5$, impossible since $A\ge7$ and $17-2n\ge3$.
So lines 2 and 3 have opposite signs at $q$.

Interchanging the primes and the two neighbors proves that lines
1 and 3 cannot agree at both primes either. With the chosen
orientation at $p$ we can therefore take the place over $q$
such that the two rows of orders are
$$
            a(n-1,n,n),\qquad b(n,n-1,-n).                    \tag{1}
$$

## 2. The unit for exponent three

Put
$$
     t=w_2/w_1=(u+v\sqrt2)/M,\qquad
     W=w_1w_2=(U+V\sqrt2)/M^{2n-1}.
$$
Here $U,V$ are new coordinates. By (1) both numerators are
integral with coprime coordinates. Each has valuation zero at one
of the two places above each prime of $M$, and their norms are
$M^2$ and $M^{4n-2}$. We have $u>M$ since $t>0$, $t\ne1$.
In particular $u$ is odd and coprime to $M$.

The orders of $t^n$ agree with those of $w_3$. The positive
unit $w_3/t^n$ has norm $-1$, so we can write
$$
                      w_3=\lambda^m t^n
$$
with $m$ odd. Invert all three $w_i$ simultaneously if necessary
to have $m>0$. Since $\lambda^{-1}<w_3<\lambda$, then $t<1$.
In addition
$$
                 uU=2M^{2n}+Z_3^2.                             \tag{2}
$$
This follows by multiplying the real coefficients of $w_2/w_1$
and $w_1w_2$. Their product is
$1+(z_1^2+z_2^2)/x^2=2+z_3^2/x^2$.

Now take $n=3$. Each $w_i$ lies between
$(\sqrt2+\sqrt3)^{-1}$ and $\sqrt2+\sqrt3$. Hence
$\lambda^m<\lambda(\sqrt2+\sqrt3)^6<\lambda^9$, giving
$m=1,3,5,7$. Write $\lambda^m=a_m+b_m\sqrt2$. Reducing
$Z_3=\operatorname{Re}(\lambda^m(u+v\sqrt2)^3)$ modulo $u$
gives $4b_m v^3$ there. Here $\operatorname{Re}$ means the
rational coefficient. Since $M^2\equiv-2v^2\bmod u$, (2) and
$\gcd(u,2v)=1$ give
$$
                             u\mid b_m^2-1.
$$
For $m=3,5,7$ the odd parts of $b_m^2-1$ are $3,105,1785$.
The first two are too small. For $m=7$, $t<\lambda^{-2}$ and
$u/M=(t+t^{-1})/2>3$. A divisor of $1785=3\cdot5\cdot7\cdot17$
above $357$ contains both 7 and 17. Thus $M$ is prime to both
and $M\ge23\cdot31$, contradicting $u>3M$. This leaves $m=1$.

## 3. Two points on one curve

This part applies to every odd $n$ with (1) and $m=1$.
For two indeterminates $u,v$ define
$$
\begin{aligned}
 Z_n(u,v)&=\operatorname{Re}\big(\lambda(u+v\sqrt2)^n\big),\\
 H_n(u,v)&=\big(2(u^2-2v^2)^n+Z_n(u,v)^2\big)/u .
\end{aligned}
$$
The numerator vanishes at $u=0$, so $H_n$ is integral and
homogeneous of degree $2n-1$. At the actual $u,v$ in §2,
$Z_n=Z_3$ and $H_n=U$ by (2).

Both primitive numerators in §2 are squares in
$\mathbb Z[\sqrt2]$. Indeed all prime ideal orders are even,
the ring is norm Euclidean, and both real embeddings are positive,
so the remaining unit is an even power of $\lambda$. Write
$$
              u+v\sqrt2=(r+s\sqrt2)^2,\qquad
              U+V\sqrt2=(h+k\sqrt2)^2.
$$
Then $u=r^2+2s^2$, $v=2rs\ne0$ and $D=r^2-2s^2=\pm M$.
Since $W/t=w_1^2$, we have
$$
              \frac{h+k\sqrt2}{M^{n-1}(r+s\sqrt2)}=\pm w_1.
$$
Taking norms fixes the otherwise ambiguous sign,
$h^2-2k^2=-D^{2n-1}$. Consequently
$$
           U+D^{2n-1}=4k^2,\qquad U-D^{2n-1}=2h^2.             \tag{3}
$$

Define
$$
 S_n(X)=\frac{H_n(X^2+2,2X)+(X^2-2)^{2n-1}}4.
$$
By homogeneity replacing $X$ by $2/X$ gives
$$
 \frac{H_n(X^2+2,2X)-(X^2-2)^{2n-1}}2
       =\frac{X^{4n-2}}{2^{2n-2}}S_n(2/X).
$$
Thus (3) gives two points on the **same** curve $Y^2=S_n(X)$,
$$
         (r/s,k/s^{2n-1}),\qquad (2s/r,2^{n-1}h/r^{2n-1}).
$$
For exponent three this polynomial is
$$
\begin{aligned}
 S_3(X)={}&X^{10}+6X^9+41X^8+208X^7+688X^6+1168X^5\\
           &+1336X^4+832X^3+368X^2+96X+16 .
\end{aligned}
$$
The [paired-point exclusion](rational-pair.md) proves that no
nonzero rational $X$ and $2/X$ both give square values. This
contradicts (3) and finishes the theorem.
