# A count from three pairings of the four slots

**Proposed theorem, 2026-12-27.** AI-generated research, unrefereed.
The result concerns a relaxation of the magic equations. All height
bounds in this note are unconditional. Finiteness with one block fixed
is ineffective.

## 1. Candidates and result

Use the [Gaussian notation](README.md#1-isolating-one-direction) with
four linearly independent rows, all full or with just one midpoint
(a row with one zero and three signs). Each row can represent a
nonempty block of distinct split primes with arbitrary positive
exponents. Choose representatives of the rows, fix one Gaussian prime
above each rational prime, and set
$$
 B_i=\prod_{p\text{ in block }i}p^{k_p},\qquad
 \beta_i=\prod_{p\text{ in block }i}\rho_p^{\pm k_p},\qquad
 e=\prod_i B_i.
$$
The orientations are part of the choice. The four $B_i$ are pairwise
coprime. With $r_i$ the four rows, set
$Z_j=\eta_j\prod_i\beta_i^{r_{ij}}$ for units $\eta_j\in\mu_4$.
An oriented candidate records the rows, block data and units. We
impose only the determinant squares of §2. In particular we omit
the two exact addition equations on the imaginary parts of $Z_j^2$.

**Four full rows.** For any fixed block, only finitely many oriented
candidates complete that block, even with no bound on the other
three. Uniformly in the block, the number of completions with
$e\le H$ is at most
$$
 S(H)=\exp\!\left(O\!\left(\frac{\log H}{\log\log H}\right)\right).
$$
Consequently the total number with $e\le H$ is at most
$H^{1/4}S(H)$. The relaxed tests include all parity splits, even
a two-to-two split which [Long's parity theorem][parity] already
excludes for a proper grid.

**Three full rows and a midpoint.** The same finiteness and
$S(H)$ completion bound hold when the midpoint block is fixed.
For the case of four distinct primes, imposing also the elementary
size condition from §5 gives totals at most $H^{1/4}S(H)$ for a
corner midpoint and $H^{1/3}S(H)$ for an edge midpoint.

Here and below $S(H)$ can absorb any fixed power of itself. Fixing
a block means fixing its prime powers, including their exponents.
There are only finitely many orientations for fixed $B_i$. Even if
the orientations are left free in the uniform bound, they cost at most
$2^{\omega(B_i)}\le S(H)$ since $\omega(B_i)!\le B_i$. The results
bound the number of candidates, without giving a running time or a
list of completions for an unbounded search.

## 2. A determinant square for every pair of directions

Choose a parity. The four projective sign directions $s$ of that parity
are mutually orthogonal. Set
$$
 U_s=\prod_j Z_j^{s_j}.
$$
Reversing the representative inverts $U_s$. A pair $s,t$ agrees on
two slots and disagrees on the other two. Thus $U_s U_t$ and
$U_s/U_t$ are products of the $W_j=Z_j^2$ with signs in their
exponents, one product for each pair of slots. Rank four implies
that neither product, nor any $U_s$, is a root of unity.

We use [Long's two determinants][pairs]. Order the slots as
$(a,b,c,d)$ for offsets $(a,b,a+b,a-b)$. Orient $t$ to agree with
$s$ at $a$. The pairing and its necessary square are as follows.

| Slots in the first pair | $x$ | $y$ | Necessary square |
|---|---|---|---|
| $a,c$ | $s_a s_c\Re(U_s U_t)$ | $s_b s_d\Re(U_s/U_t)$ | $(1+x-y)^2+4(1+x)(1-y)$ |
| $a,d$ | $s_a s_d\Re(U_s U_t)$ | $-s_b s_c\Re(U_s/U_t)$ | $(1+x-y)^2+4(1+x)(1-y)$ |
| $a,b$ | $s_a s_b\Re(U_s U_t)$ | $s_c s_d\Re(U_s/U_t)$ | $4x^2+y^2-1$ |

The first row is [the mixed calculation](README.md#2-a-square-from-the-two-mixed-pairs).
For the second, replace $b$ by $-b$, invert $Z_b$, swap $c,d$ and
transform the signs to $(s_a,-s_b,s_d,s_c)$, preserving $U_s$.
For the last row use the corner pair and the edge pair in Long's
aligned calculation. Its sign choices drop out after squaring.

Require the six squares for the majority parity among the full
rows. In a two-to-two tie require both sets of six squares. There are four vertices and an
edge for each determinant. The first two types of edges alone
connect all four vertices in a cycle. Indeed the sign changes
$(+,-,+,-)$ and $(+,-,-,+)$ are two distinct nonidentity elements
of the order-four group of even sign changes modulo overall negation.

## 3. Two ways to determine the next block

Each step below takes one unknown norm-one phase $T$ and a fixed
norm-one phase $L$, and requires a square
$$
 w^2=J(z),\qquad z=\Re(LT^4), \tag{1}
$$
where $J$ is quadratic over $\mathbb Q$ with two simple roots,
neither $1$ nor $-1$. Signs, conjugation and taking the imaginary
coordinate can all be absorbed into the fixed choices and $T$.
All the phases have rational real and imaginary parts. For the
candidates in question $z\ne\pm1$.

* **One vertex known.** For a mixed edge with $U_s$ fixed and
  $U_t=L_0T^4$, the [symmetric form](README.md#2-a-square-from-the-two-mixed-pairs)
  gives $J(z)=(1-2uz)^2+4(u-z)^2$ for a signed coordinate $u$ of
  $U_s$. Its discriminant is $-16(1-2u^2)^2\ne0$ and it is positive
  at $\pm1$.
* **One pair product known.** On any edge, suppose one of $U_s U_t$,
  $U_s/U_t$ is fixed and the other is $L_0 T^{\pm4}$. Substitute
  the fixed coordinate $h$ into its determinant in §2. Then
  $h\notin\{0,\pm1,\pm1/2\}$ since it is a coordinate of a
  non-unit rational circle point. For the mixed determinant we may
  fix $x=h$, using $(x,y)\mapsto(-y,-x)$ if needed. The discriminant
  in $y$ is $16(1+h)(1+2h)$. At $y=1,-1$ the values are $h^2$
  and $(2+h)^2+8(1+h)$. For the aligned determinant the polynomial
  is $z^2+4h^2-1$ or $4z^2+h^2-1$. These also meet the hypotheses.

**No height limit.** On the norm-one conic, use the coordinate $T$
over $\mathbb Q(\mathrm i)$, with inverse its conjugate on rational
points. The map $z=(LT^4+L^{-1}T^{-4})/2$ has degree eight, with
branch values contained in $\{1,-1,\infty\}$. Thus $J(z)$ has
sixteen simple zeros and even poles. The double cover (1) is
geometrically connected and its smooth projective model has genus
seven by Riemann–Hurwitz. [Faltings's theorem][faltings] gives only
finitely many $T$.

**Uniform count up to height $H$.** Write
$J(z)=a_2z^2+a_1z+a_0$ and put $r=(1+z)/(1-z)$, a nonzero
rational square. Then
$$
 (1+r)^2J(z)=J(1)r^2+2(a_0-a_2)r+J(-1).
$$
The abscissa $X=J(1)r$ and ordinate $Y=J(1)\sqrt r\,(1+r)w$
give a rational point on
$$
 Y^2=X\big(X^2+2(a_0-a_2)X+J(1)J(-1)\big).
$$
The quadratic on the right has discriminant four times the
discriminant of $J$, and its constant coefficient is nonzero.
Thus we have an elliptic curve with a rational point of order two.

If $e\le H$, denominators of coordinates of each $U_s$ divide
$e^4$, and those of the pair products divide $e^8$. Absolute values
are bounded by one. Therefore the exponential heights of the
Weierstrass coefficients and of $X$ are $H^{O(1)}$, with absolute
constants. Apply [Dujella, Corollary 1.3][dujella] over $\mathbb Q$
with a sufficiently large fixed power of $H$ to obtain at most
$S(H)$ points, uniformly over all the fixed data. Each $X$
determines $z$ and hence at most eight choices of $T$.

## 4. Propagation

For four full rows of the same parity the vertices are
$U_i=\xi_i\beta_i^4$, up to inversion, by orthogonality.
Fixing any one block determines one vertex up to a unit.
Follow three mixed edges of the cycle from that vertex, using the
first step of §3 each time. This determines all the $\beta_i$ with
the stated bounds.

For a three-to-one split use the majority parity. Label its unused
direction by $*$ and the opposite-parity block by 0. Up to choices
of signs and units the vertices are
$$
 U_*=\xi_*\beta_0^{\pm2},\qquad
 U_i=\xi_i\beta_i^4\beta_0^{\pm2}\quad(1\le i\le3).
$$
If block 0 is fixed we again start at $*$ and follow the cycle.
If instead a majority block $i$ is fixed, use the edge $i,*$.
One of its pair products is fixed up to a unit, the other contains
$\beta_0^{\pm4}$ times a known factor. This is precisely the
second step of §3, and explains the usefulness of the aligned
determinant as well. Having determined $\beta_0$, proceed as before.

In a two-to-two tie choose the parity opposite to that of the fixed
block. At its two unused vertices the two blocks of the opposite
parity, one fixed and one unknown, occur with exponents $(\pm2,\pm2)$.
The exponent vectors at those two vertices are independent. Indeed
the orthogonal sign change of basis is invertible, and the two
chosen-parity blocks occur only at their own vertices. Dependence
would therefore contradict rank four. After choosing signs, the
product and quotient at the unused vertices each isolate the fourth
power of one of the opposite-parity blocks, up to a unit. The fixed
one cannot be torsion since it has a nonzero Gaussian valuation.
Use the second step of `3 on the edge between these vertices. Once
both are known, the first step along the mixed cycle recovers the
two remaining blocks.

For a midpoint block $m$, fix $\beta_m$. If all three full rows
have one parity, the unused vertex contains only a power of
$\beta_m$ up to a unit. Every other vertex has its own fourth
power times a known factor, so the first step applies. If two
full rows have one parity and the third full row, labelled 0,
has the other parity, there are two unused vertices in the chosen
parity. Both are $\beta_0^{\pm2}$ times known factors. One pair
product on the edge between them cancels $\beta_0$ and cannot be
a unit by rank four. The other contains $\beta_0^{\pm4}$, as
required for the second step. We now have both unused vertices
and can continue along the mixed cycle to the remaining ones.

The units, representatives and row assignments cost bounded
choices. Gaussian valuations of $\beta_i$ recover its primes,
exponents and orientations. This proves both completion claims.
For four full rows some $B_i\le H^{1/4}$. Each $\beta_i$ with this
bound is $\alpha/\bar\alpha$ for a Gaussian integer $\alpha$ of
norm $B_i$. Counting lattice points in the disk gives
$O(H^{1/4})$ choices. This proves the total bound.

## 5. Size of a midpoint block with one prime

For four distinct prime divisors write $B_m=p^k$ for the midpoint
block. At a corner impose $B_m^8<2e^2$ by the
[second difference bound](../global-gaussian/midpoint.md#a-corner-bound).
At an edge the two corner offsets agree up to sign modulo $B_m^2$
before division by $e^2$. The [linear factor bound](../global-gaussian/midpoint.md#a-linear-factor-with-an-integer-quotient)
gives $B_m^4<2D$, where $D$ is a product of squares of some of the
other three prime powers. In fact the two corner indices have the
same absolute value in every row, so their signed differences
have magnitudes zero or two after normalization and vanish in
the midpoint row. Thus $B_m^4<2(e/B_m)^2$. Counting possible
$\beta_m$ in the two resulting disks proves the stated estimates.

## Comparison

The use of uniform elliptic point bounds for a relaxed square test
has a precedent in [Long, simultaneous norms §4][norms]. His
[genus calculation][curves] concerns a different invariant of the
projected triples with eight sign classes. Here the two paired
determinants, with the half-phase factorization, permit the
successive determination of three whole blocks starting from one.
The results use neither a conjecture on rational points of surfaces
nor an assumption that center prime powers be comparable. They
leave open the possibility of candidates with all four blocks
varying.

[parity]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/balanced-directions.md
[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md#1-two-determinant-tests
[norms]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/simultaneous-norms.md#4-an-unconditional-count-via-two-elliptic-curves
[curves]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/norm-curves.md
[dujella]: https://arxiv.org/pdf/2312.03655#page=3
[faltings]: https://doi.org/10.1007/BF01388432
