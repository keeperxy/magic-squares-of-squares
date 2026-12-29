# The two real quadratic classes at a vertex of denominator five

**Proposed lemma, 2026-12-29. AI-generated research, unrefereed.**

Take a [vertex of denominator five](mixed-five.md#1-the-row-at-five)
in a primitive magic square of nine distinct positive squares, with
$b$ the deficient slot at five. We compute the square classes of
two factors in [Schwarz's reduction](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2#issuecomment-8198429124).
Call $s_c=s_d$ aligned and $s_c=-s_d$ mixed. The result gives
necessary conditions in both cases, with no bound on $e$.

Choose $U=U_s=(-3+4\mathrm i)/5$ by reversing the signs of $s$
if necessary. Let $V$ be the vertex with both edge signs reversed.
Set $C+\mathrm iD=Z_c^{-s_c}Z_d^{-s_d}$, so $V/U=(C+\mathrm iD)^2$.
This edge product is a square on the rational unit circle. Indeed
both slots are full at every prime by the row calculation at five.
Thus all their combined Gaussian orders are even, and in the
[phase factorization](common-parts.md#2-denominators-and-a-norm-identity)
we can halve the exponents. The [aligned square classes](../aligned-curve/areas.md#1-removing-the-denominators)
give
$$
 \Re(UV)\pm\tfrac12\Im(U/V)
   =\frac{-7(C^2-D^2)+(48\mp25)CD}{25}\in-7\mathbf Q^{\times2}.
$$

Write $C+\mathrm iD=Z^2$ and $Z=(m+\mathrm il)/N$ with $m,l$ coprime
integers and $N>0$. Conjugate $Z$ and $C+\mathrm iD$ to obtain
$$
     7\{7(C^2-D^2)+hCD\}\in\mathbf Q^{\times2},
     \qquad h=23,73.                                             \tag{1}
$$
This sign convention applies throughout. Multiplication of $Z$ by
$\mathrm i$ does not change (1). Choose $m$ odd, so $4\mid l$
by $m^2+l^2=N^2$. Here $7\nmid N$ and

* in the aligned case, $5\mid N$ and $7\mid C$,
* in the mixed case, $5\nmid N$ and $7\mid D$.

Indeed $N$ divides a power of $e$, and the outer gcd product on
the $a$ axis is seven by [the row at five](mixed-five.md#1-the-row-at-five).
Hence $W_c=W_d=\pm\mathrm i\bmod 7$. The edge phase $Z^2$ has
square $-1$ modulo seven if $s_c=s_d$, and $+1$ if $s_c=-s_d$.
This gives the conditions on $C,D$. Since $c,d$ have the same order
of pole at five, the conditions on $N$ follow as well.

For $(h,d)=(23,29),(73,221)$ put
$$
  K_d=\mathbf Q(\sqrt d),\qquad \alpha_h=h+5\sqrt d,
  \qquad A_h=7(m^2-l^2)+\alpha_h ml .
$$
Then the square classes over the respective fields are
$$
\begin{array}{c|cc}
     & [A_{23}] & [A_{73}]\\\hline
  \text{aligned} & -5 & -65\\
  \text{mixed}   & 7 & 7
\end{array}                                                       \tag{2}
$$
Additionally $m/l\equiv18\bmod25$ in the aligned case.

## Proof

As $\operatorname{N}(\alpha_h)=-196$, (1) gives a nonzero square
$$
 \operatorname{N}(A_h)
 =49(m^2-l^2)^2+14hml(m^2-l^2)-196m^2l^2 .
$$
At a ramified prime the square norm directly gives even order.
At a split or inert prime away from $2,5,7,d$ the two conjugate
elements have no common divisor. Indeed their difference is
$10\sqrt d\,ml$ and neither $m$ nor $l$ could vanish there by
coprimality. Also $A_h\equiv-1\bmod4$.

Both fields split at seven. One prime above seven divides
$\alpha_h$ to order two and the other to order zero since $7\nmid h$.
In the aligned case $7\mid m^2-l^2$, so $7\nmid ml$ and $A_h$
is a unit at the second prime. The order at the first is even.
In the mixed case $7\mid ml$, so the order at the first is exactly
one and the order at the second is odd.

Both fields split at five, and at either prime
$A_h\equiv2(m+2l)^2\bmod5$. This is a nonsquare unit if $5\nmid N$.
When $5\mid N$, the equation $m^2+l^2=N^2$ gives $m/l\equiv\pm18\bmod25$.
The negative choice again gives a nonsquare unit. The positive
choice gives respectively
$$
 A_{23}/l^2\equiv 5,20\bmod25,\qquad
 A_{73}/l^2\equiv 15,10\bmod25
$$
at the two primes, in some order.

We record the small ideal-class details. The Minkowski bound
$\sqrt d/2$ for $K_{29}$ gives class number one since two is inert.
For $K_{221}$ it suffices to consider the primes above five and
seven since two and three are inert. A prime above five is
nonprincipal since norm $\pm5$ is impossible modulo thirteen.
Its square is principal by $(11\pm\sqrt{221})/2$ of norm $-25$.
The elements $(9\pm\sqrt{221})/2$ of norm $-35$ place every prime
above seven in the same class. The class number is therefore two.
The fundamental units are $(5+\sqrt{29})/2$ of norm $-1$ and
$(15+\sqrt{221})/2$ of norm $+1$. Indeed the least unit greater
than one has the form $(x+y\sqrt d)/2$, with $x,y$ positive
integers and $x^2-dy^2=\pm4$. For $y=1$ the stated values are the
least choices and $y\ge2$ gives larger units. The second fundamental
unit has square class $13$ by $(13+\sqrt{221})^2/52$.

Let $B=A_h/c$, where $c$ is seven in the mixed case, five in the
aligned case with positive residue choice, and one in the remaining
case. The ideal of $B$ is a square with positive field norm.
Its ideal square root is principal even in $K_{221}$. Otherwise the
square root is a principal fractional ideal times a prime above
five, whence every generator of its square has negative norm, a
contradiction. Consequently $[B]=\pm1$ for $d=29$ and
$[B]\in\{\pm1,\pm13\}$ for $d=221$.

At five the negative residue choice in the aligned case now
contradicts $[B]=\pm1$ for $d=29$. For $d=221$, the residue of $B$
is a square in the mixed case and a nonsquare in the aligned
case. This determines the factor thirteen, as thirteen is a
nonsquare modulo five. Finally $A_h\equiv-1\bmod4$ determines
the sign in both fields. A square unit congruent to one modulo
two is one modulo four since two is inert. This proves (2).

## A common elliptic cover

Let $F=\mathbf Q(\sqrt{29},\sqrt{221})$, $p=\alpha_{23}$,
$q=\alpha_{73}$ and set $j=13$ in the aligned case or $j=1$
in the mixed case. For $ml\ne0$ define $s=7(l/m-m/l)$.
Then $A_{23}=(p-s)ml$, $A_{73}=(q-s)ml$, so (2) gives
$$
         j(s^2+196)(s-p)(s-q)\in F^{\times2}
$$
since $s^2+196=49(l/m+m/l)^2$. Equivalently, on putting
$D_0=j(pq+196)$ and $C_0=14j(p-q)$,
$$
 X=j(p^2+196)\frac{s-q}{s-p},\qquad
 Y^2=X((X-D_0)^2+C_0^2).
$$
Indeed $(X-D_0)^2+C_0^2=j^2(p-q)^2(p^2+196)(s^2+196)/(s-p)^2$.

The remaining problem is to determine the rational values of $s$
that lift simultaneously to the two quadratic classes and the circle.
