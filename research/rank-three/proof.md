# Certificates for the additional rank-three lists

This is the finite part of the [rank-three bound](README.md).
The [verifier](verify.py) uses the standard library, independently of
the search that produced the [integer polynomials](data/). Every
record is an array `[matrix, signs, proof]` in census order.

## 1. Census and bases

Use the [normalization and coherent-triple lemma](../laurent-certificates/proof.md#1-from-offsets-to-phases)
for a primitive square. For each distinct row up to inversion write
$m_i$ for the primitive row, $X_i$ for its phase generator and $P_i$
for the product of the associated $p^{g_p}$. Write $M$ for the matrix
with rows $m_i$. The following properties are all that the calculation
uses about these groups.

* The width $k_i$ is attained in at least three positions. If $k_i>1$,
  just one position has smaller absolute value $j$, with $0<j<k_i$
  and $\gcd(j,k_i)=1$. Width one permits one zero or four signs.
* Use $X_i=\prod_{p\in i}(\pi_p/\bar\pi_p)^{2g_p}$, choosing the primes
  over $p$ so that the original indices have row $g_p m_i$.
  These are squares of rational points on the unit circle.
  The two valuations of $X_i$ at a prime in its group are $\pm2g_p$.
  At primes outside the group they vanish.
* Give each column a sign $s_j$. The imaginary parts of the signed
  monomials, meaning that $s_j=-1$ inverts the monomial, are the two
  corners followed by their sum and difference, divided by $e^2$.
  The columns are distinct up to sign.

[The census](models.py) takes a nonnegative first row of largest width,
possible by column inversions. It generates every combination of
distinct remaining rows, unordered among sets of equal width and taken
up to row sign. The first row has no zero. Check column distinctness,
rational rank three by signed minors, and the coherent-triple lemma.
Canonicalize over the column switches, physical permutations and
row symmetries of [the three-row census](../laurent-certificates/proof.md#2-counting-the-necessary-patterns).
The same operations work for any number of rows. All eight choices
$(1,\pm1,\pm1,\pm1)$ for $s$ are tested for each surviving matrix.

Apply the [oriented triple inequalities](../width-six/README.md#2-height-of-an-oriented-triple)
and [local comparisons](../width-six/README.md#3-local-powers-and-the-first-variation)
to the groups. Their proofs use one valuation at a time and products
over the other groups, so neither the three-group restriction nor a
bound of three on the individual widths is needed. The same
[integer calculation](../width-six/census.py) checks products of these
inequalities with one variable per group. For lists of total width
seven or eight we add the [exceptional edge inequalities](../prime-support/edge-norm.md).
In the notation there, each inequality $A^2/B^2<9/97$ has exponent
$2(k_i-|m_{io}|)$ in $P_i$ and $-2|d_l|$ in each other $P_l$.
Simultaneous reversal of the signs in the difference defining $d_l$
does not change these exponents. The bounds apply before any column
sign is chosen. On some lists of total width eight, the elimination
routine skips products that would involve large powers. This can only
leave more systems for the next stage. Every actual exclusion includes
a check of the multiplied inequality using the original exponents.

### Three independent generators

A record may specify a three-row integer matrix $R$ in `basis`.
Otherwise take $R=M$. The verifier solves for a matrix $C$ over
$\mathbb Z$ such that
$$
                          M=CR.
$$
It requires $R$ to have rank three and checks the equality in all four
columns. The columns of $C$ are therefore independent. Define
$$
 Y_j=\prod_i X_i^{C_{ij}},\qquad
 Z_t=\prod_{j=1}^3 Y_j^{t_j},\qquad
 S_t=\Im Z_t,\quad R_t=\Re Z_t .
$$
Here $R_t$ denotes a real part, as distinct from the basis matrix $R$.
For any nonzero $t\in\mathbb Z^3$ at least one group has a nonzero
valuation of $Z_t$, since $Ct\ne0$. Thus $Z_t$ is never a root of
unity. For the signed columns $a,b,c,d$ of $R$ we have
$$
 F=S_a+S_b-S_c=0,\qquad G=S_a-S_b-S_d=0.               \tag{1}
$$
Every $S_t$ is divisible by 8 and 3, and $R_t$ is $1\bmod32$.
Statements at a prime apply to rationals integral there.

This change of variables preserves all local arguments at 2 in
[the Laurent proof](../laurent-certificates/proof.md#4-direct-tests-at-2).
For integrality away from 2 it matters that the valuation directions
are the **rows of $C$**, which need not be coordinate axes. At the
prime with negative valuation of $X_i$, the pole order of $Z_t$ is
$2g_p C_i\cdot t$ when that dot product is positive. We can reverse
the direction by choosing the conjugate prime. For a rational witness,
integrality at either of the two primes implies integrality at both.

## 2. Direct exclusions and whole-phase witnesses

For `direct` apply [the plane, line and addition arguments](../laurent-certificates/proof.md#4-direct-tests-at-2)
to (1). Two refinements cover a few more cases.

Let $\Lambda$ be the saturation of the two independent linear rows of
(1), and $s$ the least valuation at 2 of $S_t$ on nonzero elements of
$\Lambda$. Here $3\le s<\infty$. The line argument gives additivity
on $\Lambda$ modulo $2^{s+5}$ and
$$
 S_{t+u}-S_t=S_u+O_{s+5}\quad(u\in\Lambda).
$$
We write $O_j$ for valuation at least $j$. Require both equations to
vanish after projection modulo $\Lambda$. As in the line argument, the
sines at both linear rows are then $O_{s+5}$.

Consider one equation with linear row $l$, and let $h$ be the other
linear row. Put $\Lambda'=2\Lambda+\mathbb Z h$. For $u\in\Lambda'$
we have $S_u=O_{s+1}$, so $1-R_u=O_{2s+1}$. In particular
$$
 S_{t+u}-S_t=S_u+O_{s+6}\qquad (u\in\Lambda')
$$
by $R_t=1+O_5$ and $S_t=O_3$. Thus additivity on $\Lambda'$ also
has this improved precision.

Require that within each projected class up to inversion, exponents
agree modulo $2\mathbb Z^3+\mathbb Z h$, including the representative
zero in the zero class. After reorientation, the differences from
a common representative are in $\Lambda'$ by saturation. Subtract
the common terms and sum the improved congruences to obtain
$S_l=O_{s+6}$. Finally require $l$ even, hence $l/2\in\Lambda$.
The double-angle formula gives $S_{l/2}=O_{s+5}$. When the original
linear rows have index of valuation five in $\Lambda$, the halved
row and $h$ have index of valuation four. Additivity on $\Lambda$
contradicts minimality of $s$ as before. This is `divided_line` in
[local.py](local.py).

For `at_three` choose the signs of $Y_j$ so all real parts reduce
to $1\bmod3$. This is possible since every $S_t$ is $0\bmod3$.
Absorb the signs into the four coefficients in (1). The checker
allows all eight twists. The real parts of all new monomials are
$1\bmod9$ by the norm equation and their sines are still nonzero
for nonzero exponents. With $s$ now the minimum valuation at 3
on the saturation, $s\ge1$. For $u$ in the saturation the real
part satisfies $1-R_u=O_{2s}$, hence the addition formula gives
$S_{t+u}-S_t=S_u+O_{s+2}$ in 3-adic notation. The line argument
therefore works if for every twist the projected equations vanish
and the index has valuation less than two at 3.

### Witness types

A whole-phase witness has one of the forms
$$
 P=\sum c_t (R_t-1)\quad\text{or}\quad P=\sum c_t S_t
$$
as `parity` is $1$ or $-1$. Each `terms` entry is `[x,y,z,c]`, with
$t=(x,y,z)$ lexicographically positive. We require nonzero integer
coefficients and no repetitions. Hence
$$
 |P|<H=\sum |c_t|+
 \begin{cases}|\sum c_t|&\text{for real parts},\\0&\text{for sines}.\end{cases}
$$
There are three ways to certify $P\in\mathbb Z$.

1. For `box`, $C$ is the identity. Check membership in the projected
   span of [Laurent translates](../laurent-certificates/proof.md#3-proving-integrality)
   of (1) with the stated `radius`.
2. For `triangle` use [leading triangular faces](../width-six/README.md#cancelling-poles)
   along each $v=C_i$. Replace exponent $t$ by its other two components
   and $v\cdot t$, deleting a component where $v$ is nonzero. This
   integer linear map is injective, so cancellation in the transformed
   coordinates is valid in the original lattice. Each replacement
   translates an equation by a difference of actual exponent vectors.
   The [same routine](../width-six/faces.py) works with either sign
   between a term and its inverse.
3. For `projection` use the two-variable equation of Section 3.
   The witness must omit the last variable.

For the contradiction use the [local expansions](../laurent-certificates/proof.md#5-a-finite-expansion-for-the-other-systems)
and [dependent-row calculation](../laurent-certificates/proof.md#6-when-the-two-linear-rows-are-dependent).
They prove nonvanishing and a divisor of $P$. The `primes` list
in Section 5 excludes any remaining nonzero multiples in $(-H,H)$.
It is empty when no auxiliary primes are needed.
Some sine witnesses use the [three-row determinant test](../width-six/README.md#integral-imaginary-part-cases)
instead. Each would give a multiple of 24 by the universal
congruences. At a zero, adjoining the witness linear row to the two
from (1) gives a matrix whose largest Smith invariant has valuation
less than five, impossible by the same first-order expansion.

### When an integer witness has to vanish

In a `forced` record each listed sine sum is integral by the same
pole checks. Its value is a multiple of 24. Section 5 excludes every
nonzero such value in the strict height range, so we may adjoin the
sum as an **extra equation** to (1). This works even if (1) determines
the tangent direction with too little precision to test the sum directly.

Let $B$ be the matrix of the enlarged list of linear terms. For any
three rows with nonzero determinant $\Delta$ let $d$ be the gcd of their
two-by-two minors. Put $m=\min_j v_2(\Im Y_j)\ge3$. At the identity the
error in replacing each sine by its linear term in these three imaginary
parts has valuation at least $3m-1\ge m+5$. Multiplying the three
equations by the adjugate gives
$$
 v_2(\Delta)+m\ \ge\ m+5+v_2(d).
$$
A triple violating this bound is impossible. Alternatively, apply the
line argument of Section 2 to any two equations of the enlarged list.
That argument uses only the linear terms, their index and cancellation
of the projected sine sums. It applies to arbitrary integer combinations
of sines. The [local verifier](local.py) checks one of these two
contradictions.

## 3. Eliminating a full row

Suppose the last row of the basis consists of four signs $z_j$. Write
the unsigned columns of $R$ as $(x_j,y_j,z_j)$. Use
$$
 V_j=s_j z_j Y_1^{z_jx_j}Y_2^{z_jy_j},\qquad
 A=V_1+V_2-V_3,\qquad B=V_1-V_2-V_4.
$$
Both $Y_3 A$ and $Y_3 B$ are real by (1). Thus the Laurent polynomial
$$
                    H=A B^*-B A^*                            \tag{2}
$$
vanishes, with star inverting both variables. This deduction, also
used in [Long's phase elimination][long], requires no division by
either expression.

In a few records we can divide $H$ by one or more factors
$Y_j+\epsilon$, with $\epsilon=\pm1$ and $j=1$ or $2$. Each factor
is nonzero by independence. The entries of `factors` are pairs
$[j-1,\epsilon]$. The verifier divides in the indicated variable down
to the smallest exponent of that variable and requires zero remainder.
In those records use the resulting quotient throughout the pole check
and the finite-field sieve. Even when a removed factor vanishes in a
finite field, the quotient still vanishes there because it was zero as
a rational Gaussian value before reduction.

Project each row of $C$ onto its first two coordinates. Discard zero
projections and take the other directions primitive up to sign. This
gives every possible pole direction for a function of $Y_1,Y_2$.
For one such $v$ give a Laurent monomial of exponent $t$ degree
$v\cdot t$. At a supporting prime, choose its conjugate if necessary
so that a degree-one term has pole order $b>0$. A term of degree $d$
then has valuation $-bd$ before accounting for its coefficient.

A `single` record ends here. In some direction one monomial of the
quotient has uniquely largest degree and its coefficient is a signed
power of two. At any supporting prime this term has uniquely smallest
valuation, contradicting the vanishing equation.

Otherwise, for each direction cancel all positive degrees of $2P$. On the leading
edge of $H$, order the exponents by a coordinate $j$ transverse to
$v$ (the second if the first component of $v$ is nonzero, and the
first otherwise). Let $e,f$ be the two ends in increasing order and
$w=f_j-e_j>0$. A term at exponent $n$ in a positive layer is replaced
as follows.

* If $n_j\ge w$, use the translate of (2) taking $f$ to $n$ and
  solve for that term. All same-degree terms of the replacement have
  transverse coordinate between $n_j-w$ and $n_j-1$.
* If $n_j<0$, do the same at $e$. The new same-degree coordinates are
  between $n_j+1$ and $n_j+w$.
* Combine the remaining terms with $0\le n_j<w$. Their coefficients
  must cancel exactly in this layer. Continue in descending degree.

[The reduction](poles.py) checks for dyadic rational coefficients, so
the operations introduce no pole at an odd prime. Both moves terminate
in each layer. Discarding nonpositive degrees loses only integral
terms. Since the original $P$ is integral at 2 and has no other
possible denominators, success in every direction gives $P\in\mathbb Z$.

## 4. Local square roots

A local root choice requires a row group containing **one prime**.
In every `branches` or `edges` calculation the
[root checker](roots.py) records the set $I$ of groups used for
such choices. At other groups the pole cancellation applies
simultaneously to all primes. A `cover` record gives alternative
calculations for the same signed matrix.

Let $D$ be the set of groups containing at least two primes.
If $L(e)\le8$, then
$$
 \sum_i k_i+\sum_{i\in D} k_i\le8.
$$
For **every** subset $D$ passing this inequality the verifier requires
at least one calculation with $I\cap D=\varnothing$. This accounts
even for different choices at distinct primes of the same group.
For a list of total width eight only $D=\varnothing$ needs checking.
In a list of total width seven we use only rows of width at least
two for the local choices. In $(2,2,1,1)$, if one of the first two
groups is repeated then every other group is a singleton. The
alternative calculations in that file use this fact.

### Projected half-phases
Choose rational circle points $U_j^2=Y_j$. Choose their signs so
$\Re U_j\equiv1\bmod8$ and $\Im U_j\equiv0\bmod4$. This is possible
because products of the unsquared Gaussian ratios have odd real part
and imaginary part divisible by four. The norm equation then gives
the stated choice of real part. Write $T_n=U_1^{n_1}U_2^{n_2}$.

For `branches` the terms `[x,y,kind,c]` mean
$c(\Re T_{(x,y)}-1)$ for `kind=0` and $c\Im T_{(x,y)}$ for `kind=1`.
The strict height bound for this mixed sum is
$$
 H_P=\sum |c|+\left|\sum_{\text{kind}=0}c\right|.
$$
The independence argument in Section 1 applies to the squares of all
nonconstant monomials. Again all possible odd denominators occur at
the projected directions. Use degree $v\cdot n$ in the half-variables.
Write $b$ for the pole order per degree in the half-variables. This is
half the former order and still a positive integer.

### Local alternatives on a binomial edge

Write (2) in the new variables as $\sum h_t T_{2t}=0$.
When the leading edge for $v$ has just $e,f$, with
$|h_e|=|h_f|$, put
$$
 \Delta=f-e,\quad
 E=\sum_{t\ne e,f} (h_t/h_e)T_{2(t-e)},\qquad
 T_\Delta^2=-(h_e/h_f)(1+E).                          \tag{3}
$$
The verifier checks that each $h_t/h_e$ is dyadic. Every term in
$E$ has degree at most $-2$, hence valuation at least $2b$. At the
supporting split prime
$T_\Delta$ is a unit with residue one of the two square roots of
$-h_e/h_f$. Write the selected root as $\lambda=i^r$ with
$r=0,2$ for a square root of $1$ or $r=1,3$ for a square root of $-1$.
These are distinct in the residue field since the prime is odd.

Use this split only if the direction comes from **exactly one** row of
$C$ and that row has a single underlying prime. Different primes in
the same direction could otherwise select different roots. For each
signed system the checker takes the Cartesian product of both choices
at all split directions. The integer witness may depend on the complete
choice of roots. In the actual square, at least one such choice must
hold simultaneously. The data list the root exponents in lexicographic
order of the oriented primitive rays listed in `directions`. Other rays use the
ordinary moves of Section 3 with all exponents of $H$ doubled.

### Cancellation after the split

At a selected ray put $N$ equal to the largest positive degree
of a term in $2P$, or zero if none occur. Multiply the positive
part of $2P$ by
$$
                       (T_\Delta+\lambda)^N.              \tag{4}
$$
This has degree zero and reduces to $(2\lambda)^N\ne0$. Proving
integrality after this multiplication proves it before multiplication
as well. The exponent $N$ is just a convenient choice for the given
certificates. Expand (4) by the ordinary binomial theorem and use
the same reduction as in Section 3 with all exponents of $H$ doubled.
Keep real and imaginary coefficients separate. In $2P$ an input term
has coefficient $c\,i^{-\text{kind}}$ at $n$ and the conjugate
coefficient at $-n$, apart from the harmless constant.

### One or more square roots before projection

An `edges` record uses either the phases $Y_j$ in three dimensions
(`half=false`) or their normalized square roots $U_j$ (`half=true`).
Write $V_t$ for a monomial in the chosen generators. Double all three
exponents of the original equations when using $U_j$. Each
`terms` entry is `[x,y,z,kind,c]`, with the same interpretation for
$V_{(x,y,z)}$ as above for $T_{(x,y)}$.

For each row index $i$ in `rows`, starting at zero, put $v=C_i$.
In the Laurent equations $2iF=2iG=0$, require three exponents of
largest $v$-degree. Eliminate one of them by an integer linear
combination. Check that the two remaining exponents $e,f$ have
coefficients $c_e,c_f$ of equal magnitude 1 or 2 and
$f-e=2\Delta$ for the matching entry of `deltas`. Divide by the
monomial at $e$. Lower terms vanish in the residue field, so
$$
                   V_\Delta^2\equiv-c_e/c_f .
$$
Take the Cartesian product of both roots $\lambda=i^r$ at every
listed row. For each combination use the corresponding witness,
multiplying its positive layer at each chosen prime by the local
unit $(V_\Delta+\lambda)^N$ as in (4). Other rows need no such
multiplier. Apply the triangular reduction of Section 2 to the
positive layers, separately for both parts of the coefficients.

At a full row $v=(0,0,1)$ the checker uses another reduction. All
positive terms must have the degree of the leading forms, one for
whole phases or two for half-phases. The two forms are $Y_3 A$
and $Y_3 B$ from Section 3. At this prime each equals its conjugate
expression of negative degree, hence is integral. Translate the
forms only by monomials in the first two generators, which are units
here. The [integer elimination](../laurent-certificates/integrality.py)
checks that each coefficient part of the positive layer lies in this
span over $\mathbb Z[1/2]$. It suffices to try the translates in the
box of radius equal to the largest absolute transverse coordinate of
a positive term since only successful reductions are accepted.

### Nonvanishing of a mixed sum

In either dimension, if a half-phase witness has all exponents
even, divide the exponents by two and treat it as a whole-phase
witness. A three-dimensional whole-phase witness of a single kind
uses Section 2's tests, including the quartic correction for cosines.
Use the following calculation for the other `edges` witnesses and
all `branches` witnesses.

Use $a=3$ for the generators $Y_j$ or $a=2$ for the $U_j$. With $y_j$
their imaginary parts let
$$
 m=\min_{1\le j\le3} v_2(y_j)\ge a,\qquad
 \theta_j=y_j+y_j^3/6.
$$
Let $A_0$ be the two linear rows of (1). When independent, take the
primitive cross product $D$ of the rows and let $k$ be the valuation
at 2 of the gcd of their three minors. We require $k<5$.

For $T=t\cdot\theta$ the sine and cosine expansions
[through degree four](../laurent-certificates/proof.md#5-a-finite-expansion-for-the-other-systems)
hold with the same errors $O_{5m-3}$ and $O_{6m-4}$ for $m\ge2$.
The multiplication argument there uses $2m\ge4$ and the real parts
are $1\bmod8$. For $a=3$ we have $A_0\theta=O_{3m-1}$.
For $a=2$ the offset phases are **squares** of the monomials in
these generators. Half the sine of the doubled angle is the product
of the sine and cosine, hence
$$
 T-\tfrac23 T^3+O_{5m-3}=T+O_{3m+1}.
$$
Thus in either case $A_0\theta=O_{m+5}$. Solving with a minor of
valuation $k$ gives
$$
                \theta=nD+O_{m+5-k},\qquad v_2(n)=m.
$$

When the two rows are dependent, use the additional row of
[the divided relation](../laurent-certificates/proof.md#6-when-the-two-linear-rows-are-dependent)
and the original row giving the smaller minor valuation. Define $D$
from this pair and take $k$ equal to its minor valuation **plus one**.
Indeed the new row evaluated at the whole-phase angle vector is
$O_{3m-2}$ for $a=3$ and $O_{3(m+1)-2}$ for $a=2$. In the latter
case the minimum valuation of the whole-phase sines is $m+1$ by
doubling. Their angle vector divided by two differs from $\theta$ by
$O_{3m+1}$ by the same doubled sine expansion and the cubic correction.
The new row evaluated at $\theta$ therefore gives $O_{m+4}$ in either
case. The same approximation to $\theta$ holds with this adjusted $k<5$.

Put $\ell=\sum_{\rm sine} c(t\cdot D)$ and
$q=\sum_{\rm real} c(t\cdot D)^2$, appending a zero third component to
two-dimensional exponents. Use the adjusted exponents above. Write
$v=v_2$ with $v(0)=+\infty$.

* If $v(\ell)<\min(5-k,2a-1,a-1+v(q))$, then
  $v(P)=m+v(\ell)$. Indeed the linear term $\ell n$ dominates its
  error $O_{m+5-k}$, the cubic sine terms $O_{3m-1}$ and $-qn^2/2$.
  The change in the quadratic terms is $O_{2m+5-k}$ since $k<5$,
  and the higher terms of the cosine are $O_{4m-3}$.
* For a pure real-part sum with $v(q)<\min(6-k,2a-2)$ the quadratic
  term dominates both of its errors, giving $v(P)=2m-1+v(q)$.

These tests prove a nonzero multiple of $2^{a+v(\ell)}$ or
$2^{2a-1+v(q)}$, respectively. They do not require an upper bound on
$m$.

## 5. Sieving possible integer values

All denominators of the phases are products of split primes.
At any prime $p\equiv3\bmod4$, reduce in $\mathbb F_p[i]$. The
[finite sieve](sieve.py) lists the norm-one group and checks a
generator against the full list. Even powers of that generator are
exactly its squares.

For whole phases, enumerate all triples of squares satisfying (1).
For three-dimensional half-phase witnesses lift every such triple
by taking both square roots of each coordinate. This gives eight
triples in the full group, with no restriction on the signs of the
lifts.

For projected half-phase witnesses, enumerate the first two squares
$Y_1,Y_2$ and form
$A,B$ of (2). Both must lie on a common line over $\mathbb F_p$
generated by a square unit, since multiplication by $Y_3$ takes both
to the base field. The sieve checks linear dependence and membership
of both values in the union of such lines, retaining zero. For each
retained pair check the reduced equation as well if factors have
been removed. Take both square roots of each coordinate to evaluate
the witness. This need only give a superset of the possible residues.
In particular no choice of root at a split prime is imposed at an
inert prime.

If $P$ is known to be a nonzero multiple of $D_0$ with $|P|<H_P$,
the possible integers $j=P/D_0$ satisfy
$$
              0<|j|\le\left\lfloor(H_P-1)/D_0\right\rfloor .
$$
For each listed prime retain the residues of $j$ for which $jD_0$ is
attained in the finite calculation. No such integer passes every filter.

### A short local example

Take [line 34 of the four-row file](data/2-2-1-1.jsonl#L34), signs
$(1,1,1,-1)$, with
$$
 R=\begin{pmatrix}0&0&1&1\\1&0&-1&1\\1&1&1&-1\end{pmatrix},
 \qquad
 C=\begin{pmatrix}2&1&1\\-2&1&1\\0&0&1\\0&1&0\end{pmatrix}.
$$
In the first alternative the two split rays are $(2,-1),(2,1)$. For the choice of roots
$(1,-1)$, encoded as `[0,2]`, set $C_{xy}=\Re(U_1^x U_2^y)-1$.
The witness is
$$
        P=-7C_{1,0}-8C_{2,-2}+4C_{2,0}+8C_{2,2}+8C_{3,0}.
$$
The linear rows are $(-1,2,1),(1,2,-1)$, so $D=(-1,0,-1)$ and $k=2$.
Here $q=81$ and $H_P=40$. After the pole check $P$ must be a nonzero
multiple of 8 of magnitude below 40. At 3 the possible residues
$\{0,1\}$ leave $-32,-24,-8,16,24$. At 7 the residues $\{0,2,5\}$
leave only $16$, which fails at 11 where the residues are $\{0,2,9\}$.
The other three choices have their own witnesses in the same record.
The ray $(0,1)$ uses ordinary cancellation, even when it comes from
more than one prime. The two other alternatives cover a repeated
width-two group by splitting only at the opposite width-two group
and the last group.

## 6. Multiplicative relations used in the census

For widths $(2,2,1,1)$ the inequalities leave 360 signed systems.
If $K$ generates the primitive kernel of $M$, the signed phases obey
a multiplicative relation with exponents $(s_jK_j)_j$, since the
valuation sums in each group vanish. This is an exact equality to
one in our monomial convention. Sorting the four magnitudes retains
enough information for the following inputs, which cover every sign
and placement.

| Sorted magnitudes | Signed systems | Argument |
|---|---:|---|
| $(0,1,1,4),(0,1,2,2),(0,2,2,3)$ | 128 | [Three active phases](../three-term-characters/) |
| $(0,1,3,4)$ | 57 | [The case $k=3$ of the unequal weights](../unequal-character/) |
| $(1,1,4,4),(3,3,4,4)$ | 48 | [Paired coefficients](../paired-characters/) |

The remaining 127 records consist of 30 direct line arguments, 69
triangular reductions and 28 covers checked across 216 choices of
local roots, counting all alternatives. All 28 covers have sorted
magnitudes $(1,1,2,4)$.

For widths $(2,2,2,1)$ a further 56 systems have magnitudes
$(0,1,2,2)$ and 32 have $(0,2,2,3)$. For $(2,2,1,1,1)$ another
12 have $(0,1,3,4)$. These use the same arguments.

The following table gives all additional inputs at total width eight.

| Widths | Magnitudes | Signed systems | Argument |
|---|---|---:|---|
| $(3,3,1,1)$ | $(0,1,2,3),(0,1,5,6)$ | 112 | [Unequal weights](../unequal-character/), $k=2,5$ |
| $(3,3,1,1)$ | $(1,1,3,3),(2,2,3,3),(1,1,6,6),(5,5,6,6)$ | 96 | [Pairs with ratios $3,3/2,6,6/5$](../paired-six/) |
| $(3,3,1,1)$ | $(0,1,1,3),(0,1,1,6)$, selected placements | 48 | [Repeated exponents](../three-offsets/angular-relations.md) |
| $(2,2,2,2)$ | $(0,0,1,2)$ | 32 | [The square relation](../phase-square/) |
| $(2,2,2,2)$ | $(0,1,2,2)$ | 32 | [Three active phases](../three-term-characters/) |
| $(2,2,2,1,1)$ | $(0,1,2,2),(0,2,2,3)$ | 96 | [Three active phases](../three-term-characters/) |

The placement test in the third row is essential for the cited
argument. When the omitted phase is an edge, the remaining three
imaginary parts have an additive relation with all three coefficient
magnitudes one. When the omitted phase is a corner, the remaining
corner has additive coefficient two. In the latter case apply this
argument only if both multiplicative exponents of magnitude one
occur on the edges. Thus the two phases with repeated exponent
always have equal additive weights. The cited theorem then requires
the third multiplicative exponent to be coprime to 210, excluding
both 3 and 6. The cases with corner magnitudes $0,1$ use explicit
certificates instead.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
