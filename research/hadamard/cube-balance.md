# Balance among the six primitive row products

**Proposed proof. AI-generated research, unrefereed.**

Use the notation of the [cube relation](cube-relations.md) and its
[height bound](cube-height.md).
In particular all six primitive row directions occur, the vertex
denominator is $N$ and the central root is $N^2$.
Orient the relation signs $s$ to put $s_A=1$ at the distinguished
slot $A$. Let $B$ be the other slot of the same kind and $C,D$
the two of the other kind. Choose the order and offset signs so that
$$
  D_A=D_C+D_D,\quad D_B=D_C-D_D
  \qquad\text{for a distinguished edge},
$$
$$
  D_C=D_A+D_B,\quad D_D=D_A-D_B
  \qquad\text{for a distinguished corner}.
$$
Reversing one offset conjugates its phase and flips the corresponding
relation sign. A simultaneous flip of all relation signs restores
$s_A=1$ when necessary.

For each permutation $v$ of $(-1,2,-2)$, write $P_v$ for the
product of $p^g$ over all primes whose oriented row in slot order
$A,B,C,D$ is $g(2,v)$. Thus $\prod_v P_v=N$.
Set $n=\log_2 N$.

**Theorem.** Every $P_v$ lies strictly between $N^{1/7}/7$
and $4N^{1/5}$. For a distinguished edge the sharper interval is
$(10N^{1/7}/31,2N^{1/5})$.
For every subset $S$ of directions,
$$
  \left|\sum_{v\in S}\log_2 P_v-\frac{|S|}{6}n\right|
    \le 18\sqrt n .
$$
Equivalently the sum of the positive deviations from $n/6$
is bounded by $18\sqrt n$. In particular all six products are
$N^{1/6+O(1/\sqrt{\log N})}$ uniformly.

## 1. Signs and local series

Write $Z_j$ for the normalized phase and $W_j=Z_j^2$.
Put
$$
  t=s_Bs_Cs_D Z_A,\qquad
  V_j=s_j W_j^{s_j}\quad(j=B,C,D).
$$
The phase equation gives $V_B V_C V_D=1/t$.
Indeed the row relation makes $Z_A\prod_{j\ne A}W_j^{s_j}$
a Gaussian unit and the normalization at two makes it one.
We have $W_A=t^2$ and $\Im V_j=D_j$. Hence the four expressions
$$
  T_A=t^4-1,\qquad T_j=t^2(V_j-V_j^{-1})
$$
satisfy the same linear offset equations, being the offsets
multiplied by $2\mathrm i t^2$.

At the chosen place over a prime of group $v$, the orders
of $t$ and $V_j$ are $2g$ and $2gv_j$ respectively.
Let $m$ denote the index with $v_m=-1$, $i$ that with
$v_i=-2$, and $j$ that with $v_j=2$. Express each of the
other two entries linearly in $T_A,T_m$. Specifically write
$$
   T_k=a_k(1-t^4)+b_k T_m\qquad (k=i,j).
$$
These coefficients are obtained by solving the two offset equations
above. For either profile their absolute $a_k$ are among
$1/2,1,2$. Modulo the prime, $T_m=0$ and $T_A=-1$.
Consequently
$$
 V_k=t^{v_k}\ell_k U_k,\qquad
 \ell_i=a_i,\quad\ell_j=-1/a_j,\quad
 \ell_m=1/(\ell_i\ell_j),
$$
where the three units $U_k$ are one modulo the prime and their
product is one.

Set $F_i=U_i,\ F_j=U_j^{-1}$, so $U_m=F_j/F_i$. Then
$$
 \begin{split}
 T_m &= t\ell_m U_m-t^3\ell_m^{-1}U_m^{-1},\\
 F_k &= 1-t^4+(b_k/a_k)T_m+(t^4/a_k^2)F_k^{-1}
                  \qquad(k=i,j).
 \end{split}                                                     \tag{1}
$$
Starting with constant terms one, these equations determine the
series successively over $\mathbf Z[1/2]$. Each occurrence of an
unknown on the right is multiplied by a positive power of $t$.
At an odd supporting prime the series converge to the actual units,
since each iteration improves the congruence by at least the order
of $t$. This gives a single expansion for each of the six rows
regardless of the number of primes in that group.

## 2. Turning orders into height bounds

For integer coefficient Laurent sums
$$
  f=\sum_e c_e\bigl(V^e-V^{-e}\bigr),\qquad
  H=\sum_e|c_e|,\qquad
  V^e=V_B^{e_1}V_C^{e_2}V_D^{e_3},
$$
the value $J=f/(2\mathrm i)$ is rational of absolute value at
most $H$. Its denominator is supported on the central primes,
since $J$ is a sum of imaginary parts with integer coefficients.
Suppose the orders in the variable $t$ are at least $h$ at
the rows in $S$ and at least $-d$ at the remaining rows. Put
$P_S=\prod_{v\in S}P_v$. By §1,
$$
                 J\, (N/P_S)^{2d}/P_S^{2h}\in\mathbf Z .
$$
Thus if $J\ne0$ then
$$
                      P_S^{2(d+h)}\le N^{2d}H .                  \tag{2}
$$
If a leading coefficient at one row is a unit at some prime of
that group, $J\ne0$ follows immediately. More generally, if
$J=0$ and the leading coefficient is a nonzero dyadic rational,
its odd numerator must be divisible by the square of the group
product. This follows by factoring out the leading power of $t$
and reducing the remaining series modulo $p^{2g}$ at every
prime of the group.

The following monomials will supply the principal terms of our sums.
For each layer $k\ge9$ take the six monomials
$$
       M_{kjr}=t^{-k}(t^2 V_j)^r,\quad j=B,C,D,\quad r=1,2.
$$
Their exponents in $V$ are $(k-2r){\bf1}+r e_j$. The order at
a row $v$ is $-k+(2+v_j)r$, always negative. At order $-k$
the coefficients of $M_{kjr}-M_{kjr}^{-1}$ are $\ell_j^r$ on
the two rows with $v_j=-2$, and zero elsewhere. For each fixed
$j$ the two values of $\ell_j$ on those rows are
$$
\begin{array}{c|cc}
     & j=B & j=C\ \text{or}\ D\\ \hline
 \text{edge} & \{1,-1\}&\{-1/2,-1\}\\
 \text{corner} & \{1,-1\}&\{-2,-1\}.
\end{array}
$$
In each pair the two distinct nonzero values make the matrix
with rows $(\ell_j,\ell_j^2)$ nonsingular. Thus a nonzero
combination of layers has a pole of order equal to its highest
nonzero layer at one or more of the six rows.

## 3. Fixed certificates

For each target row $v$ we use two witnesses of each of the
following types.

* For a lower bound, take $S$ to be the other five rows and use
  $d=6h$. The coefficients of $t^{-d}$ at $v$ have no common
  odd factor. A prime of this group therefore certifies at least
  one of the two evaluations as nonzero. Apply (2), obtaining
  $P_v^{2(d+h)}\ge N^{2h}/H$.
* For an upper bound take $S=\{v\}$ and $h=4d$. Check that
  the two coefficients of $t^{-d}$ at the row obtained from $v$
  by interchanging its last two entries have no common odd factor.
  Again (2) applies, giving $P_v^{2(d+h)}\le N^{2d}H$.

It suffices to check three target directions. The substitution
$V_C\leftrightarrow V_D,\ V_B\mapsto -V_B,\ t\mapsto -t$
preserves both systems and interchanges the last two components
of the row. It preserves coefficient heights and changes leading
coefficients only by signs.

Each pair in the [witness file](cube_balance.json) satisfies the
strict bound $H<C^{2(d+h)}$ in the following table.

| Distinguished slot | Bound | $d$ | $h$ | $C$ |
|---|---|---:|---:|---:|
| edge | lower | 126 | 21 | $31/10$ |
| corner | lower | 144 | 24 | 7 |
| edge | upper | 25 | 100 | 2 |
| corner | upper | 25 | 100 | 4 |

For the edge case the products therefore lie strictly between
$(10/31)N^{1/7}$ and $2N^{1/5}$, and for the corner case
strictly between $N^{1/7}/7$ and $4N^{1/5}$.

From the repository root run

~~~sh
python3 -B research/hadamard/cube_balance.py
~~~

The [verifier](cube_balance.py) uses standard-library integer and
rational arithmetic. It substitutes $t=4z$, retaining powers
$-d,\ldots,h-1$ and scaling the entire Laurent sum by
$16\cdot4^d$, which does not affect the odd-prime tests.
For each exponent it subtracts its least component, accounting
for the common shift by $V_B V_C V_D=1/t$.
The remaining exponents have maximum at most four, and
$\ell_B\ell_C\ell_D=1$ with all three constants in
$\{\pm1/2,\pm1,\pm2\}$. The factor 16 thus clears their
denominators.

The file lists the low terms explicitly. The high layers described
in §2 are compressed. Process $k=d,\ldots,9$ in that order.
For each $j$ solve the available equations for the two coefficients
of $M_{kjr}$ from the required cancellations at order $-k$ on
the rows of $S$ with $v_j=-2$. For two equations both
coefficients are forced, for one equation the first coefficient
is supplied, and for none both are supplied. The file gives the
first coefficient for the single-equation case first in each layer,
then the free pairs in $B,C,D$ order. This encoding only specifies
the polynomials. The verifier checks the resulting integer
coefficients, height, all required zero coefficients and the
leading-coefficient gcd directly.

As a cross-check, the 24 expanded Laurent sums were evaluated
separately using rational power series in the unscaled variable
$t$. With $X=t^2 V_i$, $Y=t^2/V_j$, one has $tV_m=Y/X$.
Iterating $X=T_i+t^4/X$ and $Y=-T_j+t^4/Y$ from their leading
constants reproduced all required vanishing coefficients and
the odd gcd tests.

## 4. Effective asymptotic balance

We give details of the constants to make the estimate independent
of a qualitative height comparison on curves. First we need two
bounds on the series (1). From the two offset equations,
$$
 |\ell_m|,\ |\ell_m|^{-1},\ |a_k|^{-1}\le2,\qquad
 |b_k/a_k|\max(|\ell_m|,|\ell_m|^{-1})\le2 .
$$
In each case $\ell_m,\ell_i,\ell_j$ and their inverses are
signed powers of two of magnitude at most two. The multipliers
$(b_k/a_k)\ell_m^{\pm1}$ have denominator dividing four.
Thus replacing $t$ by $4z$ in (1) gives integer coefficients
for all units and their inverses.

Equip series with the weighted sum of absolute coefficients at
radius $r=1/16$. Iterating (1) from $F_i=F_j=1$ preserves the
bound $\|F_k-1\|\le1/2$. Indeed $\|F_k\|\le3/2$,
$\|F_k^{-1}\|\le2$ by the geometric series and hence
$\|U_m^{\pm1}\|\le3$. The right side minus one has norm at most
$6(r+r^3)+9r^4<1/2$. Each coefficient stabilizes, so the same
bounds hold for the limiting series.

Take $S$ of size $m$, $1\le m\le5$. For any multiple $L$
of six with $L\ge240$, set
$$
             d=mL/6+16,\qquad h=L-d,\qquad K=6(d-8)=mL+48 .
$$
Use the $K$ terms in §2 from layers 9 through $d$.
At each row of $S$, impose the $L$ vanishing conditions at
powers $-d$ through $h-1$. The coefficient at power
$-d+j$, $0\le j<L$, becomes an integer after multiplication
by $4^{j+1}$ and its scaled absolute value is at most
$288\cdot64^j$. To see this, each monomial and its inverse
starts at power at least $-d$, followed by a constant of
denominator dividing four and magnitude at most four times a
unit power of norm at most nine. Its needed unit coefficient
is therefore of index at most $j$, with denominator dividing
$4^j$ and absolute value at most $9\cdot16^j$.
The difference of the two terms gives the stated estimate.

There is a nonzero integer combination of height
$H<2^{mL^2/15}$ satisfying these equations.
Indeed put $T=2^{\lfloor mL^2/15-\log_2 K\rfloor}$
and range each input over $0,\ldots,T-1$. Each scaled output
at index $j$ takes at most $576KT\cdot64^j$ values.
The total number of outputs is at most
$$
               (576KT)^{mL} 2^{3mL(L-1)} < T^K .
$$
For the strict inequality use $K\le6L$ and
$\log_2 K\le L/20$ for $L\ge240$. In detail,
$$
 48\log_2 T\ge (16/5)mL^2-48(\log_2 K+1)
             >mL\log_2(576K)+3mL(L-1).
$$
Subtract two different inputs with equal outputs. The coefficient
height is at most $K(T-1)$, as needed.

By the leading blocks in §2 this combination has a nonzero
leading pole coefficient at some row outside $S$.
Its denominator divides four and its absolute value is at most
$4H$, so its odd numerator is at most $16H$ in magnitude.

Suppose first that $\sqrt{n/m}\ge120$. Choose $L$ as the
largest multiple of six at most $2.06\sqrt{n/m}$, so
$L\ge2.01\sqrt{n/m}$. Then $L\ge240$ and
$$
  \log_2(16H)<4+(2.06)^2 n/15 < 2n/7-6
       <\log_2(P_v^2)
$$
for every group $v$, by §3 and $n\ge14400$.
Thus the witness cannot vanish by §2. Applying (2) gives
$$
 \log_2 P_S-\frac m6 n
 \le \frac{16n}{L}+\frac{mL}{30}
 \le \left(\frac{16}{2.01}+\frac{2.06}{30}\right)\sqrt{mn}
 <18\sqrt n .
$$

Otherwise apply §3 to all $6-m$ complementary products.
Since $n>90$ by the denominator bounds and
$(6-m)\sqrt m\le4\sqrt2$, we have
$$
 \log_2 P_S-\frac m6 n
   <(6-m)(n/42+3)
   \le \left(\frac{120\cdot4\sqrt2}{42}+\frac{15}{\sqrt{90}}\right)
        \sqrt n <18\sqrt n .
$$
Applying the upper bound also to the complement proves the
two-sided estimate. The empty and full sets give equality with
zero in the deviation.

## 5. All eight vertex denominators

For each $j=B,C,D$ set
$$
  G_j=\prod_{v_j=-1}P_v,\qquad
  H_{j,+}=\prod_{v_j=2}P_v,\qquad
  H_{j,-}=\prod_{v_j=-2}P_v .
$$
Each product contains two groups and hence has base-two logarithm
within $18\sqrt n$ of $n/3$. The central pair gcd at $j$ is
$G_j$, since its order is $g(2-|v_j|)$ at a prime of group $v$.

Keep the distinguished sign fixed and flip any subset of the
other three vertex signs. The resulting eight reduced denominators
are given by
$$
\begin{array}{c|c|c}
 \text{signs flipped} & \text{order divided by }g & \text{denominator}\\
 \hline
 \varnothing & 1 & N\\
 B,C,D & 3 & N^3\\
 j & |1-2v_j| & N^3 H_{j,-}^2\\
 \{B,C,D\}\setminus\{j\} & |3+2v_j| & N H_{j,+}^6 .
\end{array}
$$
Indeed the order is the absolute signed sum of the four phase
indices, and the sum of the three components of $v$ is $-1$.
Thus one denominator is $N$, four are
$N^{3+O(1/\sqrt n)}$, and three are $N^{11/3+O(1/\sqrt n)}$.
