# The slope controls the signs at all center primes

**2026-12-29. AI-generated proposed proof, unrefereed.** These
estimates apply to every primitive proper grid. They have no
exceptional polynomial, minimum height or restriction on the
number of primes. The pair estimate and Gaussian rank consequence
are elementary. The fourth sign uses a rational point at zero on
the [central elliptic quotient](../global-descent/central-elliptic.md)
and an elliptic discrepancy inequality.

Write $E=e^2$, $A=ha,B=hb$ in the [primitive grid](README.md),
$M=\max(a,b)$, $H=\log E$ and $L=\log(4M)$. Take
$$
 (c_1,c_2,c_3,c_4)=(a,b,a+b,|a-b|),\qquad
 P_j=x_{+j}x_{-j},\qquad x_{\pm j}^2=E\pm h c_j .
$$
Here $x_{\pm j}$ index opposite pairs. Fix the root signs once.

**Theorem.** The following conditions hold at all heights.

* A Gaussian dependence involving $s$ nonzero coefficients forces
  $E\le(4M)^{s+1}$. In particular **Gaussian rank three requires
  $E\le(4M)^5$**. There is also the individual product test (4).
* If $E>(4M)^{36}$ then all eight sign patterns up to simultaneous
  reversal occur after completing each nonfull row in both ways.
* If $E>(4M)^{60}$ then all eight already occur among rows with
  **no zero coordinate**, taking just their actual signs.
  In particular at least eight distinct center primes are needed
  in this range. A nonzero intermediate coordinate is allowed.

More generally (8) below bounds the weight of each pattern explicitly.
As $\log M/H\to0$, the eight actual sign patterns on rows with
no zero coordinate have limiting proportions $1/8$ by logarithmic
weight. This addresses a different set of primes from the
[common-step sign bound](../global-descent/step-signs.md).
It does not preclude all eight patterns occurring together.

## 1. Local signs

At $p^w\parallel E$ at most one $c_j$ is a nonunit by primitivity
and the determinants of the four linear forms. Put
$n_j=\min(w,v_p(c_j))$. If $n_j<w$, then $v_p(P_j)=n_j$ and
$$
 \left(\frac{P_j}{hc_j}\right)^2\equiv-1\pmod {p^{2(w-n_j)}} .
$$
Thus $p\equiv1\pmod4$. Choose a square root $i_p$ of $-1$ in
$\mathbf Z_p$ and define
$$
 b_{pj}=\sigma_j(1-n_j/w),\qquad
 P_j/(hc_j)\equiv\sigma_j i_p\pmod {p^{2(w-n_j)}}.            \tag{1}
$$
If $n_j=w$, set $b_{pj}=0$, since then $p^w\mid P_j$.

These are the normalized Gaussian rows up to harmless signs.
Indeed the phase $(P_j+\mathrm i hc_j)/E$ is the square of
$(x_{+j}+x_{-j}+\mathrm i(x_{+j}-x_{-j}))/(2e)$.
The two conjugate numerators of the phase have product $E^2$.
For $n_j<w$ their valuations are $n_j,2w-n_j$ in the order
specified by (1), and otherwise both are $w$. Thus under
$\mathrm i\mapsto i_p$ the phase has valuation $-w b_{pj}$.
Changing $i_p$ reverses a whole row. Changing signs of the roots
or orienting an offset differently only reverses columns as needed.
See also the [Gaussian encoding](../prime-support/block-balance.md).

## 2. A small numerator for each pair

Write
$$
 G_{ij}=\sum_{p^w\parallel E} w b_{pi}b_{pj}\log p .
$$
At any such prime, for $i\ne j$,
$$
 v_p(c_jP_i\mp c_iP_j)\ge w(1\pm b_{pi}b_{pj}).             \tag{2}
$$
Indeed when $n=\max(n_i,n_j)<w$, each term is divisible by
$p^n$, and for the matching sign the difference after dividing
by $p^n$ vanishes modulo $p^{2(w-n)}$ by (1). When $n=w$
both terms are divisible by $p^w$. Neither integer vanishes
since the difference of the two squared terms is
$(c_j^2-c_i^2)E^2$. Both magnitudes are less than
$(c_i+c_j)E$. Thus
$$
 |G_{ij}|\le\log(c_i+c_j),\qquad
 G_{ii}\ge H-2\log\gcd(E,c_i).                                \tag{3}
$$
The diagonal follows from $1-(1-n_i/w)^2\le2n_i/w$.

For a relation on a set $S$ of columns take $i\in S$ where
the absolute coefficient is largest. The $i$th row of the Gram
matrix applied to the relation gives
$$
 E\le\gcd(E,c_i)^2\prod_{j\in S\setminus\{i\}}(c_i+c_j)
      \le (4M)^{|S|+1}.                                       \tag{4}
$$
This first argument does not require the elliptic calculations.

## 3. The fourth sign from a point at zero

Let
$$
 F=\sum_{p^w\parallel E}w\left(\prod_{j=1}^4 b_{pj}\right)\log p .
$$
Use the monic quartic
$$
 y^2=\prod_{j=1}^4(X-r_j),\quad r_j=c_j^2,\qquad
 Q=((E/h)^2,\prod P_j/h^4),\qquad R=(0,\prod c_j).
$$
Choose any branch origin and use its canonical height, writing
$N=2\widehat h$. We claim
$$
 N(Q)\le2H+4L,\qquad N(R)\le6L,\qquad
 h_{\rm Weil}(j)\le12L+1 .                                   \tag{5}
$$
For a branch root $r_i$ the cubic has abscissa $x=D_i/(X-r_i)$,
ordinate $D_i y/(X-r_i)^2$, with $D_i=\prod_{j\ne i}(r_i-r_j)$.
Its three translated abscissas are
$$
 \frac{D_i}{r_i-r_j}\frac{X-r_j}{X-r_i},\qquad j\ne i .
$$
The primitive numerators over a common denominator have magnitudes
at most $(2M)^4 E^2$ at $Q$ and $(2M)^6$ at $R$. Telescoping
under duplication adds at most $(\log9)/3$, as in
[the T quotient calculation](README.md#1-four-points-and-a-two-torsion-translation).
For the $j$-invariant the three root differences on the cubic
are products of opposite differences of the $r_i$. Up to signs
they are $ab$ times $(2a-b)(a+2b)$, $(2a+b)(a-2b)$ and
$4(a^2-b^2)$. After canceling $ab$ all have magnitude at most
$4M^2$. Indeed $2a^2+3ab-2b^2=25a^2/8-2(b-3a/4)^2$
is between $-2M^2$ and $25M^2/8$, and one may swap $a,b$. Therefore
$h_{\rm Weil}(j)\le12\log(2M)+\log(256\cdot27)\le12L+1$.

We show at $p^w\parallel E$ that $Q-R$ has formal depth at least
$$
 w\left(1+\prod b_{pj}\right),                               \tag{6}
$$
whenever the bound is positive. For $Q+R$ reverse the sign.
Choose the branch origin $r_i$ for a nonunit $c_i$ if there
is one, and any branch otherwise. This choice does not affect
the point difference on the Jacobian. It does not affect the
sum either since branch origins differ by two-torsion. Formal
depth on the chosen integral cubic gives a lower bound for
the local intersection on a semistable model as explained in
[the discrepancy argument](README.md#2-a-height-cost-for-a-common-formal-subgroup).

Let $n=\max_j n_j$. If $n=w$, then $D_i$ is a unit and
both abscissas on the cubic have valuation at most $-2w$.
Suppose $n<w$. When $n>0$, $D_i$ is a unit and both
abscissas have valuation $-2n$, giving depth at least $n$
for either difference. For $n=0$ the lower bound zero
requires nothing. Write $X=(E/h)^2$, and $y_Q,y_R$ for the
quartic ordinates. Then
$$
 y_Q/y_R\equiv\prod_j\sigma_j\pmod p
$$
by $i_p^4=1$. If this is $+1$, the slope for subtraction
on the cubic is
$$
 \frac{y_Q r_i^2+y_R(X-r_i)^2}{r_i(X-r_i)X}.
$$
Its valuation is $(n+4n)-(4n+2w)=n-2w$ since
$X/r_i$ has positive valuation. Its square strictly dominates
the two cubic abscissas and the integral quadratic coefficient.
Thus $Q-R$ has depth $2w-n$. For the opposite sign use
$Q+R$. This proves (6).

Apply the two-point version of Baker–Petsche to $O,Q\mp R$.
The points are distinct since $X\ne0$. With (5) and the
sum of the bounds (6) it gives
$$
 N(Q\mp R)\ge2(H\pm F)-h_{\rm Weil}(j)/6-\log2-32/5
             \ge 2(H\pm F)-5L .
$$
Indeed $L\ge\log12$. The upper bound
$(\sqrt{N(Q)}+\sqrt{N(R)})^2$ now gives
$$
 |F|\le\tfrac{15}{2}L+\sqrt{12HL+24L^2}.                     \tag{7}
$$

## 4. All eight patterns

Use [Long's splitting of a row between its endpoint signs](https://raw.githubusercontent.com/long-mathematics/magic-square-of-squares/main/notes/fourfold.md)
with weights for the **entry** $E$. Count patterns up to simultaneous
reversal. For a row with an interior coordinate $t$ split its weight
$w\log p$ in proportions $(1+t)/2,(1-t)/2$ on the two completions.
A full row keeps its entire weight. Write $W_\eta$ for a pattern's
total. The six pair characters and the product character are
affine in the free coordinate and hence preserved by the split.
Fourier inversion on the eight patterns gives
$$
 8W_\eta=H+\sum_{i<j}\eta_i\eta_j G_{ij}+(\prod\eta_i)F,
 \qquad |8W_\eta-H|\le\tfrac{27}{2}L+\sqrt{12HL+24L^2}.      \tag{8}
$$
For $H>36L$ every weight is positive.

Now retain only the actual pattern of each row having no zero
coordinate, weighting it by $(w-n)\log p$, where $n=\max n_j$.
This removes $n(\log p)/2$ from each completion, also for
a row with a zero. The total loss at any one pattern is at most
$\tfrac12\log\gcd(E,\prod c_j)\le2L$. For $H>60L$,
(8) gives $8W_\eta>16L$, so every retained pattern occurs.
Restoring the original weights for nonzero rows changes any
mass by at most $4L$. This proves the assertions and the limiting
proportions.
