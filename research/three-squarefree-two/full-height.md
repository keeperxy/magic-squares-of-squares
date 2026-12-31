# A polynomial height bound with a partial and a full power

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

In a primitive magic square of nine distinct positive squares let
$x=c$ or $d$ be a large [coefficient corner root](../progression-extension/).
Write
$$
            x=M P B,\qquad P=p^k,\quad B=q^\ell,\quad A=p^g,
            \qquad (M,pq)=1,\quad 0<g<k,
$$
for distinct primes $p,q$. Suppose $p$ is shared with one of
the other three corner roots to exponent $g$, and $q$ is
shared in full. There are **no** restrictions on $M$ or its
sharing, and the two powers may occur on the same line.

**Theorem.** In all these cases
$$
                         \boxed{x<2^{43}M^{24}.}                 \tag{1}
$$
In particular, fixing the cofactor bounds the entire grid
effectively, even when both primes and all exponents can vary.

For $M=1$ the [full-power exclusion](../progression-extension/no-whole-power.md)
is stronger. To let $M$ vary, we express two coordinate
divisibilities by Laurent polynomials. This gives direct control
of the denominators even at primes dividing other progression gcds.

## 1. Two orientations and a rational function

Use the [oriented elements](full-short.md)
$w_i=(\pm z_i+\sqrt2\,y_i)/x$, of norm $-1$, with indices $1,2$
on the sides and $3$ on the diagonal. Let $b$ be the line with
the full power $B$. Denote the two remaining lines by $i,j$,
with $j=3$ if $b$ is a side.

If the signs of the orders on $i,j$ can be aligned simultaneously
at $p,q$, the [aligned case](full-short.md#1-application-to-one-strictly-partial-and-one-full-prime)
gives $x<72M^7$. Otherwise make both orders positive over $p$ at
one chosen place. Their orders are opposite over $q$. Also choose
$w_b$ of positive order at the chosen place over $p$. Set
$$
        S=w_iw_j,\qquad V=w_i/w_j,\qquad T=w_b^2,\qquad K=S/T .
$$
At the chosen place the orders are
$$
 \begin{array}{c|rrrr}
                   &S& |v_p(V)| & T & K\\ \hline
 \text{same line}  &2k&0&2(k-g)&2g\\
 \text{different lines}&2k-g&g&2k&-g
 \end{array}
$$
by the [corner calculation](../progression-extension/three-whole.md#1-orienting-the-three-lines)
after dividing out each local gcd. Above $q$, only $V$ has
nonzero orders, of magnitude $2\ell$.

For an element $Z$ of norm one put $C_Z=(Z+Z^{-1})/2$ and
$D_Z=(Z-Z^{-1})/(2\sqrt2)$. These are its two rational
coordinates. For $Z=S,V,T$ both denominators are odd, since
the $w_i$ and their inverses are integral above two. We have
$1\le C_Z<5$ and $|D_Z|<4$ since $w_i^{\pm1}<\sqrt2+\sqrt3$
and likewise for all lines. The corner relation gives
$$
 \begin{array}{ll}
   C_T-3=-4D_S D_V & (b\text{ a side}),\\
   C_T+3=2C_SC_V   & (b\text{ the diagonal}).
 \end{array}
$$
Define a nonzero rational number $H$ by the applicable row.
$$
 \begin{aligned}
 H_{\rm side}&=\frac{C_K^2-9}{D_S}
      =2D_S(2C_T^2-1)-4C_SC_TD_T-4D_V(C_T+3),\\
 H_{\rm diag}&=\frac{C_K^2+8}{C_S}
      =C_S(2C_T^2-1)-4D_SC_TD_T-2C_V(C_T-3).
 \end{aligned}                                                    \tag{2}
$$
Expand $C_K=C_SC_T-2D_SD_T$ and use $C_Z^2-2D_Z^2=1$.
Nonzero orders at $p$ ensure $D_S\ne0$ and $C_K\ne3$.
These are the coordinate cancellations behind the
[two sides](../full-side-pair/) and
[mixed lines](../full-mixed/).

The polynomial expressions give $|H|<1024$ and show that
$M^6 B^2H$ is integral away from $p$. Indeed a prime of $M$
with multiplicity $d$ costs at most $2d$ for each of the three
factors, and the only cost at $q$ comes from $V$ to degree one.
By the fractions in (2) the order at $p$ is exactly
$v_p(S)-2|v_p(K)|$. Taking absolute values yields
$$
              P^2 < 1024 M^6 B^2
                    \begin{cases}
                         A^4&\text{same line},\\
                         A^3&\text{different lines}.
                    \end{cases}                                 \tag{3}
$$
This remains valid for a negative order by clearing its denominator.

## 2. Three placements

When the two lines differ, apply the corner relation instead to
the two primitive lines at $p$. Orient them to agree there.
At $q$ one of the two has order zero and the other has absolute
order $\ell$, so their quotient has denominator dividing $M^2B$.
The sum or difference of the quotient and its inverse has order
$2g$ at $p$, since the corresponding product term has order
$-2k$ and the other side has order $-2(k-g)$. The
[coordinate estimate](full-short.md#3-the-other-two-lines)
therefore gives
$$
                  A^2<3M^2 B,\qquad
                  A^4<3M^2 B\quad\text{if }p\text{ is on a side}.
                                                                    \tag{4}
$$
On a **common side** the same argument uses $V$ of denominator
dividing $M^2 B^2$ and gives $A^4<3M^2 B^2$.

The [tenth-power bound](../progression-extension/four-whole.md#1-a-power-on-a-side)
for a full side gives $B^5<\sqrt{12}\,x$, hence $B^4<4MP$.
For a [full diagonal](../side-diagonal/full-diagonal.md#1-a-fourth-power-from-the-other-two-midpoints)
we have $B^6<8x^2$, hence $B^2<3MP$. Both proofs concern
one prime power at a time.

* If $b$ is a side, either (4) or the common-side bound gives
  $P^2<2^{14}M^9 B^4<2^{16}M^{10}P$ by (3).
* If $b$ is the diagonal with $p$ on a side, then
  $P^2<1024M^6(3M^2B)^{3/4}B^2<2^{14} M^9 P^{11/8}$,
  so $P<2^{23}M^{15}$.

In both cases $B^2<4MP$ and (1) follows.

## 3. Both powers on the diagonal

We retain the dependence on $M$ in the
[extra midpoint argument](../full-double-support/README.md#3-a-diagonal-and-two-choices-of-sign).
Write $Z_i,Z_j$ for the signed endpoints in $w_i,w_j$ and
$2r_a^2=z_a^2+z_b^2$ for $a=i,j$. Set
$$
 U=2y_i y_j,\quad I=Z_i Z_j,\quad W=\pm2r_i r_j,\quad
 X=U+I=x^2 C_S,\quad Y=U-I .
$$
Direct multiplication gives
$$
 XY=x^2(2x^2+z_b^2),\qquad W^2-U^2=2(z_b^4-x^4),\qquad
 W^2-I^2=z_b^2(x^2+2z_b^2).
$$
At $q$ we have $B^2\mid X$ as $S$ is a unit. Thus $q\nmid Y$
since $2U$ is a unit there, and $B^4\mid X$ by $XY$. At $p$
the order of $S$ gives $p\nmid X$ and $v_p(Y)=2k+2g$.

Choose the sign of $W$ so $W\equiv U\bmod B^4$ and write
$W\equiv\epsilon U\bmod A^4$, $\epsilon=\pm1$. Both choices
are justified by $W^2-U^2$ and the fact that $U$ is a unit at
both primes. Put $L=W-U$ if $\epsilon=1$, $L=W+I$ otherwise.
Then
$$
                A^4B^4\mid L,\qquad 0<|L|<4x^2,\qquad
                              A^2B<2MP .                         \tag{5}
$$
For the second sign use $W+I=(W-U)+X=(W+U)-Y$.
Nonvanishing follows from the two identities with $W$ and
$0<z_b<x$. The size follows from
$|U|,|W|<2x^2,\ |I|<x^2$ by the arithmetic-geometric mean.

The key quantity is now
$$
             h=(K^2+34+K^{-2})L/X=4HL/x^2 .
$$
By (2), (5) and $v_p(H)=2k-4g$,
$$
                    M^8h\in\mathbf Z,\qquad |h|<2^{14}.
$$
To track its residue take $a=\min(4g,2(k-g))$. Then
$W+\epsilon U\equiv\epsilon X\bmod p^a$ and
$L\equiv W-\epsilon U\bmod p^{4g+a}$, since
$Y=2U-X$ has order $2k+2g$. Therefore
$$
                 2h\equiv\epsilon(K^2+34+K^{-2})
                              (2z_b^2/X)^2\pmod{p^a}.
$$
Here the parenthesis involving $K$ has order $-4g$, and
$x^4$ costs no error since $4k\ge4g+a$. But
$$
           \frac{2z_b^2}{X}
             = K\,\frac{(1-T)^2}{1+S^2},\qquad
              1+34K^2+K^4\equiv1\bmod p^a .
$$
Since $v_p(T)=2(k-g)$, the fraction multiplying $K$ is also one
modulo $p^a$. Thus $p^a$ divides the **odd** integer
$M^8(2h-\epsilon)$, giving
$$
                  \min(A^4,(P/A)^2)<2^{16}M^8.                  \tag{6}
$$

If $P/A<2^8 M^4$, (5) gives $AB<2^9M^5$, proving (1).
Otherwise $A^4<2^{16}M^8$ and (3) gives
$P^2<2^{26}M^{14} B^2<2^{28}M^{15}P$.
Hence $P<2^{28}M^{15}$ and $B<2^{15}M^8$. This proves (1)
in the final case.
