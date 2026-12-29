# An effective gap when one axis has square gcd product

**Proposed theorem, 2026-12-27. AI-generated research, unrefereed.**
The explicit constant uses a finite local certificate. The other
bounds are independent of this computation.

Under the hypotheses below the [integer obstruction](../axial-integers/)
now excludes a square product on either axis. We retain the
independent argument here, in particular the identities of §1.

Assume the [Hadamard hypotheses](README.md) with **one prime power
in each direction**. In the coefficient array $1+ma+nb$, write
$L_b$ for the product of the two integer root gcds on the outer lines
$m=\pm1$ of step $b$, and $L_a$ for the analogous product on
$n=\pm1$. Take $X$ to be the product of the two blocks where
$s_c=s_d$, and $Y$ the product of the other two. Thus $XY=e$.

**Theorem.** If $L_b$ is a square then
$$
                       \boxed{X>10000Y.}
$$
If $L_a$ is square the reverse inequality $Y>10000X$ holds by
exchanging the axes, which reverses the difference slot. Thus at
least one of the four outer progressions has a prime occurring
to **odd** order in its gcd. By the [common divisor theorem](common-parts.md)
such a prime divides all four $K_i$. It is $\pm1\bmod32$ since
$\beta_i^{16}=-1$ in the norm-one group at that prime.

For every fixed $C>0$, only finitely many grids have $L_b$ square
and $X/Y\le C$. This statement is ineffective. The count of grids
with at least one of $L_a,L_b$ square and $e\le M$ is at most
$$
 M^{3/13}\exp\!\left(O\!\left(\frac{\log M}{\log\log M}\right)\right).
$$
All results for $L_b$ also allow multiple primes in the $X$ blocks
and any number in each $Y$ block subject to the common sign condition
in [the axial lemma, §1](../full-parity-split/axial.md#1-a-two-class-lemma).
For $L_a$ interchange $X,Y$. Without the square assumption these
arguments give no such ratio bound.

## 1. An integer for every numerator

Use [the axial construction](../full-parity-split/axial.md) with
$L_b$ square, the normalizations of that note and
$$
 A^2+B^2=1,\quad A>0,\quad 2AB=a,\quad R_a=A^2-B^2,\quad
 w=(R_c+R_d)/2,\quad D=(R_c-R_d)/2 .
$$
Here $R_j$ are the real parts of the normalized $W_j$ and
$A+\mathrm i B=\pm Z_a$. Choose rational $p_1,p_2$ with
$p_1^2=R_a+D,\ p_2^2=R_a-D$ and put
$$
 V=(p_1+p_2)/2,\quad U=(p_1-p_2)/2,\quad T=A+V,\quad
 H=A^2-V^2=B^2+U^2 .
$$
Each of the two $Y$ rows has a different sign pair on $c,d$
after orientation by $s_a=1$. Hence the two signs on $p_1,p_2$
can be chosen independently as in the axial lemma, giving
$$
 0<T<2,\qquad T=hY/X,\qquad h\in\mathbb Z_{>0}.
$$
Indeed at each $p^k$ in $Y$ one of $ep_1,ep_2$ vanishes modulo
$p^{2k}$ and the sign of the other gives $p^{2k}\mid eT$.
All of $a,b,D,U,V,B$ are nonzero. We use the identities
$$
 wD=-ab,\quad D=2UV,\qquad
 4H(1-H)=a^2+D^2,\qquad 4H(1-H)(a^2+w^2)=a^2 .
 \tag{1}
$$
In addition, **$H$ and $1-H$ are rational squares**. In fact
$(\Im(Z_c Z_d))^2=a^2+D^2$ by expanding $W_cW_d$. Thus
$1-2H=\pm\Re(Z_c Z_d)$, and $Z_c Z_d$ is a rational circle
square since each exponent $s_c+s_d$ is even.

Extend the small integer in [the axial lemma, §2](../full-parity-split/axial.md#2-a-small-integer)
to arbitrary $h$. Write $R=X/Y$ and put
$$
 g=\frac{4-T^2}{H}
  =1+\frac{2A}{T}+\frac{4B^2}{H}
  =6+\frac{H}{T^2}-\frac{4U^2}{H},\qquad d_0=h^2g.
 \tag{2}
$$
The important point is that **$d_0$ is an integer**.

At an odd prime $q\nmid e$, all the coordinates are integral.
If $q\nmid h$ but $H$ vanishes, then $A$ is a unit since
$H=T(2A-T)$. By (1), $H$ divides $B^2$ locally and the middle
expression gives integrality. If $v_q(T)=v_q(h)=j>0$, then
$v_q(H)\le2j$. Otherwise $v_q(2A-T)>j$, so $v_q(A)=j$ and $B$
is a unit. This contradicts $H\mid a^2$ in (1). Thus multiplying
by $h^2$ clears the denominator.

At $p^k\parallel Y$, the orders of $T,A$ are $k+v_p(h),-k$,
respectively. Hence $v_p(H)=v_p(h)$ and $d_0$ is integral.
At $p^k\parallel X$, $H$ has order $-2k$ by the
[edge calculation](../full-parity-split/axial.md#2-a-small-integer).
Indeed $e^4(a^2+D^2)$ reduces to the product of the two integral
edge offsets, a unit. As $T,A$ have orders at least $-k$, the
first expression for $g$ is integral there. The calculation at 2
is below.

We have $A/T>1/2$ and $0<B^2/H<1$. Thus for $R\le C$,
$$
 1\le h<2C,\qquad
 2h^2<d_0<\min(5h^2+2hC,\ 6h^2+C^2).
 \tag{3}
$$

## 2. Dyadic restrictions

Let $r=v_2(a)$, $s=v_2(b)$. Both are at least six by the
[quartic matching theorem](../four-prime-endpoints/quartic.md#1-consequences-for-four-full-directions),
and $X,Y\equiv1\bmod8$. We have $A$ odd,
$v_2(B)=r-1$, $A\equiv\pm1\bmod 2^{2r-3}$ and $w$ odd.
Exactly one of $U,V$ is even since $ep_1,ep_2$ are odd and
$U^2+V^2=R_a$ is odd. Also $v_2(UV)=r+s-1$ by (1).

* If $V$ is even then $h\equiv\pm1\bmod8$, $H$ is odd and
  $g-3=-2V/T+4B^2/H$ is divisible by $2^{12}$.
* If $V$ is odd then $v_2(U/B)=s$ and $H$ has order $2r-2$,
  with odd part $1\bmod8$. Of $A+V,A-V$, one has order 1
  and the other $2r-3$. Put $j=v_2(h)=v_2(T)$. When $j=1$,
  $T=2A-(A-V)$ gives $h\equiv\pm2\bmod16$.
  By (2) we have
  $$
           d_0-6h^2=R^2H-4h^2 U^2/H .
  $$
  The second term has order $2+2j+2s$. For $j=1$ this is at
  least 16. Thus the difference is zero modulo $2^{16}$ or
  has order $m=10,12,14$ and is $2^m$ modulo
  $2^{\min(16,m+3)}$. For $j=2r-3$ it is $2^{j+1}$ modulo
  $2^{j+4}$, and $j$ is odd and at least nine.

These give integrality at 2 and the residue classes in the certificate.

## 3. Local certificate

From the repository root run

~~~sh
nice -n 10 python3 -B research/hadamard/axial_gap.py
~~~

The [certificate](axial_gap.py) uses 35 primes through 233. Each
is excluded from the center by inertness or the
[ordinary residue test](../four-prime-endpoints/quartic.md#6-several-primes-per-direction).
Skip any of them dividing $h$. For each remaining $q$, enumerate
the norm-one elements $Z_j$ as in [the block calculation](README.md#3-recovering-the-outer-product-from-one-small-block).
Their powers with exponent $(q-(-1/q))/2$ share a common sign,
which is $(e/q)$ by Frobenius or the two split coordinates. Hence
$$
 (h/q)=(T/q)(e/q).
$$
Here parentheses in this display denote Legendre symbols. Allow
both signs of $A$, both choices of each root $p_i$ and all
tuples with the correct imaginary parts of $W_j$. Keep $T$ a
unit and both $H,1-H$ squares, including zero residues.

When $H\ne0$ in the residue field, use (2) directly. If $H=0$,
then $A$ is a unit, $a=B=0$ and $A^2=1$ by (1). Now
$B^2/H=(1-H)(a^2+w^2)/A^2$ and $2A=T$ modulo $q$, so
$g\equiv2+4w^2$. This gives the possible residues of $d_0$
after multiplication by $h^2$.

For $C=10000$ there are 7526 possible $h$ after §2. For each,
the script intersects the residue classes by the Chinese remainder
theorem, starting from the least representative above the lower
bound in (3). Once the combined modulus would exceed the interval
length, it enumerates the remaining integers and checks the
remaining residue conditions. No value other than $g=3,6$
survives. Both are impossible by
[the two rank-zero calculations](../full-parity-split/axial.md#3-two-elementary-descents),
which only require $B\ne0$ and the formulas at those levels.
This proves the explicit gap.

## 4. Finiteness and counting

For fixed $g>2$, solving (2) for $A$ and then using $A^2+B^2=1$
gives
$$
 A=\frac{(g-1)T^2+4}{2gT},\qquad
 B^2=\frac{(4-T^2)((g-1)^2 T^2-4)}{4g^2 T^2}.
$$
The three quantities
$$
 g(4-T^2),\qquad g((g-1)^2 T^2-4),\qquad
 g((4g-(g-1)^2)T^2+4)
$$
are squares, by $H=(4-T^2)/g$ square and the expressions for
$B^2/H$ and $U^2/H=1-B^2/H$. For rational $g>2$ other than 6
their product is a squarefree polynomial of degree six. Indeed
$4g=(g-1)^2$ has no rational solution and a repeated root between
different factors requires $g=0,2,6$. Thus [Faltings's theorem][faltings]
gives finitely many rational $T$ on this genus-two curve. Each
determines a bounded number of grids. Recover $A,B,H,V,U$ up to
finitely many signs, then $a,D$ and $b=-wD/a$ with $w^2$ fixed
by (1). The primitive scale is fixed by the normalized roots.
Equation (3) therefore proves finiteness for bounded $X/Y$.

For the uniform count put $S(M)=\exp(O(\log M/\log\log M))$.
If $R>M^{1/13}$ then $Y^2=e/R<M^{12/13}$. One of its two
blocks is below $M^{3/13}$. The
[fixed-block estimate](../four-prime-endpoints/count.md#1-candidates-and-result)
gives at most $M^{3/13}S(M)$ grids in this range. Otherwise (3)
gives $O(M^{3/13})$ possible pairs $h,d_0$. For fixed $g$ let
$z=(g-1)T/2$. Then $((g-1)^2-z^2)(z^2-1)$ is a square by
the formula for $B^2$. This gives an abscissa $-z^2$ on the
nonsingular curve
$$
 y^2=x(x+1)(x+(g-1)^2).
$$
Both $g$ and $T$ have exponential height $M^{O(1)}$ by (3)
and $T=hY/X$. Clearing denominators by Weierstrass scaling
preserves polynomial height. The
[uniform elliptic count](../four-prime-endpoints/count.md#3-two-ways-to-determine-the-next-block)
therefore gives at most $S(M)$ possibilities per pair, proving
the stated estimate. The count uses neither the explicit gap nor
a uniform bound for rational points of genus two.

[faltings]: https://doi.org/10.1007/BF01388432
