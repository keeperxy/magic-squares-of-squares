# A single partial diagonal has share below one fifteenth

**2026-12-31. Proposed computer-assisted proof, AI-generated and
unrefereed.** In a primitive magic square of nine distinct positive
squares, take either of the two largest coefficient corner roots
$x=c,d$ in [coefficient order](../progression-extension/). These
corners are side midpoints in the usual magic order. Suppose
$$
 x=p^k q^\ell,\qquad \gcd(x,z_i)=\gcd(x,z_j)=1,\qquad
                  \gcd(x,z_b)=G=p^g>1
$$
for distinct primes $p,q$, with $z_i,z_j$ the two neighboring
corner roots and $z_b$ the opposite one.

**Theorem.** For either norm sign in the
[diagonal factorization](../partial-diagonal/),
$$
                         \boxed{15g<k.}
$$

The [height argument](height.md) treats all remaining ratios at once.
It gives $\log\log x<3000000$ with natural logarithms, hence effective
finiteness in this case. The bound is far too large for enumeration.
At the other end the [divisors of the short ratio](../single-side/diagonal.md)
and a [finite residue certificate](../single-side/odd-diagonal.md)
give $G\ge5329$, with $p>100000$ whenever $g$ is odd.
[A comparison of three exponent classes](../single-side/matching.md)
then raises the general lower bound to $G\ge7921$.

**Stronger result.** The [two-exponent sieve](../single-side/diagonal-lifts.md)
uses the theorem here and the [finite-place bound](../single-height/)
to give $G>10^8$. Then [two further Laurent forms](longer.md)
give $30g<k$. [A single further form](forty.md) yields
$83g<2k$. These improvements apply after the proof below.
On the fixed curve, [the spaces of functions with small poles](simple-poles.md)
explain the triple pole in the height proof. The [three square classes](square-classes.md)
remain independent upon specialization.

The proof removes $q^\ell$ from the denominators of **two more
square roots**, using both side midpoints away from $x$. This
gives an eight-column expansion at a prime above $p$. A family
of Laurent polynomials then bounds $G$ throughout the range
$1\le k/g\le15$. What remains is a finite calculation with two
norm-one elements, independent of $q$ and $\ell$. There is no
input height bound. The method of cancelling a range of weights
at once follows the [two-side argument](../paired-pade/separation.md)
and the work of [Christian (keeperxy)](https://github.com/keeperxy/magic-squares-of-squares/blob/bbe65030dbc6a426c7478107b20469844f39364d/research/progression-extension/two-sides.md).

## 1. Two ratios supported at one prime

The grid equations used below are
$$
 x^2+z_m^2=2y_m^2\quad(m=i,j,b),\qquad
 z_i^2+z_j^2=x^2+z_b^2,\qquad
 z_m^2+z_b^2=2r_m^2\quad(m=i,j).
$$
Here $z_b<x$ and $1\le g\le k$. The primitive midpoint equations
force $x$ odd and both primes to split in $K=\mathbf Q(\sqrt2)$.
In addition $-1$ is a
square modulo $p$, by the corner identity, so $p\equiv1\bmod8$.

Choose
$$
 w_m=(\pm z_m+\sqrt2\,y_m)/x>0,\qquad w_m\bar w_m=-1
$$
with the endpoint signs giving the same orders at the two
places over $q$ for all three elements. Indeed changing a sign
inverts $w_m$. The two factors $\pm z_m\pm\sqrt2\,y_m$ with
opposite signs on the square root have product $-x^2$.
At a prime dividing $x$, divide both factors by the common
prime power first. At least one of the resulting factors is a
unit at each place, since their sum and difference recover the
reduced coordinates up to units. Thus the orders of $w_m$
over $q$ are $\pm\ell$ and those over $p$ are $\pm k$ for
the two primitive lines and $\pm(k-g)$ for the diagonal,
including zero when $g=k$. Put
$$
 X=w_b/w_i,\qquad W=w_j/w_b,\qquad V=XW=w_j/w_i,\qquad
                    \rho=2k/g-1 .
$$
These are positive norm-one elements supported only above $p$.

Put $w_*=\sqrt2+\sqrt3$, $\lambda=1+\sqrt2$. Each $w_m$
and its inverse is below $w_*$ since $z_m<\sqrt2 x$.
For $w_b$ the bound is $\lambda$. In particular
$$
 X+X^{-1},\, W+W^{-1}<8,\qquad V+V^{-1}<6.
$$
For the first two use $\lambda w_*+1/(\lambda w_*)<8$.
For the last use $2y_i y_j+z_i z_j\le x^2+z_i^2+z_j^2<3x^2$.
In particular $w_i,w_j$ have opposite orders at $p$. Otherwise
$V$ would be a totally positive unit. It is different from one
by distinctness, and every such unit has trace at least six.
After interchanging $i,j$ if necessary, choose the place where
$w_i,w_j,w_b$ have orders $-k,k,-(k-g)$. Then $X,W,V$ have
orders $g,\rho g,2k$ there, and opposite orders at the conjugate
place.

## 2. Two further midpoints with no denominator at q

Define
$$
 \begin{aligned}
 A&=1-X^2+V^2,& B&=1-W^2+V^2,\\
 U&=w_i^2+w_j^2-w_b^2-3,& L&=VU .
 \end{aligned}
$$
Since $w_m^2+w_m^{-2}=2+4z_m^2/x^2$, we have $\bar U=-U$.
Writing $S=w_iw_j$ gives
$$
        3V+L=SA,\qquad 3V-L=B/S,\qquad L^2=9V^2-AB.             \tag{1}
$$
Thus $L$ is integral away from $p$. For independent choices of
signs set $e_m=\pm2\sqrt2\, r_m/x$ for $m=i,j$, and put
$$
 \begin{aligned}
 Y_i&=B e_i/w_i,&Y_i'&=V A e_i w_i,\\
 Y_j&=A e_j w_j,&Y_j'&=V B e_j/w_j,\\
 Z&=Y_iY_j=Y_i'Y_j'.
 \end{aligned}
$$
The last equality uses $w_j/w_i=V$. All four $Y$ are integral
away from $p$. In fact, where all $w_m$ have order $-\ell$ at
$q$, (1) gives $\operatorname{ord} A\ge2\ell$. At the conjugate
place $\operatorname{ord} B\ge2\ell$. These orders compensate
both the possible poles of $e_i,e_j$ and those of the factors
$w_m^{\pm1}$. At every other prime away from $p$, integrality
follows directly from the definitions.

Use $e_m^2=w_m^2+w_m^{-2}+w_b^2+w_b^{-2}-4$ to obtain
$$
 \begin{aligned}
 Y_i^2&=B^2(1+X^2)+(V^2+W^2)(3V-L)^2-4VB(3V-L),\\
 Y_j^2&=A^2(1+W^2)+(V^2+X^2)(3V+L)^2-4VA(3V+L),\\
 Y_i'&=(3V+L)Y_i/B,\qquad Y_j'=(3V-L)Y_j/A.                  \tag{2}
 \end{aligned}
$$
For example $B/w_i^2=V(3V-L)$, giving the first identity.
At the chosen place $A,B$ are units, $L^2$ reduces to $-1$
and each unprimed $Y$ has square reducing to one. Choose the
root $\iota^2=-1$ in $\mathbf Z_p$ that agrees with $L$
modulo $p$, and the signs of the two $e_m$ so that $Y_i,Y_j$
both reduce to one. Equations (1)–(2) define convergent
power series in $X,W$ with coefficients in
$\mathbf Z[1/2,\iota]$, taking the indicated constant terms.
All divisions are by series with unit constant term or by
powers of two. Either choice of $\iota$ is covered by the
formal coefficient identities.

## 3. Reflection, size and order

Use the eight columns, indexed from zero,
$$
 f=(1,L,Y_i,Y_i',Y_j,Y_j',Z,LZ),\qquad
 c=(0,2,3,3,3,3,6,8).
$$
Let $\pi$ swap $2,3$ and $4,5$, fixing the other indices.
Write $\epsilon_t=-1$ for $t=1,7$ and $+1$ otherwise. Then
$$
     \bar f_t=\epsilon_t V^{-c_t} f_{\pi(t)} .
$$
In a Laurent polynomial $F$ use each term $d X^a W^b f_t$
together with its reflection
$d\epsilon_t X^{-a-c_t}W^{-b-c_t}f_{\pi(t)}$, counting a fixed
term once. A fixed index with negative sign must have coefficient
zero. With integral coefficients $d$ this puts
$F\in\mathbf Z[1/p]$.

The [signed sum estimate](../progression-extension/partial-side.md#1-the-two-factors)
gives $|U|<6\sqrt2$ by Cauchy–Schwarz. Also $|e_m|<2\sqrt3$.
At the positive real embedding one has
$$
 \frac{|f_t|}{V^{c_t/2}}\le H_t,\qquad
                  H=(1,9,138,138,138,138,756,6804).
$$
Indeed the four normalized $Y$ are products of $3\pm U$,
$e_m$ and $S^{\pm1/2}$ with $S^{\pm1/2}<w_*$. For the seventh
column use $Z/V^3=(9-U^2)e_i e_j$ and $|9-U^2|<63$.
For a monomial let $a'=2a+c_t,\ b'=2b+c_t$. Put
$h=\min(|a'|,|b'|)$ when $a'b'>0$ and zero otherwise.
Using the real bounds for $X,W,V$ in §1, sum the following
upper bounds over every term, including reflections, to get
a bound $\mathcal H(F)$ on $|F|$:
$$
         |d| H_t\left\lceil
         \sqrt{6^h 8^{|a'|+|b'|-2h}}\right\rceil .
$$

For integer endpoints $1\le l\le u$ and integer $N>0$ require in the
expansion from §2 that
$$
          [X^a W^b]F=0 \quad\text{if}\quad a+\min(lb,ub)<N.      \tag{3}
$$
There are only finitely many such tests since both Laurent
indices are bounded below. For $l\le\rho\le u$ this gives
$\operatorname{ord}_p F\ge gN$. Thus if $F\ne0$,
$$
                         G^N\le |F|\le\mathcal H(F).
$$

## 4. The finite certificates

The [coefficient file](forms.json) gives records
$[l,u,N,M,\text{forms}]$. Each form lists just the representatives $[a,b,t,d]$
from §3. For each row the [verifier](verify.py) checks (3) and
$\mathcal H(F)<M^N$ for every form. It also checks that for
every possible reduction of the inputs modulo 5, at least one
form in the row is nonzero. This proves $G<M$ throughout that
row. Here $5\nmid x$, and $\mathbf F_5[\sqrt2]$ is a field.
The reduction check uses all triples of norm-minus-one elements
satisfying the corner identity in their rational coordinates,
then both signs of each extra midpoint if they exist. The
result has 160 distinct tuples $(X,W,f)$.

| $[l,u]$ | $N$ | $M$ | Forms | Triples $(p,g,k)$ | Norm checks |
|---|---:|---:|---:|---:|---:|
| 1 to 3 | 4 | 1887 | 2 | 136 | 492 |
| 3 to 6 | 10 | 2681 | 2 | 188 | 680 |
| 5 to 9 | 10 | 3406 | 4 | 352 | 1287 |
| 9 to 13 | 12 | 1273 | 3 | 146 | 533 |
| 13 to 17 | 14 | 15582 | 3 | 1363 | 4954 |
| 17 to 23 | 14 | 35489 | 3 | 3755 | 13783 |
| 23 to 29 | 16 | 201869 | 2 | 18182 | 66765 |

The coefficients were found by integer kernel and weighted
lattice reduction. The [series check](series.py) uses Gaussian
integer arithmetic with $X=4x_0,W=4w_0$ and the binomial
expansion of $\sqrt{1+4h}$. It verifies each square and inverse
in a truncated polynomial ring. For minimum Laurent indices
$a_0,b_0$ the Taylor indices needed in each direction are at most
$$
 \max_{r=l,u}(N-1-a_0-rb_0),\qquad
 \max_{r=l,u}\left(\left\lfloor(N-1-a_0)/r\right\rfloor-b_0\right)
$$
respectively, by (3). The substitution only multiplies each
coefficient by a nonzero scalar.

## 5. Eliminating the small denominators

Write $P=p^k$, $D=p^{2k-g}$ and
$$
 X=(u_1+v_1\sqrt2)/G,\quad W=(u_2+v_2\sqrt2)/D,\quad
 V=(a+b\sqrt2)/P^2 .
$$
These numerators are integral by the orders in §1. By (1),
$$
 \begin{aligned}
 U^2&=6+X^2+X^{-2}+W^2+W^{-2}-V^2-V^{-2}\\
    &=8(1-2av_1v_2/P^4).
 \end{aligned}
$$
For the second line use $b=u_1v_2+u_2v_1$ and the two norm
equations. Since $U$ has trace zero, we need
$$
                         P^4-2av_1v_2
                  \quad\text{to be an integer square}.           \tag{4}
$$
Indeed it is an integer and the square of the rational number
$P^2 U/(2\sqrt2)$.

For each prime $p\equiv1\bmod8$ below the bound in the row,
the verifier obtains positive integers $r,s$ with
$|r^2-2s^2|=p$, $r^2+2s^2<3p$. It independently checks prime
coverage by the sieve of Eratosthenes. The norm-one element
$\alpha=(r+s\sqrt2)^2/p$ has orders $1,-1$ at the two places
over $p$. We may invert $X,W$ simultaneously to use this
orientation. This preserves the trace bounds and (4).
The totally positive units of $\mathbf Z[\sqrt2]$ are the
powers of $3+2\sqrt2$, so with $\eta=3+2\sqrt2$ all possibilities
occur among
$$
          X=\alpha^g\eta^n,\qquad W=\alpha^{2k-g}\eta^m,
                     \qquad n,m\in\mathbf Z .
$$
For each translate list, start in $(\eta^{-1},1]$ and walk
outwards in both directions as long as the half-trace is less
than four. The starting value is reached by multiplying by
$\eta^{-1}$ while the irrational coefficient is positive.
Half-traces increase as the positive value moves away from one
in either direction. Retain pairs with $a<3P^2$ as in §1.

The last two columns in §4 count all triples with $g\le k$,
$G<M$ and $\rho$ in the row, then all retained pairs of
translates. Overlapping rows are checked separately. None of
the integer tests (4) gives a square. Since the rows cover
$1\le\rho\le29$, this proves the theorem.

To reproduce the certificate, use Python 3.9 or later from the
repository root. No third-party packages are needed.

~~~sh
python3 research/diagonal-series/verify.py
~~~
