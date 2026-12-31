# Two unbalanced cases of a partial side and a partial diagonal

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the [three order patterns](README.md#1-the-three-patterns) at
$x=p^k q^\ell$, where the gcds on the two sides and the diagonal
in coefficient order are $A=p^g,1,B=q^h$. Both powers are
strictly partial. Write $n=k/g,\ m=\ell/h,\ \tau=2n-1,\ \nu=2m-1$.
All logarithms are natural except for explicit bases.

**Theorem.** There is no comparison hypothesis on $n,m$ in either
row. The bounds are simultaneous.
$$
 \begin{array}{c|c|c|c}
 \text{agreeing lines}&\text{range}&\text{bounds on the gcds}
                                &\text{upper bound on }\log\log x\\ \hline
 1,2&\tau\ge48 &B^2<A<2^{50}&135\\
 2,3&m\ge1024  &(41/100) A^4<B<2^{480}&434
 \end{array}
$$
For the first row seven roots suffice. For the second we add
the midpoint between corners 2 and 3. The estimates leave
individual solutions open.

In the first case the second prime disappears from the
denominators because the numerator $1+X^2$ has a zero there.
In the second case the ratio $X$ that carries the polynomial
degree is a unit at the other prime. Only a fixed third power
of the other gcd is lost, regardless of the truncation lengths.
For the final step we use [Christian's three-logarithm method](https://github.com/keeperxy/magic-squares-of-squares/blob/fd2f263aa1e1be6cb2e2a0e385a92179272fbb7c/research/asymmetric-sides/direct-height.md)
at just one of the two primes. Christian also independently
suggested this step for lines 1 and 2 with different coordinates.

## 1. The two sides agree

Use the orders
$$
             (-k+g,-k,-k),\qquad(\ell,\ell,-\ell+h)
$$
of $(w_1,w_2,w_3)$ at selected places above $p,q$ respectively,
where $w_i=(\pm z_i+\sqrt2\,y_i)/x$. We have
$B^2<A$ by [the short ratio](README.md#2-two-ratios-and-a-signed-norm).
Put
$$
       X=w_1/w_2,\qquad u=1/(w_1w_3),\qquad v=w_2/w_3.
$$
Their orders are $(g,\tau g,0)$ and $(0,-h,\nu h)$.
The conjugates are their reciprocals, and both embeddings
of all three elements are positive and below 16. The
[second quartic](toric.md#2-quartics-in-two-units) gives
$$
       (1+X^2)(u^2+v^2)=1+6Xuv+X^2u^2v^2 .                     \tag{1}
$$
In particular $1+X^2$ has order $2h$ over $q$, since
$\nu>1$. Take
$$
 W=\frac{(1+X^2-X^2u^2)v}{Xu}-3,\qquad \bar W=-W .
$$
This is the [same discriminant](../asymmetric-sides/unbounded.md#2-a-discriminant-with-a-second-order-error)
with a different support. At $q$ the fraction has order
$(\nu-1)h>0$, so $W$ is a unit. At $p$ the signed expansion
$$
       XuW=\delta\sqrt{1+X^2}+O_{\ge2\tau g},\qquad \delta=\pm1,
$$
follows by squaring as in that calculation. The error notation
denotes a lower bound on the ordinary order at the chosen place.

Take $d=\lfloor\tau/3\rfloor$ and the three pairs
$(j,a)=(d,0),(d,1),(d+1,0)$. Use the
[reciprocal rows](../asymmetric-sides/unbounded.md#1-three-reciprocal-approximants)
$P,q_0,D$ at $S=X^2$, and form
$$
 \begin{gathered}
 P_*=X^{-2j}P(S),\qquad H=X^{-2j-1}(1+S)q_0(S),\\
        F=D\big(P_*W-\delta(H/u-\bar H u)\big).
 \end{gathered}
$$
The determinant there gives at least one nonzero $F$ since
$S$ has nonzero order. Each $F$ is integral outside $p,q$ and
$\bar F=-F$. The three error estimates at $p$ in the cited
calculation use only the local expansion and give
$$
       \operatorname{ord}_{\mathfrak p}F\ \ge\
             g\min(\tau-1-2j,4j-1-\tau)\ \ge\ g(\tau/3-5).
$$
At $q$ both $DH$ and $D\bar H$ have order at least $2h$,
since $X$ is a unit. Thus $F$ is integral at both places over
$q$ despite the pole of $u$.

For clarity, $|X^{\pm1}|<6$, $|u^{\pm1}|,|v^{\pm1}|<8$ by
the [corner bounds](../diagonal-series/README.md#1-two-ratios-supported-at-one-prime), or directly by
$X+1/X<6$ and $w_3^{\pm1}<1+\sqrt2$.
Thus $|W|<2^{21}$. By the [polynomial bounds](../paired-pade/polynomials.md),
$D\le 2^{6j+2}$, $\|P\|_1\le60(j+1)88^j$ and
$\|q_0\|_1\le(2j+1)\|P\|_1$. The exponents of $X$ in $H$
are of absolute value at most $2j+1$, so at both real places
$$
 |F|\le 2^{6j+2}  6^{2j} 60(j+1)88^j
               (2^{21}+192(2j+1)) <2^{32j}\qquad(j\ge16).
$$
The norm of the nonzero row now gives
$$
       (\tau/3-5)\log_2 A<32(\tau/3+1),
$$
which proves $A<2^{50}$ for $\tau\ge48$.

## 2. The primitive side agrees with the diagonal

Here $(41/100)A^4<B$ by
[the sign argument](README.md#3-agreement-of-2-and-3).
Set $i=2,\ j=1,\ t=3$ and orient the elements with orders
$$
 \begin{array}{c|rrr|rr}
    &w_i&w_j&w_t&X=w_t/w_i&V=w_j/w_i\\ \hline
 p &-k&-k+g&-k&0&g\\
 q &-\ell&\ell&-\ell+h&h&2\ell .
 \end{array}
$$
In particular $X$ and its inverse are integral at $p$.
Use $z=X^2$, $C=1+z$ and denote the polynomials called $A,B$
in the [single-diagonal expansion](../diagonal-series/height.md#1-cancelling-the-term-of-order-zero)
by $A_0,B_0$. Its identities hold unchanged with
$$
 \begin{gathered}
 A_0=1-z+V^2,\quad B_0=1+(1-1/z)V^2,\quad
 U=w_i^2+w_j^2-w_t^2-3,\quad L=VU,\\
 e_i=\pm2\sqrt2\,r_i/x,\qquad 2r_i^2=z_i^2+z_t^2,\qquad
 Y=B_0 e_i/w_i,\qquad Y'=V A_0 e_i w_i .
 \end{gathered}
$$
At $q$ divide orders by $2h$. The orders of $z,V$ are
$1,m$, so [equations (1)–(5)](../diagonal-series/height.md)
there apply with ratio $m$ and with $Y$ reducing to one
after the choice of sign. At $p$ we instead use ordinary orders.
The conjugate expression for $U=-\bar U$ is integral there
because all three $w$ have negative order. Hence $L$ has order
at least $g$. Also $B_0$ is a unit, $Y$ is integral by the
order of $w_i$, and $Y'=(3V+L)Y/B_0$ has order at least $g$.
In fact $U\equiv3$ at this place, so $A_0=(3+U)/w_i^2$
has exact order $2k$. In particular $z\equiv1$ and $C\equiv2$.

In the notation of that expansion,
$$
 \begin{aligned}
 a&=2/C,\qquad R=(5z+1)/(zC),\\
 D&=V^{-3}(Y-aVY'),\qquad \bar D=Y'-\bar aY/V,\\
 H_-&=2C^2(D+R\bar D)/z,\qquad H_+=\bar H_- .
 \end{aligned}
$$
Both $H_-$ and $H_+$ have order at least $-3g$ at the chosen
place over $p$. Indeed $2C^2/z$ is invariant under conjugation
and clears all nonmonomial denominators, including $R\bar a$
and $\bar R a$. The largest negative power of $V$ is three.
Integrality away from $p,q$ is unchanged.

Use the [four large-ratio gaps](../diagonal-series/height.md#4-four-gaps-for-all-larger-ratios)
with shift $b=\lfloor m/2\rfloor$ and target $l=m/22$.
The fifth block there has length $3\lceil\log_2(5m)\rceil+6$,
independent of the exponent $h$ in $B$. The
resulting nonzero element
$$
 F=D_0(P_*z^{-b}H_--J_- -\bar J_+)
$$
has order at least $2hl$ at **both** places over $q$.
Nonvanishing uses only the dyadic calculation there. In
particular $V$ is still a dyadic unit. After multiplication
by $D_0$ every term of $J_\pm$ is an integral multiple of
a power of $X$ times $V^{-3}$ or $V^{-1}$. The estimates
for $H_\pm$ therefore give orders at least $-3g$ for $F$
at both places over $p$. By the [same real estimates](../diagonal-series/height.md#5-real-sizes),
$$
            B^{m/11}/A^3\le\sqrt{|N_{K/\mathbf Q} F|}<2^{43m}.
$$
Since $A\ge7$, we have $A^3<B$. Consequently
$\log_2 B<43m/(m/11-1)<480$ for $m\ge1024$.

## 3. A logarithmic form at one prime

In §1 take $(y,R)=(v,u)$. In §2 take $(y,R)=(1/(w_iw_j),V)$.
Use $l$ for the main prime and $r$ for the other prime,
$T=\log x$ and $t$ for the contribution of $l$ to $T$.
The two cases have the following data.
$$
 \begin{array}{c|cccccc}
    & l&r&t&\gamma&\text{positive order }j\text{ of }y
                       \text{ above }r& L_0\\ \hline
 1,2 &p&q&k\log p&1+X^2&2\ell-h&35\\
 2,3 &q&p&\ell\log q&(X^2-1)^{-1}&2k-g&334
 \end{array}
$$
In particular $\log p,\log q<L_0$ by the gcd bounds just proved.
At the selected place over $l$, we have the exact equality
$$
                \operatorname{ord}_{\mathfrak l}(\gamma y^2-1)
                                  \log l=2t .                    \tag{2}
$$
For §1 this follows from (1) because $6Xuv$ has order $2k$
and $2\tau g>2k$. In §2 use
$$
   y^2+R^2=(X^2-1)(1-y^2R^2/X^2)+6yR,                           \tag{3}
$$
the [diagonal identity](../double-series/README.md#1-the-common-variable-and-height-recurrence).
Now $6yR$ has order $2\ell$ and $4\ell-2h>2\ell$.
Thus (2) is finite in both cases.

For the absolute logarithmic heights $\mathsf h$ we have
$$
 \mathsf h(X)\le t/2+\log16,\qquad
 \mathsf h(R)\le 3t/2+\log16,\qquad
       \mathsf h(y)\ge (T-t)/2.
$$
Indeed $X$ has denominators only above $l$. The main-prime
contribution to the height of $R$ is at most $t$, and the
other contribution is $(\log B)/2$ or $(\log A)/2$, below
$t/2$ by the comparisons above. Also $j$ is at least the
exponent of $r$ in $x$. By the quadratic in $y$ given by
(1) or (3), clearing $X^2$ if necessary,
$$
     \mathsf h(y)\le4\mathsf h(X)+2\mathsf h(R)+\log36 .
$$
In fact the three coefficients have bidegrees at most $(4,2)$
and coefficient sums at most 18. The local root bounds cost
at most $\log 2$ after summing and applying the product formula
to the leading nonzero coefficient. Since $t>10$ these estimates
give $T<25t$.

The element $y$ is totally positive of norm one, supported only
above $r$. Use the [unit decomposition](../double-series/height.md#3-two-finite-places)
$y=\pi^j\eta^s$ with $\eta=3+2\sqrt2$ and $1<\pi<\eta$.
Here the exponents of $\gamma\pi^{2j}\eta^{2s}$ have absolute
value below $5T$. The respective heights of the three bases
are bounded by $2L_0+7,L_0+2,1$, since
$\mathsf h(X)<L_0+\log16$ by its denominator and real bounds.
As in that calculation, [Bérczes, Evertse and Győry, Proposition 3.10](https://arxiv.org/pdf/1301.7168#page=12)
applied to (2) now gives
$$
       \frac{2T}{25}<2t<
           \exp(52+L_0)(2L_0+7)(L_0+2)\log(5T).
$$
Since $T/\log(5T)$ increases for $T>1$ and
$25(2L_0+7)(L_0+2)(L_0+100+\log5)<2e^{48}$ in both rows,
we get $\log T<L_0+100$ as asserted.
