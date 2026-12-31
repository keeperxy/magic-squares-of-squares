# Fixed jets for two partial powers on one diagonal

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

The [genus-three quotient](quotient.md) uses this construction
with both midpoint signs as targets and gives $\log\log x<780$.

At either of the two largest [coefficient corners](../progression-extension/)
of a primitive magic square of nine distinct positive squares, let
$x$ be the corner root, $z_t$ its opposite root and $z_i,z_j$
the neighboring roots. Suppose
$$
 \begin{gathered}
    x=p^kq^\ell,\qquad \gcd(x,z_t)=AB,\qquad A=p^g\ge B=q^h>1,\\
    p,q\text{ distinct primes},\qquad
          0<g<k,\quad 0<h<\ell,\qquad
          \rho=2k/g,\quad\sigma=2\ell/h .
 \end{gathered}
$$
The other two lines are primitive by the
[corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner).
The [full-power argument](../full-double-support/) gives the
strict inequalities in a full grid.

**Theorem.** If $\rho\ge10^{12}$, then
$$
             \boxed{\log_2(AB)<10^8,\qquad \log\log x<10^8.}
$$
Here and below $\log$ without a subscript is natural.
There is **no condition** on $\log B/\log A$, on $\sigma$ or on
the relative reduction signs of the extra midpoint. Beyond the
three progressions through $x$ the proof uses just the midpoint
between $z_t$ and $z_i$, with the labeling in §1.

The [bounded-ratio reduction](../diagonal-reduction/) and
[boundary argument](../diagonal-boundary/) give the complementary
range, as detailed in §5. Hence the corner height bound
$\log\log x<10^8$ holds for **all** shares on this diagonal.
This is effective finiteness. It does not rule out the individual
grids below the bound.

The construction uses the
[fixed-subspace idea](../hadamard-intermediate/interpolation.md)
on two curves. Over the actual value of $X$ the three square roots
in §1 give a genus-five curve with sixteen marked points. Their
jets give constant linear conditions on a separate conic. The
two signs on that conic separate the midpoint lifts even when
the signs at the two arithmetic primes differ.

## 1. The common parameter

Use the [common-variable setup](../double-series/README.md#1-the-common-variable-and-height-recurrence)
over $K=\mathbf Q(\sqrt2)$. For $a=i,j,t$ write
$x^2+z_a^2=2y_a^2$ and $w_a=(\pm z_a+\sqrt2 y_a)/x$.
With the signs, labels and chosen places of that setup put
$$
 X=w_t/w_i,\qquad z=X^2,\qquad u=1/(w_iw_j),\qquad v=w_j/w_i,
 \qquad D=uv=w_i^{-2}.
$$
The orders at the two split odd primes are
$$
 \begin{array}{c|rrrr}
      &X&u&v&D\\ \hline
   p &g&0&2k&2k\\
   q &h&2\ell&0&2\ell
 \end{array}
$$
and the conjugates of these four elements are their inverses.
They are units at all other finite places. At the real places
$X,u,v$ are positive and less than 16. In particular $z>0$
and $z\ne1$.

Let $2r_i^2=z_i^2+z_t^2$, $Y=2\sqrt2\,r_i/(xw_i)$.
The [midpoint identity](../double-series/README.md#3-a-second-expansion-at-both-primes)
gives $\bar Y=Y/D$. Using
$u^2+v^2=-(1-z)(1-D^2/z)+6D$ yields
$$
 \begin{aligned}
   (u+v)^2&=z-1+8D+(1/z-1)D^2,\\
   (u-v)^2&=z-1+4D+(1/z-1)D^2,\\
       Y^2&=1+z-4D+(1+1/z)D^2 .
 \end{aligned}                                                   \tag{1}
$$
Write $\epsilon_p,\epsilon_q\in\{1,-1\}$ for the respective
reductions of $Y$ at the chosen places. There is no need to
change either one.

Suppose $\rho\ge10^{12}$. If $\log A<10^4$ the product bound
is already true since $B\le A$. Otherwise the
[height recurrence, equation (3)](../double-series/README.md#1-the-common-variable-and-height-recurrence)
gives
$$
              |\sigma\log B/(\rho\log A)-1|<0.01 .
$$
Thus $\sigma\ge0.99\rho$ and we may use (1) of the
[arithmetic proposition](arithmetic.md). The rest of the proof
checks its three jet hypotheses.

## 2. A complete linear series on the fixed curve

Hold $X$ fixed. Replace $D$ by an indeterminate $s$ in (1)
and denote the three square roots by $W_1,W_2,W_3$ in the
displayed order. Let $C$ be the smooth projective curve of this
function field over the algebraic closure. The first two
quadratics have real roots of opposite signs, and their
difference $4s$ shows that they have no common root. The last
quadratic has discriminant $-4(z-1)^2/z<0$. Thus the three
quadratics have six distinct simple roots in all, each nonzero.
Each square class has a simple zero outside the other two
supports. It follows that $C$ has degree eight over $s$ and
is branched at these six roots only, with inertia two at each.
Both $s=0$ and $s=\infty$ split into eight distinct points.
Riemann–Hurwitz gives $2g_C-2=-16+24=8$, so $g_C=5$.

Write $E_0,E_\infty$ for the two reduced fibers and $L=64$.
The following functions form a basis for the divisor
$\mathcal D=L(E_0+E_\infty)$:
$$
          s^a W_I,\qquad -L\le a\le L-|I|,\qquad
          W_I=\prod_{j\in I}W_j,\qquad I\subseteq\{1,2,3\}.    \tag{2}
$$
Indeed each root has simple poles only at $E_\infty$.
Independence follows from the independent square classes.
The count $16L-4=1020$ equals $\deg\mathcal D+1-g_C$.
Evaluate this ordered basis at
$(s,W_1,W_2,W_3)=(D,u+v,u-v,Y)$ to obtain the row $c$.
It is nonzero since it contains 1 and is integral off $p,q$
by (1). At both real embeddings $|D^{\pm1}|<256$,
$|u\pm v|<32$ and $|Y|<2^{18}$ by (1). Thus every entry is
below $2^{10000}$ in absolute value.

At the eight points over zero use the parameter $t=s$ and multiply
(2) by $t^L$. At the eight points over infinity use $t=1/s$ and
again multiply by $t^L$. In either frame the resulting rows are
regular. At each point take their Taylor coefficient rows in
increasing order. For any union of initial segments of total
length at most 984 the rows are independent. Indeed removing
the corresponding jet divisor from $\mathcal D$ leaves degree
at least $1024-984=40>2g_C-2$, so Riemann–Roch gives exactly
the requested drop in dimension.

## 3. The sixteen lists and local matching

Let $\alpha$ be the chosen square root of $1+X^2$ from the
[arithmetic proposition](arithmetic.md#1-hypotheses-and-conclusion).
At zero write $m=X$ and $R_j=W_j$. At infinity write $m=1/X$
and $R_j=W_j/s$. In either case
$$
    R_j^2=m^2+\tau_j+c_j t+(m^{-2}+\tau_j)t^2,\qquad
       (\tau_1,\tau_2,\tau_3)=(-1,-1,1),\quad(c_1,c_2,c_3)=(8,4,-4).
                                                                    \tag{3}
$$
The labels $x=0_\delta,\infty_\delta$ refer to the points of
the separate parameter conic $E^2=1+M^2$. Put $s_0=\alpha$
and $s_\infty=\alpha/X$. Select the following points on $C$
for each label and each prime, giving both choices of
$R_1(0)=\pm\sqrt{m^2-1}$ in every row.

| label | prime | $R_2(0)/R_1(0)$ | $R_3(0)$ |
|---|---|---:|---|
| $0_\delta$ | $p$ | $1$ | $\epsilon_p\delta s_0$ |
| $0_\delta$ | $q$ | $-1$ | $\epsilon_q\delta s_0$ |
| $\infty_\delta$ | $p$ | $-1$ | $\epsilon_p\delta s_\infty$ |
| $\infty_\delta$ | $q$ | $1$ | $\epsilon_q\delta s_\infty$ |

These are the sixteen distinct points of §2, so their lists
have the required independence. For local matching, at the
chosen place above $p$ the coordinate $v$ reduces to zero,
so $u-v$ and $u+v$ agree in reduction. At $q$ instead $u$
reduces to zero. At the conjugate places use
$$
     (u+v)/D=1/v+1/u,\qquad (u-v)/D=1/v-1/u,
                  \qquad Y/D=\bar Y .
$$
This gives the indicated ratios and the same midpoint reductions.
The sign $\delta$ at each extension is the reduction of $s_0$
or $s_\infty$ respectively, as required by the proposition.
Consequently the table always selects the actual reduction of
$R_3$.

Divide orders by $g$ or $h$ as appropriate. At the place under
consideration $m$ has order one. In (3) make the substitution
$t=m t'$. All coefficients become integral and the constant
terms are units. At odd primes the square root series with the
chosen initial values are integral in $t'$. The basis in the
regular frame at zero uses the powers $t^{L+a}$ times products
of $R_j$. At infinity the powers are $t^{L-a-|I|}$. All are
nonnegative. Thus the order of the coefficient of $t^j$ in the
regular frame is at least $-j$. The series converge at $t=D$
or $1/D$, where the scaled order is $\rho$ or $\sigma$, and
give the actual values by uniqueness of the lifted square root
with the prescribed reduction. This proves the local matching
condition including the entire tail.

## 4. Equations over the coefficient algebra

We give explicit bounds for the cleared rows. Take
$(a,b)=(ABX,AB)$ at zero and interchange $a,b$ at infinity,
so $m=a/b$. Both are integral in $K$ with real absolute
values below $16\cdot2^H$, where $H=\log_2(AB)$.
Write $B_\pm=a^2\pm b^2$, $\gamma^2=B_-$ and $\beta^2=B_+$.
Both $B_\pm$ are nonzero. In particular $s_0$ or $s_\infty$
is exactly $\beta/b$ at the corresponding end.

Through degree $J=244$ in $t$, a root in (3) is its initial
signed value $\gamma/b$ or $\beta/b$ times
$$
             \sum_{j=0}^J\binom{1/2}{j}
               \left(\frac{c_i b^2 t}{B_{\tau_i}}
                       +\frac{\tau_i b^2t^2}{a^2}\right)^j .
$$
The common multiplier
$$
                      R=4^J b(a^2 B_+ B_-)^J
$$
clears these series. Regarding $a,b,\gamma,\beta$ as variables
of degree one, the resulting polynomials have degree at most
$1+6J$ and coefficient sums in absolute value below $2^{1600}$.
Indeed $a^2 B_+B_-$ has coefficient sum at most four, and
multiplying the parenthesis by this polynomial gives coefficient
sum at most $8\cdot2+4=20$. Use
$4^J(J+1)20^J<2^{1600}$. The multiplier $R$ alone meets the
same bounds.

For each framed basis entry multiply by $R^3$ and take the
desired coefficient. This costs degree at most 4395 and
coefficient sum below $2^{4800}$. Reduce $\gamma^2,\beta^2$
to their quadratic expressions. Each product contains at most
two $\gamma$'s and one $\beta$, so the coefficient sum is still
below $2^{5000}$. The two choices of $R_1(0)$ in a table row
correspond to changing only the sign of $\gamma$. The two
parts, independent of $\gamma$ and multiplying $\gamma$, span
the same row space since $\gamma\ne0$. This supplies equations
in $\mathbf Z[\sqrt2,\beta]$. Their four integer coordinates
are bounded by
$$
             2^{5000}(16\cdot2^H)^{4395}
                             <2^{10^6(H+1)}
$$
using the two real embeddings of $K$ on the coefficients of
$1,\beta$. This proves the remaining hypothesis of the
[arithmetic proposition](arithmetic.md), hence $H<10^8$.

## 5. From the product to the corner height

For the large-ratio case take $L_0=7\cdot10^7$ so that
$\log A\le H\log2<L_0$. The calculation with
[two finite places](../double-series/height.md#3-two-finite-places)
through its estimate for $T_0=\log x$ gives
$$
       T_0/\log(5T_0)<\exp(52+L_0)(2L_0+7)(L_0+2).
$$
The upper limit on $L$ in that argument is used only in its final
numerical substitution. Here
$(2L_0+7)(L_0+2)(L_0+120+\log5)<e^{68}$, so monotonicity gives
$\log\log x<L_0+120<10^8$. The two finite-place estimates use
strict partiality of the exponents, already assumed here.

For $\rho<10^{12}$ use $R=5\cdot10^{11}$ in the
[diagonal reduction](../diagonal-reduction/README.md#1-result).
Only §§1–6 are used. The stronger slope gap using the other
midpoint is unnecessary here.
In the notation of that reduction $L<7\cdot10^{14}$,
$N<10^{17}$ and its error bound $H_{\rm red}$ satisfies
$\log_2 H_{\rm red}=160000L^3<10^{50}$. Write the resulting
monomial presentation as
$v=U^b$, $u=V^d$, $X=\mu U^a V^c$. Then $b,d\le N$,
$a/b,c/d\le1/2$, and the absolute logarithmic Weil height
of $\mu$ satisfies
$$
             h(\mu)\le\log H_{\rm red}+\log256<10^{51}.
$$
Indeed the two scaled order errors in (2) of the reduction give
finite height contributions at most
$(1/b+1/d)(\log H_{\rm red})/2$. At infinity use
$|X|,|v^{\pm1}|,|u^{\pm1}|<16$ and the slope bounds.
The [diagonal boundary theorem](../diagonal-boundary/) applies,
with its exception excluded by $z_t<x$. Its
[height estimate](../diagonal-boundary/height.md) gives
$$
            \log x\le24(12bd)^9(1+h(\mu)),\qquad
                         \log\log x<900 .
$$
Together these estimates give the asserted corner bound at
every exponent ratio.
