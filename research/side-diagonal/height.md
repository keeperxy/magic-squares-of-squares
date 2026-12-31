# Effective finiteness from a rational cubic

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
Use the [side and diagonal hypotheses](README.md#1-the-three-patterns)
and natural logarithms. The [common expansion](common-branch.md)
bounds $M=AB$ even when the exponents grow. A rational
$S$-integral point now bounds the exponents themselves.

**Theorem.** For all equal rational exponents $n=m>1$,
without any sign assumption,
$$
                       \log\log x<753000 .                       \tag{1}
$$
More generally, set
$\rho=\min(2n-1,2m-1)$ and $\Delta=2|n-m|$. The first four
rows hold without a sign assumption or an ordering of $n,m$.

| Condition | Upper bound on $\log\log x$ |
|---|---:|
| $\rho\ge1024$, $\Delta=0$ | $753000$ |
| $\Delta\le\rho/5$ | $1943000$ |
| $\rho<1024$, $\Delta\le10^{-60}$ | $146$ |
| $\rho<1024$, $\Delta\le\rho/2$ | $2310$ |
| $\rho\ge4096$, $\Delta\le\rho/4$, lines 1 and 3 agree | $2433000$ |

These are effective finiteness statements. They do not exclude
solutions below the bounds.

## The cubic

For $\rho\ge1024$ in the indicated ranges, [the sign theorem](README.md)
excludes agreement of 2 and 3, since
$(n-1)/(m-1)\le1+\Delta/(\rho-1)<7/4$.
Thus lines 1 and $j$ agree for $j=2$ or 3. Let $s_1$ be the
root at the midpoint between $z_1,z_j$, which is $y_3$ if $j=2$.
Set
$$
    X=w_1/w_j,\qquad \alpha=X+X^{-1},\qquad
    W=w_1w_j=T+\sqrt2 R,\qquad Y=2s_1 R/x .
$$
Both $X,W$ have norm one. All of $\alpha,T,R,Y$ lie in
$\mathbf Z[1/(pq)]$, since $X,W$ have integer coordinates
after multiplication by odd powers of $p$ and $q$.
Now
$$
    8s_1^2/x^2
      =(w_1-w_1^{-1})^2+(w_j-w_j^{-1})^2
      =\alpha(W+W^{-1})-4 .
$$
Consequently $(2s_1/x)^2=\alpha T-2$ and $T^2-1=2R^2$,
so
$$
                     2Y^2=(\alpha T-2)(T^2-1).                  \tag{2}
$$
The three roots are distinct since $2<\alpha<8$.
Indeed $X>0$, $X\ne1$ by distinctness, and
$\alpha/2=(2y_1y_j-Z_1Z_j)/x^2<\sqrt6+\sqrt2$.
For $j=2$ the stronger bound $\alpha/2<3$ follows from
$z_1^2+z_2^2<2x^2$.

Write $\mathsf h$ for the absolute logarithmic height and put
$M_*=M$ for $j=3$, $M_*=A$ for $j=2$. The two orders
of $X$ over $p$ are $\pm g$, and those of $W$ are
$\pm(2k-g)$. Over $q$ the respective absolute orders are
$h,2\ell-h$ for $j=3$ and $0,2\ell$ for $j=2$.
Hence $\alpha$ has denominator exactly $M_*$ and
$T=(W+W^{-1})/2$ has denominator exactly $x^2/M_*$.
In particular
$$
               \mathsf h(T)\ge\log(x^2/M_*)>\log x .             \tag{3}
$$

## Applying the height theorem

Apply [Bérczes, Evertse and Győry, Theorem 2.2, equation (2.6)](https://arxiv.org/pdf/1301.7168#page=4)
to (2) over $\mathbf Q$ with $S=\{\infty,p,q\}$.
The polynomial has degree three, $b=2$, the field discriminant
is one, $|S|=3$ and $Q_S=pq\le M$. The joint logarithmic height
of 1, $b$ and the polynomial coefficients is at most $\log(8M_*)$,
by the denominator and the real bound for $\alpha$.
Equations (2) and (3) therefore give
$$
 \begin{aligned}
 \log\log x
    &\le \log \mathsf h(T)\\
    &\le 212\cdot3^4\cdot3\log36
                +20\cdot3^3\log M+50\cdot3^4\log(8M_*)\\
    &<193031+540\log M+4050\log M_* .                           \tag{4}
 \end{aligned}
$$
For $j=3$ and $\rho\ge1024$, substitute
$M<2^{176},2^{550},2^{704}$, respectively,
from the [common expansion](common-branch.md). For $j=2$,
the [two-side estimate](two-sides.md) excludes $n\ge m$ in the
first two rows. For $n<m$ in the second row the
[asymmetric estimate](asymmetric.md) gives $M<2^{700}$,
$M_*=A<2^{500}$. These also give $\log\log x<1943000$ by (4).

For $\rho<1024$ the [weighted Laurent argument](weighted.md)
proves the third row. That row and the first prove (1).
The [monomial section argument](toric.md) proves the fourth
row and thus also the second row at $\rho<1024$. Both
arguments allow unbounded reduced denominators.
For equal integral exponents with $\rho<1024$ the
[one-variable Runge bound](runge.md) gives the sharper
$\log x=n\log M<512\cdot3400\cdot1024\log2$, hence
$\log\log x<21$. Bounding $x$ bounds the whole primitive grid
since the remaining corners are below $\sqrt2 x$ and the
other entries are midpoints.
