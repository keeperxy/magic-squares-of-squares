# Eight distinct prime divisors for balanced corner offsets

**2026-12-27. Proposed proof, unrefereed.** In coefficient order
write $x_{ij}^2=E+iA+jB$, with $E=e^2$, and write $C=A+B$,
$D=A-B$. The slots $A,B$ are the corners in the Gaussian
convention.

**Theorem.** A primitive proper square satisfying $E\mid AB$
has at least **eight distinct prime divisors** of $e$. This
holds at all heights and for any number of Gaussian directions.

This strengthens the count for this special case in
[the five-prime calculation](../global-gaussian/five.md).
Compare the [five-direction result](balanced-directions.md)
and [the count for balanced diagonals](diagonal-primes.md).
The improvement for corners uses fourth roots of unity in two
different comparisons to order $4v_p(e)$.

## 1. Factor the common pair

Use the [physical phases](balanced-diagonals.md#1-physical-phases)
but now orient all primes with the $C$ sign positive. For
clarity, $W_L=(x_L x_{-L}+\mathrm i L)/E$ with
$x_{\pm L}^2=E\pm L$, $x_{\pm L}\equiv1\bmod4$, and
$F_N=(\alpha_N/\bar\alpha_N)^2=(U_N+\mathrm i V_N)/N^2$
for a product $N$ of whole prime powers of $e$. The Gaussian
integer $\alpha_N$ has norm $N$ and contains one chosen prime
over each rational prime with its full multiplicity in $N$.
Here all center primes split but they need not all be $1\bmod8$.
The same unit argument works, since with odd real part every
chosen Gaussian prime has even imaginary part, giving
$\pi/\bar\pi\equiv1\bmod4$. Thus $W_L$ is a product of the
$F_{p^m}$ with exponents the physical signs, zero for an
omitted slot.

Form four products of the full prime powers of $e$.

| Omitted column | $D$ positive | $D$ negative |
| --- | --- | --- |
| $A$ | $X$ | $Y$ |
| $B$ | $Z$ | $W$ |

Both rows and both columns have support. Indeed both omissions
must occur since $E>|A|,|B|>0$, and otherwise $C,D$ would agree
up to sign. Interchanging $A,B$ reverses the table, i.e.
$X\leftrightarrow W$, $Y\leftrightarrow Z$. Put $H=XZ$ and
$J=YW$. Then $W_C=F_H F_J$, $W_D=F_H/F_J$. Hence
$$
 A=V_H U_J,\qquad B=U_H V_J ,
$$
so
$$
 X^2\mid U_J,\quad W^2\mid U_H,\quad
 Y^2\mid V_H,\quad Z^2\mid V_J . \tag{1}
$$
In fact
$$
 2X<J,\quad 2W<H,\quad \sqrt8\,Y<H,\quad\sqrt8\,Z<J . \tag{2}
$$
For $N=H,J$ one has $U_N\equiv1\bmod8$ and $8\mid V_N$ by
expansion of the fourth power. Neither coordinate vanishes,
and they are coprime. The positive integer $|U_J|/X^2$ is
$\pm1\bmod8$ and cannot be one. Otherwise $J^4-X^4=V_J^2$
contradicts [Fermat's right-triangle theorem][F] as in
[the fourth-power lemma](balanced-diagonals.md#3-a-fourth-power-comparison).
Thus $J^2>|U_J|\ge7X^2$. The remaining inequalities follow
likewise or directly by division by eight. In particular
$XW,YZ>1$ by multiplying the two pairs in (2). Every prime
of $XW$ is $1\bmod8$, since at a split prime where $U_N$
vanishes, $(\alpha_N/\bar\alpha_N)^4\equiv-1$ and the ratio
has order eight.

## 2. Individual and grouped inequalities

For $p^m\parallel X$ let $X'$ be the product within $X$ with
$B$ sign opposite to that at $p$. Define $Y'$ similarly for
$p^m\parallel Y$. We claim
$$
 \begin{array}{ll}
 p^{4m}<\sqrt2\,(X')^2 YZ & (p\mid X),\\
 p^{8m}\le 2(Y')^2 XW & (p\mid Y).
 \end{array} \tag{3}
$$
Use the Gaussian prime at which $F_H$ in the first case, or
$F_J$ in the second, has a pole of order $2m$. Let $t$ be the
$B$ sign at $p$. In both cases $W_B^t$ has just such a pole.

For $p\mid X$, (1) gives $\operatorname{Im}F_J\equiv\pm1$
modulo $p^{4m}$ by the norm identity. Now
$$
 W_B^t-W_B^{-t}=t\mathrm i(F_H+F_H^{-1})\operatorname{Im}F_J .
$$
Divide by $F_H$ to see that $W_B^t/F_H\equiv\pm\mathrm i$ to
order $4m$, since the terms involving inverses vanish after
division. For $p\mid Y$ use
$\operatorname{Re}F_H\equiv\pm1$ and
$$
 W_B^t-W_B^{-t}=t(F_J-F_J^{-1})\operatorname{Re}F_H
$$
to obtain $W_B^t/F_J\equiv\pm1$ to the same order.

Both ratios are $(\beta/\bar\beta)^2$ for a Gaussian integer
$\beta=a+\mathrm i b$ with disjoint support from its conjugate.
The norm is $(X')^2YZ$ or $(Y')^2XW$ respectively. Indeed the
exponents on the $F$'s have absolute value two on the opposite
signs in the same cell and one on the two adjacent cells. For
$p\mid X$ these are $Y,Z$, and for $p\mid Y$ they are $X,W$.
All remaining exponents vanish.
Both norms exceed one and are prime to $p$.

In the first case $\beta^2\mp\mathrm i\bar\beta^2$ is a unit
at odd primes times $a^2-b^2\pm2ab$. Hence $p^{4m}$ divides
this nonzero rational integer of absolute value strictly below
$\sqrt2\,N(\beta)$ by Cauchy–Schwarz and irrationality of
$\sqrt2$. In the second case the two square roots of either
sign are distinct, so $\beta-\zeta\bar\beta$ vanishes to order
at least $4m$ for some $\zeta\in\{\pm1,\pm\mathrm i\}$. Thus
$p^{4m}$ divides one of $a,b,a-b,a+b$. None vanishes by
disjoint support and odd norm greater than one. Its absolute
value is at most $\sqrt{2N(\beta)}$, proving (3).

Let $x,y,z,w$ denote the prime counts of $X,Y,Z,W$ and let
$$
 s=\log_2(XW),\qquad h=\log_2(YZ).
$$
For $n\le7$ put $j=\lfloor n^2/4\rfloor$ and define
$$
 \alpha_n=\begin{cases}(n+j)/(4-j)&n\le3,\\+\infty&n\ge4,\end{cases}
 \qquad
 \beta_n=(2n+j)/(16-j).
$$
Then
$$
 \begin{array}{ll}
 \log_2 X\le\alpha_x(h+1/2),&\log_2 W\le\alpha_w(h+1/2),\\
 \log_2 Y\le\beta_y(s+1),&\log_2 Z\le\beta_z(s+1).
 \end{array} \tag{4}
$$
Indeed, split $X$ according to the two signs into products
having logarithms $a,b$ and counts $r,t$. Multiplying (3)
gives $4a\le r(2b+h+1/2)$ and $4b\le t(2a+h+1/2)$.
Solving gives the coefficient $(r+t+rt)/(4-rt)$ when $rt<4$.
Use $rt\le j$ for $n=r+t$. For $Y$ the same system has 8
instead of 4 and $s+1$ instead of $h+1/2$, giving the
coefficient $(2(r+t)+rt)/(16-rt)$. Reverse for $Z,W$.

## 3. Exclude totals up to seven

Assume a total at most seven. By reversal take $x\le w$.

First let $x=0$. Now $2W<Z$ and $W>1$. By (4) we need
$\beta_z>1$, so $z\ge5$. Since $y\ge1$, the only possibility
is $y=w=1,z=5$. But then (3) and (2) give
$$
 Y^8\le2W,\qquad W^4<\sqrt2\,YZ<\sqrt2\,Y^2W ,
$$
which are incompatible for $Y\ge5$.

For $x\ge1$ we can increase $y,z$ to have total seven, since
this only weakens (4). Leave $x,w$ unchanged, and if $x=w$
arrange $y\le z$. When $w\le2$ we have $y>0$ even before
padding. Indeed $Y=1$ would give $\sqrt8\,Z<W$ while (4)
gives $W\le\sqrt2\,Z$. Similarly $z>0$ when $x\le2$.

Put $R=(h+1/2)/(s+1)$ and $q=1/(4(x+w)+1)$. Since every
prime of $XW$ is at least 17, $1/(s+1)<q$. Now (4) gives
$$
 L=\max\left\{\frac{1-q}{\alpha_x+\alpha_w},
                \frac{1-\beta_z}{2\alpha_x}\right\}
 < R <
 U=\beta_y+\beta_z+q/2 . \tag{5}
$$
Use zero for the first fraction when the denominator is infinite.
For the second lower bound, $2W<XZ$ from (2) gives
$s+1<2\log_2 X+\log_2 Z$. The other two bounds follow by
adding the respective pairs in (4).

Here are the minimum values of $L-U$ on the displayed ranges,
obtained by substitution with $z=7-x-w-y$. The ranges sometimes
include additional allocations, which only weakens the check.

| $x$ | $w$ | $y$ checked | minimum $L-U$ | $y$ with $L<U$ |
| ---: | ---: | --- | ---: | ---: |
| 1 | 1 | 1,2 | $43/72$ | |
| 1 | 2 | 1 through 4 | $89/728$ | |
| 1 | 3 | 0 through 3 | $61/238$ | |
| 2 | 2 | 1 | $-7/408$ | 1 |
| 1 | 4 | 0 through 2 | $41/42$ | |
| 2 | 3 | 0 through 2 | $-1/42$ | 0 |
| 1 | 5 | 0,1 | $321/200$ | |
| 2 | 4 | 0,1 | $117/400$ | |
| 3 | 3 | 0 | $47/1000$ | |

Both remaining cases have $x=2$ and $z\le2$ before padding.
Thus $X\le\sqrt2\,YZ$ by (4), and $Z^4\le2J^2=2Y^2W^2$ by
[the four linear factors](diagonal-primes.md#1-four-products),
which only requires odd split primes.

* For $(x,y,z,w)=(2,0,2,3)$ we have $Y=1$, so
  $2W<XZ\le\sqrt2 Z^2\le2W$, impossible.
* For $(2,1,2,2)$ we have $Y>1$ and $W\le\sqrt2\,YZ$.
  Thus $Z\le2Y^2$. By (3),
  $Y^8\le2XW\le4Y^2Z^2\le16Y^6$, contrary to $Y\ge5$.

This proves the assertion.

## 4. A version for composite blocks

The same proof requires at least eight distinct labels of the
following type. They refine the Gaussian direction and do not
give eight unmarked directions. Use fixed choices of $\alpha$
throughout, and form $\beta$ from the indicated monomial by
taking the product of the $\alpha$'s to positive exponents and
the conjugates to the absolute values of negative exponents.

* For a prime of $X$ retain the sign $t$ in §2 and the choice
  of $a^2-b^2+2ab$ or $a^2-b^2-2ab$ divisible by $p^{4m}$.
* For a prime of $Y$ retain $t$, the choice of $a,b,a-b,a+b$
  divisible by $p^{4m}$ in §2, and the choice of linear factor of
  $V_H$ divisible by $p^{2m}$ in (1). For the latter write
  $\alpha_H=u+\mathrm i v$ and use $u,v,u-v,u+v$.
* For $W,Z$ use the reversed table and keep the labels in
  distinct cells separate.

In a single cell, fixing $t$ fixes $\beta$ in (3) independently
of the prime. Thus the product of all prime powers with the
same label satisfies (3) in place of $p^m$. Products of at
most two labels of $Z$ still give $Z^4\le2J^2$ by the last
linear-factor choice. This was the only further use of individual
prime powers apart from the lower bounds, which only get
stronger. Therefore §§2–3 apply to the numbers of labels.

Neither count excludes an arbitrary number of marked blocks,
even in this single-kind case.

[F]: https://kconrad.math.uconn.edu/blurbs/ugradnumthy/congnumber.pdf#page=3
