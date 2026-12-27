# An effective bound from one block

**Proposed theorem, 2026-12-27.** AI-generated research, unrefereed.
The results concern actual grids. A sign of a square root must work
simultaneously at all primes of a block. This holds for the grids and
is unnecessary for the [separate candidate count](count.md).

## 1. Four full rows split three to one

Use the [four-block notation](count.md#1-candidates-and-result).
For rank four with three full directions of one parity and one full
direction of the other, let $P$ denote the opposite-parity block
product, and $Q_i$ the products in the other three directions.
Each product can have arbitrarily many prime factors. Let $s_*$ be
the fourth direction in the majority parity, the one absent from
the matrix. Up to overall sign the direction at $P$ differs from
$s_*$ in one slot $j$.

**Theorem.** For **every** $i$ we have
$$
 P^4<6 Q_i^4 . \tag{1}
$$
There is one $i$ where the two pairs in the proof are the two
corners and the two edges. For this $i$ the bound improves to
$P^4<3 Q_i^4$ if $j$ is a corner and to $P<Q_i$ if $j$ is an edge.
Fixing any one majority block gives an effective finite search
for all completions. No global bound on the center is needed.

Combining this with [Long's computer-assisted projection theorem,
§2][projection] gives the following numerical consequence, dependent
on that external calculation. His projected bound for the two
retained blocks here reads
$$
 10^{22}<\min(P,Q_i)\max(P,Q_i)^3.
$$
With $P^4<cQ_i^4$ and $c\ge1$, it implies
$10^{88}<c^3 Q_i^{16}$. Rounding up gives 225994, 257360 and
316228 for $c=6,3,1$. Each block is a product of primes $1\bmod4$.
Consequently **every majority block is at least 225997**. The block
from the corner-edge partition is at least 257361 or 316229,
respectively. These lower bounds use Long's
reported computation. The proof of (1) is independent of it.

## 2. A square root with a common sign

For the [three determinant pairings](count.md#2-a-determinant-square-for-every-pair-of-directions)
denote the oriented pair phases by
$$
 X=s_1s_2 W_1^{s_1}W_2^{s_2}=x+\mathrm i h_x,\qquad
 Y=s_3s_4 W_3^{s_3}W_4^{s_4}=y+\mathrm i h_y.
$$
The subscripts here order the slots by pairs. Use the transformed
slot and sign conventions in the second mixed pairing. When needed
one may put the other mixed pair first by taking new corner slots
$(b,-a)$ instead of $(a,b)$. This changes $(x,y)$ to $(-y,-x)$
in the mixed determinant. Use the ordering with the larger pole at
the selected block in $Y$. We have
$$
 w^2=\Delta=\begin{cases}
 (1+x-y)^2+4(1+x)(1-y) &\text{mixed},\\
 a_0^2 y^2+b_0 x^2-1 &\text{aligned},
 \end{cases}
$$
where $(a_0,b_0)$ is $(1,4)$ for corners first and $(2,1)$ for edges
first. Set $a_0=1$ also in the mixed case.

Suppose the block at which we compare the phases is full or a
midpoint and $Y$ has strictly larger pole order than $X$ at every
prime in it. The first pair has an ordinary slot, which we put
first. Write its two offsets as $l_1,l_2$, its first real part as
$R_1=\Re W_1$, and $t=l_2/l_1$. The second pair is a rational
linear transformation of the first, with at worst powers of two
in its denominators. In the first pair coordinates let the second
quadratic form before division by $1-y^2$ have matrix
$$
 \begin{pmatrix} f(y)&g(y)\\g(y)&k(y)\end{pmatrix}
$$
with affine entries, obtained by transforming
$\left(\begin{smallmatrix}1&y\\y&1\end{smallmatrix}\right)$.
The difference after clearing denominators is
$$
 N=h_y^2\begin{pmatrix}1&x\\x&1\end{pmatrix}
   -h_x^2\begin{pmatrix}f&g\\g&k\end{pmatrix}.
$$
By the determinant identity,
$-\det N=h_x^2h_y^2\Delta/a_0^2$. The extra factor $1/4$ for
edges first is the squared determinant of the inverse change from
edges to corners. Since $(1,t)$ is isotropic,
$-\det N=(N_{12}+N_{22}t)^2$. Also
$l_2+x l_1=s_1h_x R_1$ by the sine addition formula. Thus one
rational square root is
$$
 w=a_0\left(h_y\frac{s_1 R_1}{l_1}
     -\frac{h_x}{h_y}(g(y)+k(y)t)\right). \tag{2}
$$

At each prime of the selected block choose the Gaussian prime so
that the oriented row agrees with the chosen block representative.
The ratio $t$ is integral there since $l_1$ is ordinary before
normalization. In $w/y$ the second term vanishes in the residue
field. Indeed $h_y$ has the same pole as $y$, $h_x$ has at worst
the smaller pole and the coefficients are affine. The first term
divided by $y$ reduces to $\pm a_0$. To see that the sign is common,
$h_y/y$ reduces to $\pm\mathrm i$ according to whether $Y$ or
$Y^{-1}$ has a pole, and $s_1R_1/l_1$ reduces to $\pm\mathrm i$
according to the pole of $W_1^{s_1}$ or its inverse. Each choice is
constant on the block. Change the sign of (2) once if necessary to
obtain
$$
 w/y\equiv a_0 \quad\text{at every prime of the block}. \tag{3}
$$
The sign mechanism is related to
[Long's common-sign argument for a valuation relation][common].
Here the two pair products need no common rational-circle generator.

## 3. One product independent of the selected block

Assume that $x$ is integral at the selected block and the pole of
$y$ there has order $h$ times the prime exponent. Write $m$ for
the $h$-th power of the block product. Suppose $nm$ clears $x,y$
for some positive odd integer $n$ coprime to $m$. Then $nm$ also clears $w$
by the determinant equation. Put
$$
 R=\begin{cases}
 y-3(1+x)&\text{mixed},\\
 a_0 y&\text{aligned}.
 \end{cases}
$$
In the mixed case $R^2-w^2=4(1+x)(1+2x)$, and in the aligned case
$R^2-w^2=1-b_0 x^2$. These are nonzero since $x$ is a coordinate
of a rational circle point with nonzero other coordinate and
cannot equal $\pm1/2$. By (3), $w+R$ has the pole of $y$.
Factoring the difference of squares now gives
$$
 m^2\mid nm(w-R),\qquad w-R\ne0 . \tag{4}
$$
For the mixed pairing $|w|<5$ and $|R|<7$. Both real coordinates
have odd numerator and denominator, since the pair phases are
signed products of rational circle squares. Hence $nmR$ and $nmw$
are odd, so (4) gives $m<6n$. For the aligned pairing with corners
first we have $|w|<2$, $|R|<1$, giving $m<3n$. With edges first
we have $|w|<2$, $|R|<2$ and $nm(w-R)$ is a multiple of four.
Indeed $h_x$ is a multiple of four at 2 for a rational circle
square. Therefore $(nmw)^2\equiv4\pmod{16}$ and both $nmw,nmR$
are 2 modulo 4. In this case $m<n$.

Apply this to $s_*$ and any majority direction $s_i$. Their
vertex products are, up to units and orientation,
$$
 U_*=\beta_P^{\pm2},\qquad
 U_i=\beta_{Q_i}^{4}\beta_P^{\pm2}.
$$
One pair product contains $\beta_{Q_i}^4$ alone up to a unit or
inversion, the other also contains $\beta_P^{\pm4}$. The pair
independent of $P$ is the one containing the flipped slot $j$,
since the signs relative to $s_*$ cancel on that pair. Therefore
$n=Q_i^4$, $m=P^4$ in (4), proving the bounds in §1.

**Effective recovery.** Given $Q_i$, enumerate its Gaussian
orientations and the bounded $P$ and their orientations. This
determines $x,y$ up to finitely many signs. As in
[Long's two determinant tests][pairs], the difference of the two
normalized forms is nonzero. In the mixed placement the off-diagonal
entries in corner coordinates have opposite signs. In the aligned
placement the corner cosine is nonzero. Solve the resulting quadratic
for the projective offset ratio, then use either form to fix the
scale up to sign. Check the four offsets and the eight rational
square roots and clear denominators primitively. The other block
data can now be read from Gaussian valuations. This procedure uses
no estimate for rational points on a curve.

## 4. An elementary count for one fixed majority block

Write $Q=Q_i$. With $Q$ fixed the number of complete primitive
grids in §1 is at most
$$
 \exp\!\left(O\!\left(\frac{\log Q}{\log\log Q}\right)\right)
$$
with **no** additional height parameter. Here is a reduction to
bounded generalized Pell equations. It does not need uniform
elliptic point counts.

Use $n=Q^4$, $m=P^4$ and write $x=A/n$, $y=B/(nm)$,
$W=nmw$. Both $A$ and $B$ are nonzero integers. Our signed
pair phases are rational circle squares, and $nm$ is a square.
Consequently $nm-B=2s^2$ for some integer $s$. Indeed $(1-y)/2$
is a rational square and the denominator of $s^2$ divides two.

**Mixed case.** Write $L=B-3(n+A)m$ and $C=(n+A)(n+2A)$.
Then $W^2-L^2=-4Cm^2$. By (4) and parity,
$W-L=2km^2$ for a nonzero integer $k$, and $W+L=-2C/k$.
Since the latter is even, $k\mid C$. Eliminating $B$ gives
$$
 2s^2=km^2-(2n+3A)m+C/k,\qquad
 (2km-(2n+3A))^2-8ks^2=A^2.
$$

**Aligned case.** Put $C=b_0 A^2-n^2$. We have
$W-a_0B=km^2$ and $W+a_0B=C/k$ for a nonzero integer
$k\mid C$. Consequently
$$
 (km+a_0 n)^2-4a_0ks^2=a_0^2 n^2+C .
$$
The right side is either $4A^2$ or $3n^2+A^2$.

In both cases $C\ne0$, $m<6n$, and all the integers in the
equations are bounded by fixed powers of $Q$. For completeness,
in a box of this size the number of solutions of
$z^2-ds^2=N$ with $dN\ne0$ and $|d|,|N|\le Q^{O(1)}$ is
$O(\tau(|N|)^2\log Q)$, uniformly in $d,N$. For positive square
$d$ this follows by factoring into integers. Otherwise the ideal
of $z+s\sqrt d$ in the quadratic field divides $(N)$, with at
most $\tau(|N|)^2$ possible ideals by prime ideal factorization.
For a split prime of exponent $a$ this allows $(a+1)^2$,
for an inert prime $a+1$, and for a ramified prime
$2a+1\le(a+1)^2$. Generators of the same ideal differ by a unit.
In an imaginary quadratic field there are at most six units. In
a real quadratic field a unit of absolute value greater than one
has absolute value at least $(1+\sqrt5)/2$ by its integer trace
and norm $\pm1$. Both conjugates of $z+s\sqrt d$ are bounded by
fixed powers of $Q$, so each is also bounded below by an inverse
power of $Q$. This leaves $O(\log Q)$ unit multiples.

The divisor bound used here follows by separating the primes
below $\sqrt{\log Q}$, contributing at most
$(1+O(\log Q))^{\sqrt{\log Q}}$ to the divisor count, from larger
primes whose total multiplicity is $O(\log Q/\log\log Q)$.
This controls both the number of $k$ and the number of solutions
per $k$. Each solution determines $m,B$ and hence both cosines.
The recovery in §3 costs boundedly many choices per solution.
Allowing all Gaussian orientations of $Q$ costs at most
$2^{\omega(Q)}\le\tau(Q)$. These facts prove the count, without
a claim about the time to enumerate the solutions.

## 5. Three full directions and one midpoint

Write $P$ for the midpoint block product. The following extensions
hold at arbitrary height.

* If the full directions have the same parity, fixing **any one**
  of their products $Q$ gives an effective finite search.
  In particular $P\le33 Q^8$.
* If two full directions have one parity and the third full direction
  has the other, let $Q$ be the third full block product. Fixing
  **either $P$ or $Q$** gives an effective finite search.
  The bounds $Q^4<6P^4$ and $P\le33 Q^6$ suffice.

We first handle the case of two unequal positive pole orders.
Suppose
$$
 x=\Re(C Z),\quad y=\Re(D Z^2),\quad Z=\beta_P^2,\qquad
 C,D\in\{\pm1,\ \pm\beta_Q^{\pm4}\}.
$$
Each coordinate may be written using the inverse phase to obtain
these exponents. The signs in (2) are taken from the original pair
phases. Suppose $L=C^2/D$ is nonreal, as it will be below.
Choose the Gaussian primes above $P$ so that $Z$ has a pole of
order $2k$ at a prime of exponent $k$. Equation (3) still applies.
Here $x$ has pole order $2k$, $y$ has pole order $4k$. In particular
$$
 x^2/y\equiv L/2\pmod{\pi^{2k}} .
$$
With $R$ as in §3, $w-R$ is integral at $p$ by factoring
$w^2-R^2$. Expanding the quotient $(w^2-R^2)/(w+R)$ gives
$$
 \begin{aligned}
 R-w&\equiv2L&&\text{mixed},\\
 4a_0(w-R)&\equiv b_0 L&&\text{aligned}
 \end{aligned}
 \qquad\pmod{\pi^{2k}} . \tag{5}
$$
For example in the mixed case the numerator for $R-w$ has leading
term $8x^2$ and the denominator is $2y$ up to relative order
$2k$. In the aligned case the corresponding leading terms are
$b_0x^2$ and $2a_0y$.

The rational terms on the left of (5) have denominators dividing
$Q^4$. This follows from the pole orders away from $P$ and
integrality on $P$. If $L=\pm\beta_Q^{\pm l}$ with $l=4,8,12$,
multiplication by a Gaussian integer of absolute value
$Q^{4+(l-4)/2}$ clears both sides. Indeed multiply $Q^4$ by
the appropriate Gaussian factor of norm $Q$ raised to $l-4$.
The resulting difference is nonzero by the imaginary part of $L$.
Its absolute value before clearing is at most 14 in the mixed case
and at most $4a_0(2+a_0)+b_0\le33$ in the aligned case. Since
the product of the Gaussian prime powers in (5) has absolute
value $P$, we get
$$
 P\le33 Q^{4+(l-4)/2}. \tag{6}
$$

For the first extension use the unused direction $s_*$ in the
parity of the three full directions and the full direction at $Q$.
Their dot products with the midpoint have magnitudes 1 or 3,
and just one direction of that parity has magnitude 3. When both
magnitudes are 1, one pair product is independent of $P$ and the
other contains $\beta_P^{\pm2}$. Then §3 gives $P^2<6Q^4$.
For magnitudes 1 and 3 the two products contain $\beta_P$ to
powers of magnitudes 2 and 4 and each also contains $\beta_Q$
to power of magnitude 4. Thus $l=4$ or 12 in (6).

For the second extension use the two unused directions in the
parity of the first two full directions. Each vertex contains
$\beta_Q^{\pm2}$ times a power of $\beta_P$ of magnitude 1 or 3.
Exactly one pair product contains $\beta_Q^{\pm4}$. Thus §3 gives
$Q^4<6P^4$ by treating $Q$ as the selected block. If the two
midpoint magnitudes are 1 and 3, reversing the roles gives (6)
with $l=4$ or 8. If both are 1, the rank assumption places
$\beta_P^{\pm2}$ in the product independent of $Q$, since a
constant product is impossible. Then §3 gives $P^2<6Q^4$.
In all cases the procedure in §3 finishes recovery after bounding
the other block.

### Fixing a different full direction in the second extension

Here assume $P$ is a single prime power. Write $r,s$ for the
same-parity full rows and $h$ for the other full row. We give a
sufficient condition for an effective search fixing the product
$B_r$ instead of $P$ or $B_h$.

Choose representatives so $s,h$ differ at just one slot $j$.
Let $k$ be the zero slot of the midpoint row $m$. Suppose $k\ne j$
and call the other two slots $i,l$. Impose
$$
 m_i s_i=-m_l s_l,\qquad |\lambda_i|=|\lambda_l|=1,
$$
where $\lambda$ is the primitive relation on the three offsets
omitting $j$. For clarity the four possible relations in order
of omission are $(0,-2,1,-1),(-2,0,1,1),(1,-1,0,-1),(1,1,-1,0)$.
Then
$$
 P^2\le 8 B_r^d,\qquad
 d=\begin{cases}2&r_i s_i\ne r_l s_l,\\4&r_i s_i=r_l s_l.\end{cases}
$$

Indeed reverse $m$ if necessary to have $m_i s_i=1$. Put
$v_u=r_us_u$, $Z=\beta_P^2$. The oriented phases $W_u^{s_u}$ in
the triple share the factor $\Gamma=(\beta_s\beta_h)^2$, where
the subscripts on these last two bases denote their rows.
The offset relation says that the following expression is real.
$$
 w=\Gamma(C Z+D+E/Z),\qquad
 C=\pm\beta_r^{2v_i},\quad D=\pm|\lambda_k|\beta_r^{2v_k},
 \quad E=\pm\beta_r^{2v_l}.
$$
Here the signs include the coefficients and unit factors.
Take $\gamma^2=C/E$ with $\gamma=\xi\beta_r^{v_i-v_l}$,
$\xi\in\mu_4$. Dividing the parenthesis by $\gamma E$ gives
$R+c$, where $R=2\Re(\gamma Z)$ and $c=D/(\gamma E)$.
The exponent $2v_k-v_i-v_l$ in $c$ is nonzero since the distinct
same-parity rows $r,s$ give both signs among the three $v_u$.
Thus $\Im c\ne0$, and taking norms gives
$$
 (w-R-\Re c)(w+R+\Re c)=(\Im c)^2 .
$$
At the prime of $P$, $R$ has pole order twice its exponent and
$c$ is integral. After choosing the sign of $w$, the first factor
therefore has order at least twice that exponent. The integer
$P^2 B_r^d$ clears both factors. Their absolute values are at
most eight, and neither vanishes, proving the bound.

Now enumerate the bounded midpoint block. The nonzero parenthesis
in the formula for $w$ determines $\Gamma$ up to sign since $w$
is real and has its absolute value. This determines all three
offsets and hence the grid, with the primitive recovery in §3.

## Scope

The argument uses the [Gaussian block model](../prime-support/block-balance.md)
and [width-six sign conventions](../width-six/) together with
[Long's denominator method][gap]. It exploits pairs whose exponents
at a selected block are different, even though the full index matrix
has rank four. It gives no effective search from a single block in
the Hadamard case, where both pair products on such an edge have the
same pole order. It also leaves all the displayed block parameters
free to grow together.

[projection]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/coprime-projection.md#2-eliminate-two-directions
[common]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md#7-an-effective-procedure-for-a-single-exceptional-column
[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md#1-two-determinant-tests
[gap]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-gap.md
