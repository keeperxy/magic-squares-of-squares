# An explicit bound in the uniform argument

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the notation of [the uniform proof](uniform.md) and
[its interpolation lemma](interpolation.md). A generous bound is
$$
          G=\log \prod_i P_i^{n_i}<2^{384}.                   \tag{1}
$$
This bounds the gap product before applying the effective $S$-unit
theorem. The finite search it yields is extremely large.

If $s<2^{30}$, then the
[earlier height estimate](quantitative.md#5-one-explicit-constant)
gives $G\le(\log e)/s<2^{380}$. Take $s\ge2^{30}$ from now on,
so $q=\lfloor45/S\rfloor\ge2^{34}$ by $S\le3/(2s-1)$.
This suffices for the interpolation lemma and all expansions in
§3 of the uniform proof. In this note put $H=G/\log 2$, so
$|a_*|=|b_*|=2^H$. We give the bookkeeping for this range.

## 1. Clearing a jet row

Use integral polynomials in $a_*,b_*,\beta_\nu$ and an optional
Taylor variable $h$. In the sum of absolute coefficients give
each radical variable weight 4 multiplicatively. Reducing
$\beta_\nu^2$ to its homogeneous quadratic preserves total degree
and cannot increase this weighted sum, since each quadratic has
coefficient sum at most eight. For each frozen jet column of
index at most 44 we can clear a denominator nonzero on every
component, leaving polynomial entries of degree at most 800
and weighted sum at most $2^{8192}$. Here are details.

For a mixed point its marked coordinate is $V_0=u/d$ where
$d=2b_*$ and $u$ is a linear form of weighted sum at most six,
by the four monic quadratics. Write $Y_0=P_0/E_0$ with
$P_0=\pm(u^4+d^4)$ and $E_0=ud(u^2-d^2)$, absorbing the sign
from inversion. By §2 of the uniform proof neither vanishes.
To compute jets take $V=(u+h)/d$. This rescales every jet of
a given index by the same nonzero scalar, with no change of
the conditions. In these coordinates $Y^2=R/Q$ with
$$
\begin{aligned}
 R &=(4a_*^2+b_*^2)b_*^2(u+h)^4
     +6a_*^2 b_*^2 d^2(u+h)^2
     +(4b_*^2+a_*^2)a_*^2 d^4,\\
 Q &=4a_*^2 b_*^2 d^2(u+h)^2 .
\end{aligned}
$$
Put $N_1=R E_0^2-QP_0^2$, $D_1=QP_0^2$ and $J_0=44$.
These polynomials $N_1,D_1$ have degree 16 with $h$ of degree
one, and weighted sums below $2^{50}$ by the displayed formulas.
We have $N_1(0)=0$. Through index $J_0$ use
$$
 Y=\frac{P_0}{E_0}\sum_{j=0}^{J_0}
             \binom{1/2}{j}N_1^j D_1^{-j}.
$$
Multiplying the entire basis by the common denominator
$2^{2J_0}E_0D_1^{J_0}d^L(u+h)^L$ therefore gives integral
polynomial numerators modulo $h^{J_0+1}$. Each has degree
$4+16J_0+2L=756$ and weighted sum below $2^{3200}$.
Indeed the binomial denominators divide $2^{2J_0}$,
$P_0,E_0$ have weighted sum below $2^{13}$, and after the
powers of $V$ are inserted the two powers of $d,u+h$ outside
the sum together have degree $2L$.

The $h$-dependence in the denominator is precisely
$(u+h)^{2J_0+L}$. Expand its inverse and clear the additional
$u^{J_0}$ together with the denominator at $h=0$. Thus the common
multiplier of the original jets is independent of $h$. In the
numerators this uses coefficients $\binom{-2J_0-L}{j}u^{J_0-j}$
for $0\le j\le J_0$, costing at most 44 more degrees and a factor
below $2^{400}$ in weighted sum. This proves the claimed bounds.

In the aligned frame the square of the regularized $Y$ is
$A+(3/2)h^2+C h^4$ or its reversal. Here $h=1/V$ or $V$.
Use $Q=4a_*^2 b_*^2$ and the corresponding numerator $R$.
The initial $P_0/E_0$ is a signed $\beta_\nu$ divided by $2a_*$
or $2b_*$. The same binomial calculation has $N_1,D_1$ of
degree six in the coefficient variables and weighted sums below
$2^{12}$. The denominator is independent of $h$, and all the
remaining powers in the regular frame are nonnegative powers
of $h$. This gives the same bounds.

## 2. The matrix and a small section

In the scalar basis of $\mathcal A$ the cleared rows also require
multiplication by a squarefree $\beta_I$. Allowing this factor and
the radical reductions gives degree at most 804 and weighted
sum at most $2^{8200}$. On substitution of $a_*,b_*$ the logarithmic
entry cost in bits is at most $8200+804H$.

The order-$q$ expansions on $\mathcal Y$ of each basis monomial,
at either end, have a common denominator dividing $2^{16(q+1)}$.
Indeed each radical after extracting its initial term is the
square root of 1 plus a polynomial of degree at most two with
coefficient sum at most eight and denominator dividing four.
Use $2^{2j}$ for the denominator of $\binom{1/2}{j}$.
The coefficient sums of the four truncated series multiplied
together are at most $2^{32(q+1)}$ including leading constants.
Multiplication by $M^j$ shifts the index. Consequently in the
Gaussian integer matrix in §4 of the uniform proof we may take
$$
               \log_2 A_0\le 64q+804H .
$$
Each individual entry comes from a single basis monomial, jet
column and Taylor order. There is no need to change the frozen
subspaces to any other basis.

The number $N$ of columns satisfies $N\le16^2\cdot96 q$ and
$r\ge q/129$, so $N/(16r)<2^{18}$. Since
$\log_2(6N)<q$, the choice of $Z$ in the uniform proof gives
$$
            \log_2 Z\le2^{18}(65q+804H)+2 .
$$

## 3. Product formula

In (5) of the uniform proof there are at most $N$ monomials
before applying the operator. At $|M|=1$ the four radical
absolute values are at most 4 and $|\beta_\nu|\le 4\cdot 2^H$.
In the binomial expansion for the operator the numerator
$\Delta_\nu(M(1+h))-\Delta_\nu(M)$ has coefficient sum at most
64. After multiplying by $\Delta(M)^k$ each radical factor
costs at most $(k+1)64^k$ in addition to its initial value,
since $|\Delta_\nu(M)|\le 8$. The monomial in $M$ costs at
most $2^T$ by the binomial theorem. The phase basis has absolute
value at most 2. Including $2^{2k+2}$ and the coefficient bound
$\sqrt2 Z$, we may use
$$
                        \log_2 |J'|\le 2^{26}q+2^{28}H
$$
at every complex embedding.

Finally the estimate in §1 of the uniform proof for
$\sqrt{\max z_i/G}$ gives
$$
                  4Lx_0/G\le (48/45)q+2^{10}\sqrt q
$$
by $g_0\le G$ and $1/S<(q+1)/45$. Substituting in (6) of that
proof, with logarithms converted to bits throughout, gives
$$
  (2-0.79-8/128-48/45-408/q-2^{10}/\sqrt q)q H
                 \le 2^{26}q+2^{28}H .
$$
For $q\ge2^{34}$ the coefficient of $qH$ on the left exceeds
$0.07$. Thus $H<2^{31}$ in this range. Together with the small
$s$ case this implies (1).
