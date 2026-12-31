# A signed norm when two partial sides have different prime supports

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
There is no numerical search or height assumption. The result
excludes both alternative sign arrangements of the
[third-pair calculation](../third-pair/README.md#1-signs-at-the-two-primes)
for equal shares of **any** size. It also applies to unequal
shares.

## Statement

Use a large coefficient corner $x=c$ or $d$ of a primitive
proper grid, with two neighbors $z_1,z_2$ and the opposite
corner $z_3$. Let $y_i$ be the three midpoint roots, so
$$
 x^2+z_i^2=2y_i^2,\qquad z_1^2+z_2^2=x^2+z_3^2.
$$
Assume
$$
 \begin{gathered}
 x=PQ,\qquad P=p^k,\quad Q=q^\ell,\qquad
 A=p^g,\quad B=q^h,\quad 0<g<k,\quad 0<h<\ell,\\
 \gcd(x,z_1,y_1)=A,\qquad \gcd(x,z_2,y_2)=B,
 \qquad \gcd(x,z_3,y_3)=1 ,
 \end{gathered}
$$
where $p,q$ are distinct primes. Put
$$
 L=P/A,\qquad H=Q/B,\qquad n=k/g,\qquad m=\ell/h .
$$
Neither $n$ nor $m$ needs to be integral.

For $Z_i=\pm z_i$ the positive elements
$w_i=(Z_i+\sqrt2 y_i)/x$ have norm $-1$. Reversing $Z_i$
inverts $w_i$. Orient the lines so their orders at a fixed
place over $p$ are $k-g,k,k$, respectively. At a place over $q$
the absolute orders are $\ell,\ell-h,\ell$. All other finite
orders vanish. We use the [corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner)
that the roots are odd, both primes are $\pm1\bmod8$,
$z_3<x$ and $z_i<\sqrt2x$. In particular $p,q\ge7$.
Agreement of two lines at both primes means that in this
orientation their orders at $q$ also have the same sign.

**Theorem.** All three lines cannot agree at both primes.
If lines 2 and 3 agree there, then
$$
 \boxed{\quad B>\frac25 A^4,\qquad H<3L^2,\qquad
                    n-1>\frac74(m-1).\quad}                   \tag{1}
$$
The transposed implications hold if lines 1 and 3 agree.
In particular, whenever
$$
                 \frac47\ \le\ \frac{n-1}{m-1}\ \le\ \frac74 ,
$$
the two rows of orders, with a suitable choice of the place
over $q$, must be
$$
                       (k-g,k,k),\quad (\ell,\ell-h,-\ell).
$$
This includes every equal-share case $g/k=h/\ell$.
The theorem concerns the alternatives to this last arrangement.

## 1. The signed norm

For **any** choice of inversions $w_i\mapsto w_i^{\pm1}$ let
$$
 T=w_1^{\pm2}+w_2^{\pm2}-w_3^{\pm2}.
$$
Its trace is six since $w_i^2+w_i^{-2}=2+4z_i^2/x^2$.
Write $T=3+2\sqrt2 Y_*/x^2$ with $Y_*$ a signed sum of
the three products $z_i y_i$. By Cauchy–Schwarz
$$
 Y_*^2\le(x^2+2z_3^2)(2x^2+z_3^2)<9x^4 .
$$
Thus
$$
                  -63<\operatorname{Nm}(T)\le9.                \tag{2}
$$
The norm is nonzero by the trace.

If all three lines agree, take $T=w_1^2+w_2^2-w_3^2$ and choose
both places with positive orders. At $p$ the unique lowest
order is $2(k-g)$, and at $q$ it is $2(\ell-h)$. At each
opposite place the order is zero by the trace. Thus the
nonzero integer norm is a multiple of $L^2H^2$, contradicting
(2).

Suppose now that lines 2 and 3 agree and line 1 differs at
$q$. The orders can be written
$$
 \begin{array}{c|rrr}
            &w_1&w_2&w_3\\ \hline
 \mathfrak p&k-g&k&k\\
 \mathfrak q&-\ell&\ell-h&\ell .
 \end{array}
$$
Use the inversion
$$
                    T=w_1^{-2}+w_2^2-w_3^2.
$$
At $\mathfrak q$ the order is exactly $2(\ell-h)$ by the
unique minimum, and at its conjugate it is zero.
At $\mathfrak p$ it is exactly $-2(k-g)$, again by the unique
minimum. At the conjugate prime the trace now forces that
**same negative order**. Hence $L^2T$ is integral, so
$$
 L^2T=3L^2+2\sqrt2 Y,\qquad 9L^4-8Y^2=c H^2,\qquad
         Y,c\in\mathbf Z,\quad p\nmid Y,\quad q\nmid c.          \tag{3}
$$
Indeed the irrational coefficient before clearing denominators
is $2(-Z_1y_1+Z_2y_2-Z_3y_3)/x^2$, so $Y$ is an odd integer
because all denominators are odd. The assertion at $p$ follows
from the exact orders and $p\mid L$.

Since $L,H$ are $\pm1\bmod8$, equation (3) gives $c\equiv1\bmod16$.
If $c<0$, the value $-15$ is impossible. Divisibility by 3
would force $3\mid Y$ and then $9\mid c$ since $3\nmid H$.
Also $c=-31$ is impossible modulo 3 since $cH^2$ is a
square there. Thus $c\le-47$. If $c>0$ and $c\ne1$ then $c\ge17$.
Consequently
$$
 H<3L^2,\qquad
 c\ne1\ \Longrightarrow\ H<\sqrt{63/47}\,L^2<\tfrac65 L^2 .
                                                               \tag{4}
$$
For $c=1$ the first inequality is strict because $Y$ is odd,
and (3) modulo $p$ gives $(-8/p)=1$. As $2$ is a
quadratic residue this requires $p\equiv1\bmod8$, hence $p\ge17$.

## 2. The small ratio

We give the [two-line argument](../third-pair/README.md#1-signs-at-the-two-primes)
with the unequal orders. The element $t=w_2/w_3$ has only
the two nonzero orders $\pm h$ above $q$. Write
$$
       Bt=u+v\sqrt2,\qquad u^2-2v^2=B^2,\quad B<u<4B .
$$
The bounds follow from $t\ne1$, positivity and
$u/B=(2y_2 y_3-Z_2 Z_3)/x^2<\sqrt6+\sqrt2$.
Here $u$ is odd. Also
$$
 2(Z_2y_3+Z_3y_2)(Z_2y_3-Z_3y_2)
             =x^2(x^2-z_1^2),\qquad
 Z_2y_3-Z_3y_2=x^2v/B .
$$
The first parenthesis is a $p$-unit because both lines have
the same orientation and both are primitive at $p$. Since
$v_p(z_1)=g<k$ this gives $v_p(v)=2g$. Hence one of
$(u+B)/2,(u-B)/2$ is divisible by $A^4$ and is less than
$5B/2$. This proves the first inequality of (1).

For the complementary bound orient lines 1 and 3 to agree
at $q$ by inverting line 1. The ratio $w_1^{-1}/w_3$ now
has only the two orders $\pm(2k-g)$ over $p$. Repeating the
calculation with denominator $P^2/A$ and the omitted side
of gcd $B$ gives
$$
 B^4<\frac{5P^2}{2A},\qquad
 p^{15g-2r}=\frac{A^{17}}{P^2}<(5/2)^5,\qquad r=k-g .
$$
Since $7^3>(5/2)^5$ and $g\ge1$, we get $r\ge7$.

## 3. Comparing the exponents

If $n-1\le7(m-1)/4$, then
$$
 \frac{H}{L^2}
 =\frac{B^{m-1}}{A^{2(n-1)}}
 >\left(\frac25\right)^{4r/(7g)}p^{2r/7}
 \ge\left(\left(\frac25\right)^4 p^2\right)^{r/7}.
$$
For $p\ge17$ the right side exceeds three. For $p=7$ it
is at least $784/625>6/5$ and $c=1$ was excluded.
Both contradict (4).
Interchanging the two sides and reorienting at the other
prime gives the transposed assertion.
