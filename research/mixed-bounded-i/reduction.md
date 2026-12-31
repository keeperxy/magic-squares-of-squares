# A Laurent polynomial on the midpoint cover

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use [the data (2)–(4)](README.md#1-the-two-supports), $R=\lceil\alpha\rceil$ and
$$
        D=125R,\qquad N=20D,\qquad N_0=5000,\qquad C=1000D,\qquad \log Y>C .
$$
We prove that there are nonzero integer polynomials $R_p(X,b)$,
$R_q(X,a)$ vanishing at the point, of degree at most $N$ in $X$
and at most $N_0$ in $b$ or $a$, with coefficient sums in absolute
value below $\exp C$.
We adapt the [two-chart construction](../double-reduction/README.md#3-laurent-cancellation-in-two-charts)
to the separate coordinates $X,b,a$ and the midpoint $T$.

## 1. Independence and the series

At $\mathfrak p$ write $(y,u)=(b,a)$, at $\mathfrak q$ write
$(y,u)=(a,b)$. The equation $E=0$, up to sign, is
$A_0u^2+2B_0u+C_0=0$, with
$$
 \begin{array}{c|ccc}
 &A_0&B_0&C_0\\ \hline
 \mathfrak p &1-X^2-X^2y^2& 3Xy&-1-y^2+X^2y^2\\
 \mathfrak q &1-X^2+X^2y^2&-3Xy& 1-y^2+X^2y^2 .
 \end{array}                                                     \tag{1}
$$
The polynomial $E$ is absolutely irreducible. In the first row
$B_0^2-A_0 C_0$ specializes at $y=0$ to $1-X^2$, which is nonsquare.
If the discriminant were square in $\mathbf C(X,y)$, it would be a
square in $\mathbf C[X,y]$ by unique factorization. The quadratic is primitive
since the linear coefficient is a monomial and $A_0(0,0)=1$.

Moreover $G$ is nonsquare on $E=0$. At $b=0$ the curve
$(1-X^2)a^2=1$ is irreducible and smooth, and the derivative of $E$
with respect to $a$ is nonzero there. Thus $b$ cuts out a prime
divisor with residue field $\mathbf C(X,\sqrt{1-X^2})$.
The nonzero residue of $G$ is $(1+X^2)/(1-X^2)$, with simple zeros
over $X=i$ since this quadratic field is unramified there. A square
root of $G$ would be a unit in the local ring at the generic point
of that divisor and would give a square root of its residue. This
proves that adjoining $T$ doubles the dimension of any space of
functions on the surface when we use both the functions and their
products by $T$.

At the origin of (1) the chosen constant terms $u_0,T_0$ are each
$\pm1$ at $\mathfrak p$ and each $\pm i$ at $\mathfrak q$.
At the latter prime fix a lift of a square root of $-1$ in the
completion, possible since $q\equiv1\bmod8$. Choose both signs to
match the arithmetic reductions. The series
$$
 u=\frac{-B_0\pm\sqrt{B_0^2-A_0 C_0}}{A_0},\qquad
 \frac1u=\frac{-B_0\mp\sqrt{B_0^2-A_0 C_0}}{C_0},\qquad
 T=\sqrt{(1+X^2)(u^2+y^2)-4Xuy}
$$
use the indicated constant terms. They have only dyadic denominators
in $\mathbf Q$ or $\mathbf Q(i)$. They converge at the chosen places,
where $X,y$ have strictly positive orders, and give the actual roots
by uniqueness for each simple reduction. At $q$, vanishing of the two
rational coordinates of a coefficient imposes both conjugate choices
of $(u_0,T_0)$ simultaneously. The sign of $T_0/u_0$ is fixed.

## 2. Dimension and order

Take rational linear combinations $F$ of
$$
                    X^j b^s a^t T^\delta,\qquad
                    \delta\in\{0,1\},\qquad |j|\le D .           \tag{2}
$$
Use the following two boxes.

* If $\beta\le D/10$, put $I=\lceil D/\tau\rceil$,
  $J=\lceil D/\nu\rceil$ and take $|s|\le I$, $|t|\le J$.
  Choose a maximal independent set of the monomials without $T$
  modulo $E$, and use it for both $\delta$. The number of columns is
  $$
    n=2\big((2D+1)(2I+1)(2J+1)-(2D-1)(2I-1)(2J-1)\big)
      =16(DI+DJ+IJ)+4 .                                        \tag{3}
  $$
  Indeed the minimum and maximum exponents of $E$ in each
  variable are zero and two. These extrema add under multiplication,
  so the subtracted term counts exactly the permitted multipliers
  of $E$ in the Laurent ring.
* If $\beta>D/10$, allow the exponent of the variable supported
  at $Y$ to range from $-I_*$ to $I_*$, $I_*=\lceil D/\alpha\rceil$,
  and take exponent zero or one for the variable supported at $Z$.
  All columns are independent since $E$ has width two in the
  latter variable. Here $n=4(2D+1)(2I_*+1)$.

In either case $n\le50D^2$. Moreover $|s|,|t|\le250$, since
$D/\alpha=125\lceil\alpha\rceil/\alpha<250$.
Impose conditions at both primes in the first box, only at the
prime of $Y$ in the second box.
For an imposed prime use $(X,y)$ from (1) of weights $(1,\omega)$,
with $\omega=\tau$ or $\nu$, and put $I_\omega=\lceil D/\omega\rceil$.
Require all terms of weight below $D/3$ to vanish in the series
for $F$ and in the series for its conjugate. For the latter, replace
each column of (2) by
$$
                   X^{-j-\delta} b^{-s-\delta} a^{-t-\delta}T^\delta
$$
using $\bar T=T/(Xab)$. Both series start at exponents at least
$-D-1,-I_\omega-1$ in $X,y$. The shifts caused by the midpoint
are included here.

After translating these lower bounds to zero, cover the counted
lattice points by their unit squares above and to the right. For
one series the number of monomial indices is at most
$$
 \frac{(D/3+D+2+\omega(I_\omega+2))^2}{2\omega}
                   <\frac{(8D/3)^2}{2\omega}.                  \tag{4}
$$
Indeed the numerator before squaring is at most
$7D/3+3\omega+2$, with $\omega\le D/10$ and $D\ge250$.
Each index costs one
rational equation at $p$, two at $q$. Thus for the first box the
number $m$ of rows is at most
$$
              \frac{64D^2}{9}\left(\frac1\tau+\frac2\nu\right)
                        <\frac89 n
$$
by (3). For the second box it is at most $128D^2/(9\alpha)<8n/9$,
including the case when only $q$ is used. This last count is where
the quadratic degree of the midpoint is particularly useful.

## 3. A small integer solution

Only coefficients of total degree at most $3D$ in the series
$u^k T^\delta$, $|k|\le D+1$, are used by (4). Each coefficient
of total degree $j$ has denominator dividing $16^j$. In fact
$\binom{1/2}{l}$ has denominator dividing $4^l$ by the Catalan
number formula for $l\ge1$. Replacing $X,y$ by $4X,4y$ therefore
makes $u,1/u$ integral series over $\mathbf Z[i]$, using geometric
expansion for the denominators. Applying this substitution once
more makes $T$ integral as well.

On the complex bidisk of radii $1/64$, both $A_0,C_0$ differ
from their constant terms by at most $2/4096$, $|B_0|\le3/4096$,
and the discriminant under the radical differs from its constant
term by at most $5/4096$. The binomial series then gives
$|u-u_0|<1/64$, and the radicand for $T$ differs from $T_0^2$
by less than $1/8$. Thus $|u|,|1/u|,|T|\le2$. Cauchy's bound
for the coefficient above is $2^{D+2}64^j$.
Multiplying the matrix by $16^{3D}$ and separating the coordinates
when needed gives integer entries bounded by $2^{32D}$.

Take the vectors with entries in $[0,2^{300D}]\cap\mathbf Z$.
There are more than $2^{300Dn}$ such vectors, and at most
$2^{333Dm}$ images since $3n<2^D$. As $m<8n/9$, a difference
gives a nonzero integral vector with entries at most $2^{300D}$
in absolute value. Use this vector for $F$. By independence $F$
is nonzero in the function field. At each real embedding of the
arithmetic point,
$$
                 |F|\le n\,2^{300D}16^{3D+1}<2^{320D}.          \tag{5}
$$

The value is integral outside $p,q$. At both places of every
imposed prime it has order at least $D/3$ times the exponent
of that support, by series convergence and integrality there.
In the second box the orders at the two places of the omitted
prime are at least $-D$ and $-D-1-2\beta$ times the exponent
of $Z$, by (2) and its conjugate. By [(4) of the main proof](README.md#1-the-two-supports),
$$
     (2D+1+2\beta)\log Z <\tfrac{45}{2}\beta\log Z
                 <81R\log Y ,
$$
since $\beta>D/10\ge25$ and $\log Y>C$. We have
$2D/3-81R=7R/3>D/100$. In either box a nonzero value would
therefore have absolute norm at least $Y^{D/100}$.
This contradicts (5) and $\log Y>C=1000D$, as $D\ge250$.
Consequently $F$ vanishes at the arithmetic point.

## 4. The two eliminations

Clear the Laurent exponents by shifting the minimum in each
variable to zero. Write the result as
$P_0+T P_1$, where both polynomials have individual degrees at
most $2D$ and coefficient sums in absolute value at most
$n\,2^{300D}$. Then
$$
                       M=P_0^2-GP_1^2
$$
vanishes at the point and is nonzero modulo $E$ by §1 and
independence. Its individual degrees are at most $4D+2$, and in
$a,b$ they are at most $4\cdot250+2=1002$. Also
$\|M\|_1\le9 n^2 2^{600D}<2^{603D}$, where $\|\cdot\|_1$
denotes the sum of absolute coefficients.

Eliminate $a$ and $b$ in turn from $E,M$ by Sylvester resultants.
Both resultants are nonzero by irreducibility of $E$ and coprimality,
and vanish at the given point. Each has two rows from $M$ and at
most $4D+2$ from $E$. The degree in each remaining variable is at
most $2(4D+2)+2(4D+2)<20D$. For the remaining variable other
than $X$ we have the sharper bound $2\cdot1002+2\cdot1002<N_0$
since the eliminated variable also has degree at most 1002 in $M$.
The coefficient sum is bounded by the product of the row sums
of coefficient norms, since the
permutation products are a subset of the products in that expansion.
It is therefore at most
$$
               2^{1206D}12^{4D+2}<\exp(1000D)
$$
using $\|E\|_1=12$. This proves the claimed bounds for both
polynomials in (5) of the main proof.
