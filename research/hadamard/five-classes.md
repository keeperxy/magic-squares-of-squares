# The two real quadratic classes at a vertex of denominator five

**Proposed lemma, 2026-12-29. AI-generated research, unrefereed.**

We derive two square classes for simultaneous rational points of
two quartics. The [dyadic argument](five-dyadic.md) uses them to
classify the points and exclude a denominator-five vertex in a
primitive magic square of nine distinct positive squares.

## From the grid to the two quartics

The grid application uses [Schwarz's reduction](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2#issuecomment-8198429124).
Choose the [vertex](common-parts.md#1-statement) of denominator
five as $U=U_s=(-3+4\mathrm i)/5$ by reversing all signs of $s$
if necessary. The real numerator is $1\bmod4$ and the imaginary
one even. Here $|K|=7$, so the [common divisor theorem](common-parts.md)
gives $L=7$ since $3$ is a nonsquare modulo seven. Let $V$ be the
vertex with both edge signs reversed. Set
$C-\mathrm iD=Z_c^{-s_c}Z_d^{-s_d}$, so $V/U=(C-\mathrm iD)^2$.
The [aligned square classes](../aligned-curve/areas.md#1-removing-the-denominators)
give
$$
 \Re(UV)\pm\tfrac12\Im(U/V)
   =\frac{-7(C^2-D^2)-(48\mp25)CD}{25}\in-7\mathbf Q^{\times2}.
$$
Thus $C^2+D^2=1$ and
$$
     7\{7(C^2-D^2)+hCD\}\in\mathbf Q^{\times2},
     \qquad h=23,73.                                             \tag{1}
$$
This formulation conjugates the circle point in the linked reduction.

## Square classes on the rational circle

From now on take **any** rational circle point satisfying (1). Write
$$
 C+\mathrm iD=\frac{m+\mathrm i l}{m-\mathrm i l},\qquad
 \gcd(m,l)=1.
$$
This includes $-1$ at $m=0$. Replacing $(m,l)$ by $(-l,m)$ negates
the point and preserves both conditions. No assumption that
$m^2+l^2$ is a square will be needed.

For $(h,d)=(23,29),(73,221)$ put
$$
  K_d=\mathbf Q(\sqrt d),\qquad \alpha_h=h+5\sqrt d,
  \qquad A_h=7(m^2-l^2)+\alpha_h ml .
$$
The factors have norm equal to the respective expressions in
(1) multiplied by $(m^2+l^2)^2$. After taking $m$ odd as justified
below, $4\mid l$ and exactly one of the following rows applies.
$$
\begin{array}{c|cc}
     & [A_{23}] & [A_{73}]\\\hline
  7\mid m^2-l^2 & -5 & -65\\
  7\mid ml   & 7 & 7
\end{array}                                                       \tag{2}
$$
The first row has $m/l\equiv3\bmod5$, the second $5\nmid m+2l$.

## Proof

As $\operatorname{N}(\alpha_h)=-196$, (1) gives a nonzero square
$$
 \operatorname{N}(A_h)
 =49(m^2-l^2)^2+14hml(m^2-l^2)-196m^2l^2 .
$$
If $m,l$ are both odd this norm is $12\bmod16$, which is
impossible. Take $m$ odd. Then $l\equiv2\bmod4$ would give
$5\bmod8$, so $4\mid l$. At a ramified prime the square norm
directly gives even order.
At a split or inert prime away from $2,5,7,d$ the two conjugate
elements have no common divisor. Indeed their difference is
$10\sqrt d\,ml$ and neither $m$ nor $l$ could vanish there by
coprimality. Also $A_h\equiv-1\bmod4$.

The norm is divisible by seven and hence by 49. Reducing the
formula modulo 49 gives $7\mid ml(m^2-l^2)$, with just one of
the two factors divisible by seven. Both fields split at seven. One prime above seven divides
$\alpha_h$ to order two and the other to order zero since $7\nmid h$.
If $7\mid m^2-l^2$ then $7\nmid ml$ and $A_h$
is a unit at the second prime. The order at the first is even.
If $7\mid ml$ then the order at the first is exactly
one and the order at the second is odd.

Both fields split at five, and at either prime
$A_h\equiv2(m+2l)^2\bmod5$. This is a nonsquare unit if
$5\nmid m+2l$. Otherwise $m/l\equiv3\bmod5$. The derivative
$14(m/l)+\alpha_h$ of $A_h/l^2$ vanishes modulo five at this
residue, so substitution of 3 suffices modulo 25. This gives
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

Let $B=A_h/c$ for $c=7^e5^f$, where $e=[7\mid ml]$ and
$f=[5\mid m+2l]$. The ideal of $B$ is a square with positive field norm.
Its ideal square root is principal even in $K_{221}$. Otherwise the
square root is a principal fractional ideal times a prime above
five, whence every generator of its square has negative norm, a
contradiction. Consequently $[B]=\pm1$ for $d=29$ and
$[B]\in\{\pm1,\pm13\}$ for $d=221$.

At either prime above five in $K_{29}$ the residue of $B$ must
be a square. The unit $A_{23}/5^f$ is a nonsquare for $f=0$
and a square for $f=1$ by the table of residues modulo 25.
Since seven is a nonsquare modulo five, $e=1-f$. For $d=221$
the unit $A_{73}/5^f$ is a nonsquare in both cases. Thus $B$
has square residue when $e=1$ and nonsquare residue when $e=0$.
This determines the factor thirteen, a nonsquare modulo five.
Finally $A_h\equiv-1\bmod4$ determines
the sign in both fields. A square unit congruent to one modulo
two is one modulo four since two is inert. This proves (2).

## A common elliptic cover

Let $F=\mathbf Q(\sqrt{29},\sqrt{221})$, $p=\alpha_{23}$,
$q=\alpha_{73}$ and set $j=13$ if $7\mid m^2-l^2$ or $j=1$
if $7\mid ml$. For $ml\ne0$ define $s=7(l/m-m/l)$.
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

The [dyadic comparison](five-dyadic.md) completes the classification.
