# At least five unmarked directions for two balanced axes

**2026-12-27. Proposed proof, unrefereed.** This concerns the
case $E\mid AB$ in the notation $x_{ij}^2=E+iA+jB$ for a proper
primitive square. Equivalently every prime power of the center
root is shared to full order with one of the opposite pairs of
offsets $A$ or $B$. These are the two **corner slots** in the
[Gaussian convention](../endpoints/README.md#1-four-phases).

**Theorem.** Under $E\mid AB$ there are at least **five distinct
normalized Gaussian row directions**, with rows identified up to
simultaneous negation and **without any additional root signs**.
In particular among squares of Gaussian rank four this excludes
all configurations on four such directions, regardless of how
many prime powers occur per direction.

This is a special case of the support problem studied in
[the marked-orbit calculation](../global-gaussian/orbit-support.md),
with a different grouping. That proof allows both kinds of
exception and in the single-kind case also bounds the number
of labels retaining a fourth root of unity for a comparison.
Here no fourth root of unity for an individual comparison is
retained. We use the second-difference divisibility from
[Long's valuation argument][L] and
[the four-prime calculation](../global-gaussian/midpoint.md#1-signs-and-prime-powers)
in its elementary rational norm form from
[the center proof](center-quartets.md#3-if-one-axis-has-no-disagreement).
A product inequality accounts for the simultaneous orientations.

## 1. Four labels on each axis

Write
$$
 E=e^2,\quad D_A=\gcd(E,A),\quad D_B=\gcd(E,B).
$$
Since $E\mid AB$ and the square is primitive, $D_A D_B=E$ with
coprime factors. Neither factor is one since $0<|A|,|B|<E$.
Choose all roots $1\bmod4$, and use
$$
 P=x_{++}x_{--},\quad Q=x_{-+}x_{+-},\qquad
 R_A=x_{+,0}x_{-,0},\quad R_B=x_{0,+}x_{0,-}.
$$
Their squares are $E^2-c^2$ for $c=A+B,A-B,A,B$ respectively.
In particular these are all odd and $1\bmod4$ before squaring.

For $p\mid D_A$ use the label $(\epsilon,\delta)$ such that
$$
 \epsilon P\equiv\delta Q\equiv R_B\bmod p ,
 \qquad \epsilon,\delta\in\{1,-1\}.
$$
It exists uniquely since the three products are units of square
$-B^2\bmod p$. Likewise at $D_B$ use $R_A$. For a label on the
$A$ axis let $D_{A,\epsilon,\delta}$ be the product of the
**full prime powers of $E$** having that label. Take empty
products to be one. Use the same convention on the $B$ axis.

These labels together with the axis are equivalent to the
normalized Gaussian rows up to simultaneous sign. To verify this,
for a signed offset $c$ with product $P_c$ the unit circle phase is
$(P_c+\mathrm i c)/E$. For the three ordinary offsets, reducing
$\mathrm i$ to one chosen square root of $-1\bmod p$, exactly one
of $P_c\pm\mathrm i c$ vanishes. The choice specifies the sign
of the extreme Gaussian entry by
$(P_c+\mathrm i c)(P_c-\mathrm i c)=E^2$. The ordinary offsets
reduce to $B,-B,B$ using $A+B,A-B,B$ on the $A$ axis, or
$A,A,A$ on the other. Thus ratios of their products determine
the relative signs, and conversely. Changing the square root
reverses all signs. The remaining offset is divisible by $p^{v_p(E)}$,
as is its product, and so its phase has valuation zero at both
Gaussian primes. This is the omitted coordinate of the row.

## 2. Divisibility

On the $A$ axis put $R=R_B$. On the other use $R=R_A$.
For the first axis the identity
$$
 \prod_{\epsilon,\delta}(\epsilon P+\delta Q-2R)=16E^2 A^2
$$
follows by substituting the squares. At a prime of $D_A$,
exactly the factor indexed by its label vanishes modulo $p$,
since the others reduce to $\pm2R$ or $\pm4R$ up to sign.
Consequently
$$
 D_{A,\epsilon,\delta}^4\ \mid\ \epsilon P+\delta Q-2R .
 \tag{1}
$$
The second axis is identical with $A,B$ exchanged.

Put $u=(P+Q)/2$, $v=(P-Q)/2$. For the two labels with equal
signs the factors in (1) are divisible by four. For the other
two they are divisible by two. Since the $D$'s are odd, we
therefore have four respective bounds for their fourth powers,
given by
$$
 f_\pm(R)=|R\pm u|/2,\qquad
 g_\pm(R)=|R\pm v| .
$$
Each bound is a positive integer even for an empty label.
The identities
$$
 u^2+v^2=E^2-A^2-B^2,\qquad uv=-AB,\qquad
 |u|+|v|=\sqrt{E^2-(|A|-|B|)^2}<E
$$
will control products of the bounds.

## 3. Pairing the bounds

Each $f$ is less than $E$. The product of the two $g$ bounds on
the same axis is $R^2-v^2<E^2$, since $R^2>u^2+v^2$.
Most importantly, **any $f$ and any $g$ have product less than
$E^2$**, whether their axes agree or differ.

For the same axis write $a=|A|$, $b=|B|$ and take $R=R_B$.
Twice the product is at most
$$
 (|R|+|u|)(|R|+|v|)
 = E^2+b(a-b)+\sqrt{E^2-b^2}\sqrt{E^2-(a-b)^2}
 <2E^2 .
$$
The last inequality is Cauchy–Schwarz, strict since equality
requires $a=2b$, a collision of entries. Swap $a,b$ for the
other axis. For different axes use
$$
 |R_A R_B|+|uv|=\sqrt{E^2-a^2}\sqrt{E^2-b^2}+ab\le E^2
$$
and bound the two cross terms by $E(|u|+|v|)<E^2$.

In particular any two different labels on one axis have product
of their bounds below $E^2$. Thus **an axis with $D_A\ge\sqrt E$
has at least three labels**, and likewise for $D_B$. This part
also holds if only the primes counted on that axis are fully
shared and there are other kinds of center primes. Among three
labels every pair of $P,Q,R$ disagrees somewhere modulo a prime
of that axis, since agreement of a given pair specifies only
two labels.

Suppose that at most four labels in total occur for $E\mid AB$.
Pad with unused labels to four. In a split of two and two, pair
within the axes. In a split of three and one, pair an $f$ among
the three with the singleton, leaving two on the same axis.
In either case (1) and the two strict product bounds give
$$
 E^4=(D_A D_B)^4<E^4 ,
$$
a contradiction. This proves the theorem.

The distinction between the two kinds of exceptions matters.
The equal-magnitude triple at an omitted corner gives the fourth
power in (1). When a diagonal offset $A\pm B$ is omitted, the
other three multipliers have magnitudes $1,1,2$ and this proof
does not apply. The result also leaves five or more directions
of the indicated type open.

[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/valuation-rank.md
