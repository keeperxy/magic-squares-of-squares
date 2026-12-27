# Endpoint rows force valuation rank four

**Proposed proof, 2026-12-27.** AI-generated mathematical research,
without peer review. This proves the endpoint statement formulated by
[Christopher D. Long][theorem] and corrects
[the doubled-corner calculation][correction].
It uses no height cutoff or computer
classification. All curve calculations are included in [the elliptic
note](descent.md) and [the mixed case](mixed.md).

**Theorem.** In a primitive magic square of nine distinct positive
integer squares, suppose that for each $p^k\parallel e$, where $e^2$
is the center, all four local Gaussian indices belong to
$\{-k,0,k\}$. Then the index matrix has rank four over $\mathbb Q$.

Equivalently, width one in every row after division by its gcd forces
rank four. The number of center primes and their multiplicities are
unrestricted. In particular a squarefree center root needs at least
four distinct primes. The theorem leaves rank four and rows with
intermediate indices open.

The main simplification is in the [positive mixed case](mixed.md#positive-sign).
Keeping the phases in $\mathbb Q(i)$ exposes a cubic polynomial whose
value is a square or five times a square. Two descents in the cubic field
of discriminant $-23$ suffice. This bypasses the [degree-nine descent
and elliptic Chabauty calculation][unit]. Other simplifications include
a parity classification, an integral triple argument even when there
is no common prime, and a single comparison for all placements of 1234.

## 1. Four phases

The four lines through the center show the line sum is $3e^2$. The
entries opposite about the center are $e^2(1\pm j)$ for offsets
$$
 j=a,b,c=a+b,d=a-b .
$$
Here $a,b$ come from corners, and the outer lines give $c,d$ after
choosing signs. None vanishes and their absolute values are distinct.

For roots $u,v$ with $u^2=e^2(1+j),v^2=e^2(1-j)$, the Gaussian integer
$w=(u+v)/2+i(u-v)/2$ satisfies $w\bar w=e^2$ and $\operatorname{Im}w^2=e^2j$.
An even $e$ would force all roots even modulo 4. A prime $p\mid e$
inert in $\mathbb Z[i]$ would divide every root by $u^2+v^2=2e^2$.
Thus every $p\mid e$ splits as $\pi_p\bar\pi_p$.

Choose $U_j=(w/e)^2$ or its negative conjugate so that its real part
is $1\bmod4$ at 2. Either is a square on the rational unit circle
with imaginary part $j$. A rational circle point in lowest terms has
odd denominator, and its even coordinate is divisible by 4, by squares
modulo 4 and 8. Thus the square roots of $U_j$ have odd real part,
$\operatorname{Re} U_j\equiv1\bmod32$ and
$\operatorname{Im} U_j\equiv0\bmod8$. Half sums and half differences
of the phase angles have rational sine and cosine, with odd cosine,
by multiplying square roots. All congruences of rationals are local.

For $p^k\parallel e$ the exponents in $w$ over $p$ are $k+n,k-n$.
The signed index $n_{pj}=v_{\pi_p}(U_j)/2$ equals $n$ up to the
column sign chosen above. Reducing $w^2-\bar w^2$ at $\pi_p$ shows
$p\nmid e^2j$ exactly when $|n|=k$. Two nonunits among the four
integer offsets would force both $e^2a,e^2b$ divisible by $p$ and
hence every root divisible by $p$. This is the
[block-balance argument](../prime-support/block-balance.md).

Divide each row by $k$. By hypothesis it consists of signs and at most
one zero. Group equal rows up to a sign, conjugating the chosen primes
when necessary. For each group $l$ with row $m_l$ put
$$
 \gamma_l=\prod_{p\ \mathrm{in}\ l}\pi_p^{v_p(e)},\qquad
 X_l=(\gamma_l/\bar\gamma_l)^2,\qquad
 U_j=\prod_l X_l^{m_{lj}}.                                  \tag{1}
$$
The last equality holds by valuations and the congruence to 1 modulo
4, which removes the Gaussian unit. Indeed $\gamma_l/\bar\gamma_l$
has odd real part at 2 since $N(\gamma_l)$ is odd. Every monomial
with nonzero exponent vector has infinite order by disjoint support.
No column is zero or equal to another up to sign. An integral kernel vector
$h$ gives the exact relation $\prod U_j^{h_j}=1$.

## 2. Why eight types suffice

Rank at most one is impossible by column distinctness. For rank two,
projection to two independent rows preserves that distinctness, so
the columns up to signs must be $(1,0),(0,1),(1,1),(1,-1)$. The
first three already give a relation of type 0111 below.

For rank three divide the vector of signed maximal minors of three
independent rows by its gcd. It generates the integral kernel. Sort
the four absolute entries to obtain the type. Each minor
has magnitude at most 4. Indeed the maximum on the entry cube occurs
at a sign matrix by multilinearity. Its determinant is divisible by 4
by subtracting rows, and Hadamard gives a bound $3\sqrt3<8$.
At most one coefficient vanishes, since proportional nonzero columns
would coincide up to sign. Invert individual phases as needed to make
the coefficients positive on their support. Signs in additive equations
then change accordingly.

* With three active coefficients, the active columns have rank two.
  A row omitting one active coefficient requires the other two equal.
  A row using all three requires the largest to equal the other two
  combined. Each fixed omission or full support gives at most one
  row direction on these three entries. Hence we have **0111** or
  **0112**.
* With four active coefficients of odd total, every row omits an odd
  coefficient. At least three different omissions are needed, so there
  are three odd coefficients and one even. Two odd coefficients agree
  since they are 1 or 3. Omitting the third forces the even coefficient
  to be twice this common value. This gives **1112** or **1123**.
* With even total and four odd coefficients all rows are full.
  A split of one against three admits only that split, so all three
  partitions into pairs must balance. This gives **1111**.
* Otherwise exactly two coefficients are odd. Only even coefficients
  can be omitted. At least one full row is needed, and a split of one
  against three allows at most one omission, of the largest. Thus a
  partition into pairs must balance. At least one omission is also
  required, since three balanced partitions would make all coefficients
  equal. If the odd coefficients agree, an omission requires them both
  1 and one even coefficient 2. The partition gives **1122**.
  If the odds are 1 and 3, the evens cannot both be 4, leaving
  **1223** or **1234**.

We use the following consequences of [the elliptic calculations](descent.md#curves-with-rational-two-torsion).
For $s\in\mathbb Q^\times$ neither pair below can consist of two
nonzero rational squares.
$$
 (1-s^2,1-4s^2),\qquad (1+s^2,1+9s^2).                     \tag{2}
$$
Here $E(A,B)$ denotes $Y^2=X(X^2+AX+B)$. The first pair gives a
nonzero ordinate at $X=4s^2$ on $E(-5,4)$, the second a positive
square abscissa $X=9s^2$ on $E(10,9)$. We also use the impossibility of
$$
 v^2=B^2s^4-Ls^2+4,\qquad (B,L)=(1,3),(4,17),\qquad s\ne0.   \tag{3}
$$
Set $R=(v+2)/s^2$. Then $X=4R-L=(R^2-B^2)s^2$ and
$Y=4s(R^2-B^2)$ give $Y^2=X(X+L-4B)(X+L+4B)$ with $Y\ne0$.
These are $E(6,-7)$ and $E(34,33)$.

## 3. An integral triple excludes 1112, 1123 and 1223

Any three offsets have a signed linear relation with absolute weights
$1,1,1$ or $2,1,1$ by the formulas in Section 1. Suppose the three
phases can be inverted so that in each row their nonzero entries have
one sign. Call the phases $V_j$ and adjust the signed weights $r_j$
accordingly. Then $\sum r_j V_j$ is rational by its zero imaginary
part, and integral at one prime over each center prime by (1). Thus
it is an integer. It is congruent to $\sum r_j$ modulo 32, so the two
are equal by size.

Equal signs are impossible by real parts. With unit weights the
remaining case is $V_1+V_2=1+V_3$. A chord of a circle is determined
by its noncentral midpoint, so some $V_j=1$. With a doubled weight,
$2V_1=V_2+V_3$ would force equality by lengths. The only other case
is $2(V_1-1)=V_2-V_3$. Taking lengths and writing $V_j=e^{i\theta_j}$
gives $4\sin^2(\theta_1/2)=\sin^2((\theta_2-\theta_3)/2)$, contrary
to (2). The cosines are nonzero by distinctness and the nonzero offsets.

For each type below the columns $A,B,C,D$ are in coefficient order.
The three possible rows up to sign are obtained by balancing the
coefficients as in Section 2. All must occur. The last column lists
a triple as just excluded.

| Type | Three rows | Triple |
|---|---|---|
| 1112 | $(1,1,0,-1),(1,0,1,-1),(0,1,1,-1)$ | $A,B,D^{-1}$ |
| 1123 | $(1,1,-1,0),(1,0,1,-1),(0,1,1,-1)$ | $A,B,D^{-1}$ |
| 1223 | $(1,1,0,-1),(1,-1,-1,1),(1,0,1,-1)$ | $B,C,D^{-1}$ |

## 4. One comparison for all placements of 1234

We first record a small height bound. Let $Z=(\gamma/\bar\gamma)^2$
have infinite order, with $\gamma$ Gaussian integral of odd norm $M$.
Suppose $L>1$ is an odd product of split primes coprime to $M$, and
for each $p^k\parallel L$ at one prime above $p$ we have
$\lambda+\mu Z\equiv0$ to exponent $2k$, with the same signed
coefficients throughout. For magnitudes 1 and 1 we have $L^2<M$.
For magnitudes 1 and 2 in either order we have $L<M$.

Indeed set $\gamma^2=u+iv$. In the first case $L^2$ divides $u$ or
$v$ by clearing $\bar\gamma^2$, with one common choice. Both coordinates
are nonzero and strictly smaller than $M$ in magnitude. In the second
case $L^2$ divides the norm $9u^2+v^2$ after possibly exchanging $u,v$.
If $L\ge M$, the quotient is positive, below 9 and $1\bmod8$, so
equals 1. Now $s=u/v$ contradicts the second pair in (2), since
$u^2+v^2=M^2$.

For 1234, invert columns $B,C$ to change the relation coefficients
from $(1,2,3,4)$ to $(1,-2,-3,4)$. The three possible rows are
$(1,1,1,1),(1,0,-1,-1),(1,-1,1,0)$. Thus the four phases in
coefficient order have a common factor $x$ and remaining factors
$$
 (T_A,T_B,T_C,T_D)=(yz,1/z,z/y,1/y),
$$
where $x,y,z$ are the group phases. Write $Q,R$ for the norms of the
Gaussian bases of $y,z$. Let $f,g$ be the two coefficient rows of the
signed offset equations $a+b-c=a-b-d=0$, permuted and signed in the
same way. Their minors $\Delta_{ij}=f_i g_j-f_j g_i$ have magnitude
one except for the corner pair of magnitude two, as seen from
$(1,1,-1,0)$ and $(1,-1,0,-1)$ before the column operations.
Since $x\sum f_jT_j$ and $x\sum g_jT_j$ are real, eliminating $x$ gives
$$
 \sum_{i<j}\Delta_{ij}(T_i/T_j-T_j/T_i)=0 .
$$
The coefficients of $y^2$ and $z^2$ are respectively
$$
 \Delta_{AC}+\Delta_{AD}z,\qquad
 \Delta_{AB}y-\Delta_{BC}/y .
$$
At a pole of $y$ over $p^k\parallel Q$, divide by $y^2$. The first
coefficient vanishes modulo that prime to exponent $2k$, since $z$
is a unit there. The second works likewise at poles of $z$ over $R$.
Apply the bound first with $Z=z$ and then with $Z=y^2$ of base norm
$Q^2$. This gives
$$
 Q^2<R\ \text{or}\ Q<R,\qquad R<Q\ \text{or}\ R<Q^2,
$$
with the first choice in each pair when the two magnitudes agree.
At most one pair can have unequal magnitudes. Either way the two
strict inequalities contradict each other.

## 5. The three active angles

These arguments and the equal-pair reductions below follow
[Long's angle identities][angles]. Signs on sines allow inversions
of individual angles. All half-angle coordinates used below are
rational by Section 1.

**0111.** Put $w=u+v$, taking $w$ to carry the doubled additive weight
if present. Then $k\sin w=\pm\sin u\pm\sin v$ with $k=1$ or 2.
Write $H=(u+v)/2,K=(u-v)/2$. Cancellation gives either
$k\cos H=\pm\cos K$ or $k\sin H=\pm\sin K$.
For $k=1$ either equality forces a zero sine at $u$ or $v$.
For $k=2$ the cosine equality fails by oddness at 2, and the sine
equality fails by (2).

**0112.** Orient the angles as $w+\theta,w-\theta,w$.
Write $C=\cos\theta,S=\sin\theta$. The phase of $\theta$ is itself
a square by division of the first phase by the third. Neither coordinate
vanishes by distinctness. If the first two additive weights are both
one, the sine equation gives $2C=\pm k$ or
$2S=\pm k\tan w$ with $k=1,2$. The first is impossible by $S\ne0$
and rationality. The second gives a nonzero ordinate on
$Y^2=X(X-1)(X+4/k^2)$ at $X=-4S^2/k^2$, since $1-S^2$ and
$1+4S^2/k^2$ are squares. This contradicts $E(3,-4)$ or $E(0,-1)$.

Otherwise give the first phase weight two. Replacing $\theta$ by
$\theta+\pi$ if necessary gives
$$
 ((2+\epsilon)C+1)\sin w+(2-\epsilon)S\cos w=0,
 \qquad \epsilon=\pm1 .
$$
The sum of the squares of the two coefficients is a square, since
the coefficient vector is a rational multiple of $(\cos w,-\sin w)$.
Put $s=S/(1+C)$, so $1+s^2$ is a square by the half-angle formula.
The squared length times $(1+s^2)^2/4$ is $1+9s^2$ if
$\epsilon=-1$ and $s^4-3s^2+4$ otherwise. These contradict (2) and
(3) respectively.

## 6. The two pairs

Write $\alpha,\beta,\gamma,\delta$ for the original angles in offset
order. For **1111** and for **1122** with equal coefficients in
magnitude on each physical pair, we can make signs agree within pairs.
Swapping $a,b$ negates $d$ and aligns the edges if needed. Negating
$b$ swaps $c,d$ and can then align the corners. With
$h=(\alpha+\beta)/2,\ k=(\gamma+\delta)/2$, addition gives
$$
 \frac{(a+b)^2}{\sin^2 h}+\frac{(a-b)^2}{\cos^2 h}=4,\qquad
 \frac{a^2}{\sin^2 k}+\frac{b^2}{\cos^2 k}=1.               \tag{4}
$$
All denominators are nonzero by distinctness.

**1111.** Here $h=\pm k\bmod\pi$. Subtracting the equations after
multiplying the second by four gives
$r(2-r)\tan^2 h=2r+1$ with $r=(a+b)/(a-b)$.
Thus $X=-2r$ gives a nonzero ordinate on $E(3,-4)$, impossible.

**1122, doubled edges.** Now $h=\pm2k\bmod\pi$. Set $x=\cos 2k$ and
$t=b/a$. Eliminating $a^2$ in (4) gives
$$
 1+2(2x^2-1)t+t^2=8x^2(1+x+(1-x)t^2).
$$
The discriminant in $t$ is $16x^2(16x^4-15x^2+3)$. Since $x\ne0$,
the second factor is a square. Taking $s=\sin 2k$ contradicts (3).

**1122, doubled corners.** Here $k=\pm2h\bmod\pi$. Put $x=\cos 2h$.
Then (4) gives $a^2+b^2+2xab=1-x^2$ and
$a^2/(1-x^2)+b^2/x^2=1$. Thus
$2x^3a=(1-2x^2)b$. In particular $1-2x^2\ne0$. Substitute
$b=2x^3a/(1-2x^2)$ into the second equation. With $T=1-x^2$ we get
$$
      a^2\bigl(1-4x^2T^2\bigr)=T(1-2x^2)^2.
$$
The factor on the left is missing in the [pinned version of the
doubled-corner argument][correction]. That calculation does not
establish proportionality of the edge angles. Instead, put
$W=(1-2x^2)\sin(2h)/a$. Both $T$ and $W$ are rational since $2h$
is a sum of the original angles. Then $W^2=4T^3-4T^2+1$ and
$(4T,4W)$ lies on $Y^2=X^3-4X^2+16$. Distinct absolute offsets
give $0<T<1$. The [descent for this cubic](descent.md#absolute-discriminant-44)
excludes all such points.

**1122, mixed pairs.** Swapping corners or edges puts the unit
coefficients at $a,c$. The [mixed lemma](mixed.md) rules out all
signs. This exhausts Section 2 and proves the theorem.

## Provenance

The [local Gaussian framework](../laurent-certificates/proof.md#1-from-offsets-to-phases)
and [width-six comparisons](../width-six/README.md#3-local-powers-and-the-first-variation)
motivate Sections 1, 3 and 4. Long gives the [earlier classification][types]
and the [common-phase elimination for one placement][common]. The
linked notes identify the elliptic calculations and Eisenstein cover
used here. No computation in the external repository is required.

[theorem]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rational-points.md#L5-L16
[unit]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/genus-two-unit.md#L28-L70
[types]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-finiteness.md#L17-L28
[common]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-finiteness.md#L32-L67
[correction]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#L101-L108
[angles]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#L26-L106
