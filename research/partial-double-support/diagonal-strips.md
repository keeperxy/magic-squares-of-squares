# Both shares on a common diagonal are below a twentieth

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $x=p^kq^\ell$ be one of the two largest coefficient corner
roots in a primitive magic square of nine distinct positive squares.
Suppose that the opposite corner root $z_t$ satisfies
$G=(x,z_t)=p^gq^h$ with $g,h>0$ and $p,q$ distinct primes.

**Theorem.** At all heights,
$$
              \boxed{20g<k,\qquad 20h<\ell.}
$$
In particular $k+\ell\ge42$ in this case.

The [finite rectangles](diagonal-twentieths.md) give the result
for at least one of the two shares. Here the corresponding
slope runs over a half-line. To treat it, we separate four
square classes in the coefficient of each low power of $v$.
After a common denominator is removed, checking a finite number
of coefficients proves that the **entire** series vanishes.
Thus even an arbitrarily large exponent carries no loss there.

## 1. Arithmetic setup

Exchange the primes if needed. The previous bound and the
[full-power exclusion](../full-double-support/) let us assume
$$
        \rho=k/g-1>19,\qquad 0<\sigma=\ell/h-1\le19
$$
for a contradiction. Take $z,v,Z_1,\ldots,Z_4$ as in the
[local calculation](diagonal-twentieths.md#1-the-two-local-variables).
At the chosen places above $p,q$ the orders of $(z,v)$ are
$(2g,2(k-g))$ and $(2h,2(\ell-h))$ respectively. Write
$$
 Z_a^2=1+c_a z+b_a zv+(c_a z+z^2)v^2,\qquad
 (c_a,b_a)=(-1,-4),(-1,-8),(1,-4),(-2,-2)
$$
in order. The initial signs are $(+,+,+,+)$ at $p$ and
$(+,-,\pm,\pm)$ at $q$. For products $Z_A$ use only subsets
$A$ with an even number of indices in $\{1,2,4\}$.

Use the reflected pairs of
[the rationality argument](diagonal-twentieths.md#2-an-odd-rational-number)
to write
$$
 H=z^{-m}v^{-b}P,\quad P=\sum C_{A,i,j}z^iv^jZ_A,
 \qquad i,j\ge0,\quad i\le2m-|A|,\quad j\le2b-|A|.
$$
The pairs make $H$ rational and integral away from $p,q$.
The sum of coefficients for $A=\varnothing$ is odd, also
checked below. Thus $H$ is nonzero.

## 2. The unbounded interval at the first prime

For a word $A$ define $d_3=[3\in A]$, $d_4=[4\in A]$. The
constant term in $v$ of $Z_A$ is a polynomial of degree at
most one times
$$
     L_{d_3,d_4}(z)=(1-z)^{d_4/2}(1+z)^{d_3/2}(1-2z)^{d_4/2}.
$$
Indeed the parity of the number of letters 1 and 2 is $d_4$.
The only possible extra factor is $1-z$ when both are present.
Set $D=(1-z)(1+z)(1-2z)$. For a fixed group $(d_3,d_4)$
the coefficient of $v^j$ in its part of $P$ has the form
$$
                   L_{d_3,d_4}(z)D^{-j} B_j(z),
                    \qquad \deg B_j\le 2m+4j .                  \tag{1}
$$
To see this, divide each radical by its constant term in $v$.
Expand the square root of
$$
           1+\frac{b_a zv+(c_a z+z^2)v^2}{1+c_a z}.
$$
At total $v$-degree at most $j$ the numerator degrees contributed
by these fractions sum to at most $j$, and at most $j$ linear
denominators occur. Clearing them with $D^j$ adds at most $3j$
to the degree. The original monomial and possible extra factor
together contribute at most $2m$.

For each $j<b$ the certificate verifies that the terms in each
of the four groups separately vanish through $z$-degree
$2m+4(b-1)$. The prefactor in (1) is a unit at zero. Therefore
all four polynomials $B_j$ vanish identically, for every $j<b$.
For $j\ge b$ we combine all four groups and require zero for
$$
               0\le i<m+L-19(j-b).                             \tag{2}
$$
Here and below $L$ is the positive integer in the table.
Only finitely many $j$ occur in (2). Every remaining term
satisfies $i-m+\rho(j-b)\ge L$, so $v_p(H)\ge2Lg$.

## 3. The bounded interval at the second prime

For an interval $[\alpha,\beta]$ with $\alpha>0$ we check that
$[z^iv^j]P=0$ at the indicated signs whenever
$$
                 i<m+L+\max(\alpha(b-j),\beta(b-j)).
$$
This gives $i-m+\sigma(j-b)\ge L$ by linearity. In the first
interval $(0,4]$ we instead impose vanishing for
$$
                  i<\max(m,m+L+b-j,m+L+4(b-j)).
$$
The last check stops before $j=\max(2b+2m-1,b+L)$.
Indeed $[z^i]P$ has degree at most $2b+2i$ in $v$ by the
radical equations, so for $i<m$ it is already exhausted
at that cutoff. This proves
$i-m+\sigma(j-b)\ge L\min(1,\sigma)$, using the endpoints
$0,1,4$. Consequently $v_q(H)\ge 2L\min(h,\ell-h)$ in every
interval. The series used in these two arguments converge at
the chosen places and are integral there since the primes are odd.

## 4. Certificate and real bound

The [data](diagonal-strips.txt) use the
[reflected coefficient format](diagonal-twentieths.md)
with each header giving $\alpha,\beta$, the four signs at $q$,
and $m,b,L$. The same
[real bound](diagonal-twentieths.md#4-the-real-estimate) gives
$|H|\le B$ by summing the absolute values of the coefficients
times
$$
 4^{|A|}\left\lceil\sqrt{10^{|u|}6^{|u-r|}}\right\rceil,\qquad
      u=2(i-m)+|A|,\quad r=2(j-b)+|A| .
$$
The final column is a strict upper bound on $B^{1/(2L)}$ for
all four choices of signs.

| Range of $\sigma$ | $m$ | $b$ | $L$ | Upper bound |
| --- | ---: | ---: | ---: | ---: |
| $(0,4]$ | 8 | 5 | 3 | 161000 |
| $[4,9]$ | 10 | 5 | 4 | 356000 |
| $[9,13]$ | 13 | 5 | 5 | 173000 |
| $[12,17]$ | 16 | 5 | 6 | 623000 |
| $[14,19]$ | 18 | 5 | 7 | 303000 |

We obtained the forms by solving the four separate systems in
(1) over the integers, then imposing (2) and the conditions at
$q$ on the combined kernel. Weighted lattice reduction gave
short vectors with odd constant-word sum. The
[verifier](diagonal-strips.py) needs only Python 3.9 or later.
It imports the polynomial expansion and reflection routines of the
[earlier verifier](diagonal-twentieths.py) and checks all twenty
blocks by exact arithmetic. It prints the header, the number of
expanded terms and the integer $B$ in each case.

~~~sh
python3 research/partial-double-support/diagonal-strips.py
~~~

Finally $M=(G,x/G)=p^gq^{\min(h,\ell-h)}>10^6$ by the
[small-denominator proof](small-diagonal.md). We have shown
$$
                 M^{2L}\le |H|\le B < (10^6)^{2L},
$$
a contradiction.
