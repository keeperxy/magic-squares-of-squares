# A numerical height bound for two partial sides

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Under the seven-root hypotheses of the
[finiteness theorem](finiteness.md) one has
$$
                   \boxed{x<\exp\!\big(\exp(10^{10})\big)} .
$$
This gives a concrete, very large upper bound. It does not
decide whether any septuple exists. The two additional
midpoints of a full nine-square array are not used.

We use [the two supports and their trace bounds](README.md),
the [discriminant approximations](unbounded.md), the
[two gaps](finiteness.md), and the [Runge argument](runge.md).
The numerical estimates here replace the compactness and
enumeration steps in the latter. Neither Faltings's nor
Siegel's theorem enters this proof.

## 1. The division into ranges

All logarithms are natural. We use $H(t)$ for the absolute
logarithmic height, reserving $h$ for the exponent in $B=q^h$.
Recall the notation
$$
 \begin{gathered}
    A=p^g\ge B=q^h,\qquad \rho=2k/g-1,\quad \beta=2\ell/h-1,\\
    (m,n)=(g,2k-g)\ \text{or}\ (2k-g,g),\quad j=2\ell-h,\quad
    A_0=p^m,\qquad \alpha=n/m .
 \end{gathered}
$$
At the selected places over $p,q$ the orders of $(X,u,v)$
are $(m,n,0)$ and $(h,0,j)$ respectively. They are negated
at the conjugate places. All coordinates are units elsewhere
and their real sizes and reciprocals are bounded by 16.
By the trace bound (3) of the finite-share proof,
$$
 \begin{aligned}
      (j-h)\log q&\le 2(m+n)\log p+ 2\log(257\cdot256+1),\\
      2\log x&\le 3(m+n)\log p+2\log B+24 .                     \tag{1}
 \end{aligned}
$$

First let $\log A<10^4$. Use the squarefree quartic $f$
in [§3 of the discriminant argument](unbounded.md) with
variable $t=u$ and fixed $X$ for two changes, or variable
$t=X$ and fixed $u$ for one change. In both cases the fixed
coordinate has height at most $\log A+\log16$.
The equation is
$$
       f(t)=\big((1+X^2-X^2u^2)v-3Xu\big)^2 .
$$
In [Bérczes, Evertse and Győry, Theorem 2.2](https://arxiv.org/pdf/1301.7168#page=4)
take degree four over $\mathbf Q(\sqrt2)$ and the six
places consisting of both real places and those above
$p,q$. The coordinates and coefficients are integral
elsewhere. The product of the finite prime norms is
$Q_S=p^2q^2\le e^{40000}$. The coefficient height with
one adjoined is at most $4(\log A+\log16)+\log8<41000$
by the quartic formulas. Thus their bound gives
$$
 H(t)\le
    96^{212\cdot4^4\cdot6}\,8^{8\cdot4^3}
        \exp(20\cdot4^3\cdot40000+50\cdot4^4\cdot2\cdot41000)
            <\exp(2\cdot10^9).
$$
Now $(m+n)\log p\le2H(t)+\log A$ by the orders.
Equation (1) proves the stated bound in this range.

Otherwise $\log A\ge10^4$. By the
[explicit two-gap thresholds](runge.md#two-explicit-thresholds)
we have $\rho<10^7$. It remains to treat
$$
                   10^{-7}\le\alpha\le10^7,\qquad \beta>1 .
$$
For all remaining estimates put $L=10^{100}$.
We will get $\log x<L^{1000}$ in this range.

## 2. Two elimination equations of bounded size

Write $E$ for the polynomial
$$
     (1+X^2)(u^2+v^2)-1-6Xuv-X^2u^2v^2 .
$$
If $\log A_0\le L^{100}$ then (1) finishes the proof.
Assume $\log A_0>L^{100}$. We apply the order construction
of [§2 of the finite-share proof](README.md) directly at
the actual weights. Set
$$
      D=10^{20},\quad I=\lfloor D/\alpha\rfloor,\quad
      M=3+2\cdot10^7 .
$$
For $\beta\le12M$ use the box of absolute exponent bounds
$D,I,J$ in $X,u,v$, with $J=\lfloor D/\beta\rfloor$.
For $\beta>12M$ replace the last index range by $\{0,1\}$.
There are fewer than $10^{70}$ monomials in either box.
Choose a maximal subset independent modulo $E$.

Use rational coefficients. At the chosen $p$-branch impose
weight at least $D/3$ on the expansion of the polynomial
and of the polynomial with all exponents negated. Each
costs at most
$$
        \frac{(7D/3+1+\alpha)^2}{2\alpha}<3D^2/\alpha
$$
equations, by covering the index points of the triangle
with unit squares. In the first box impose the analogous
conditions at the $q$-branch with weight $\beta$.
The available dimensions in the two cases are
$$
 \begin{aligned}
    8(DI+DJ+IJ)+2 &>7D^2(1/\alpha+1/\beta),\\
    2(2D+1)(2I+1)&>7D^2/\alpha .
 \end{aligned}
$$
Thus there is a nonzero solution in either case.

For clarity, the integer matrix used here has entries of
absolute value less than $e^L$ after clearing denominators.
Indeed all necessary series indices after shifting the lower
bounds to zero have total degree below $R=10^{30}$. For
the expansion of $v$ use the quadratic formula with numerator
$3Xu\pm\sqrt{\Delta}$, where
$$
     \Delta=1+X^2+(6X^2-1-X^4)u^2+X^2(1+X^2)u^4 .
$$
The denominator is $1+X^2-X^2u^2$. For $1/v$ use the
other sign and denominator $(1+X^2)u^2-1$. The transposed
formulas apply at $q$. The binomial and geometric series
through total degree $R$ have, after multiplication, coefficient
sum at most $1000^R$ and common denominator $4^R$.
Here $\|\Delta-1\|_1\le11$ and the two geometric series use
polynomials of coefficient sum two. Raising a truncated series
to powers at most $10^{27}$ permits the single common
denominator $4^{R\,10^{27}}$ and gives the asserted bound.

By minors we can therefore take an integral Laurent form $F$
with $\log\|F\|_1<L^3$. Its two real absolute values are below
$\exp(L^4)$. In the first box a nonzero value would have norm
at least $(A_0B)^{2D/3}$. In the second box the lower bound
is $A_0^{2D/3} B^{-2D-\beta}$. By (1),
$$
    (2D+\beta)\log B
       \le (1+2D/(12M))(M\log A_0+24),
$$
so the second lower bound is also larger than $\exp(2L^4)$.
Thus $F=0$ at the given point.

Multiply by a monomial to clear negative exponents. The new
polynomial has total degree below $L$ and is coprime to the
irreducible polynomial $E$. Its resultants with $E$ eliminating
$v$ and $u$ are nonzero integer polynomials in $(X,u)$ and
$(X,v)$ respectively, both vanishing at our point. Their
degrees are below $L^3$ and the logarithms of their coefficient
sums below $L^5$ by the Sylvester determinants.

## 3. A single component of controlled height

At the chosen place above $p$, two monomials of the first
resultant tie at minimum order. Since
$m\log p>L^{100}$ and $n\log p>L^{99}$, their two index
differences are nonzero and of opposite signs. Dividing by
their gcd gives positive coprime $a,b\le L^3$ with
$$
                   |bm-an|\log p\le L^5 .                      \tag{2}
$$
If $\log B>L^{100}$ the second resultant likewise gives
positive coprime $c,d\le L^3$ with
$|dh-cj|\log q\le L^5$. In this case use the positive
real roots $U^b=u$, $V^d=v$ and put
$$
                         \mu=X U^{-a}V^{-c}.
$$
If $\log B\le L^{100}$ use $U^b=u$, $V=v$, $d=1$, $c=0$
and $\mu=X U^{-a}$. In either case
$$
                        H(\mu)<L^{102}.
$$
Indeed (2) bounds the total contribution over $p$ by $L^5$,
and the contribution over $q$ is at most $L^5$ or $L^{100}$.
At infinity the bound is $(1+a+c)\log16$.
The fields of the extracted roots can vary. All ensuing
estimates use absolute heights.

For $c>0$ the exponents meet the strict inequalities of
[§3 of the Runge proof](runge.md). To see the numerical
margin, §7 of the finite-share proof gives
$A^7\le10^{50}(p^k/A)^{10}$. In that argument one may take
$C\le16N$, $I\le9N/A^4$, $J\le9N$ and $|Y|\le30P^2$.
The difference of squares gives
$\sqrt N\le300(P/A)^2 B$, and $B^4\le9P^2/A$ by the
transposed trace. These bounds suffice for the displayed
constant. As $\log A>L^{99}$, we get $\rho>2.3$.
For $c>0$ the transposed estimate in the two-change case,
or $s>r$ in the one-change case, gives $\beta>2.3$.
The errors in the slope comparisons from (2) and its
transpose are below $L^{-90}$.

Choose any geometrically irreducible component through our point of
$$
         E(\mu U^a V^c,U^b,V^d)=0 .                             \tag{3}
$$
For $c>0$ neither coordinate can be constant on that
component, since setting the other to zero would force
$u^2=1$ or $v^2=1$ at the given point. For $c=0$ the
irreducibility argument in §2 of the Runge proof works
unchanged since $\mu$ has positive order at the chosen
place over $q$. The degree of (3) is below $L^4$.
Sections 1–4 of the Runge proof give two functions of the
separate coordinates with a common pole on the normalization.
This argument uses the boundary of the component and applies
even if our point is singular. We may choose any lift of our
point to the normalization. Up to exchange the functions are
$$
     U^{\pm1},\quad V^{\pm1}
          \qquad\text{or}\qquad
     U^{\pm1},\quad 1/(V^d+\epsilon)
$$
with the sign and direction chosen there. At every finite
place at least one is integral at our point. At every
infinite place at least one has absolute value at most 16.

Raise each function to the pole order of the other at
that common pole. These positive powers are at most $L^8$
by the degrees of the coordinate maps and of the functions.
Call the results $z,w$. They have equal pole orders there.
At our point the two values are finite, since $u,v$ have
nonzero orders at their supporting primes. At any place
we have
$$
    \log^+\min(|z|,|w|)\le
     \begin{cases}
         0 &\text{at finite places},\\
         L^9 &\text{at infinite places}.
     \end{cases}                                               \tag{4}
$$

## 4. The plane equation

Let $R(z,w)=0$ be the irreducible plane equation of the
image of the component in §3. We use the bounds
$$
                D_1=\deg R\le L^{65},\qquad H(R)\le L^{200},   \tag{5}
$$
where polynomial height is the absolute projective height of
its coefficient list. Here are details of the elimination
estimates used in (5) and below.

For a list of polynomials use the height of all coefficients
together with one. A determinant of size $l$ with entries
from such a list of height $B$, each having at most $m_0$
terms and degree at most $d_0$, has degree at most $l d_0$
and coefficient height with one at most
$$
                     l(B+\log l+\log m_0).
$$
This follows at finite places by the maximum norm and at
infinity by the coefficient sum. The estimate also holds
simultaneously for all minors of size at most $l$.

In (3) the coefficient height with one is below $L^{103}$
by the bound on $\mu$. The two coordinate equations
obtained on clearing denominators of $z,w$ have degrees below
$L^{12}$ and logarithmic coefficient sums below $L^{10}$.
The first Sylvester determinant eliminates $U$ and has
degree below $L^{30}$ and coefficient height with one below
$L^{120}$. The second eliminates $V$ and gives degree below
$L^{65}$ and coefficient height with one below $L^{160}$.
Both results are nonzero because the coordinate equations
use separate variables, with coprime numerator and denominator
and independent indeterminates $z,w$.

For the factor bound, substitute $z=t$, $w=t^{n+1}$
where $n$ is the degree of the second result. The coefficients
of the polynomial and each factor separately are preserved,
and the univariate degree is at most $n(n+2)$. In one variable
the height of a factor of a polynomial of degree $N$ is at
most the height of the polynomial plus
$N\log 2+\log(N+1)$. At a finite place the coefficient
maximum is multiplicative. At infinity the leading absolute
coefficient times the product of $\max(1,|\alpha|)$ over
the roots is multiplicative, at most the coefficient sum
by Jensen's formula, and within a factor $2^N$ of bounding
each coefficient by expansion. Adding the inequalities and
using nonnegativity of the complementary factor height proves
the stated estimate and hence (5).

## 5. A polynomial bounded at every place

Homogenize $R$ in coordinates $[z:w:t]$. By the equal
pole orders in §3 the projective closure contains a point
at infinity with both $z,w$ nonzero. Thus the sum of
the multiplicities of the two axis points $[1:0:0]$ and
$[0:1:0]$ on the plane curve is at most $D_1-1$.
Indeed each multiplicity is at most the multiplicity
in the restriction of the equation to the line at infinity.
Use multiplicity zero at a point off the curve.

Take $N=D_1^2+1\le L^{131}$ and homogeneous forms $G$ of
degree $N$ modulo the equation. Their dimension is
$$
   \binom{N+2}{2}-\binom{N-D_1+2}{2}
       =D_1N-D_1(D_1-3)/2 .
$$
In each of the two affine charts $z=1$ and $w=1$ impose
that $G$ agrees with a multiple of $R$ through total
degree $N-1$ at the origin of that chart. At a point of
multiplicity $m_1$ this costs at most $m_1 N$ conditions.
Indeed multiplication by the local equation modulo terms
of degree at least $N$ is injective on polynomials of
degree below $N-m_1$, by addition of initial orders.
The remaining codimension is
$\binom{N+1}{2}-\binom{N-m_1+1}{2}\le m_1N$.

The two conditions together therefore leave dimension
at least $N-D_1(D_1-3)/2>1$. Choose $G$ such that
$G(z,w,1)$ is nonconstant on the curve. For bounds,
scale $R$ to have one coefficient one. Include the two
local multipliers of degree below $N$ as unknowns in
the system. It has fewer than $L^{264}$ rows and columns.
By (5) and the minor estimate its kernel has a spanning
set with each vector of coefficient height with one at
most $L^{500}$. Indeed one may use a maximal invertible
minor and Cramer's rule, clearing its determinant. Choose
a member with nonconstant image.

Write $y_0=G(z,w,1)$ at our point. In the chart $z=1$,
subtract the multiple of $R$ just obtained from $G$.
All remaining terms $c_{ij}w^i t^j$ have $i+j\ge N$
and total degree at most $N+D_1$. At the point in the
original affine coordinates they contribute
$$
                        c_{ij} w^i z^{N-i-j}.
$$
Use this representation when $|z|\ge\max(1,|w|)$,
and the transposed one for a dominant $|w|$. When both
are at most one use $G$ directly. By (4) all variable
factors are bounded by one at finite places and by
$\exp((N+D_1)L^9)$ at infinity. The two remainders and
$G$ together have coefficient height with one below
$L^{505}$ by (5) and the multiplier bounds. Thus
$$
                             H(y_0)<L^{510}.
$$

The resultants of $R$ and $G(z,w,1)-y_0$ eliminating
either coordinate are nonzero by nonconstancy. The
determinant estimate bounds their coefficient heights
by $L^{700}$. A root of a univariate polynomial has
height at most its coefficient height plus $\log 2$
by the local root bound. We get $H(z),H(w)<L^{701}$
and hence $H(U),H(V)<L^{702}$ by the coordinate
formulas. Finally
$$
    \log x\le H(X)+H(u)+H(v)
        \le H(\mu)+(a+b)H(U)+(c+d)H(V)<L^{1000}.
$$
The first inequality uses the finite orders in §1.
Since $L^{1000}<\exp(10^{10})$, this completes the bound.
