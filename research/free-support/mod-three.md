# Effective finiteness for coherent Hadamard blocks

**2026-12-29. Proposed AI-generated proof with a finite certificate,
unrefereed.** This uses surface Riemann–Roch in characteristic zero
and an explicit calculation on the special fiber at three. It requires
no low-genus classification, Faltings or conjectural height bound.
The [weighted extension](weighted.md) includes additional local
calculations for rows with intermediate indices.

## 1. Statement

Consider primitive magic squares of nine distinct positive squares
with center root $e$. Use the [signed convention](vertex-norms.md#1-statement)
and [axial signs](axial-boundary.md#1-results). Assume the following.

1. Every center prime is full and the directions have one parity
   $\epsilon=n_a n_b n_c n_d$. Each direction may contain any
   number of prime powers of arbitrary exponents.
2. On one axis the product of the two opposite outer root gcds is
   square. Name the midpoints on this axis $1\pm a$ after exchanging
   $a,b$ and negating $d$ if necessary.
3. In each of the two matching directions $n_c=-n_d$ the sign of
   $h_\delta/Z_a^{n_a}$ is constant within the block,
   $\delta=n_a n_c$. This is automatic for one prime per block.

**Theorem.** Under these assumptions the primitive grids form an
effectively computable finite set.

This applies in particular to four full center primes in the four
Hadamard directions with either axial product square. The proof
does not determine the set or give a practical search cutoff.

Under exactly these hypotheses, the [integer obstruction](../axial-integers/)
now excludes every grid by combining the local expansion at three
with congruences at two and a real estimate. The curve argument
below also supplies ingredients for the [weighted theorem](weighted.md).

For each $\delta$ independently, choose the sign on
$p_\delta=h_\delta$ to make its selected leading ratio **minus**
one. This is possible since exactly one matching direction per
$\delta$ has the required parity. For an empty matching block still
select the lift with ratio $-1$ after choosing the signs of the
functions. The product $p_+p_-$ can now be either choice of
$\pm\Re(Z_c Z_d)$, fixed on the chosen cover. Select both lifts of
each nonmatching direction of parity $\epsilon$ and just the
indicated lift at each matching one. Use both orientations.

The [positive-square construction](axial-boundary.md#4-a-criterion-for-arbitrary-sets-of-full-directions)
and [section argument](axial-boundary.md#5-obtaining-the-finite-list)
put these lifted grids on finitely many computable curves and
points, using the section before taking its norm. The rest of
the proof makes the step on the fixed curves effective.

## 2. Boundary points of a fixed curve

Use a projective model of the axial double cover, resolving the
nodes at infinity as in [the splitting calculation](axial-boundary.md#2-splitting-on-the-surface).
Take an integral geometric curve from the finite list, handling
its singular points separately. We can work over a fixed number
field defining the curve and the boundary points of its
normalization. A grid at a smooth point lifts to this field.

**Claim.** If the curve meets any unselected strict component or
any boundary conic, the grids on it are effectively finite.

Indeed take a point $Q$ over such an intersection. Use a function
with just one pole, at $Q$, as in the
[one-pole argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively).
Its archimedean values on the grids are bounded effectively by
integrality over the affine signed-root ring and bounded grid
coordinates. At a finite place where the function has sufficiently
large pole order the normalized pole vector of the four phases
approximates the geometric one arbitrarily closely. The thresholds
are computable and zero outside a fixed finite set. This follows
by comparing the local orders with the order of the one-pole
function as in [the fixed-curve estimates](../four-prime-curves/fixed.md#1-comparing-the-contributions-of-marks).

At an interior point of a conic the geometric row has one zero
entry and three extreme entries. At an endpoint it is strictly
intermediate because the branch meets both divisors with positive
orders. Neither is possible for full rows at these places.
At a strict component away from the conics the geometric row is
full. If its parity is wrong the row again cannot occur. Otherwise
an unselected component requires the opposite matching sign.
The function $p_\delta/Z_a^{n_a}-1$ vanishes at $Q$, so its order
at the seeing place must be positive for sufficiently large
one-pole order, by the same local comparison. This contradicts
the selected ratio $-1$ at every center prime, all odd.
Thus the one-pole function has bounded denominators. Enumerate
its bounded values and finite fibers, proving the claim.

It remains to consider a curve meeting only selected strict
components away from the conics. We will exclude any grid on
such a curve.

## 3. Specialization preserves the boundary restriction

Enlarge the number field to define the geometric boundary
components and localize its ring of integers at a prime above
three. The signed surface has a projective model smooth near the
resolved boundary, with the same incidence in the two fibers.
Here are local details. At zero center root $E$ the four offsets
have distinct slopes $0,1,-1,\infty$ in the offset pencil, also
in characteristic three. Away from these slopes the surviving
square roots are units and the usual charts are étale over
the slope and $E$. Each strict sign component remains integral
since the three independent radicands over the slope line are
$t,1+t,1-t$ up to constants. At a vanishing slot the other
three slots are units after dehomogenizing, and the two linear
phase forms in that slot satisfy $xy=E^2$. Blow up only the
boundary node sections. This gives chains with one conic each in both fibers.

Take the finite normalization in the axial extension. This is étale near the
resolved boundary also over the valuation ring. Indeed the
[even-divisor proof](axial-boundary.md#2-splitting-on-the-surface)
handles every horizontal divisor through it. The vertical order
of $f_+$ is zero, since its reduction has a pole of order two
on a matching component with $\delta=+1$ by the same identity.
The signed special fiber is integral on the affine chart by
independence of the eight distinct linear radicands. Thus in
the regular local rings near the boundary we can strip squares
to obtain a unit. The explicit two leading signs over each
strict component and the gluing over the conics are unchanged
in odd characteristic. Equivalently one can split the finite
étale covers of the geometric conics and use the residues in
[the gluing calculation](axial-boundary.md#3-how-the-signs-meet).
Consequently the strict curves and conics give relative Cartier
divisors there, with geometric self-intersections $-12,-2$ in
each fiber. Nothing here requires smooth reduction on the
entire affine surface.

Use a divisor $P$ with these strict weights.

* The selected lifts have weight zero and the remaining lifts
  of parity $\epsilon$ have weight two.
* On the opposite parity multiply the following weights by
  $17/18$. Use one at nonmatching components. At matching
  components use $3/2$ for the spare sign with the same
  $\delta$ and $1/2$ for the selected sign with that $\delta$.

Use the average of endpoint weights on every conic. Clear
denominators to obtain a relative Cartier divisor. Before clearing,
$P$ intersects each conic in zero and each strict component
**positively**. Indeed for strict weight $p$ its intersection
is half the sum of the 16 neighboring weights minus $4p$.
At a spare lift the sum before multiplying by $17/18$ is
$6+4+8=18$. At a component of opposite parity the sum from
the spares is $8,12,4$ respectively for weights proportional
to $1,3/2,1/2$. For the first of these counts, changing both
root signs of slot $a$ preserves the nonmatching lift (its
sign is read using a surviving edge phase) and exchanges the
matching labels. Thus exactly two of the four conics to each
matching neighbor lead to its spare. The other counts are
the equal-sign and evenly mixed gluings. A selected strict
component has only positive neighbors.

Take the flat closure of the curve over this ring. Its generic
intersection with $P$ is zero by the boundary restriction.
The special cycle also has degree zero against $P$, by constancy
of degree of a line bundle in a projective flat family of curves
(equivalently use the difference of the two Euler characteristics).
For a possibly nonreduced special fiber, this degree is the sum
of the component degrees with their generic lengths as weights
by [Stacks, Lemma 33.44.7](https://stacks.math.columbia.edu/tag/0AYQ).
Every component has nonnegative intersection by effectiveness
and the preceding calculation on the support. Hence every
component meeting the affine chart is disjoint from all unselected
strict components and all conics. Any grid on the original curve
specializes to an affine point since $3\nmid e$. It belongs to
such a curve component by [Stacks, Lemma 33.19.2](https://stacks.math.columbia.edu/tag/0B2H)
applied to the integral projective closure over the valuation ring.

## 4. A quotient calculation in characteristic three

Use the [axial variables](../hadamard/axial-gap.md#1-an-integer-for-every-numerator)
with our signs. Work in characteristic three from now on. Write
$$
\begin{gathered}
 A=(Z_a+Z_a^{-1})/2,\quad V=(p_++p_-)/2,\quad U=(p_+-p_-)/2,\\
 w=(R_c+R_d)/2,\quad D=(R_c-R_d)/2=2UV,\quad wD=-ab,\\
 u=A+V,\quad v=A-V,\quad h=uv,\quad r=1-2h,\quad J=h(1-h),\\
 W=a^2+w^2,\qquad \sigma=\epsilon R_b U w/r.
\end{gathered}
$$
In this note $u$ denotes $A+V$ throughout the quotient calculation.
The elementary identities
$$
 4h(1-h)=a^2+D^2,\quad 4h(1-h)W=a^2,\quad
 w^2=r^2 W,\quad R_b^2=4h(1-h)+w^2
$$
give, since $4=1$ in this field,
$$
\begin{gathered}
 M=(u+v)^2,\quad N=M(1-M),\quad U^2=u^2+v^2-1,\\
 JW=N,\quad \sigma^2=U^2 W(J+r^2 W),\\
 G=J\sigma,\qquad G^2=F=U^2 N(J^2+r^2 N).                 \tag{1}
\end{gathered}
$$
In fact $\sigma$ is regular on the affine cover. Write
$C(Z)=(Z+Z^{-1})/2$. We have
$$
 r=V^2-U^2=p_+p_-=\pm C(Z_c Z_d),\qquad
 w=C(Z_c Z_d)C(Z_c/Z_d).
$$
Hence $\sigma=\pm\epsilon R_b U C(Z_c/Z_d)$ with the same
fixed sign as in the product identity.

Assign weights to $u,v$ and take highest-weight terms in the
polynomial ring over $\mathbf F_3$. The following table gives
the leading forms of $G$ at selected generic strict components.
A positive weight means a pole. The subscripts distinguish
the two kinds of direction.
$$
\begin{array}{c|c|c|l}
 & (u,v)&\deg J & \text{leading form of }G\\ \hline
 X:\ n_c=n_d &(1,1)&4&g_X=h(u+v)^2(u-v)(u^2+v^2)\\
 Y:\ n_c=-n_d &(-1,1)&0&g_Y=r v^5
\end{array}                                                    \tag{2}
$$

To check signs, write $\sim$ for equality of leading terms.
At either kind of end $R_j\sim \mathrm i n_j D_j$ with
$(D_a,D_b,D_c,D_d)=(a,b,a+b,a-b)$. Thus
$R_aR_b\sim n_a n_b wD$. Substitution gives
$$
            G\sim n_c n_d\,r N\,2 V U^2/R_a .                 \tag{3}
$$
At $X$ we have $w\sim \mathrm i n_c a$,
$D\sim\mathrm i n_c b$, so $J$ has pole order four and
$h,r$ have pole order two. Both $u,v$ have at most simple
poles and their product has order $-2$, giving the first
weight pair. At $Y$ one has $w\sim\mathrm i n_c b$,
$D\sim\mathrm i n_c a$, so $W$ has pole order four and
$J=a^2/W$ is a unit. Hence $h,1-h,r$ are units there.
Exactly one $p_\delta$ has a pole, with leading term $-2A$
by the selected sign. Therefore $v\sim2A$ and $u=h/v$ has
order one. Now use $R_a=2A^2-1$ and $N=M(1-M)$ in (3)
to obtain (2). The homogeneous ratios used in these
expansions are nonconstant. At $X$, $h/A^2$ has leading
square proportional to $1-(b/a)^2$. At $Y$, $J$ has leading
value $1/(1-(b/a)^2)$. In particular no nonzero weighted
homogeneous polynomial in $u,v$ has generic leading value
zero after substitution.

## 5. The finite certificate

[The coefficients](coefficients.txt) give three polynomials in
$u,v,W,\sigma$. Each row has integers $e',l,j$ followed by a
word. Starting at position $s=0$, a letter supplies the three
coefficients of
$$
          \sigma^{e'} W^l u^i v^j,\qquad
          i=2s+((j+e')\bmod 2).
$$
Use the zero-based index of the letter in
`abcdefghijklmnopqrstuvwxyz0` and take its three base-three
digits, least significant first. Omitted coefficients are zero.

Each polynomial gives a function $(P+Q G)/J^{16}$ upon replacing
$W$ by $N/J$ and $\sigma$ by $G/J$. For either weight (2) let
$m=\deg P$. The leading form of $P$ is the negative of that
of $Qg_X$ or $Qg_Y$, respectively. The pairs
$(m,\deg(P^2-FQ^2))$ are
$$
 \begin{array}{c|ccc}
 X&(104,168)&(104,168)&(100,164)\\
 Y&(16,16)&(18,18)&(14,14).
 \end{array}
$$
The norm degree is therefore at most $m+16\deg J$.
Since $P-QG$ has pole order $m$ generically, the function
$(P+QG)/J^{16}$ has no pole on the selected strict component.
This is a divisorial calculation. At points away from the
conics the surface is smooth, and the function is regular
there by normality, since it is integral on the affine part
and no other boundary divisor passes through those points.
Thus on the normalization of a special curve from §3 through
an affine point with $r\ne0$, all three functions are regular
everywhere and hence constant.

## 6. The four affine expansions

At a grid modulo three, $a=b=0$ since $1\pm a,1\pm b$ are
squares. The four $R_j$ agree. Indeed the
[Gaussian factorization](../hadamard/common-parts.md#2-denominators-and-a-norm-identity)
gives the same exponents modulo two in all four phases by
fullness. Reducing the phases in the norm-one group of order
four modulo three therefore gives equal squares. Since
$p_+^2=R_a$ at this point, all $R_j=1$. Here $A=\pm1$,
$w=1$ and exactly one of $U,V$ is $\pm1$, the other zero.
In particular $r\ne0$. Simultaneously negating $A,U,V$ leaves
each monomial of §5 unchanged. Take $A=1$ at the point.

The affine cover is smooth here with parameters $a,b$. Modulo
terms of degree at least three, $A=1+a^2$ and $W=1-b^2$.
For parity $+1$ the four expansions are
$$
 (V,\sigma)=\pm(1-a^2,ab),\qquad
 (V,\sigma)=\pm(ab,-1+a^2+b^2).
$$
These follow directly from $U^2+V^2=R_a$ and $2UV=-ab/w$.
For parity $-1$ negate $\sigma$, equivalently replace $b$
by $-b$ in the first pair and exchange the signs and replace
$b$ by $-b$ in the second pair. Thus it suffices to check
the displayed expansions.

In the basis $a^2,ab,b^2$ the three quadratic parts give the
following matrices, one per expansion in the order $+,-,+,-$.
$$
 \begin{pmatrix}1&2&0\\1&0&0\\0&0&1\end{pmatrix},\quad
 \begin{pmatrix}2&1&0\\1&2&1\\1&1&2\end{pmatrix},\quad
 \begin{pmatrix}1&0&2\\1&1&0\\2&2&2\end{pmatrix},\quad
 \begin{pmatrix}0&1&2\\2&1&1\\2&1&2\end{pmatrix}.
$$
Their determinants are $1,2,2,1$ modulo three.
The [standalone checker](verify.py) verifies the polynomial
identities of §5 and these matrices by direct finite arithmetic.
From this directory run `python3 -B verify.py`. It needs only
the standard library. The search for the coefficients is
irrelevant to the verification.

After subtracting the constant values, the functions therefore
generate the square of the maximal ideal locally by Nakayama's
lemma. No curve through the point can have all three functions
constant. This contradicts §3 and completes the proof.
