# Eight independent square classes from the two unit relations

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**

The [limitation on étale covers](moving-arithmetic.md) suggests
allowing branch curves in the affine smooth locus. We use both
unit-coefficient relations, each with four choices of signs.
The branch curves are where three signed phases differ by
cube roots of unity. This gives another uniform arithmetic
obstruction for **both moving models**, including their ends.

Use the physical slots $a,b,c=a+b,d=a-b$ and the signed roots
$Z_j$ in center-one units. Put $W_j=Z_j^2=R_j+\mathrm iD_j$,
$R_j=x_j y_j$. Take the two coefficient triples
$$
     (a,b,c):\lambda=(1,1,-1),\qquad
     (a,b,d):\lambda=(1,-1,-1).
$$
For each triple $I$ and sign vector $s$ up to overall reversal
write
$$
     F_{I,s}=\sum_{j\in I}\lambda_j s_j R_j
       =\sum_{j\in I}\lambda_j s_j W_j^{s_j}
       =\sum_{j\in I}\lambda_j s_j W_j^{-s_j}.                \tag{1}
$$
These are the normalized forms from the
[unit-relation quotients](../full-parity-split/quotients.md).
All eight values are rational and nonzero at a grid. Indeed
three Gaussian rationals of modulus one summing to zero would have
ratios that are primitive cube roots of unity.

**Theorem.** For primitive proper grids of Gaussian rank three with
six center primes, above an effective bound on $e$, choose either
repeated row. Let $o$ be its omitted edge. On the triple **excluding**
$o$, designate the one sign vector agreeing projectively with
the three ordinary signs of this row, using the physical $Z_j$.
Divide that one form by $3$, leaving the other seven unchanged.
Then the resulting **eight classes are independent** in
$$
                 \mathbf Q^\times/(\{\pm1\}\mathbf Q^{\times2}).
$$
Use this rule separately for each chosen row. The exceptional
index can change with the row.

In particular, at least **six distinct primes** outside $6e$
divide the numerators of the eight forms to odd orders. At
least **seven** are required if no singleton is full. All these
primes are $\pm1\bmod12$ and are outside the four outer
progression gcds. Thus counting the
[compulsory outer progressions](progressions.md) as well gives
at least **ten** distinct primes outside $6e$ in the union of
these two sets, even with one full row. **Increase each of
these three lower bounds by one** if any repeated prime is
not $1\bmod24$. This is a necessary condition. It does not
bound the number or size of the new primes from above.

## 1. Splitting at one signed node

Choose one ordinary corner ratio sign at the repeated row and
orient its three extreme pole signs $r_j$. Use the homogeneous
center $E$ in a nonzero ordinary corner frame. Then
$A_j=E Z_j^{r_j}$ is a unit for each ordinary slot. The two
functions $E Z_o,E/Z_o$ both vanish at the node.

For each form we give a Laurent monomial $M$ in the $Z_j$ such
that the form, after the stated division if designated, divided
by $M^2$, is a regular unit at the node whose initial value
is $\pm1$ or $\pm1/2$. All these tests work at odd primes
other than 3.

* If the triple contains $o$ and the two ordinary signs $s_j r_j$
  differ, one term in the first phase sum of (1) is the unique
  ordinary pole term. Use $M=Z_l^{r_l}$ for its slot $l$. The
  omitted term after division vanishes since $E Z_o^{s_o}$
  vanishes.
* If the triple contains $o$ and the two ordinary signs $s_j r_j$
  agree, choose the sum in (1) using the inverse ordinary terms
  $Z_j^{-2r_j}$. Write its omitted term up to sign as $Z_o^{2v}$
  and use $M=Z_o^v$. Indeed
  $Z_j^{-r_j}/Z_o^v=(E Z_o^{-v})/A_j$ vanishes at the node.
* On the triple excluding $o$, a nondesignated form has a unique
  pole term in one of the two phase sums, so again take its
  root for $M$. For the designated form take $s_j=r_j$ and
  use the inverse sum, with $M=Z_l^{-r_l}$ for a corner $l$.
  At the node the squared ratios $A_l^2/A_j^2$ are
  $r_l D_l/(r_j D_j)$ in leading terms. The two contributions
  $\lambda_j D_j$ of the corners are equal there, and the
  remaining one is minus twice either. Consequently the initial
  value of $F_{I,s}/M^2$ is
  $\lambda_l r_l(1+1-1/2)=3\lambda_l r_l/2$.
  After dividing by 3 this is $\pm1/2$.

All these initial values are squares in the field of the
node $K(\sqrt2)$ with $K=\mathbf Q(\mathrm i)$.

Take any nonempty product $B$ of the adjusted forms, and let
$M$ now denote the product of their monomials. If the asserted
independence fails for this product we have a Gaussian rational
lift
$$
                         V^2=B,\qquad \eta=V/M .               \tag{2}
$$
The possible minus sign is absorbed by $\mathrm i$. In the local
frame the two values of $\eta$ at the node are nonzero and
opposite, defined over the field of that node. They give two
orbits over $K$ when the conjugate node is included. Only one
orbit can be selected by the single prime of this corner ratio
sign. In fact its ordinary roots already specify the reduction
of $\sqrt2$, and the Gaussian rational $\eta$ then specifies
one of the two square roots. The prime is split in the Gaussian
field and is different from 2 and 3. This works also when the
index at $o$ is zero or changes sign.

## 2. Affine branch curves

Work over algebraically closed constants of characteristic zero.
For an index $(I,s)$ put $T_j=\lambda_j s_j W_j^{s_j}$ on the
triple. At a zero of (1), $\sum T_j=\sum T_j^{-1}=0$. Thus,
up to order, the three values are
$$
                         t,\quad \zeta t,\quad \zeta^2t,     \tag{3}
$$
where $\zeta$ is a primitive cube root of unity. Each assignment
occurs along a curve, since (3) gives the three slots satisfying
their offset relation and the fourth can be obtained by taking
roots. There is a simple zero generically there. In fact the two
equations $\sum T_j=\sum T_j^{-1}=0$ have independent gradients
because the three squares in (3) are distinct. Their difference
is the offset relation up to a constant. Taking square roots
of nonzero phases is étale, and the remaining slot has nonconstant
offset, so gives no ramification at a generic point.

No other index vanishes identically along this curve. On the same
triple, flipping one sign replaces a term by its negative inverse,
which changes the sum generically. On the other triple, the two
corner terms must still have primitive cube ratio up to the
sign change in the coefficient of $b$. If just one corner
orientation changes the ratio is nonconstant. With neither or
both changed the new ratio is minus a primitive cube root or
its inverse, again impossible. Thus every product in (2) gives
a geometrically connected cover of the surface.

On a compact interior parameter interval this already excludes
(2) above an effective height by
[the split interval argument](progressions.md#3-separating-a-repeated-row-away-from-the-limit-vertices).
For clarity, (2) is finite after normalization over the affine
surface, and $B/M^2$ is a regular unit near the chosen node.
The conic and its two crossings on the resolution therefore
have the two split lifts used in that argument. The new
ramification in the affine smooth locus has no effect on the
product formula. Sections with no affine poles are integral
over the affine ring by finite descent, with the same bounded
costs at infinity and outside the center. All exceptional
equations descend to fixed proper equations and are removed
by [fixed-curve finiteness](six.md#1-on-a-fixed-curve).
There are only finitely many products, sign choices and frames.

## 3. Connectedness on the end fibers

Use the parameters $Y$ of [the end proof](progression-ends.md#1-parameters-and-lists),
a product of two heavy roots or of all four roots after switches.
In physical coordinates $Y$ is a fourth root of unity times the
product of $Z_j^{\xi_j}$ on the chosen slots with
$\xi_j=\pm1$. The heavy pair includes $o$ for the repeated row
under consideration.

Except in one elementary case the cover (2) remains connected
on the geometric generic fiber of $Y$. As in
[the geometric fiber proof](progression-ends.md#2-geometric-fibers),
failure would make the class of $B$ the class of a rational
function of $Y$ over algebraically closed constants.
In particular no simple zero in §2 could be horizontal.

On a curve (3) each of the three active phases is a constant
times $t$ or $t^{-1}$. The unused phase cannot be a monomial
in $t$ even up to a fractional power and a constant. Indeed
its difference from its inverse is $A t-B' t^{-1}$ with
$AB'=3$, by subtracting the two corner contributions in (3)
instead of adding them. A monomial would require exponent
$\pm1$ and product one. Thus $Y$ is nonconstant on this
curve whenever it uses the fourth slot. This handles all
products in the four-weight case.

In the pair case only the triple containing both heavy slots
can have a vertical curve. If there is such a triple it contains
$o$ and the other heavy slot $l$ is a corner. For verticality
one must have $\xi_o s_o+\xi_l s_l=0$. Up to overall reversal
there are just two such forms, differing by the sign on the
third slot. If exactly one occurs in the product and there
are no horizontal zeros, compare its zero curve with the
one for the other form using the same two heavy phases.
Choose the same heavy roots as well. This gives the same
constant $Y$ and the two curves have different parities of
order in the product. Both have multiplicity one in that
fiber, since the two heavy slots are independent local
coordinates at a generic point, by the independent offsets
and nonvanishing of the generic real parts. This contradicts
pullback from the parameter line.

The remaining possibility is the product of both vertical
forms alone. Neither is designated. Multiply them, choosing
the common signs on the heavy slots. Writing
$U=Z_o^{s_o}/Z_l^{s_l}$ we get
$$
  (\lambda_o s_o R_o+\lambda_l s_l R_l)^2-R_j^2
       =1+2\lambda_o\lambda_l s_o s_l\Re(U^2),
$$
where $j$ is the third slot. This follows by using the
signed sum of the offsets for $D_j$ up to sign. The result
is $4v^2-1$ with $v$ one of the rational coordinates of $U$.
Both coordinates are nonzero by distinctness of the absolute
offsets. If $v$ is odd at 2 the value is $3\bmod8$, so cannot
be a square up to sign. If $v$ is even the only possible sign
would give $1-4v^2$ square, impossible since $1-v^2$ is also
square. Indeed if $u^2=1-v^2$ and $w^2=1-4v^2$, then
$(X,Y)=(1/v^2,uw/v^3)$ satisfies $Y^2=X(X-1)(X-4)$.
The [two-isogeny calculation for $(-5,4)$](../endpoints/descent.md#curves-with-rational-two-torsion)
leaves only $X=0,1,4$ for finite points. None is possible
since $v$ is nonzero and even at 2. This excludes (2) in the
exceptional case.

## 4. Interpolation at the ends

We detail the substitutions into
[the end proof, §§3–6](progression-ends.md#3-local-coordinates-at-the-ends).
Its two-copy space uses just a rational double cover of the
generic fiber, connected by §3 above, and one selected
ordinary sign at one end. At the two selected points over
each branch of the parameter cover use $\eta$ of (2) instead
of the progression radical in that proof. Choose the orientation
in §1 at the zero of $Y$, undoing the column switches to read
the pole signs in physical coordinates. With this choice the
monomials of §1 give regular unit series for $\eta^2$ in the ordinary corner frame,
including at the crossing. In the two end charts $E$ and
$E Z_o^{\pm1}$ are regular and vanish at the chart origin
after scaling by the ordinary frame, directly by the indicated
substitutions there. Thus the series and their square roots
have integral coefficients outside 2 and 3 in the same initial
constant field. Exactly one of the two lifts at each selected
point belongs to the missing orbit. The parameter substitution
$Y=z^2$ still clears all possible odd initial orders for the
extra radicals on conjugate branches.

At unselected points use the separate copies of the original
basis, with no change to the pole or jet orders. The proof of
independence of the two-copy jets subtracts the zero divisor
of $\eta$ on the lifted fiber, of fixed degree, and uses
Riemann–Roch on its normalization. It applies equally with
the affine branch curves of §2. The actual $\eta$ is finite
and nonzero by (1). For the arithmetic cost, the height of
$\eta$ is $O(1+\log e)$ with a uniform effective constant
since its square is a fixed rational expression of bounded
degree in the signed roots. The same charge is made only
once in the product formula, as in
[the specialization](progression-ends.md#6-specialization).
This gives exactly the strict saving of that proof. Its
fixed choices can be enlarged to absorb this absolute
constant before shrinking the end neighborhoods. This
excludes (2) there too, proving the independence.

## 5. Counting the new primes

At a nonfull center prime $p^k\parallel e$ omitting a slot of
the triple, the two ordinary phases have absolute valuation
$2k$ and the third has strictly smaller absolute valuation. Choose one
of the two sums in (1). If the two ordinary pole signs in
the first sum are opposite, one term has unique least order.
Otherwise take the sum in which the ordinary terms have
positive order. The exceptional term then has unique least
order. In either case the valuation is even.

If the triple is entirely ordinary but the row is nonfull,
the omitted slot is the other edge. The calculation of §1
on the triple excluding the omission gives order $-2k$ or
$2k$ since the coefficient $3/2$ is a unit there. Thus only
full center primes can contribute any odd order. At most
one such prime occurs by [the width and progression results](six.md#further-restrictions-on-the-two-families).

All forms are odd units at 2. At an outer progression gcd
prime one corner offset vanishes and the other three offsets
are $\pm1$ by [the outer calculation](arithmetic-outer.md).
This excludes 3, since an offset of $\pm1$ would require
2 to be a square modulo 3. The original forms reduce to
$\pm1$ and the adjusted one to $\pm1/3$, all units.
At a prime outside $6e$ of positive order, (3) holds
in reduction, using the norm-one group of order $q-(-1/q)$
as in [the unit-relation proof](../full-parity-split/quotients.md#2-cube-roots-at-the-remaining-primes).
Hence $q\equiv\pm1\bmod12$.

The independent classes in the theorem need at least eight
distinct rational primes of odd valuation. Remove 3 and
possibly the single full prime. This proves the claimed
counts. With a full prime, [both edge gcds are squares](arithmetic-outer.md#3-specialization-to-six-center-primes)
and hence all four outer gcds are nonsquares. Otherwise at
least three outer gcds are nonsquares. Their primes of odd
order are distinct and outside $6e$, giving the total of ten.

Finally suppose some repeated prime $p$ is not $1\bmod24$.
Choose its row in the theorem. The node requires $p\equiv1\bmod8$
since $p$ splits in $K$ and $2$ is a square modulo $p$.
Thus $3$ is a nonsquare modulo $p$. Every adjusted form
is a square in $\mathbf Q_p$ by its monomial and initial
unit in §1. A nonempty product supported modulo squares on
the prime 3 alone would be $\pm3$ times a square by the
theorem. This is impossible at $p$. The valuation vectors
remain independent after deleting 3, giving all three
improvements.
