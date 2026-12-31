# Removing a degenerate class with two exponent differences

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Assume the [single-side hypotheses](README.md) and $G=7$.
By the [square half-trace argument](square-trace.md),
$t=(11+6\sqrt2)/7$. Put $\lambda=1+\sqrt2$. Comparing finite orders
and real signs gives $\tau=t^k\lambda^m$ for an integer $m$.

**Result.** The partial side must match the other side over 7,
so $\epsilon=1$. Moreover
$$
 (k,m)\equiv (1,1)\ \text{or}\ (1,-1)\pmod {5737172641200}.
$$
The [elliptic projection](seven.md) excludes the two remaining
classes. There is no upper bound on the exponents in this proof.

The [one-wide-row argument](../one-wide-row/exponents.md) uses
Jacobi symbols at moduli that depend on a single unknown index.
Here we remove the largest common power of an odd prime from
**two** exponent differences. Two Jacobi symbols test different
linear combinations of what remains. The contradiction needs
neither an upper bound on this common power nor a list of its values.

Run the certificate from the root with Python 3.9 or newer.

~~~sh
python3 -B research/single-side/rotations.py
~~~

## 1. Fixed residue classes

Write $T=\tau^2=A+B\sqrt2$, $t^2=c+d\sqrt2$, $y=U/(2\sqrt2)$.
The [trace-zero identity](README.md#1-a-trace-zero-square-root-supported-at-one-prime)
gives a rational square integral away from 7,
$$
 y^2=1+B\big(B+\epsilon(cB-dA)\big).                        \tag{1}
$$
At any odd prime $\rho\ne7$, test (1) and then set
$D=t^{-2}+\epsilon(1-T^{-2})$. If $N(D)$ vanishes modulo $\rho$,
keep the class. Otherwise $\rho\ne q$, since $w_i^2D=3+U$,
and over $q$ the pole of $w_i$ forces a zero of $D$.
Try both roots of (1) and put
$$
 L=(3+2\sqrt2 y)/D,\qquad
 I=(\Re L-1)/2,\quad J=(\Re(L/T^2)-1)/2,\quad
 Z=(\Re(L/t^2)-1)/2.
$$
Here $\Re$ means the rational coordinate. The actual $L=w_i^2$
makes $I,J,Z$ the squares of $z_i/x,z_j/x,z_b/x$. Require square
residues for $I$, $\Re L+1=4y_i^2/x^2$, $(I+J)/2$ and
$(Z+J)/2$ if $\epsilon=1$ or $(Z+I)/2$ if $\epsilon=-1$.
The last two use the remaining midpoints. Zero is allowed.

Let $N_0=5737172641200$. The function **fixed** in
[the certificate](rotations.py) starts with all classes modulo one.
At each stage it multiplies the modulus by the given factor and tests
every lift of the surviving pairs using the listed primes. Both
$t^2$ and $\lambda^2$ raised to the period $\rho-(2/\rho)$ are
checked to be one, and this period divides the new modulus.
For either sign exactly 48 pairs survive modulo $4N_0$.
Their reductions modulo $N_0$ are precisely
$$
        (k_0,j)=(0,0),\quad(1,-1),\quad(1,1).               \tag{2}
$$
At the first pair $\tau=1$ would allow $\sigma=\lambda t$,
and at the other two $\tau=t\lambda^j$ would allow $\sigma=1$.
In each example $z_b^2=x^2$ and $z_i^2=z_j^2$. Thus these
degenerate values satisfy all the square tests.

For $\epsilon=-1$ the function **lift** also forces both differences
in (2) to be divisible by $17N_0$ for $j=-1$ and by
$283\cdot3187 N_0$ for $j=1$. For each extra prime $r$, write
$k=k_0+N_0 i$, $m=j+N_0 h$. At each listed $\rho$ the two elements
$t^{2N_0},\lambda^{2N_0}$ are checked to be powers $a,b$ of a
common order-$r$ element. Thus the test on $T$ only depends on
$ai+bh\bmod r$. Test all $r$ possible values. The first two
forms are independent, so inverting their matrix gives all
surviving pairs. Applying the other forms leaves only $(0,0)$.

## 2. Variable moduli

For a row pair in the table below take $r=5$ when $j=0$ and
$r=7$ otherwise. Write
$$
     (k-k_0,m-j)=r^a(K,M),\qquad (K,M)\not\equiv(0,0)\pmod r .
$$
This is possible since $k>6$. For each designated divisor $b$
we know $Cb$ divides both differences by §1, with $r\nmid Cb$.
In particular $Cb$ divides both $K,M$. Set
$$
 H=t^{K/b}\lambda^{M/b},\quad
 X+Y\sqrt2=7^{2K/b}H^2,\quad
 Z_0=H^4=\frac{X+Y\sqrt2}{X-Y\sqrt2},\qquad n=r^a b .
$$
Here $C$ is divisible by 24. Thus $H$ has norm one,
$X^2-2Y^2=7^{4K/b}$, $X>0$, and $X,Y$ are coprime by the
orders at 7. Also $X\equiv1,\ Y\equiv0\bmod24$ by powering
$11+6\sqrt2$ and $\lambda$ modulo 8 and 3.

Use the four positive odd moduli $L_h$ below. None is divisible
by 7 since $X^2\equiv2Y^2\not\equiv0\bmod7$. For $h>2$, $X$
is a unit modulo $L_h$ by coprimality and $X\equiv1\bmod24$.
At every prime of the indicated modulus direct substitution gives
the table, where $\Im$ denotes the coefficient of $\sqrt2$.

| $h$ | $L_h$ | $\Re Z_0$ | $\Im Z_0$ |
| ---: | --- | ---: | ---: |
| 2 | $X$ | $-1$ | $0$ |
| 3 | $3X^2+2Y^2$ | $-1/2$ | $Y/(2X)$ |
| 4 | $X^2+2Y^2$ | $0$ | $Y/X$ |
| 6 | $X^2+6Y^2$ | $1/2$ | $3Y/(2X)$ |

In every row $Z_0^h=1$ by the table.
Since $n\equiv\delta=\pm1\bmod h$, the real coordinate stays
the same on raising to $n$ and the other is multiplied by $\delta$.

Put $T_0=t^{2k_0}\lambda^{2j}$ and write
$(1+\epsilon/t^2)T_0^2=l+m_0\sqrt2$. Then $T^2=T_0^2 Z_0^n$
and (1) becomes
$$
           4y^2=3-\epsilon c+l\Re Z_0^n+2m_0\Im Z_0^n .
$$
Multiply by the square $7^{2k_0+2}$. For $h=2$ the right side
reduces to a fixed integer $A_0$. For the other rows it reduces to
$A_0+\delta B_0Y/X$. The function **coefficients** derives these
integers from the table. Consequently the following Jacobi symbols
cannot be negative,
$$
 \left(\frac{A_0}X\right)\ (h=2),\qquad
 \left(\frac{X(A_0 X+\delta B_0Y)}{L_h}\right)\ (h>2).         \tag{3}
$$

## 3. Reciprocity

For $h=2$ the first symbol in (3) is $(X/R)$ with $R$ the
positive odd part of $A_0$, since $X\equiv1\bmod8$.
For $h>2$ write $L_h=D_1X^2+E_1Y^2$ and
$(A_0,B_0)=g_0(a_0,b_0)$ with $g_0>0$ and coprime coordinates.
The checker verifies $g_0\in\{1,2,4\}$, $a_0$ odd, and
$(A_0/D_1)=1$. Let $R$ be the odd part of $D_1b_0^2+E_1a_0^2$.
The second symbol in (3) is
$$
             \left(\frac{a_0(a_0X+\delta b_0Y)}{R}\right).  \tag{4}
$$

Indeed $(X/L_h)=(E_1/X)=1$ by $X\equiv1\bmod24$. Put
$W=a_0X+\delta b_0Y$ and complete this linear form to a
unimodular change of variables $(W,W')$. Modulo $|W|$,
$L_h\equiv(D_1b_0^2+E_1a_0^2)(W')^2$ with $W'$ invertible
by primitivity. Thus reciprocity first interchanges $W,L_h$,
then replaces $L_h$ by the indicated coefficient and interchanges
its odd part with $W$. The sign factors, including the powers of
two and the symbol of $g_0$, are identical to those at $X=1,Y=0$
because $W\equiv a_0$ and $L_h\equiv D_1\bmod8$. This works for
either sign of $W$, using
$(W/L_h)=(-1)^{(W-1)(L_h-1)/4}(L_h/|W|)$.
At $(1,0)$ the original symbol is one. Since $\gcd(a_0,R)=1$,
comparison gives (4), also when a symbol is zero.

## 4. Two independent tests for each class

The rows specify the prime $P$ carrying the nonconstant symbol.
For every other odd prime dividing $R$ the checker verifies
$t^C=\lambda^C=1$ in the quadratic algebra there. Hence $Y$
vanishes there and $X$ is a nonzero square. At $P$ the multiplicity
in $R$ is odd and both $t^C$ and $\lambda^C$ have orders dividing
$r$. The residue of $H$ therefore depends only on $(K,M)\bmod r$,
using the two exponents $K/(Cb),M/(Cb)$ modulo $r$. In evaluating
(3) after reciprocity, the common factor $7^{2K/b}$ in $X,Y$
can be dropped since it is a square unit at $P$.

| $\epsilon$ | $j$ | $h$ | $P$ | $C$ | choices of $b$ |
| ---: | ---: | ---: | ---: | ---: | --- |
| $1$ | $0$ | 3 | 2161 | 432 | 1, 19 |
| $1$ | $0$ | 4 | 9241 | 1848 | 1, 31 |
| $-1$ | $0$ | 3 | 59 | 168 | 1, 17, 19, 323 |
| $-1$ | $0$ | 6 | 31 | 312 | 1, 17, 19, 323 |
| $-1$ | $-1$ | 2 | 13 | 4488 | 1, 5, 25 |
| $-1$ | $-1$ | 6 | 3821 | 90168 | 1, 5, 25 |
| $-1$ | $1$ | 2 | 83 | 76488 | 1, 5, 25 |
| $-1$ | $1$ | 4 | 2947729 | 212025864 | 1, 5, 25 |

For each pair of rows the function **rotations** checks all $r^2$
vectors and both parities of $a$, enough since $r^2\equiv1\bmod h$.
For instance, with $\epsilon=-1,j=0$ the two tests depend on
$K+3M$ and $K+4M$ modulo 5. In every pair only the zero vector
survives. This contradicts the definition of $a$ and excludes
all four indicated classes.
