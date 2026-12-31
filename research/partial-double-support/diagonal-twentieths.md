# A shared diagonal cannot take a twentieth of both exponents

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $x=p^kq^\ell$ be one of the two largest coefficient corner
roots in a primitive magic square of nine distinct positive integer
squares. Suppose both primes occur in the gcd
$G=(x,z_t)=p^gq^h$ with the opposite corner $z_t$.

**Theorem.** For every such grid,
$$
                          \boxed{\min(g/k,h/\ell)<1/20.}
$$

We use the [one-seventh bound](diagonal-sevenths.md) and the
[small-denominator obstruction](small-diagonal.md)
$$
                    M=\gcd(G,x/G)>10^6 .                         \tag{1}
$$
The proof adapts the [Laurent forms for a common side](side-twentieths.md).
Three radicals now have leading square $-1$. We use an even number
of these in each term, and in the asymmetric range allow different
initial signs at the two primes.

## 1. The two local variables

The powers in $G$ are strictly partial by the
[full-power exclusion](../full-double-support/). The two other
corner roots $z_i,z_j$ are coprime to $x$ and
$$
 z_i^2+z_j^2=x^2+z_t^2,\qquad
 x^2+z_a^2=2y_a^2\quad(a=i,j,t),\qquad
 2r_a^2=z_a^2+z_t^2\quad(a=i,j).
$$
Both $p,q$ are $1\bmod8$. Each sees both 2 and $-1$ as squares.

Suppose to the contrary that both shares are at least $1/20$.
Order the primes so that
$$
                0<\ell/h-1\le k/g-1\le19 .
$$
In particular $k/g-1>6$ by the one-seventh bound. We use two
closed ranges, allowing a common endpoint.

| Range | $k/g-1$ | $\ell/h-1$ |
| --- | --- | --- |
| Both high | $[5,19]$ | $[5,19]$ |
| Mixed | $[5,19]$ | $(0,5]$ |

Take $w_a=(\pm z_a+\sqrt2\,y_a)/x$ of norm $-1$. Choose
the signs so that $w_i,w_j$ have their poles at the pole of
$w_t$ over $q$. Their poles over $p$ are then opposite by the
[primitive factorization](README.md#1-proof-of-lemma-1).
Choose $i$ to have its pole at the pole of $w_t$ also over $p$.
This orientation may be chosen afresh after ordering the primes.
At either chosen pole of $w_t$, let $s$ be the order of $G$
and $w$ the order of $x/G$. Define
$$
     z=(w_t/w_i)^2,\qquad v=w_t^{-2},\qquad d=zv=w_i^{-2}.
$$
The orders of $w_t,w_i$ are $-w,-w-s$, so
$\operatorname{ord} z=2s$ and $\operatorname{ord} v=2w$.
The slope $w/s$ is just the corresponding entry in the table.

Allow four independent signs and write
$$
 (Y_1,Y_2,Y_3,Y_4)=
      \frac2{xw_i}(\pm z_j,\ \pm\sqrt2 y_j,\ \pm\sqrt2 r_i,\ \pm\sqrt2 r_j).
$$
At each place choose a local square root $\iota$ of $-1$.
Put $Z_a=Y_a/\iota$ for $a=1,2,4$, and $Z_3=Y_3$.
Then
$$
 \begin{aligned}
 Z_a^2&=1+z(c_a+b_a v+c_a v^2)+z^2v^2,\\
 (c_a,b_a)&=(-1,-4),\ (-1,-8),\ (1,-4),\ (-2,-2)
                  \quad\text{in order}.
 \end{aligned}                                                   \tag{2}
$$
Indeed $4z_i^2/(xw_i)^2=(1-d)^2$ and
$4z_t^2/(xw_i)^2=z(1-v)^2$. Thus
$Y_1^2=-1-d^2+z(1+4v+v^2)$ and $Y_2^2=Y_1^2+4d$.
The two extra means give the last two expressions.

Choose the four signs to give every $Z_a$ constant term $+1$
at the place over $p$. At the place over $q$ choose $\iota$
to give $Z_1$ constant term $+1$. The constant term of $Z_2$
there is $-1$. In fact the signed ratio of the endpoint to
$\sqrt2$ times the midpoint in $w_j$ reduces to $-1$ over $p$
and $+1$ over $q$, since $w_j$ has a zero and a pole respectively.
Thus $Z_1/Z_2$ changes sign. We allow all four possibilities
$\eta=(+,-,\pm,\pm)$ for the vector of signs at $q$.

## 2. An odd rational number

For a subset $A$ of the four indices, put $a=|A|$ and use only
products with $e=|A\cap\{1,2,4\}|$ even. At both places
$$
 Z_A=\prod_{t\in A} Z_t=(-1)^{e/2}\prod_{t\in A}Y_t
                        \quad\text{lies in }\mathbf Q(\sqrt2).
$$
The right side is independent of the chosen square root of $-1$.
Conjugation in this real field inverts $z,v$ and sends
$Z_A$ to $\epsilon_A Z_A/d^a$ for
$\epsilon_A=(-1)^{[1\in A]}$. Indeed $\bar w_i=-1/w_i$,
and only the numerator of $Y_1$ lacks a factor $\sqrt2$.

For integers $m,b>0$ form
$$
  H=z^{-m}v^{-b}P,\qquad P=\sum_{A,i,j} C_{A,i,j} z^iv^j Z_A .
$$
Use integral coefficients and pair the terms by
$$
       I=2m-a-i,\qquad J=2b-a-j,\qquad
       C_{A,I,J}=\epsilon_A C_{A,i,j},\qquad i,j,I,J\ge0.       \tag{3}
$$
A fixed term occurs once. This makes $H$ rational. At all
finite primes outside $p,q$ it is integral since the $w$'s are
units there. At 2 every $w_a^2$ is one modulo two by oddness
of $x,z_a$. Each nonempty product $Z_A$ vanishes modulo two.
The sum of the coefficients with $A$ empty is checked to be
odd, so $H\ne0$.

## 3. Orders from two expansions

For each range and each sign choice the
[coefficient file](diagonal-twentieths.txt) gives one form
and a positive integer $L$. Expand the products in (2) by
using the specified local signs. These power series have
coefficients integral at both odd primes. We require vanishing
of $[z^iv^j]P$ for $0\le i<I_j$ as follows.

* At a place with slope in $[5,19]$, use
  $I_j=\max(0,m+L+5(b-j),m+L+19(b-j))$.
  This is zero from $j=b+\lceil(m+L)/5\rceil$ onwards.
* At a place with slope in $(0,5]$, use
  $I_j=\max(m,m+L+b-j,m+L+5(b-j))$.
  Test only $j<\max(2b+2m-1,b+L)$. Indeed $[z^i]P$ has
  degree at most $2b+2i$ in $v$ by (2) and (3). Thus no
  term with $i<m$ can occur beyond this test, and $I_j=m$
  there.

For high slopes the remaining exponents satisfy
$(i-m)s+(j-b)w\ge Ls$ by linearity. For low slopes the
bound is $L\min(s,w)$. To see the latter, if $j\le b$ use
$w\le5s$. Otherwise both $i\ge m$ and $i+j\ge m+b+L$.
Since the orders of $z,v$ are $2s,2w$, this proves
$$
                             H\in M^{2L}\mathbf Z.                \tag{4}
$$

## 4. The real estimate

At the positive real embedding $w_i^{\pm1}<\sqrt{10}$ and
$w_t^{\pm1}<\sqrt6$, since $z_i<\sqrt2 x$ and $z_t<x$.
Each $|Y_a|<4/w_i$. Put $u=2(i-m)+a$ and $r=2(j-b)+a$.
A term without its coefficient is bounded in absolute value by
$$
       4^a w_t^{\,u-r}w_i^{-u}\le4^a\sqrt{10^{|u|}6^{|u-r|}}.
$$
Round the square root upwards, multiply by the absolute
coefficient and sum over all terms including their reflections.
Call the result $B$. The following bounds on $B^{1/(2L)}$
are rounded upwards.

| Range | Signs | $m,b,L$ | Terms | Upper bound |
| --- | --- | --- | ---: | ---: |
| Both high | `+-++` | 10,3,4 | 275 | 4765 |
| Both high | `+-+-` | 10,3,4 | 276 | 3582 |
| Both high | `+--+` | 12,3,5 | 461 | 47569 |
| Both high | `+---` | 12,3,5 | 462 | 34900 |
| Mixed | `+-++` | 11,3,4 | 804 | 439396 |
| Mixed | `+-+-` | 11,3,4 | 804 | 263043 |
| Mixed | `+--+` | 11,3,4 | 804 | 664369 |
| Mixed | `+---` | 11,3,4 | 804 | 408795 |

In particular $0<|H|\le B<(10^6)^{2L}$, contradicting
(1) and (4). This proves the theorem.

## Reproduction

Run the [verifier](diagonal-twentieths.py) with Python 3.9 or
later from the repository root.

~~~sh
python3 -B research/partial-double-support/diagonal-twentieths.py
~~~

A block starts with its range, signs at $q$, and $m,b,L$.
Each subsequent line gives the digits of $A$ (a dash for the
empty subset), $i$, and $C_{A,i,0},C_{A,i,1},\ldots$ up to
the last listed index. All other coefficients follow by (3)
or are zero. The verifier checks both expansions after $z=4u$
by multiplying radicands and taking their formal square root
by coefficient comparison. The tested regions are closed under
decreasing either index. It also checks parity, full coverage
and the strict bound on $B$ by integer arithmetic. To find the
forms we used weighted lattice reduction in the kernel of the
linear conditions. Verification needs only the supplied coefficients.
