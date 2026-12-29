# Distinguishing progression signs near a vertex

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
This proves the endpoint assertion of
[the progression gcd theorem](progressions.md#4-approaching-either-end).
We need the following setting only. In Gaussian rank three with
six center primes, take either of the two end neighborhoods
in [the six-prime proof](six.md#4-two-weights-near-one-and-two-near-zero).
Pick one of its two repeated rows, whose omission $o$ is an edge.
Suppose we have a Gaussian rational lift
$$
                 V^2=\gamma L_T L_U,\qquad \gamma\in\mu_4
                                                               \tag{1}
$$
for two different lines in one row of
[the multiplier table](progressions.md#2-the-two-groups-at-an-edge-omission).
Choose the endpoint orders of these lines so the forms are nonzero
at the selected node, as there. This is possible on replacing the
lift by a rational multiple since $L_T L_T^*=y_T^2$ and likewise
for $U$. Then $e$ is effectively bounded if the neighborhood is
sufficiently small, with both constants computable.

The issue is that the two sheets over a node meet the same limiting
direction. We work on the full signed fiber of a small character.
This keeps the quadratic lift connected on that fiber and separates
the two sheets in the local power series. We need the separation
at only one end and only one ordinary ratio sign.

## 1. Parameters and lists

Use the switched circle coordinates $Z_j$ of the
[signed surface](README.md#1-what-the-prime-count-controls).
Any switches can be undone by fixed linear changes of the
signed roots in (1). We work with two choices of parameter $Y$.
Write $H=\log e$, denote the actual value of $Y$ by $y$ and set
$$
        n_p=|v_{\pi_p}(y)|,\qquad
        G=\sum_{p\mid e} n_p\log p,\qquad R=Z_0 .
$$
Here $k_p=v_p(e)$. The two places over a prime with $n_p>0$
select an end over zero and an end over infinity. A label $s$
specifies a sign direction, oriented by the **zero** of $y$.
All the relevant signs are extreme in the limit.

* **Two large weights.** Put them in slots 0 and 1 and use
  $Y=Z_0 Z_1$, with the four labels of the
  [pair-limit argument](pair-limit.md#1-four-directions-and-their-heights).
  Reverse a label for $d_s<0$ to use the stated orientation.
  Only heavy exceptions have $n_p>0$. Use the rates
  $l_s=1/\lambda_s-2$ there for $d_s\ne0$.
* **Four large weights.** Use $Y=\prod Z_j$ and the three
  partitions of the [two-slot argument](../hadamard-intermediate/split-mass.md).
  In this case $n_p$ is the actual gap. For a label with
  $d_s>0$ use
  $l_s=\min_{o:s_o=1} c_o/d_s-2$. In either of its two positive
  slots a prime of that label has $k_p/n_p\ge l_s+2$.

Let $a$ be the number of labels, four or three respectively.
Use only labels of nonzero difference in all lists and sums
involving $l_s$. Put $S=\sum 1/l_s$. We can assume
$$
               \frac HG=\frac aS(1+o(1)),\qquad S=o(1),
               \qquad G\longrightarrow\infty .                \tag{2}
$$
As in [the individual shares](pair-limit.md#6-the-individual-shares-with-arbitrary-support),
these limits mean effective estimates to any prescribed fixed
accuracy in sufficiently small neighborhoods above sufficiently
large height. The exceptional equations are removed by
[the fixed-curve bound](six.md#1-on-a-fixed-curve).
In the pair case use (3) of the pair-limit argument. With four
large weights, each label has weight close to $1/3$, and
$n_p/k_p=d_s/c_o$ with all $c_o$ close to one. The bounded
$G$ cases are [a fixed product](zeros.md#1-a-fixed-product-of-two-roots)
and [fixed quartics](../hadamard-intermediate/split-mass.md#1-aggregate-heights-and-the-bounded-gap-case),
respectively. In the pair case at a light exception of gap
$n'_p$ also recall $\sum n'_p\log p=O(G)$ from (1) there.

The chosen repeated row has a label $s_*$ with
$$
                         1/(l_{s_*}S)\ge1/20 .
                                                               \tag{3}
$$
This is the large-label bound in the pair case, and the main
partition bound of [§5 of the six-prime proof](six.md#5-all-four-weights-near-one)
in the other case. Choose one ordinary corner ratio sign for
its specified omission $o$. Exactly one rational prime uses
this base mark. It can select only one of the two lifted
orbits in (1) at the zero of $y$. Call the other orbit missing.

## 2. Geometric fibers

All geometric arguments use algebraically closed constants of
characteristic zero. Use the resolution of the signed surface.
For the pair case [the degree-sixteen calculation](pair-limit.md#2-a-curve-of-degree-sixteen)
gives a geometrically integral generic fiber of $Y$, and $R$
has degree $d=16$ on it. Above $R=0,\infty$ the places are
simple and there are $b=4$ per oriented label at its specified
end of $R$. The opposite orientation occurs over the other end.

For four large weights the generic fiber is again geometrically
integral. To see this, at a full sign curve $C_s$ the order of
$Y$ is $-\sum_j s_j$. The orders on the intervening conics are
the corresponding averages. Neighboring orders cannot be strictly
opposite, so there is no indeterminacy on this resolution.
The only horizontal boundary components are the six full curves
with two signs of either kind. Here a component is horizontal
when the restriction to it is nonconstant.

More explicitly, on such a strict curve the ratio $t=b_{\rm off}/a_{\rm off}$
of the two corner offsets has degree eight. Indeed the four
nonzero homogeneous roots on one side at the generic point
are proportional to $1,\sqrt t,\sqrt{1+t},\sqrt{1-t}$.
The three simple zeros give independence of the square classes.
On the curve
$$
       Y^2=\frac{\prod_{s_j=1}D_j}{\prod_{s_j=-1}D_j}
$$
by the leading terms of $Z_j^2-Z_j^{-2}=2\mathrm i D_j$.
This has degree two as a function of $t$, so $Y$ has degree
eight on $C_s$. For positive corners the displayed function
is $t/(1-t^2)$, and for positive edges its reciprocal. The two
maps to the $Y$-line have disjoint branch sets. Indeed $t$ as
a function of $Y$ has quadratic discriminant $1+4Y^4$ or
$4+Y^4$ respectively, and the only remaining possible branch
places in the $t$-line are $0,\infty,\pm1$. Above those places
$t$ has ramification index two on $C_s$ and $Y^2$ has a simple
zero or pole as a function of $t$, so $Y$ is unramified there.

The algebraic closure of the parameter field in the surface
field gives a finite curve cover of the $Y$-line through which
both restrictions factor, by Stein factorization. It can have
no branch values, hence has degree one by Riemann–Hurwitz.
This proves geometric integrality at the generic point. On
the fiber $R$ has a simple zero or pole at each point over
one of the six full curves and none elsewhere. Thus $d=24$
and $b=8$ here. In both cases $d=ab$.

**The quadratic cover stays connected.** If the class in
(1) vanished on the geometric generic fiber, its nontrivial
quadratic extension on the surface would come by pullback
from the parameter line. Indeed geometric integrality makes the
surface field linearly disjoint from algebraic extensions of the
parameter field. A square root in the constant extension lies
in a finite Galois constant extension, and the subgroup fixing
it has index two. So the class would be that of $F(Y)$ for
a rational function $F$ with algebraic constants.

For each nonzero finite value $Y_0$ there is a simple component
of $Y=Y_0$ meeting the affine smooth locus. In the pair case
take generic $R$ and use the explicit radicands (4) of the
pair-limit calculation. They are nonzero at generic $R$ even
if the corresponding light offset vanishes identically.
This gives an étale chart. With four weights take one of the
two horizontal curves above on which $Y_0$ is unramified.
The fiber is simple and transverse there, giving the assertion
since the boundary near that point is just the horizontal curve.
But (1) is unramified on the affine smooth locus by
[the node calculation](progressions.md#1-a-quadratic-cover-at-a-pair-of-progressions).
Thus the class of $F$ can only be $1$ or $Y$. The latter
branches on the exceptional conics for exactly the central
slots in the product defining $Y$. Indeed at the conic of
slot $j$ the order of $Z_j$ is zero and each other $Z_h$
has order $1$ or $-1$. There are an even number of factors
in the product. These cannot be exactly $T,U$. In the pair
case the two slots include the selected omission, and in the
other case there are four slots. This proves connectedness.

All required assertions on the fibers hold outside a fixed
effective finite list of parameter values. For example compute
separable plane equations with primitive elements for the two
geometric function fields over the $R$-line, clearing coefficient
denominators. Exclude degree drops and reducible specializations
by the closed factor conditions for fixed degree, and exclude
failures of the inverse formulas by clearing their identities.
One can normalize over the parameter field and retain smooth
projective models away from finitely many values by the
Jacobian criterion and projectivity. The fixed point lists,
their disjointness and simple local parameters are algebraic
conditions on a finite parameter cover. A bounded list of
exceptional values of $y$ bounds $G$ since its absolute
logarithmic height is $G/2$.

## 3. Local coordinates at the ends

At the zero of $Y$ the label $s$ uses the $b$ points of
orientation $s$, and at its pole the $b$ points of orientation
$-s$. Their assignments to particular series can depend on the
chosen branch of a fixed splitting cover of the parameter line.
On the frozen fiber the lists at opposite ends are disjoint
since the oriented sign vectors are different. We use a fast
parameter $T'$ at each such point, a local parameter on the
fiber. At the actual prime it has order at least $l_s n_p$.

In the pair case use $T'=t/u$ of
[the local expansions](pair-limit.md#3-marked-points-at-the-two-ends-of-the-product-parameter)
with $u=Y$ or $1/Y$. Each heavy omission has four choices of
its ordinary signs. At an edge omission two of these four
realize either of the two corner ratio signs. The expansions
are integral in $u,T'$ at odd primes with the indicated frames
for the roots.

Here is the corresponding chart for four large weights.
At a zero of $Y$ take one of the positive slots as omission
$o$, the other as $l$, and call the negative slots $j,k$.
Write
$$
     w=1/Z_l,\quad U_o=wZ_o,\quad U_j=w/Z_j,\quad U_k=w/Z_k,
          \qquad U_o=Y U_j U_k,\qquad T'=w/Y .
$$
For $D_j=A_j D_l+B_j D_o$ the equations are
$$
 U_j^2-w^4/U_j^2
       =-A_j(1-w^4)-B_j(U_o^2-w^4/U_o^2)
$$
and similarly for $k$. Substitute $w=YT'$ and the equation
for $U_o$. The right side is regular near $Y=T'=0$ for
nonzero $U_j,U_k$. Their initial squares are $-A_j,-A_k$,
signed powers of two. Both signs are free, by the invertible
diagonal Jacobian there. This gives four points per omission
and two omissions, accounting for all eight. At the other
end replace $Y,Z_j$ by their reciprocals throughout. This
negates every offset and preserves the linear relations.
The orders at the selected primes follow from
$v(w)=k_p$ and $v(Y)=n_p$ in the zero chart. All expansions
and the inverse units are integral away from 2. At fixed
generic $Y$, $T'$ is a local parameter since $w$ has a
simple zero.

At the selected base mark over zero let $C$ be a normalized
ordinary corner root. Put $\eta=V/C$. Both homogeneous forms
in (1) are nonzero there, so $\eta^2$ is a regular unit in
the displayed charts. Indeed dividing all the entries by
the ordinary corner frame at the selected mark gives regular
series in the two variables. In the pair chart this frame
has order $t^{-1} u^{-\nu}$ in the notation of (5) there,
with $\nu$ for the ordinary slots, and the exceptional slot
has an additional factor $u$ in its leading term. In the
four-weight chart the frame is a unit times $w^{-1}$.
By [the two-group calculation](progressions.md#2-the-two-groups-at-an-edge-omission)
both square roots of $\eta^2$ have initial values in
$\mathbf Q(\mathrm i,\sqrt2)$ and are odd-place units.
They give integral series by simple root lifting. At every
branch of the parameter cover over zero, two of the $b$
points realize the selected ordinary sign and omission.
At each of those two points exactly one lift belongs to the
missing orbit. We do not need a selected lift over infinity.

To define all frozen columns choose a fixed splitting cover for
the $b$ points in each list and the two values of $\eta$ at
the selected points, including conjugates as necessary.
The base points split at zero and infinity by the charts above.
The additional square roots may ramify over either end on
other branches. First put $Y=z^2$. Over the $z$-line the
combined cover now splits without ramification at both ends.
Indeed every extra radicand is a nonzero Laurent series in
$Y$ or $1/Y$ on the base branches where it is used, allowing
an arbitrary integral initial order on its conjugates.
After substitution these orders are even. Use a fixed number
field for all the initial constants. As usual the series
coefficients through index $m$ have conjugate sizes and common
denominators at most $\exp(O(m+1))$. This follows by the
simple implicit equations, factoring out initial powers before
inversion or square roots. The power-series recursion with
these bounds is given, for instance, in
[the paired argument](../paired-wide/near-equal.md#1-the-sixteen-choices-over-the-small-power).
The same bounds hold for any fixed rational functions on the
splitting cover by Laurent division. Outside finitely many
fixed places all these expansions are integral after removing
their initial monomials.

## 4. A space of sections on the frozen fiber

Take a large fixed integer $B$. Let $D_\infty$ be the reduced
pole divisor of $R$ on the fiber at $y$, and take a basis
$\Phi$ of $\mathcal L(B D_\infty)$. Its dimension is
$N=dB+1-g$ for fixed genus $g$. Use two copies of the basis
with evaluation
$$
                            f+\eta g_1 .
$$
At a selected point use jets of this combination with each
of the two analytic choices of $\eta$. At every unselected
point use separate jets of $f,g_1$. Multiply sections by
$R^{-B}$ at a pole of $R$, using no multiplier at a zero.

There is a fixed $C_0$ independent of $B$ such that initial
segments of these jets with total length at most $2dB-C_0$
are independent **provided the two lengths are equal at each
unselected point**. We may also add one further evaluation at the
actual lift. Indeed first prescribe the equal lists on the
two copies at unselected points. Subtract their common jet
divisor from $BD_\infty$ to get $D'$. The first step follows
from Riemann–Roch. On the connected smooth double cover $\pi$
every section with divisor bound
$\pi^*D'-(\eta)_0$ is of the form $f+\eta g_1$ with
$f,g_1\in\mathcal L(D')$, by taking the sum and difference
under the involution. This space suffices to prescribe the
remaining jets on the two sheets and the extra value by
Riemann–Roch as long as $C_0$ exceeds the degree of the zero
divisor of $\eta$ plus twice the covering genus plus four.
These are fixed effective quantities by §2. The actual
$\eta$ is nonzero and finite, since $y_T,y_U,C$ are nonzero.
This is the [two-copy argument](../hadamard-intermediate/root-signs.md#3-separating-the-two-signs)
with both full signed fibers retained.

For precision about the arithmetic of $\Phi$, take a basis
over the generic parameter field and specialize away from
finitely many more values. It can be computed as in
[the paired basis construction](../paired-wide/near-zero.md#2-a-basis-with-independent-jets).
Each entry is a polynomial in the signed affine coordinates
over the parameter field. The generic affine fiber is smooth,
and these functions have no poles there. Each entry is also
integral over the polynomial ring in $R$ over that field,
and its product with $R^{-B}$ is integral over the ring in
$1/R$ by the pole condition at infinity. Multiply the basis
by one common polynomial in $Y$ to clear the finitely many
denominators of these three presentations, including constant
denominators. Thus at any finite place the cost in ordinary
orders of an unframed entry is bounded by
$$
              B\max(0,-v(R))+O_B(|v(Y)|+1_v),                \tag{4}
$$
where $1_v$ is supported at finitely many fixed primes.
This follows from the two monic equations. The signed
coordinates at a grid have bounded complex absolute values,
so the entries have bounded archimedean sizes for fixed $B$.

In the charts of §3, multiplying the framed entries by
$u^{C_B}$ for a fixed sufficiently large $C_B$ gives integral
series in $T',u$ outside finitely many places, with $u=Y$ or
$1/Y$. Indeed the polynomial presentations first give Laurent
series with bounded negative exponents in both variables.
The negative $T'$ terms cancel identically by regularity on
the generic fiber in the indicated frame. The same applies
to the selected combinations, using the unit series for
$\eta$. These chart scalings preserve jet independence at
fixed $Y$.

## 5. A saving at one end

Freeze all columns at a chosen lift $P_*$ of the actual
parameter on the splitting cover of the $z$-line, $z^2=Y$.
In particular the sign and omission specifying a point can
depend on the expansion branch $x$ of that cover at an end.
At any such $x$ list all $b$ points per used label with two
columns at each jet index as in §4. Use the two analytic
sheets for the two selected points over zero and separate
copies of the base columns everywhere else. Discount only
the missing sheet at each selected point. Thus there are
$m=2$ discounted lists over zero and **none** over infinity
per branch.

Use $L_s=2l_s$, $S'=\sum 1/L_s=S/2$ since the local order
of $z$ or $1/z$ at a gap prime is $n_p/2$. Choose a large
fixed integer $J$, set $B=J^2$ and put
$$
 \begin{gathered}
  q=\left\lfloor\frac{dB-C_2}{b S'}\right\rfloor,\quad
  D=\lfloor q/(16J)\rfloor,\quad
  \rho=\frac{m}{2b L_{s_*}S'}\ge1/160,\quad
  e_0=\lfloor\rho D\rfloor,\\
  \delta=1/10000,\qquad
  T_0=\lceil q-e_0+4\delta D\rceil,\qquad
  r_0=\lfloor\beta D\rfloor .
 \end{gathered}                                                \tag{5}
$$
Take $C_2=C_0+10d$ fixed independently of $J$, and
$0<\beta<\delta$ small and fixed later. On vector functions
of length $2N$ on the splitting cover with pole divisor at
most $T_0$ times the fiber of infinity, impose at each $x$
the vanishing orders
$$
        \max(0,\lceil q_P-jL_s\rceil),\qquad
        q_P=q-D\ \text{on discounted lists},\quad q_P=q\
        \text{elsewhere},
$$
against frozen columns of index $j$, using the regular
frame $z^{-T_0}$ over infinity. The indices used are bounded
in terms of $B$ alone.

Write $c_*$ for evaluation at the actual lift in the vector
space of §4. The first $r_0$ scalar Taylor coefficients of
contraction with $c_*$ at $P_*$ have full rank on this kernel.
Here are the changes to the
[dual differential argument](pair-limit.md#4-interpolation-with-unequal-rates).
In case of failure take its differential with principal part
along $c_*$. For $h=0,\ldots,J$ project away the first
$\lceil hD/L_s\rceil$ columns of **both copies** at every
point of each used label at both ends. This is a fixed nested
sequence of spaces independent of the branch. Indeed at the
selected point the two analytic lists of equal length span
the same space as the two base lists by the unit property of
$\eta$. Also changing a uniformizer or multiplying by a local
unit preserves a whole prefix. We remove at most
$4bJDS'+4d$ columns, so by §4 the evaluation survives all
these projections. As $2N(1-\delta)^J<1$ for large $J$, some
$h<J$ decreases the dimension $w$ of the projected constant
span by at most $\delta w$ in the next projection.

At this $h$ the levels above $q-hD$ disappear and each of
the next $D$ levels costs at most $\delta w$ at each end.
Pair branches over opposite ends by any bijection. For
$$
                   hD+D-e_0<k\le q-(h+1)D
$$
pair level $k$ at zero with $k'=q-e_0+1-k$ at infinity.
The prefixes of lengths $\lceil(q_P-k+1)/L_s\rceil$ and
their opposite-end counterparts all include the projected
prefixes. Their total length before projection is at most
$$
  2b(q+e_0+1)S'-mD/L_{s_*}+4d
       \le 2b(q+1)S'+4d\le 2dB-C_0 .
$$
The saving here counts the missing sheets only **once**.
The lists based at opposite ends are disjoint on the frozen
fiber, so §4 gives disjoint images after projection. Thus
each pair of middle levels costs at most $w$. Counting
$w$ on each of the bottom $hD+D-e_0$ levels at each end,
the [Wronskian inequality](../hadamard-intermediate/interpolation.md#4-counting-orders-with-a-wronskian)
gives
$$
               T_0\le q-e_0+2\delta D+r_0+O_B(1).
$$
This contradicts (5) for sufficiently small $S'$, proving
the scalar rank assertion.

## 6. Specialization

Apply [arithmetic on a fixed cover](../paired-wide/near-equal.md#4-arithmetic-on-a-fixed-cover)
in the variable $z$. Its evaluating value $z_*$ has bounded
degree, conjugates of absolute value one and height $G/4$.
All the frozen columns used are fixed formulas at $P_*$
of height $O_B(1+G)$ by §§3–4. Exclude the finite lists
of bad parameter values for these formulas and the derivative
polynomial as in §2. There is a vector $\mathcal F$ with the
stated constraints in the integral basis construction there
and a divided derivative of index $0\le j<r_0$ giving
$$
 I=\Pi(z_*)^j c_*^{\mathsf T}(\partial_j\mathcal F)(P_*)
                   \ne0,\qquad
 \partial_j f=[v^j]f(z(1+v)) .
$$
The clearing polynomial $\Pi$ is fixed independently of $\beta$.
Take $\beta$ small enough that $C_1\beta<\delta$ for
$C_1=\deg\Pi$. The ordinary logarithmic size bound at
infinity is $O_B(q+G)$ plus the cost of the single factor
$\eta$ in the evaluation. At all places together we can
charge $O(H)$ for that factor, with an absolute constant,
since $eV,eC$ are Gaussian integers of absolute value
$\le 2e$. The sections in §4 do not involve its powers.

At a gap prime, use orders in units $n_p/2$ at both places.
In the regular frames of §§4–5 the contraction before the
clearing polynomial has order at least $q$ at each end, subject
to the pole allowance for $\eta$ and the fixed-prime errors
specified below.
Indeed on a selected list the actual sign is never the
discounted one, and on an unselected list impose both
separate conditions before multiplying the second value by
$\eta$. The latter costs at most its local pole as charged
above. Each index $i$ gives at least
$\max(0,\lceil q-iL_s\rceil)+iL_s\ge q$, including the
integral tail. This uses the frozen expansion for the branch
of $P_*$ at the place in question. The multiplicative divided
derivative preserves the vanishing orders by its integral
binomial multipliers. The orders spent undoing the two
parameter frames and clearing the derivative are bounded
by $T_0+C_1 j+O_B(1)$ in the same units. The two $R$ frames
together cost at most $B k_p$ in **ordinary** orders. When
$n_p=0$ the cleared derivative is integral at both places,
and (4) gives the same $R$ cost with at most fixed constants.
Outside the center support use the integrality of the signed
coordinates and derivative, with the same separate allowance
for $\eta$.

For completeness the bounds on the splitting cover need
integral expansions only away from fixed bad places. At a
bad place with $n_p$ bounded by a fixed constant use the
cleared derivative polynomials of degree $O_B(q)$ and (4)
directly. The lost claimed gain and any extra cost total
$O_B(q)$ there. For larger $n_p$ the full set of end
expansions converges and parametrizes the fiber. For example
choose a separating generator. Differences of its distinct
Laurent branches have a nonzero leading term, dominating
the tail beyond an effective fixed threshold by the
exponential coefficient bounds in §3. Hence these branches
exhaust the roots, and identities recover the other
functions. The coefficient of order $r\ge0$ in a regular
parameter frame of $\mathcal F$ or its differentiated
expansion has pole order at most $O_B(1+r+q)$ there, by
the same bounds and integrality of the coefficients in the
basis construction. In a contraction vanishing through
order $a-1$ with $0\le a\le q$, evaluation therefore loses
at most $O_B(q+1)$ in ordinary orders from the target
$a n_p/2$ once $n_p$ exceeds the fixed slope bound. The
fast series at center primes are integral by §3 after the
fixed clearings in §4, so the same estimate includes their
tails. There are only finitely many bad rational primes.

Multiplying the absolute product formula by two now gives
$$
       (2q-T_0-C_1j-O_B(1))G/2-BH
                    \le O(H)+O_B(q+G).                       \tag{6}
$$
Choose $J$ sufficiently large. By (2) and $d=ab$,
$$
          2BH/G\le q+\delta D
$$
for sufficiently small neighborhoods and sufficiently large
height, since the rounding and fixed loss $C_2/(bS')+1$
are $O(D/J)+1$. Also $D G\asymp JH$ with absolute comparison
constants. The saving $e_0\ge D/160-1$ therefore absorbs the
absolute $O(H)$ term in (6) by increasing $J$ at the outset.
The other losses $O_B(q+G)$ are absorbed by taking $S'$ small
and $G$ large after these fixed choices. This contradicts
(6), leaving the effective bounded cases of §1.
