# A rank-two quotient requires a large common divisor

**2026-12-29. AI-generated proposed proof with a small finite
calculation, unrefereed.** Use the [notation, model, height bounds
and small check](README.md) of the T quotient argument. Suppose
$$
 D=E/\gcd(E,AB(A-B)(A+B))\ge E^{7/10}.                    \tag{1}
$$
We prove that the four points $P_+,P_-,S_+,S_-$ generate a subgroup
of rank at least three. In particular any T quotient of rational
rank at most two forces $E^{3/10}<\gcd(E,ab(a-b)(a+b))<M^4$.
There are no restrictions on how many primes divide the offsets
or the center.

## 1. Four points in a common subgroup

At $p^l\parallel D$, put $w_0=v_p(E)$ and
$n=v_p(AB(A-B)(A+B))<w_0$. At most one of the four factors has
positive valuation, and $l=w_0-n$ is even. Divide the cubic
abscissa $z$ by $A$, scaling the ordinate over an extension.
The roots are $A,\pm B$. The new abscissas in the two pairs are
$$
 \pm AB/E,\qquad B^2/A\pm B(B^2-A^2)/(AE).
$$
Both abscissas in the first pair have valuation at most $-l$,
and the same holds for the second pair. In the latter the constant
term divided by the variable term has valuation
$w_0+v_p(B)-v_p(B^2-A^2)\ge l$.
Thus **within each pair** the ratio of formal logarithms has square
$-1$ modulo $p^l$ by [§3](README.md#3-reflected-formal-points),
using depth at least $l/2$ and reflection precision at least $l$.
For example if $0<v_p(A)=n<w_0$, the second pair has depth
$(w_0+n)/2$ and reflection precision $w_0$, which suffices.
All four points lie at depth at least $l/2$. Their subgroup
$\Lambda$ is torsion-free and has $U\ge(\log D)/2$
in [the discrepancy inequality](README.md#2-a-height-cost-for-a-common-formal-subgroup).

For every nonzero $G\in\Lambda$ apply that inequality to
$0,G,2G,3G$. As $H>24$,
$$
 10\widehat h(G)\ge 1.05H-H/2-5>0.34H .
$$
For any independent $G_1,G_2$ use $0,G_1,G_2,G_1+G_2$.
The mean pairwise squared distance is half the sum of their
heights, so
$$
 \widehat h(G_1)+\widehat h(G_2)>0.17H .                      \tag{2}
$$
Neither pair can be dependent. Otherwise applying (4) of the
main note to multiples of its own generator gives
$D\le2(H+1)/(0.034H)<62$, impossible.

## 2. Bounded matrices

Suppose $\Lambda$ has rank two. Take a reduced basis with heights
$x\le y$ and height pairing of magnitude at most $x/2$.
One obtains this by extending a shortest vector and reducing
the other vector along it. Its area is at least
$\sqrt{xy-x^2/4}>0.065H$. Indeed $x/H>0.034$ and
$(x+y)/H>0.17$. For $x/H\le0.085$ the quadratic lower bound
$0.17Hx-5x^2/4$ is concave, so check the endpoints. Above this
range use $3x^2/4$.

Each of the six pair determinants in this basis has magnitude
at most $(H+1)/(0.065H)<17$ by the area bound. Orient the
basis so the determinant of the ordered $P$ pair is positive,
say $d$. Cramer's rule gives an integer matrix
$$
 d\binom{S_+}{S_-}=
 \begin{pmatrix} u&v\\r&s\end{pmatrix}\binom{P_+}{P_-}
                                                               \tag{3}
$$
whose entries are signed mixed determinants. Here $u,v$ are
matrix entries, unrelated to the reduced slope. The last determinant
is $(us-vr)/d$. The gcd of the six determinants is one since the
points generate $\Lambda$.

At each $p^l\parallel D$ divide (3) in formal logarithms by
$\log_p P_+$. Write $i_p=\log_p P_-/\log_p P_+$, so
$i_p^2\equiv-1\pmod {p^l}$. The normalized left entries are
integral by the right side, and their ratio also squares to $-1$
modulo $p^l$. Consequently
$$
 (u+vi_p)^2+(r+si_p)^2\equiv0\pmod {p^l}.
$$
Multiply the reduced linear expression by its conjugate to get
$$
 D\mid (u^2-v^2+r^2-s^2)^2+4(uv+rs)^2 .
$$
This integer is at most $(4\cdot16^2)^2<D$ by (1). Thus
$r+\mathrm i s=\epsilon\mathrm i(u+\mathrm i v)$ for
$\epsilon=\pm1$. In particular we need only consider
$$
 M_0=\begin{pmatrix}u&v\\-\epsilon v&\epsilon u\end{pmatrix},
 \quad u^2+v^2=dj,\qquad
 1\le d,j\le16,\quad |u|,|v|\le16,\quad \gcd(d,j,u,v)=1 .     \tag{4}
$$
Here $\epsilon j$ is the determinant of the ordered $S$ pair.

## 3. Two small primes

At 2 fix all four ordinates with $Y/X^2\equiv1\pmod4$ on
the original quartic. We were free to make this choice before
forming (3). At 3 use the branch with $Y/X^2\equiv1\pmod3$,
which may negate any subset of the four points, since $T=-T$.
At either prime let $p_+,p_-,s_+,s_-$ be elliptic logarithms
on these branches, and put $w_\pm=s_\pm-p_\pm$. Use
$\Delta p=p_+-p_-$, $\Delta w=w_+-w_-$,
$\Sigma w=w_++w_-$.

With $n=v_2(B)\ge3$ we claim
$$
 v_2(\Sigma w/\Delta p)=n,\qquad
 v_2(\Delta w/\Delta p)=2n-1.                                \tag{5}
$$
At 3, $\Delta p$ is nonzero and both $w_\pm/\Delta p$
have strictly positive valuation.

Here are details. Write $t=1/E$. Up to a common nonzero factor
the logs on the two pairs are
$$
 c+f(\pm t),\qquad c+g(\pm t),
$$
where $c$ is the logarithm of $R$ in the same normalization,
$f(0)=g(0)=0$ and
$$
 f'(x)=(1-A^2 x^2)^{-1/2}(1-Bx)^{-1/2},\qquad
 g'(x)=((1+Bx)^2-A^2x^2)^{-1/2}(1+Bx)^{-1/2}.
$$
Indeed use $dX/Y$ at $X=1/x,B+1/x$, respectively. Translation
by torsion does not change the logarithm. To justify the
primitives on these disks, scale the quartic labels down by
$h$. In inverse abscissa $z$ the branch at infinity is then
$\prod(1-\lambda z)^{1/2}$ with integral labels $\lambda$.
On $v_2(z)\ge3$ or $v_3(z)\ge1$ this series converges and
subtraction of $R$ gives a formal point. Explicitly in the scaled
cubic of the main note the chord slope for subtraction is
$(1+\prod(1-\lambda z)^{1/2})/z$. Its reciprocal is analytic
of positive valuation throughout the disk, with valuation at
least two at 2. In the chord formulas for the formal parameter
the numerator and denominator after extracting this reciprocal
are units of the form $1+O(\text{reciprocal}^2)$, with integral
bounded remaining coefficients, by the integral scaled cubic.
Thus the formal logarithm is a convergent power series there.
Its derivative and constant term give the displayed primitives
after substituting $z=h x$ or $h x/(1+Bx)$.
This also follows by the [formal calculation on a quartic](../global-descent/near-progression.md#1-a-local-condition-on-a-rank-one-quartet).

At 3 all terms of positive total degree $m$ in $A,B$ after
integration have valuation at least $m-v_3(m+1)\ge1$.
At 2 the coefficient denominators before integration divide
$4^m$ by the binomial series, so the positive-degree terms
have valuation at least $m-v_2(m+1)$, with an additional
$j(n-3)$ for $B$-degree $j$. For $\Delta p$ only even
degrees survive before multiplication by two, hence $\Delta p$
is twice a unit in the displayed normalization. For $f-g$ the
terms through total degree four are
$$
 Bx^2-\tfrac12 B^2x^3+
 (\tfrac58B^3+\tfrac12 A^2B)x^4
 -(\tfrac7{16} B^4+\tfrac34 A^2 B^2)x^5 .
$$
All higher terms contain $B$. For odd $m\ge5$,
$m-v_2(m+1)\ge4$ and $j\ge1$. For even $m\ge6$,
$j\ge2$ and the bound is at least $6+2(n-3)$.
Thus the first term controls the sum and the second controls
the difference, proving (5).

## 4. The finite contradiction

In logarithms let $p,w$ denote the two-component columns.
Then $(dI-M_0)p=-dw$. Multiplying by the adjugate and
subtracting the rows gives
$$
 F\Delta p+c_1\Delta w+y_1\Sigma w=0,\qquad
 F=d+\epsilon j-(1+\epsilon)u,
$$
where $(c_1,y_1)=(d-u,v)$ for $\epsilon=1$ and
$(d-v,u)$ for $\epsilon=-1$. Thus
$$
 v_2(F)\ge\min(3+v_2(y_1),4+v_2(c_1)).
$$
If $F=0$ we need $y_1\ne0$ and
$v_2(y_1)\ge 2+v_2(c_1)$ by (5). Indeed if $y_1=0$ we
would also need $c_1=0$. The matrix then is $dI$ or $d$ times
the swap, both forcing $\Sigma w=0$.

At 3 the same adjugate argument uses $M_0$ with arbitrary
row and column sign changes. If $i,k=\pm1$ are the respective
changes of its two diagonal entries, the determinant changes
by $ik$. The adjugate equation divided by $d$ has integral
coefficients as before, so the positive valuations at 3 require
$$
 3\mid d+\epsilon jik-u(i+\epsilon k)
$$
for some choices. This contradicts the following entire enumeration
of (4) after the necessary tests at 2. The sentinel 99 represents
infinite valuation here. All finite valuations in the check are
below ten.

~~~python
from itertools import product
from math import gcd

def val(n):
    return 99 if n == 0 else (n & -n).bit_length() - 1

cases = []
for d, j in product(range(1, 17), repeat=2):
    for u, v in product(range(-16, 17), repeat=2):
        if u*u+v*v != d*j or gcd(d, j, u, v) != 1:
            continue
        for eps in (1, -1):
            F = d+eps*j-(1+eps)*u
            c, y = (d-u, v) if eps == 1 else (d-v, u)
            if val(F) < min(3+val(y), 4+val(c)):
                continue
            if F == 0 and (y == 0 or val(y) < 2+val(c)):
                continue
            cases.append((d, j, u, v, eps))
            assert all((d+eps*j*i*k-u*(i+eps*k)) % 3
                       for i, k in product([1, -1], repeat=2))
print(len(cases))  # 24
~~~
