# Prime classes above the finite branches

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

We combine the [center signs](README.md) with the two calculations
at primes away from the center. The prime counts here hold for
**sufficiently large** $N$. They use no new finite certificates.

* For an [unchanged corner](corner-factors.md), each of the four
  factors $g_+,g_-,E_+,E_-$ splits into four classes, each with
  logarithm $(\log N)/12+O(\sqrt{\log N})$. Hence $K=a^2-b^2$
  has at least sixteen distinct prime divisors.
* For an [unchanged edge](edge-factors.md), each indicated odd cube
  base $h_c$ splits into eight classes, each with logarithm
  $(\log N)/48+O(\sqrt{\log N})$. A further split in §5 shows
  that for $F_c=|b|$ the factors $x,y$ each contain at least
  **sixteen distinct odd primes** to exponents divisible by
  three. For $F_c=|a|$ this holds for $x+y,x-y$.
  In either pair at least eight such primes in **each** member
  are one modulo eight.

## 1. The signs

All reductions of phases below are of their two rational coordinates.
An element of norm one whose square is one has to be $\pm1$, also
in the split algebra at an odd prime.

**Corner.** For a fixed $a+\epsilon b$ use the conjugation of
[the corner expansions](corner-factors.md#3-the-two-local-expansions).
Choose norm-one Gaussian rational phases $H_1,H_2$ with
$$
              H_1^2=V_C/V_B,\qquad H_2^2=-V_D/V_B.
$$
These exist since $V_j=s_j Z_j^{2s_j}$, and have denominators
supported on $N$. At every prime under consideration both radicands
reduce to one by the [two residue patterns](corner-factors.md#1-the-sign-of-a-prime-of-k).
The two roots thus give two signs. Keep the full exponent of the
prime in the corresponding factor $g_\epsilon$ or $E_\epsilon$.

**Edge.** Use the transformed phases and $T$ of
[the edge calculation](edge-factors.md#1-three-simple-branches-and-one-triple-branch)
for the indicated $c$. Choose three norm-one phases with
$$
               H_1^2=-V_B,\qquad H_2^2=V_C,\qquad H_3^2=-V_D .
$$
On the triple branch their reductions are signs. Keep the full
prime power in $h_c$. Since $(H_1H_2H_3)^2=1/T$, the product
of the roots is a fixed Gaussian unit times $\bar U_s$.
For $c=S$ the unit is $\pm1$, and $U_s$ reduces to $1,-1$
at divisors of $y,x$ respectively. For $c=-S$ the unit is
$\pm\mathrm i$, and $U_s$ reduces to $\mathrm i,-\mathrm i$
at divisors of $x-y,x+y$ respectively. Thus the product sign
partitions the eight labels into the two groups of four in the
statement.

## 2. Detecting nonzero sums at the center

Let $r=2,3$ be the number of roots in §1. Use all $2^r$ products
$H_\alpha=\prod H_j^{\alpha_j}$ for $\alpha\in\{0,1\}^r$.
Write $H_\alpha^2=\epsilon_\alpha V^{a_\alpha}$, with
$\epsilon_\alpha=\pm1$ and $\sum |a_{\alpha,j}|\le4$. We write
$t$ also for the transformed $T$ in the edge case. Use the high
monomials $M=t^{-j}(t^2 V_l)^i$ of
[the interpolation argument](corner-factors.md#5-balance-without-a-height-cutoff),
in layers $17\le j\le w_0$. Take a sum $J$ of real and imaginary
parts of $H_\alpha M$ with integer coefficients. Thus
$$
 2J=\sum_\alpha H_\alpha A_\alpha,\qquad
 A_\alpha=\sum_M\left(c_{\alpha M}M+
             \epsilon_\alpha\bar c_{\alpha M}V^{-a_\alpha}M^{-1}\right)
$$
for Gaussian integer coefficients. Suppose at least one coefficient
is nonzero, the total height is $2^{O(w_0^2)}$ and $w_0$ is
asymptotic to a sufficiently small constant times $\sqrt{\log N}$.
We show $J\ne0$ at a grid of large height.

Use the [degree-six field](enumeration.md#1-a-degree-six-equation-and-why-the-full-degree-is-available)
$L$ over $\mathbf Q(\mathrm i)(t)$. The radicands in §1 are
independent modulo squares in $L$. For a corner the rows
deficient in $C,D$ have respective order parities $(1,0)$
and $(0,1)$. For an edge the rows deficient in $B,C,D$ give
the three coordinate vectors. Thus the $2^r$ products
$H_\alpha$ are a basis over $L$ of the field they generate.

Some $A_\alpha$ has a pole at a center row of order equal to the
highest occupied layer. This follows from the two-row leading
matrices in [the column argument](enumeration.md#3-the-columns-and-their-heights)
since each paired inverse term has order at least $j-8-8>0$.
Therefore $J$ is a nonzero element of the extension. By the
[denominator bound](enumeration.md#a-denominator-bound-for-vanishing-on-a-grid)
with $R=2^r$, vanishing on a grid implies $N\le2^{O(w_0^2)}$,
impossible for sufficiently small $w_0/\sqrt{\log N}$ and large $N$.

## 3. Balance of the labels

At one chosen finite branch and label of §1 the signs select
ordinary square roots of series with constant term one. Thus
the two coordinates of each product have coefficients in
$\mathbf Q(\sqrt3)$ for a corner and $\mathbf Q$ for an edge.
The successive divisions by two are allowed at all the supporting
primes. The same height estimates as in
[the finite-branch interpolation](corner-factors.md#5-balance-without-a-height-cutoff)
apply. For the chosen label impose order at least $d$ in the
local parameter, taking
$$
       d=24(w_0-17)\quad\text{for a corner},\qquad
       d=96(w_0-17)\quad\text{for an edge}.
$$
This takes at most $2d,d$ rational equations respectively,
with $12\cdot2^r(w_0-16)$ variables. Counting inputs and outputs
gives a nonzero integer vector of height $2^{O(w_0^2)}$.
By §2 its value is nonzero for large $N$.

For the prime power product $P$ of this label,
$P^d\mid N^{2w_0+8}J$. Indeed the extra roots cost at most four
in units of the center parameter order, and each finite parameter
has the stated prime order. Thus
$$
        \log P\le\frac{2w_0+8}{d}\log N+O(w_0).
$$
This gives the claimed upper bounds with coefficients $1/12,1/48$.
The lower bounds follow from the already proved balance of
$g_\epsilon,E_\epsilon$ and $h_c$, by multiplying the four or
eight labels respectively.

## 4. Edge prime residues

For a prime $q$ of the indicated $h_c$, all offsets vanish
modulo $q$. Let $X_j,Y_j$ be the normalized signed roots in the
**original** slots at $+D_j,-D_j$. They reduce to signs. Write
$t_0=cS=X_A=Y_A$ and $(b_0,c_0,d_0)=(X_B,X_C,X_D)$.
The three signs are equivalent to the three labels of §1 up to
a fixed permutation and fixed signs. In fact $Z_j$ reduces to
$X_j$ or $\mathrm i X_j$ according as $R_j=X_jY_j$ is $1$ or
$-1$, and the triple branch fixes
$$
        (R_B,R_C,R_D)=(-c s_B,c s_C,-c s_D).
$$
At least one of $R_C,R_D$ is negative by the choice of $c$.

For an outer progression with endpoint signs $l,n$ and midpoint
sign $v$, the [signed line identity](../hadamard/outer-classes.md#1-signed-classes-on-the-four-outer-progressions)
gives $\chi_q(v)=1$ when $l=n$ and $\chi_q(v)=\chi_q(2)$ otherwise.
Indeed both $2v\pm(l+n)$ are squares modulo $q$ since the root
gcd is one and $e$ is square.

* For $q\equiv7\bmod8$ all four midpoint signs would be positive.
  This is impossible.
* For $q\equiv5\bmod8$ all endpoint pairs must agree, requiring
  $R_B=1$ and $b_0=t_0$.
* For $q\equiv3\bmod8$ each midpoint equals the product of its
  endpoints. Thus $c_0=t_0 b_0$, $d_0=t_0 R_B b_0$ and
  $R_C=R_D=R_B=-1$.

The last two cases require opposite $R_B$ and so cannot occur in
the same profile and sign $c$. For either fixed product
$b_0c_0d_0$, at most two of its four labels can satisfy the
case of five modulo eight, and at most one can satisfy the case
of three modulo eight. Hence at least two require $q\equiv1\bmod8$.

## 5. Four further signs at the triple branch

Fix one of the eight triples $b_0,c_0,d_0$ in §4. The four
physical outer lines have the following normalized endpoints
$p,n$ and middle roots $v$.

| $v$ | $p$ | $n$ |
|---|---|---|
| $X_C$ | $X_A$ | $X_B$ |
| $Y_C$ | $Y_A$ | $Y_B$ |
| $X_D$ | $X_A$ | $Y_B$ |
| $Y_D$ | $Y_A$ | $X_B$ |

For each line take one rational root
$$
                 H^2=\frac{2v+\delta(p+n)}4,\qquad \delta=\pm1,
$$
choosing the sign to have nonzero reduction on this triple.
This is possible since the two radicands sum to a unit $v$.
The four reductions $a_j$ of these radicands are fixed values
in $\{1,-1,1/2,-1/2\}$. Let
$$
       E=\mathbf Q(\sqrt{a_1},\sqrt{a_2},\sqrt{a_3},\sqrt{a_4}),
                          \qquad b=[E:\mathbf Q]\le4 .
$$
Choose the actual rational roots once for the whole triple.
Over the rational power series in the triple parameter $w$
each root has two expansions, starting at $\pm\sqrt{a_j}$.
All 16 choices lie in $E[[w]]$. The Galois group of $E$
acts freely on their tuples since their constants generate $E$.
The resulting $16/b$ orbits partition the primes of the triple.
Indeed for any fixed embedding at $q$ the actual roots select
a unique tuple by reduction, and changing the embedding preserves
the orbit. All series are integral away from two.

**Column count and nonvanishing.** Use the three original
phase roots $Z_j^{s_j}$ and these four line roots in the
[degree-128 argument](enumeration.md#2-independent-square-roots).
The resulting extension is the same one as there. Over the phase
field each line radicand has the class of its Gaussian form
$(1+\mathrm i)p/2+(1-\mathrm i)n/2$. The product of the two
forms at each corner has the class of its axial radicand by the
[product identity](../free-support/full-labels.md#2-a-product-identity).
Thus using both individual lines instead of one line and the
axial root preserves the field and the basis size.

Use all 128 products in the real and imaginary columns of
[the disk argument](enumeration.md#3-the-columns-and-their-heights)
through layer $w_0$. Every nonzero coefficient vector gives a
nonzero field element, with $N^{2w_0+10}J$ integral on a grid.
Indeed the three phases cost at most six and the four line
roots at most four in units of $v_p(N)$.
For vectors of height $2^{O(w_0^2)}$ the
[same denominator bound](enumeration.md#a-denominator-bound-for-vanishing-on-a-grid)
with $R=128$ again proves nonvanishing on a grid for $w_0$
asymptotic to a sufficiently small multiple of $\sqrt{\log N}$.

**Balance.** Use the original $t,V_j$ for the columns and recover
them from the transformed phases in the triple series of §1.
For the chosen triple all real and imaginary coordinate series
of the phase roots are rational since they start at $\pm1$ or
$\pm\mathrm i$. Thus at one representative of an orbit the
series of $J$ is in $E[[w]]$. Impose order at least
$$
                       d=12\cdot128(w_0-17)/b .
$$
This takes at most $bd$ rational conditions in
$12\cdot128(w_0-16)$ variables. As in §3 the geometric bounds
on series and linear growth of denominator bit lengths give a
nonzero integer solution of height $2^{O(w_0^2)}$. The same
vanishing holds at all conjugate tuples.

Write $P$ for the product of $q^{v_q(w)}$ assigned to the orbit.
Then $P^d\mid N^{2w_0+10}J$, whence
$$
            \log P\le\frac{b}{768}\log N+O(\sqrt{\log N}).
$$
The $16/b$ products multiply to the triple product with logarithm
$(\log N)/48+O(\sqrt{\log N})$ from §3. Thus each has the matching
lower bound. Every triple therefore contributes at least four
distinct primes. Each of the two factors in §1 gets four triples,
of which at least two require one modulo eight by §4. This proves
the claimed counts.

More precisely, the following are the numbers of orbits in
**each** member of the pair. The last column counts the orbits
requiring primes one modulo eight.

| Triple-branch residues | Orbits | Requiring $1\bmod8$ |
|---|---:|---:|
| $R_B=1$ | 24 | 8 |
| $R_B=R_C=R_D=-1$ | 20 | 12 |
| $R_B=-1$ and $R_C\ne R_D$ | 16 | 16 |

Indeed the four constants are $v$ for equal endpoint signs and
$v/2$ for opposite endpoint signs. When $R_B=1$, two of the
four triples have all endpoints paired equally and give
$E=\mathbf Q(\mathrm i)$ since some $v=-1$. The other two
have all pairs opposite, with midpoint signs of both kinds,
giving $b=4$. When $R_B=-1$, two endpoint pairs are equal
and two opposite. The field has degree four unless all equal
pairs have midpoint $+1$ and all opposite pairs midpoint $-1$,
when $E=\mathbf Q(\sqrt{-2})$. This last pattern is exactly
the case described for three modulo eight in §4. If all $R_j$
for $j=B,C,D$ are negative it gives one triple for either
fixed product $b_0c_0d_0$, since $c_0=t_0b_0$ and
$d_0=-t_0b_0$. Otherwise it gives none. In every degree-four
case the field contains both $\mathrm i$ and $\sqrt2$,
forcing $q\equiv1\bmod8$.
