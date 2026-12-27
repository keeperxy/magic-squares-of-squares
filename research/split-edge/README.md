# Three full directions of both parities and one balanced edge

**AI-generated working proof, 2026-12-27.** Computer-assisted, exact and
unrefereed. This calculation has no height cutoff.

**Theorem.** None of the four patterns below can occur in a primitive
magic square of nine distinct positive squares. Each full direction can
carry any nonempty product of prime powers. The balanced row represents
a single prime of arbitrary positive exponent.

| Number | Normalized rows | Omitted edge |
| --- | --- | --- |
| 1 | `----/---+/--+-/-+-0` | $d$ |
| 2 | `----/---+/-+--/-+0+` | $c$ |
| 3 | `----/---+/-+--/-++0` | $d$ |
| 4 | `----/--0+/-+--/-+++` | $c$ |

These are all the outstanding patterns in the
[three-direction reduction](../global-gaussian/three-full.md).
Consequently, in Gaussian rank four with one balanced prime and all
other primes full in exactly three directions, **the three full directions
must have the same parity**, whether the omitted slot is a corner or an
edge. Here a direction identifies a sign vector with its negative, and its
parity is the product of the four signs.

For a squarefree center root with four prime factors the
[endpoint rank argument](../endpoints/README.md) supplies rank four.
Together with the [earlier endpoint exclusions](../global-gaussian/README.md#consequence-for-four-prime-divisors),
this leaves only four full rows or three full rows of a single parity
and one balanced row. This note does not settle those cases.

The [degree obstruction](../global-gaussian/low-degree.md) leaves no
nonconstant sections of degree at most 23 on the signed-root surface in
these four patterns. We use the [corner half-angle cover](../global-gaussian/two-edges.md)
and track the orders of a phase and its inverse separately at each
full row. At the balanced edge the phase selects a particular local sign.
The final polynomials have degree at most 23 in the original roots, with
an additional factor from the cover allowed.

## 1. Normalization and the rational lift

Use the [signed-root normalization](../global-gaussian/one-full.md#1-normalization).
Write $e^2$ for the center. In center-one units the offsets and roots are

$$
 D=(a,b,c,d)=(a,b,a+b,a-b),\qquad x_j^2=1+D_j,\quad y_j^2=1-D_j,
 \qquad x_j,y_j\equiv1\pmod4 .
$$

The roots are rational. Put
$z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2$, so $z_j^2=x_jy_j+\mathrm iD_j$.
For a prime $p^k\parallel e$ choose the Gaussian prime so that the orders
of these four phases, divided by $k$, are $r_js_j$ for the applicable
table row $r$ and the same column switches $s=(1,\sigma,v,w)$ at every
prime. Simultaneous reversal is covered by negating both offsets. The
first two slots are corners. A full prime has four ordinary slots and
the single balanced prime has just one omitted slot $o$, either $c$ or
$d$. Both roots in that slot are integral at the prime.

Both corners are ordinary everywhere. Thus
[the corner lift and congruence](../global-gaussian/two-edges.md#1-the-lift-and-a-congruence)
give
$$
 a,b\in16\mathbf Z_2,\qquad P_0^2=z_a z_b^{-\sigma},
 \qquad P_0\in\mathbf Q(\mathrm i),\quad |P_0|=1,\quad P_0\equiv1\pmod4 .
$$
The argument there applies with a single balanced prime. The exponents
in the phase product are even at every center prime. Halve them in the
factorization by Gaussian prime ratios congruent to one modulo four.
There is no unit ambiguity in the original phases, which are one
modulo four. At the balanced prime $2$ is a square in the residue field
by the ratio of the two leading squared roots at the ordinary edge
and the first corner. Hence this split prime is $1\bmod8$, and its
Gaussian ratio is $1\bmod8$. For every other prime the four exponents
agree up to sign and the ratio agrees with its inverse modulo eight.
Thus the $z_j$ agree modulo eight, the $D_j$ agree modulo sixteen and
$c=a+b$ gives the assertion.

Take $m=(1-\sigma)/2$, choose $z\in\{0,1\}$ and $\eta\in\{1,-1\}$,
and set
$$
 t=(1,(-1)^z,1,1),\qquad X_j=t_jx_j,\quad Y_j=t_js_j y_j,\qquad
 u_j=\frac{X_j-\mathrm iY_j}{\sqrt2},\qquad P=\eta\,\mathrm i^z P_0 .
$$
Then $u_j^{-1}=(X_j+\mathrm iY_j)/\sqrt2$ and
$$
                 P^2=\mathrm i^m u_a/u_b . \tag{1}
$$
In fact $u_j=t_j\zeta^{-s_j}z_j^{s_j}$ with
$\zeta=(1+\mathrm i)/\sqrt2$. The choices of $z,\eta$ will normalize
the one balanced prime. All choices of $\sigma,v,w,z,\eta$ will be
checked at two.

## 2. Bounded integers and their local expansions

The candidate sections have the form
$$
 F=G+H\Re P+K\Im P=\tfrac12(F_++F_-),\qquad
 F_\epsilon=G+P^\epsilon(H-\epsilon\mathrm i K),\quad \epsilon=\pm1.
$$
Here $G,H,K$ are integral polynomials in $a,b,X_j,Y_j$. Each term uses
a mask $J$ with entries $0,1,2,3$ meaning $1,X_j,Y_j,X_jY_j$,
respectively. The other factor is $a^A b^B$ with $A,B\ge0$.
Away from the center primes the values of $F$ are integral, including
at two by the Gaussian factorization. It suffices to check both
$F_\epsilon$ at the chosen embedding of each odd center prime, since
$F$ is rational.

Use the [local expansions of the signed roots](../global-gaussian/one-full.md#3-integral-functions-from-specified-signed-roots).
Write $T^{-2}=a$, so the valuation of $T$ at $p$ is $k$.
Put $D_j=L_j/T^2+E_j$. For an ordinary slot write
$$
 R_j^\pm=\left(1+(E_j\pm1)T^2/L_j\right)^{1/2},\qquad
 Q_j=(R_j^++R_j^-)/2 .
$$
In these formulas the constant terms are one. With $b_j=\pm1$,
$$
 X_j=b_j\sqrt{L_j}\,T^{-1}R_j^+,\qquad
 Y_j=-\mathrm i r_j b_j\sqrt{L_j}\,T^{-1}R_j^-,\qquad
 u_j^{-r_j}=b_j\sqrt{2L_j}\,T^{-1}Q_j .
$$
Use consistent square roots in the last expression. The first two
leading signs are linked in each slot by the order of its Gaussian
phase. All ordinary $L_j$ are units. The unit series and the further
square roots and inverses below converge with integral coefficients at
odd $p$.

**Full rows.** Take $h=b/a$, $L=(1,h,1+h,1-h)$ and $E=0$.
Let $q=(1+r_b)/2$, using $r_a=-1$. By (1) the order of $P$ in
units of the order of $T$ is $-q$. Require
$$
 \operatorname{ord}_T G\ge0,\qquad
 \operatorname{ord}_T(H-\epsilon\mathrm i K)\ge\epsilon q . \tag{2}
$$
For $q=1$ the second condition allows $H+\mathrm i K$ a simple pole
and requires $H-\mathrm i K$ to vanish through order zero. Separate
the masks of slots with a single leading radical. This imposes the
identities for every choice of $b_j$.

**Balanced edge.** Take $h=D_o$ and use the following data.

| $o$ | $L$ | $E/h$ |
| --- | --- | --- |
| $c$ | $(1,-1,0,2)$ | $(0,1,1,-1)$ |
| $d$ | $(1,1,2,0)$ | $(0,-1,-1,1)$ |

Choose the sign of $T$ so $b_a=1$, and take $\sqrt{-1}=\mathrm i$.
Choose $z$ so $b_b=1$. The sign of $\sqrt2$ absorbs the remaining
ordinary sign. Set $q=(1+r_b)/2$ for the balanced row. With
$\alpha=m+r_b[o=c]$, choose $\eta$ so that
$$
 P^\epsilon=(\sqrt2)^{\epsilon q}\zeta^{\epsilon\alpha}
 T^{-\epsilon q}
 \left(\sqrt{Q_a Q_b^{r_b}}\right)^\epsilon . \tag{3}
$$
Squaring for $\epsilon=1$ gives (1), so a sign suffices. This choice
is global because only one prime needs an edge sign. Require all
negative powers of $T$ to cancel in each **sum** $F_\epsilon$.
Separate the four masks in the omitted integral roots, and the
coefficients of $1,\mathrm i,\sqrt2,\mathrm i\sqrt2$.
These checks imply $F$ is an integer for a compatible grid.

## 3. Exact certificate for the polynomials

[The boundary verifier](boundary.py) works directly in
$\mathbf Z[h]$, with no sampling. For the full expansion set
$B_*=h(1+h)(1-h)$, and for the edge set $B_*=2$. In the series
after extracting leading powers, substitute $T^2=4B_* W$.
For $l\ge1$ the coefficient of $W^l$ in $\sqrt{1+4uW}$ is
$$
 2(-1)^{l-1}\binom{2l-2}{l-1}u^l/l,\qquad u=(E_j\pm1)B_*/L_j.
$$
This is integral. The further square roots in (3) use coefficient
recursion with every division by two checked. For scalar factors use
$\zeta^j=\mathrm i^{\lfloor j/2\rfloor}
 ((1+\mathrm i)/\sqrt2)^{j\bmod2}$, including for negative $j$.

Take $D_*$ one greater than the largest root degree of the input
terms, counting $a,b$ twice. A term with initial pole $M$ receives
a factor $(4B_*)^{\lfloor(D_*-M)/2\rfloor}$. At a full row count
the original monomial pole before (2). At the edge omit the degree
of the omitted-root mask and add $\epsilon q$ for a term multiplied
by $P^\epsilon$. Thus at residual pole $p=M-2l$ the combined factor
is $(4B_*)^{\lfloor(D_*-p)/2\rfloor}$, common to that equation.
At the edge a further common factor two clears scalar denominators.
Through $W^{\lfloor D_*/2\rfloor}$ suffices, including pole zero
in the full expansion. The verifier multiplies each coefficient
matrix by the submitted vectors over the integers and requires
the entire product to vanish.

**How candidates were found.** [The search](construct.py) uses
$u_j^2+u_j^{-2}=2D_j$. Let $q_*,\alpha$ be the parameters of (3),
$\delta=\alpha-m$ and $d_*\in\{0,1\}$ with
$d_*\equiv q_*+\alpha\bmod2$. The monomials used for the search are
$$
 (2a)^A(2b)^B\,\mathrm i^{\delta k_b}
 \big((\sqrt2)^{d_*}\zeta^{-\alpha}P\big)^l\prod_j u_j^{k_j},
 \qquad l\in\{0,1\},\quad \sum_j k_j+lq_*\equiv0\bmod2 .
$$
This parity makes the value Gaussian rational. At the marked edge
$\mathrm i^{\delta k_b}$ cancels the phase from $\sqrt{L_b}$,
and $\zeta^{-\alpha}$ cancels the phase in (3). The remaining
$\sqrt2$ parity from the ordinary edge and the lift can now agree
even for terms with different $l$. This permits cancellation across
the two parts of the cover.

At full rows group terms by $l$, the parity of the four integral
exponents and $\sum_j k_j+2A+2B$ modulo four. For a lift term the effective
powers of $u_a,u_b$ include the shifts $1/2,-1/2$ from (1).
The search degree is the sum of absolute effective powers plus the
weight of the offset powers. The large root of $V+V^{-1}=2D_j$
at infinity gives the unit factor $(1+\sqrt{1-4x})/2$ at
$x=(2D_j)^{-2}$. Expanding its fractional powers gives small
independent systems for the full rows. The remaining edge equations
can mix those systems. The search uses modular pivots, rational
solves and lattice reduction, then takes real combinations and
expands back in signed roots. Its completeness, dimension estimates
and choices of short vectors are unnecessary for the proof.

## 4. Checking all integer levels at two

[The lifting code](lift.py) works with $a=16U,b=16V$,
$U,V\in\mathbf Z_2$. It uses the [half-angle series](../global-gaussian/two-edges.md#4-dyadic-certificate-and-repeated-diagonals),
the [residue-class translation](../global-gaussian/dyadic_charts.py)
and the [bounded-integer lift](../global-gaussian/one-full.md#4-small-integer-values-and-two-variable-lifting).

For positive degree $n$ the homogeneous part of each original root
with initial value one is divisible by $2^{2n+1}$. This follows from
the binomial formula in §3. The same holds for $z_a,z_b^{-\sigma}$
since even and odd degrees come from the sum and difference of the
two roots, respectively. Their product has the same divisibility.
Recursively squaring the series for $P_0$ with constant one gives
divisibility by $2^{n+1}$ in degree $n\ge1$. Indeed the degree-$n$
term in the product and all contributions from two positive degrees
of the square root are multiples of $2^{n+2}$ before the division by
two. This selects the prescribed $1\bmod4$ lift. After exact series
construction, including division by two of the imported doubled phase
coordinates, use degree 63 and modulus $2^{63}$. All higher degrees
vanish at this precision, also after replacing
$$
                  (U,V)=(u,v)+2^l(X,Y).
$$
A monomial with $a^A b^B$ has an extra $4(A+B)$ bits of divisibility.
Only the low 63 bits are needed in unsigned 64-bit products and sums.

For each choice of switches and chart, take integer combinations of
the verified sections. For the resulting $F$ subtract an integer $c_0$
so that
$$
             f(X,Y)=(F-c_0)/2^S
                  \in\mathbf Z_2\langle X,Y\rangle .
$$
Here $F$ is evaluated after the substitution. All nonconstant
coefficients are checked for divisibility by $2^S$ after the
combinations are chosen. Use the exact value $F(0,0)$ in the chart
through the origin. On initial sections the sum of absolute coefficients
is checked to be below $2^{62}$, so recovery from the series is exact
there. On other charts take the centered residue of the constant
modulo $2^S$. Thus $f$ takes a rational integer value at a compatible
grid. If $F_j$ is a term coefficient with $t_j$ single-root slots and
powers $a^{A_j}b^{B_j}$, a valid integer bound is
$$
 R=\left\lfloor
 \frac{100|c_0|+\sum_j |F_j| w_j}{100\cdot2^S}
 \right\rfloor,\qquad
 w_j=\left\lceil100\cdot 2^{t_j/2}
 \frac{A_j^{A_j}B_j^{B_j}}{(A_j+B_j)^{A_j+B_j}}\right\rceil .
$$
Use $0^0=1$. Indeed $|a|+|b|\le1$, paired roots have product of absolute
value at most one, and $|\Re P|,|\Im P|\le1$. The weights are rounded
with integer arithmetic.

Lift both coordinates one bit at a time, keeping only residues of
each $f$ consistent with $[-R,R]$. The depth limit inside a chart is
$63-S$. Empty residue sets exclude that chart. In a chart through
the origin another certificate can stop at depth $k$ when only the
origin remains and $2^k$ exceeds all bounds. The integer values must
then be zero. If two linear terms have determinant of valuation $d<k$,
a nonzero solution with minimum coordinate valuation $t\ge k$ would
give $t+d\ge2t$ by the adjugate applied to the two equations. This is
impossible. The isolated origin has repeated entries. A search cap or
an unproved branch cannot certify exclusion. The first pattern allows
subdivision of an unresolved chart into its four children.

### Repeated-entry lines

We also use exact powers of $U,V,U-V,U+V$ in the second through
fourth patterns. Each is nonzero at a proper grid. Use only lines
through the center of the chart under consideration. For a prospective
division replace $c_0$ by the exact $c_*=F(0,0)$ at the **original**
origin. Require $\delta=(c_*-c_0)/2^S$ to be an integer and increase
$R$ by $|\delta|$. Check the powers on $F-c_*$ before any modular
truncation.

For a diagonal use $a=t,b=\pm t+4\Delta s$ with
$\Delta=(1-t^2)(1-4t^2)$ and the
[exact diagonal calculation](../global-gaussian/half_diagonals.py)
through order four in $s$. That code uses the exponent $-\sigma$ in
the lift also as the switch of $y_b$, so the check compensates by
negating every term with a $Y_b$ factor. It takes twice the section
and twice the constant to match the doubled phase coordinates. For
the axis $b=0$ take $b=4\Delta s$ and require separate cancellation
of $G-c_*,H,K$. For $a=0$ first exchange the corners and interchange
the two roots of $d$. In each coefficient reduce all paired radicals
to polynomials, as in the
[axis calculation](../global-gaussian/three-full.md#3-multiplicities-on-both-axes).
Only consecutive vanishing orders count. The modular estimates used
to prioritize these checks never certify a factor.

The verified product divides the normalized series after translation
in the corresponding local linear forms. Indeed monic division in
each homogeneous degree is integral and preserves convergence, and
the pairwise nonassociate forms generate prime ideals. The same
division of the truncated series gives the quotient modulo $2^{63-S}$
since the omitted coefficients all vanish at that precision. If the
integer bound forces a zero value for the section at any residue,
also require the quotient to vanish there modulo the current power
of two. For the linear determinant test a quotient is used only
through the origin with an additional exact check. If the product
has degree $n$, evaluate the degree-$n$ term of $F-c_*$ on
$(U,V)=(2t,t)$. Since none of the four factors vanishes identically
on this line, zero coefficient of $t^n$ proves the quotient has
zero constant.

## 5. Reproduction

Run [the proof driver](prove.py) from this directory. The arithmetic
environment here is Python 3.14.4, python-flint 0.9.0 and NumPy 2.3.5.

~~~sh
python3 -B prove.py
~~~

A single number from 1 through 4 as an argument runs just that pattern.
The neighboring [global Gaussian directory](../global-gaussian/) supplies
the input list, signed-root data and lifting routines. No saved search
state, height estimate or number-field calculation is needed. Lattice
reduction can select different vectors on other versions. The proof
requires verified principal parts and a completed exclusion for every
branch in the run.

## 6. Completed calculations

Each row below covers $2^4=16$ choices of $(v,w,z,\eta)$. "Degree" is
the largest root degree of the retained $G,H,K$, without counting
the half-angle factor. The section count is the number checked and
used to form combinations. In a translated chart away from the origin
only the twenty lowest resulting bounds are needed. Depth is measured
within the chart.

| Pattern | $\sigma$ | Search degree | Degree | Sections | $S$ | Initial $l$ | Empty | Isolated | Max depth |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| 1 | $-1$ | 22 | 23 | 40 | 43 | 2 | 243 | 16 | 19 |
| 1 | $+1$ | 22 | 23 | 40 | 43 | 2 | 240 | 16 | 13 |
| 2 | $+1$ | 20 | 20 | 40 | 41 | 0 | 4 | 12 | 15 |
| 2 | $-1$ | 22 | 23 | 45 | 43 | 1 | 52 | 12 | 15 |
| 3 | $-1$ | 20 | 20 | 40 | 41 | 0 | 4 | 12 | 16 |
| 3 | $+1$ | 22 | 22 | 45 | 43 | 1 | 52 | 12 | 13 |
| 4 | $-1$ | 22 | 22 | 45 | 43 | 0 | 8 | 8 | 15 |
| 4 | $+1$ | 22 | 22 | 45 | 43 | 0 | 8 | 8 | 9 |

The first row includes one chart at $l=2$ replaced by four at $l=3$,
of which three are empty and one has an isolated origin. In total
the verifier checked 340 sections across the eight rows and covered
all 128 signed branches. Of 707 final residue classes, 611 are empty
after imposing the necessary conditions for a proper grid and 96
have only the isolated origin. In 32 of the empty classes, the
repeated origin was present before quotient filtering. Both outcomes
exclude a proper grid, which proves the theorem.
