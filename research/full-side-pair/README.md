# A partial side and a full side are incompatible

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

**Theorem.** Suppose seven positive integers satisfy
$$
 x^2+z_i^2=2y_i^2\quad(i=1,2,3),\qquad
 z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x .
$$
There is no such septuple with
$$
 \begin{gathered}
 x=p^k q^\ell,\qquad
 A=\gcd(x,z_1)=p^g,\qquad B=\gcd(x,z_2)=q^\ell,\\
 p,q\ \text{distinct primes},\qquad 0<g<k,\qquad \ell\ge1 .
 \end{gathered}
$$
The diagonal is automatically primitive. Distinctness and the two
other midpoint equations are unnecessary. This excludes the stated
pair of side gcds at either $x=c$ or $d$ in the
[two-prime problem](../progression-extension/two-primes.md).

In the [two-partial-side variables](../asymmetric-sides/) the
orders of $X=w_1/w_2$ and $v=w_2/w_3$ over $q$ are now both
$\ell$ in the orientation below. Their ratio of orders is one,
outside the strict slope inequalities used in the
[Runge argument](../asymmetric-sides/runge.md) and its
[height bound](../asymmetric-sides/height.md). The equality lets
us cancel the entire $q$-denominator in $t=X/v$. A divisibility
in the two coordinates supported over $p$ will give
$p^{2k-g}<1200A^2B^2$, contradicting two elementary trace bounds.

## 1. Orienting the three lines

If $x$ were even, both side gcds would be even. Hence $x$ is odd.
At $p$ the second neighbor is a unit, and at $q$ the first is a
unit. The corner identity gives $\gcd(x,z_3)=1$. The third midpoint
equation shows that $2$ is a square modulo each prime, so both
are at least seven.

In $\mathbf Q(\sqrt2)$ take
$$
             w_i=(Z_i+\sqrt2\,y_i)/x,\qquad Z_i=\pm z_i .
$$
These are positive of norm $-1$, and changing $Z_i$ to $-Z_i$
inverts $w_i$. For $r=p,q$ use either lift of $\sqrt2$ in
$\mathbf Z_r$ to take orders, normalized by $\operatorname{ord}_r r=1$.
Indeed a root $h$ modulo $r^j$ lifts uniquely to $h+tr^j$
modulo $r^{j+1}$ since the linear coefficient $2h$ is a unit
modulo $r$. If
$r^j\parallel x$ and $e=\operatorname{ord}_r\gcd(x,z_i)$, the two
orders of $w_i$ are $\pm(j-e)$. Indeed $r^e$ divides $y_i$.
After dividing $Z_i\pm\sqrt2\,y_i$ by $r^e$ the product is
$-x^2/r^{2e}$. If $e<j$ the sum is a unit, and if $e=j$ the
product is a unit.

Choose signs on lines 2 and 3 giving orders $-k,-k$ at a chosen
place above $p$. Use the place above $q$ where $w_3$ has order
$-\ell$ and choose the sign on line 1 giving order $\ell$ there.
Line 2 has order zero above $q$. Put
$$
 u=\frac1{w_1w_3},\qquad v=\frac{w_2}{w_3},\qquad
 t=\frac{w_1w_3}{w_2^2},\qquad s=\frac{w_1}{w_3}=tv^2,\qquad
 R=tu=w_2^{-2}.
$$
These positive elements of norm one have orders
$$
 \begin{array}{c|ccccc}
       &t&u&v&s&R\\ \hline
 p     &m&n&0&m&2k\\
 q     &0&0&\ell&2\ell&0
 \end{array}
 \qquad \{m,n\}=\{g,2k-g\}.
 \tag{1}
$$
Indeed the remaining order of $w_1$ above $p$ is $\pm(k-g)$.
Write $N=p^n$.

For any of these elements $F$ put
$$
 C(F)=\frac{F+F^{-1}}2,\qquad
 D(F)=\frac{F-F^{-1}}{2\sqrt2},\qquad
 F=C(F)+\sqrt2\,D(F).
$$
Both coordinates are rational with denominators supported on
$p,q$, directly from the formulas for $w_i$ and their inverses.
If the column of $F$ in (1) is $(i,j)$ and $H=p^i q^j$, then
$$
 F=(c+d\sqrt2)/H,\qquad c,d\in\mathbf Z,\qquad
 c^2-2d^2=H^2,\qquad \gcd(cd,H)=1 .
 \tag{2}
$$
At a positive order the inverse term has strictly smaller order,
so both coordinates have exactly the indicated denominator there.
At order zero both are integral. Also $c>H$ and $d\ne0$ since
$F>0$ and each column has a positive entry.

## 2. Two fourth powers

Since $z_3<x$, the corner identity gives $z_1,z_2<\sqrt2\,x$.
Consequently
$$
 C(u),C(v),C(s)<\sqrt6+\sqrt2<4,\qquad
 C(R)=1+2z_2^2/x^2<5 .
 \tag{3}
$$
Indeed each of the first three traces divided by two has the form
$(2y_i y_3\pm Z_i Z_3)/x^2$ for $i=1$ or $2$, with
$y_i<\sqrt{3/2}\,x$ and $y_3<x$.

For $\{i,j\}=\{1,2\}$ we have
$$
 \left(\frac{w_i}{w_3}-\frac{w_3}{w_i}\right)
 \left(\frac1{w_iw_3}-w_iw_3\right)=w_j^2+w_j^{-2}-6 .
 \tag{4}
$$
Expand the product and use $w_l^2+w_l^{-2}=2+4z_l^2/x^2$
and the corner identity. With $i=2$ at $p$ the second factor
has order $-2k$ and the right hand side has order $-2(k-g)$.
Thus $v-v^{-1}$ has order $2g$. With $i=1$ at $q$ the first
factor has order $-2\ell$ and the right hand side is integral.
Thus $u-u^{-1}$ has order at least $2\ell$.

In (2) for $v$ we therefore have $H=B$ and $A^2\mid d$.
For $u$ we have $H=N$ and $B^2\mid d$. In either case $c$ is
odd and the positive integers $(c+H)/2,(c-H)/2$ have product
$d^2/2$. The relevant odd prime divides at most one of the two
factors since it does not divide their difference $H$. By (3)
both factors are below $5H/2$. This proves
$$
                 A^4<\tfrac52 B,\qquad B^4<\tfrac52 N .
 \tag{5}
$$
In particular $N>B>A$, so (1) forces $n=2k-g$ and $m=g$.

## 3. Removing the full power

We now have the exact denominators
$$
 t=\frac{a+b\sqrt2}{A},\qquad u=\frac{c+d\sqrt2}{N},\qquad
 s=\frac{e+f\sqrt2}{AB^2}.
$$
By (4) with $i=1$ and $R=tu$,
$$
 C(R)-3=4D(s)D(u),\qquad
 ac+2bd-3AN=4f\,\frac{d}{B^2}.
 \tag{6}
$$
The nonzero integer $d/B^2$ divides $ac-3AN$. Multiplying by
$ac+3AN$ and using $c^2=N^2+2d^2$ and $\gcd(d,N)=1$ gives
$$
                    \frac{d}{B^2}\ \bigm|\ a^2-9A^2 .
 \tag{7}
$$
The right hand side is nonzero since $p\nmid a$ by (2).

The key real estimate retains the factor $|d|/N$. Since $t=R/u$,
$$
 C(t)-3=4D(s)D(u)+C(R)(C(u)-1)-2D(R)D(u).
$$
For a positive norm-one element $F$ we have
$\sqrt2\,|D(F)|<C(F)$ and $C(F)-1\le\sqrt2\,|D(F)|$.
Thus (3) gives
$$
 \begin{aligned}
 |C(t)-3|&<\sqrt2\,(2C(s)+2C(R))|D(u)|<18\sqrt2\,|D(u)|,\\
 C(t)&\le C(R)C(u)+2|D(R)D(u)|<40 .
 \end{aligned}
$$
Using (7) and $18\sqrt2\cdot43<1200$ we conclude
$$
 \frac{|d|}{B^2}\le |a^2-9A^2|
   =A^2|C(t)-3|(C(t)+3)
   <1200 A^2\frac{|d|}{N}.
$$
Canceling $|d|$ gives $N<1200A^2B^2$. Together with (5) this
implies $B^2<3000A^2$ and then
$$
                         A^6<18750<7^6 ,
$$
which is impossible.
