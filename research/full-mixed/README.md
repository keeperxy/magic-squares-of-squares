# A side and a diagonal with one full prime power

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Suppose seven positive integers satisfy
$$
 x^2+z_i^2=2y_i^2\quad(i=1,2,3),\qquad
 z_1^2+z_2^2=x^2+z_3^2,\qquad z_3<x .
$$
Write $G_i=\gcd(x,z_i)$. For positive integer exponents $k,\ell,g$
assume
$$
 x=p^k q^\ell,\qquad A=p^g,\qquad B=q^\ell,\qquad
 g<k,\quad p,q\text{ distinct primes}.
$$

* **Full side.** The pattern $(G_1,G_2,G_3)=(B,1,A)$ is impossible.
* **Full diagonal.** For $(G_1,G_2,G_3)=(A,1,B)$ there are
  [only finitely many septuples](full-diagonal.md), with
  $\log\log x<10^7$ using natural logarithms.
  The elementary argument below gives $2A^4/5<B$ and
  $B^2<p^{2k-g}<99 A^2 B^2$.

These statements apply at either $x=c$ or $d$ in the
[two-prime problem](../progression-extension/two-primes.md).
Neither distinctness nor a further midpoint equation is needed.
The proof adapts the [full-side-pair argument](../full-side-pair/).
For the exclusion we retain a factor of four in the divisibility
and bound two real coordinates together.

## 1. Two kinds of coordinate divisibility

Let $i$ be the index with $G_i=A$ and $j$ the one with $G_j=B$.
In fact $G_2=1$ follows by reducing the corner identity at $p,q$.
Since $G_2=1$, the second midpoint equation forces $x$ odd and
makes $2$ a square modulo both primes. Thus $p,q\ge7$.
At the prime shared with $z_3$, the corner identity also makes
$-1$ a square, so this prime is $1\bmod8$ and at least 17.

Work in $\mathbf Q(\sqrt2)$ with
$$
 w_l=(Z_l+\sqrt2\,y_l)/x,\qquad Z_l=\pm z_l .
$$
Each $w_l$ is positive of norm $-1$, and changing its sign choice
inverts it. At the two places above $r^h\parallel x$ its orders
are $\pm(h-\operatorname{ord}_r G_l)$, normalized by
$\operatorname{ord}_r r=1$. Indeed after removing the common
power of $r$ from $Z_l\pm\sqrt2\,y_l$ their product is minus
the square of the reduced denominator. When that denominator
is divisible by $r$, their sum is a unit.

Choose signs on $w_2,w_j$ giving orders $-k,-k$ at one place
over $p$. Take the place over $q$ where $w_2$ has order $-\ell$
and choose $w_i$ to have order $\ell$ there. Put
$$
 u=\frac1{w_iw_2},\qquad v=\frac{w_2}{w_j},\qquad
 t=\frac{w_iw_2}{w_j^2},\qquad s=\frac{w_i}{w_2}=\frac{t}{v^2},
 \qquad R=tu=w_j^{-2}.
$$
These elements are positive of norm one, with orders
$$
 \begin{array}{c|rrrrr}
      &t&u&v&s&R\\ \hline
 p    &m&n&0&m&2k\\
 q    &0&0&-\ell&2\ell&0
 \end{array}
 \qquad \{m,n\}=\{g,2k-g\}.
 \tag{1}
$$
For such an element $W$ use the coordinates
$$
 C(W)=\frac{W+W^{-1}}2,\qquad
 D(W)=\frac{W-W^{-1}}{2\sqrt2},\qquad W=C(W)+\sqrt2 D(W).
$$
If its column is $(a_0,b_0)$, let $H=p^{|a_0|}q^{|b_0|}$. Then
$$
 HW=r+h\sqrt2,\qquad r,h\in\mathbf Z,\quad
 r^2-2h^2=H^2,\quad \gcd(rh,H)=1,\quad r>H .
 \tag{2}
$$
Indeed the coordinates have denominators supported on $p,q$
by the formulas for the $w_l$ and their inverses. At each
nonzero order one term in each coordinate has strictly smaller
order than the other. Also $W\ne1$ by (1), giving $r>H$.

The relevant identities for $\{a,b\}=\{1,2\}$ are
$$
 \begin{aligned}
  2 C(w_1/w_2) C(w_1w_2)&=C(w_3^2)+3,\\
  4 D(w_a/w_3) D(1/(w_aw_3))&=C(w_b^2)-3 .
 \end{aligned}                                                    \tag{3}
$$
Expand using $C(w_l^2)=1+2z_l^2/x^2$ and the corner identity.
For a pair of sides the two $C$ coordinates are below $3$.
For a side and the diagonal the two $C$ coordinates are below
$\sqrt6+\sqrt2<4$. Indeed each is at most
$(2y_a y_b+z_a z_b)/x^2$ for the corresponding indices $a,b$.
For two sides this is at most $1+(z_1^2+z_2^2)/x^2$ by twice
applying the arithmetic-geometric mean inequality. For a side
and the diagonal use $z_a<\sqrt2 x$, $y_a<\sqrt{3/2}\,x$ on
the side and $z_3,y_3<x$.

At $p$ apply (3) to the pair $2,j$. The factor involving
$w_2w_j$ has order $-2k$ and the right hand side has order
$-2(k-g)$. At $q$ apply (3) to $i,2$. The factor involving
$w_i/w_2$ has order $-2\ell$ and the right hand side is integral.
Thus in (2) we have the following divisibilities, with $N=p^n$.

| Pattern | $v$ with $H=B$ | $u$ with $H=N$ |
|---|---|---|
| Full side | $A^2\mid r$ | $B^2\mid h$ |
| Full diagonal | $A^2\mid h$ | $B^2\mid r$ |

Here are two elementary bounds for this table. Write $M$ for
the prime power whose square divides a coordinate. It is coprime
to $H$. The integers $(r+H)/2,(r-H)/2$ are positive and coprime,
with product $h^2/2$, since $r,H$ are odd, $h$ is even and
$\gcd(r,H)=1$.

* If $M^2\mid h$, then $M^4$ divides one of these factors.
  Hence $M^4<5H/2$ because $r<4H$.
* If $M^2\mid r$, then $M^2<H$. Indeed $r<3H$ and the odd
  quotient $r/M^2$ must be at least three. Otherwise $r=M^2$.
  Of the two coprime factors above, one is a square $a^2$
  and the other twice a square $2b^2$, with $a,b>0$. Thus
  $M^2=a^2+2b^2$ and $H=|a^2-2b^2|=|(M-2b)(M+2b)|$.
  The latter factors are coprime since $M$ is odd and
  $\gcd(a,b)=1$. As $H$ is a prime power, $|M-2b|=1$,
  whence $H=2M\pm1$. This contradicts $M^2<3H$ for $M\ge7$.

In particular $N>B>A$ in either case, forcing $n=2k-g$ and
$m=g$. We can therefore write
$$
 t=\frac{a+b\sqrt2}{A},\qquad
 u=\frac{c+d\sqrt2}{N},\qquad s=\frac{e+f\sqrt2}{AB^2}.
 \tag{4}
$$

## 2. Exclusion when the side is full

Here $i=3$, $j=1$. We have $A\ge17$ and
$$
                   A^2<B,\qquad B^4<5N/2 .                      \tag{5}
$$
Since $s=w_3/w_2$, the second identity of (3) gives
$$
 C(R)-3=-4D(s)D(u),\qquad ac+2bd-3AN=-4f\,d/B^2.
$$
As $b$ is even, $4d/B^2$ divides $ac-3AN$. Multiply by
$ac+3AN$ and use $c^2=N^2+2d^2$. Since $d$ is even,
$4d/B^2$ divides $2a^2d^2$, and since $N$ is odd and prime
to $d$ we get
$$
                    4d/B^2\mid a^2-9A^2 .                       \tag{6}
$$
Both sides are nonzero by (2).

Set $J=z_1^2/x^2<2$. We have $C(R)=1+2J$ and
$$
 C(s),C(u)\le 1+(z_2^2+z_3^2)/x^2<4-J .
$$
Consequently $C(s)+C(R)<7$ and
$$
 C(t)=2C(R)C(u)-C(Ru)
    <2(1+2J)(4-J)-1\le77/4<20 .
$$
The quadratic maximum is attained at $J=7/4$.
Now $t=R/u$ gives the real cancellation
$$
 C(t)-3=-4D(s)D(u)+C(R)(C(u)-1)-2D(R)D(u).
$$
Using $C(W)-1\le\sqrt2|D(W)|<C(W)$ for positive norm-one $W$,
$$
 |C(t)-3|\le 2\sqrt2\,(C(s)+C(R))|D(u)|<20|d|/N .
$$
Thus (6) implies
$$
 4|d|/B^2\le A^2 |C(t)-3|(C(t)+3)<460 A^2 |d|/N .
$$
Cancelling $|d|$ gives $N<115 A^2 B^2$. With (5) this yields
$A^2<575/2<17^2$, a contradiction.

## 3. When the diagonal is full

Here $i=1$, $j=3$, and §1 gives
$$
                  A^4<5B/2,\qquad B^2<N .
$$
The first identity of (3) reads
$$
 C(R)+3=2C(s)C(u),\qquad ac+2bd+3AN=2e\,c/B^2 .
$$
In particular $F=c/B^2$ is a positive odd integer dividing
$2bd+3AN$. It is not a square. Otherwise $c=M^2$ for
$M\ge B$, and the factorization in §1 gives $N=2M\pm1$,
contradicting $M^2<3N$. Since (2) gives $\gcd(c,N)=1$, the
factorization works for any odd $M$ when $N$ is a prime power.
Squaring the congruence
$2bd\equiv-3AN\pmod F$ gives
$-2b^2 N^2\equiv 9A^2N^2\pmod F$ by $2d^2=c^2-N^2$.
Hence
$$
 F\mid a^2+8A^2=(3a-4b)(3a+4b),\qquad N<F B^2<3N .
$$
In fact $F\equiv3a\pm4b\bmod16$ for both signs. All seven
roots are odd by the midpoint equations modulo four. Thus
$C(R)\equiv3\bmod16$ and $D(R)\equiv2\bmod4$, using odd
denominators. The latter means that exactly one of the even
integers $b,d$ is $2\bmod4$, since $AN D(R)=ad+bc$.
Hence $aF\equiv ac\equiv3\bmod16$ by $AN\equiv B^2\equiv1\bmod16$.
Also $a(3a\pm4b)=3A^2+2b(3b\pm2a)\equiv3\bmod16$.

Here $1<C(u),C(R)<3$, so $C(t)=2C(R)C(u)-C(Ru)<6C(u)-1<17$.
Retaining the factor $C(u)=c/N$ gives
$$
 \frac{N}{A^2 B^2}
     =\frac{F}{A^2 C(u)}
     \le\frac{C(t)^2+8}{C(u)}
     <36C(u)-12+\frac9{C(u)}<99 ,
$$
where the last expression is increasing on $[1,3]$.
This bound is compatible with $B^2<N$. The
[seven-root finiteness proof](full-diagonal.md) uses the square
of $(u+u^{-1})(s-s^{-1})$ to eliminate $q$.
For nine roots, the [two further midpoints](../side-diagonal/full-diagonal.md)
give $B^4<8AN$. Thus $B^2<792A^3$ and $A^8<25B^2/4$,
which would imply $A^5<4950<7^5$.
