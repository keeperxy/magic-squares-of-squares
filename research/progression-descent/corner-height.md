# An explicit height bound from a single entry

**2026-12-29. Proposed AI-generated proof, unrefereed.** This
argument is independent of the [one-orbit obstruction](README.md),
the modular sieve, and any general finiteness statement about
magic squares. It uses a relative unit in a quartic field and
Baker–Wüstholz. The constants are deliberately large.

## 1. Statement

In coefficient order take a corner with root $x$. Write $z_1,z_2$
for the neighboring corner roots, $z_3$ for the opposite one and
$e$ for the center root. Order the neighbors so that $z_1>z_2$.
Assume distinct corner values. We use only the six positive integers
$x,z_1,z_2,z_3,y_1,e$ satisfying
$$
          x^2+z_1^2=2y_1^2,\qquad
          x^2+z_3^2=z_1^2+z_2^2=2e^2.                       \tag{1}
$$
In particular the hypotheses hold for a corner with three complete
incident progressions of squares, since then both neighboring
midpoints are available. No primitivity or support condition is needed.

**Theorem.** With natural logarithms and $L=\log(10x)$,
$$
                    \boxed{\log e<10^{38} x^2 L^6.}           \tag{2}
$$
If $x<z_2$, put
$$
       \beta=\frac{z_1+\sqrt2 y_1}{z_3+\sqrt2 e}
             =\frac{a-b\sqrt2}{d},\quad
       d>0,\quad\gcd(a,b,d)=1 .
$$
Then $0<b<d$, $d\mid x^2$, and $b\mid(z_2^2-x^2)/2$.
Let $B$ be the product of the **odd** primes occurring to odd
order in $b$, with empty product one. The stronger bound is
$$
                      \log e<10^{38} B L^6 .                 \tag{3}
$$

For a proper square of nine squares the least entry is a coefficient
corner $x^2$. Consequently if **any entry** is at most $X^2$, then
(2) with $X$ in place of $x$ bounds the entire grid. This implication
uses no information on the center primes. For (1) itself with a
fixed $x$, the [count below](#6-counting-by-the-corner) gives
$x^{o(1)}$ solutions and an effective enumeration of
$x^{2+o(1)}$ candidates as $x\to\infty$.

## 2. A quadratic quotient

Write $K=\mathbb Q(\sqrt2)$, with conjugation denoted by a bar.
It suffices to treat $x<e$. Put
$$
             w=\frac{z_3+\sqrt2 e}{x},\qquad Z=2z_2/x .
$$
Then $w>1$ has norm $-1$ and $\beta$ has norm one. The denominator
$d$ of $\beta$ divides $x^2$ by rationalization. Also
$z_1,z_3$ both lie between $e$ and $\sqrt2 e$ since $x<e$
and $z_1>z_2$. The ratio $y_1/e$ lies between 1 and $z_1/z_3$
in either order, so $1/\sqrt2<\beta<\sqrt2$.
By (1),
$$
       Z^2=4+(1-\beta^2)w^2+(1-\beta^{-2})w^{-2}.             \tag{4}
$$
Indeed $2z_3/x=w-w^{-1}$ and $2z_1/x=\beta w-(\beta w)^{-1}$.
If $x>z_2$ then $z_1>z_3$ and $\beta>1$. The nonzero integer
$|b|$ gives $\beta^2-1=2\sqrt2\,|b|\beta/d>2/d$.
Hence $w^2<5d/2$ by (4), proving (2) in this case.

Now $x<z_2$ and $\beta<1$. Then $b>0$, $b/d=(\beta^{-1}-\beta)/(2\sqrt2)<1$,
and $a^2-2b^2=d^2$ shows $\gcd(b,d)=1$. The numbers
$z_3y_1-z_1e=bx^2/d$ and $z_3y_1+z_1e$ have product
$x^2(z_2^2-x^2)/2$. This proves the divisibility in §1.

Put $c=\sqrt{1-\beta^2}>0$, and let $\theta=\sqrt{B\sqrt2}>0$.
Then
$$
             K(c)=K(\theta)=:F,\qquad c^2=2\sqrt2\, b\beta/d.
                                                                    \tag{5}
$$
To see this, $d,a$ are odd and $b$ even by primitivity and
reduction modulo four and eight. The positive coprime integers
$(a\pm d)/2$ have product $b^2/2$, so one is a square and the
other twice a square. Thus their square roots lie in $K$, and
the square of the difference of those roots is $a-b\sqrt2$.
Since 2 is a square in $K$, (5) follows. The conjugate of $c^2$
is negative, so $F$ has degree four and signature $(2,1)$.
Also $c>1/x$ since $c^2>2/d$, and
$\sqrt{\beta^{-2}-1}<1$.

## 3. A relative unit of bounded height

Denote by $*$ the nontrivial automorphism of $F/K$. We give the
argument to control the dependence on $B$. For the standard ideal
factorization and lattice facts see [Sutherland, Number Theory I,
lectures 3, 5–6 and 14][S]. Use the two real embeddings, followed
by real and imaginary parts at one complex embedding, with ordinary
Lebesgue measure. The order with basis
$1,\sqrt2,\theta,\sqrt2\theta$ has covolume $16\sqrt2 B$ by
the determinant in these coordinates.

Set $H=50 B$, $M=H^2$, $A=H(1+\log H)^3$. For
$j=0,\ldots,\lfloor A\rfloor$ apply the lattice point theorem to
the symmetric box with coordinate bounds
$$
                      M^j,\quad M^{-j},\quad5\sqrt B,\quad5\sqrt B.
$$
Its volume $16\cdot25 B$ exceeds 16 times the covolume.
The resulting nonzero element $u_j$ has absolute norm between 1
and $H$. Its real absolute values lie in
$[M^j/H,M^j]$ and $[M^{-j}/H,M^{-j}]$ by the norm lower bound.

There are at most $A$ integral ideals of norm at most $H$ in the
full ring of integers. Indeed the number of norm $n$ is at most
the fourfold divisor function, by prime ideal factorization and
the at most four factors above each prime. Equivalently the local
generating series is bounded coefficientwise by $(1-T)^{-4}$.
Sum over the first three factors of an ordered product and
bound the count of fourth factors by $H$ divided by their product.

Two of the ideals $(u_j),(u_i)$ with $j>i$ must coincide.
For $v=u_j/u_i$ the unit $\lambda=\pm v/v^*$ with positive
first embedding has relative norm one. Its logarithm $R$ satisfies
$$
 1<2\log H\le R\le 2\log H+4A\log H
      \le6H(1+\log H)^4<3\cdot10^4 B L^4.                   \tag{6}
$$
The first two bounds on $R$ follow from the real intervals,
and the last uses $B\le x^2$ and $1+\log H\le3L$.

## 4. A logarithmic approximation

Work in $F(\mathrm i)$ of degree eight, with the involution $\tau$
sending $\sqrt2,\theta,\mathrm i$ to $-\sqrt2,\mathrm i\theta,-\mathrm i$.
Extend $*$ by fixing $\mathrm i$. Put
$$
 \gamma=\lambda\tau(\lambda),\qquad
 W=Z+cw+\tau(cw)=Z+cw-\tau(c)/w.
$$
These elements are fixed by $\tau$. Since $\tau(\lambda)$ has
complex modulus one, $|\gamma|=\exp R$ and $\gamma^*=1/\gamma$.
Also by (4),
$$
           W W^*=4+2c\tau(c),\qquad 4\le|WW^*|<6.             \tag{7}
$$
Here $\tau(c)$ is purely imaginary of magnitude below one.
We have $cw\le Z\le cw+4/(cw)$ by (4). Also
$Z\le\sqrt{w^2+4}\le\sqrt5 w$ since $w>1$ and $c<1$.
Together these give
$$
           w/x<|W|\le 7w,\qquad
           0<\left|\frac{W}{2cw}-1\right|
                   \le 3x^2/w^2.                             \tag{8}
$$
The nonzero imaginary part proves the strict inequality.
Each embedding gives either $(W,\gamma)$ or $(W^*,\gamma^*)$,
up to complex conjugation. This follows since the subgroup fixing
$\sqrt2$ consists of the independent changes of signs of $\theta$
and $\mathrm i$, and $\tau$ fixes both displayed elements.

Put $q=3+2\sqrt2$, $m=\lfloor\log w/\log q\rfloor$,
$w_0=w/q^m$ and $U=W/(2cw_0)$. We write $h$ for absolute
logarithmic Weil height. For all integers $r,s$,
$$
 h(U^r\gamma^s)\le |r m\log q+sR|+12L|r|.                   \tag{9}
$$
Indeed at each embedding the logarithms of the absolute values
of $W,\gamma$ differ from a common sign times $(m\log q,R)$
by at most $(3L,0)$ by (7)–(8). The finite contribution to
$h(W^r\gamma^s)$ is at most $3L|r|$ for $r\ge0$, since
$dx W$ is integral and $\gamma$ is a unit. The case $r<0$
follows by simultaneous inversion, which preserves the height.
Finally $h(w_0)\le\log(qx)<L$ by $1\le w_0<q$ and
$xw_0$ integral. Also $dc$ is integral and all conjugates of
$c$ have magnitude below one, giving $h(c)\le\log d\le2L$.
These estimates suffice for (9).

## 5. Using a reduced basis

A direct reduction by just a power of $\gamma$ can cost a
factor $R$ in each of two heights. To use it only once, take
the plane lattice
$$
       (r,s)\longmapsto (12L r,\ r m\log q+sR),
       \qquad r,s\in\mathbb Z .
$$
There is a basis with lengths $\ell_1,\ell_2$ satisfying
$$
  \ell_i\ge1,\qquad \ell_1\ell_2\le24LR
                        < S:=10^6 B L^5 .
$$
Indeed a shortest nonzero vector is primitive, so extend it to
a basis and subtract the nearest multiple from the second
vector. The resulting angle has sine at least $\sqrt3/2$.
The lower bound follows from the first coordinate or (6).

Suppose $m>S$, since otherwise (3) follows at once from
$e<xw$. Write $(r_i,s_i)$ for the integer basis coordinates,
and $D_i=U^{r_i}\gamma^{s_i}$. Then $h(D_i)\le2\ell_i$ by (9).
We have $|r_i|<m$ and $|s_i|\le3m^2$ by the two coordinates.
Since the integer determinant is $\pm1$, $U$ is a product of
powers of $D_1,D_2$ with exponents bounded by $3m^2$.

The principal logarithm of $U q^{-m}=W/(2cw)$ is nonzero
of magnitude at most $6x^2/w^2<\exp(-m)$ by (8) and $m>S$.
It is an integer linear form in principal logarithms of
$D_1,D_2,q,-1$ with coefficients of magnitude at most $20m^2$
after correcting whole turns. Omit any zero terms. Use
[Baker–Wüstholz][BW] with the
[same constants as in the one-orbit argument](sieve.md#2-the-exponent-bound).
The constant is below $3\cdot10^{21}$. The modified heights
are at most $50\ell_1,50\ell_2,20,4$, respectively, by the
degree bound eight and the principal logarithms. Hence
$$
 m < 10^{33} B L^5\log(20m^2),\qquad m<10^{37} B L^6 .
$$
For the second inequality use monotonicity of $m/\log(20m^2)$
and $\log(20(10^{37} B L^6)^2)<100L$ since $B\le x^2$.
Now $\log e<\log x+(m+1)\log q$ proves (3).

## 6. Counting by the corner

For each fixed $x$, solutions of $z^2-2y^2=-x^2$ with
$z,y>0$ lie in at most $d_2(x^2)$ branches, with $d_2$ the
usual divisor function. Indeed a principal ideal of norm $x^2$
has at most this many choices in $K$, by the same reasoning as
in §3. Two generators of norm $-x^2$ with positive first
embedding differ by a power of $q$. Normalize $(z+\sqrt2 y)/x$
to $[1,q)$ by one such power.

Thus for $z_3,y_3=e$ there are at most $d_2(x^2)$ choices of
$w_0$, and similarly for $z_1,y_1$. When $x<e$, their exponents
differ by at most one by the bound on $\beta$. Fix the two
branches and that difference. This fixes $\beta$.
When $x\ge e$ or $x>z_2$, the bounds $e\le x$ or $w^2<5x^2/2$
show there are $O(L)$ exponents for each individual branch.

In the remaining case there are only $O(L)$ possible successful
exponents $m$ per pair of branches and fixed difference as well.
To see this, use $T=q^{2m}$. By (4) the points
$$
 (T,q^m Z)=
 \left(T,\sqrt{c^2 w_0^2T^2+4T+(1-\beta^{-2})/w_0^2}\right)
$$
lie on a strictly concave graph wherever $T>0$ and the radicand
is positive. Twice differentiation gives a negative sign because
the leading and constant coefficients have opposite signs.
Thus three distinct exponents $m_1<m_2<m_3$ give a nonzero
determinant on the columns $q^m,q^{-m},Z$. Multiply that
determinant by $x/(4\sqrt2)$ to obtain a nonzero integer, since
the first two columns give minors $\pm2\sqrt2 V_{m_j-m_i}$
and $xZ=2z_2$. Subtract $cw_0$ times the first column from
the last. By (8) or the estimate just before it the new entries
have magnitude at most $4x q^{-m}$. The integer therefore has
magnitude at most
$$
                       6x^2 q^{m_3-2m_1}.
$$
Every interval $[H,3H/2)$ with $H\ge10L$ contains at most
two such exponents. The range up to $10^{37}x^2 L^6$ is covered
by $O(L)$ such intervals plus $O(L)$ small integers.
This gives $O(d_2(x^2)^2 L^2)=x^{o(1)}$ solutions.

An enumeration can generate the normalized seeds from the
$O(x)$ possible integer coefficients of $\sqrt2$ in $xw_0$
and a square check. Iterate powers of $q$ up to the exponent
bound, using the bounded differences above, and recover $z_2$
by (1). When $x\ge e$ use the shorter separate exponent ranges.
Thus at most $x^{2+o(1)}$ candidates suffice. This counts
candidates, not bit operations. The constant in (2) is too
large for a direct practical search.

[S]: https://math.mit.edu/classes/18.785/2018fa/lectures.html
[BW]: https://doi.org/10.1515/crll.1993.442.19
