# Large prime divisors of the corner-index gcd

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [six-prime models](six.md#2-statement-for-moving-weights)
above the effective bounds there. Choose either repeated group,
write $u=1-|r_o|$ for its actual gap fraction and $\sigma$ for
its product of corner signs. Use the switched coordinates and
the [corner-index gcd](arithmetic-powers.md)
$$
       R=Z_a/Z_b^\sigma,\qquad
       d=\gcd_{p\mid e}|m_{pa}-\sigma m_{pb}|,\qquad H=\log e .
$$
Here $a,b$ denote corners, and the indices are not divided by
the row gcd.

**Theorem.** For every prime $\ell\mid d$,
$$
                          H\le C(\ell/u)^A                     \tag{1}
$$
with effective absolute constants. Thus on each closed interior
interval every prime factor of $d$ is at least a fixed positive
power of $H$, up to an effective constant. In particular $d$
has a bounded number of prime factors even with multiplicity
there, since $d\le2H/\log5$. The conclusion also applies with
a smaller power whenever $u\ge H^{-1/(2A)}$. For
$u\ge H^{-1/(3A)}$ the two primes of this group must satisfy
$p\equiv1\bmod d$ above an effective bound. We do not exclude
$d=1$ or obtain a uniform power at arbitrarily small $u$.

We use the [polynomial costs on the signed surface](moving-geometry.md)
and the [fixed odd prime argument](arithmetic-powers.md#1-a-fixed-odd-prime-divisor).
The latter already handles the finitely many $\ell\le17$ at
all parameters. Take $\ell>17$. In this proof "polynomial"
means polynomial in $K=\lceil\ell/u\rceil$, with effective
absolute constants. We derive a contradiction for $H$ greater
than a sufficiently large polynomial.

## 1. A missing set of sheets

Use the degree $\ell$ cover $W^\ell=R$. It is integral by
the order two of $R$ at a full vertex of opposite corner sign
product. The grid lifts with $W$ Gaussian rational of modulus
one by factorization, since $\ell$ divides the actual indices
of $R$ and is odd. Over the signed interval of one chosen corner
ratio $\alpha\in\mu_4$, orient the row positively at $a$.
The ratio $R$ is a regular unit on the ordinary node chart,
of value $\alpha$ over the exceptional conic. Among the $\ell$
sheets the one with value $\beta\in\mu_4$, $\beta^\ell=\alpha$,
is distinguished. These choices persist on the entire open
interval after subdivision. They are transported by conjugation
on all conjugate intervals.

Exactly one prime uses this mark in the group. No other prime
is on that signed interval near the cut. For the other repeated
group this follows because either the omitted slot differs
or an extreme sign differs, even up to reversal. The singleton
vertices stay uniformly separated from the chosen row. At the
chosen prime the two alternatives of using the distinguished
sheet or one of the others are well defined over the Gaussian
place, as in the fixed odd prime argument. They agree after
conjugation at the opposite orientation. With $g=ku$ the
actual gap, a distinguished lift satisfies
$$
                           v(W-\beta)\ge 2g-v_p(\ell).
                                                               \tag{2}
$$
Indeed $R-\alpha$ has order at least $2g$. At $p=\ell$ the
residue Frobenius forces the distinguished reduction, and the
linear term in the power difference has uniquely least order
for positive integral $v(W-\beta)$. At other primes the
nondistinguished case has $v(W-\beta)=0$.

On these intervals use a nonnegative tent $g_0$ with plateau
one at the cut, supported in a ball of radius at most $u/4$
and at most $1/100$ about the cut, with radii bounded below
by an inverse polynomial up to constants. Choose rational
breakpoints on a mesh of step $1/(1000K)$, widening that mesh
by a fixed factor in the denominator if needed. Extend by
the indicated Galois assignments. Let $D_+$ be this boundary
function on the **unused** set of sheets, either the distinguished
one or all the others, zero on the used set and elsewhere.
Thus the arithmetic evaluation is zero. Its normalized
pushforward to the base is $\rho g_0$, $\rho\ge1/\ell$.

## 2. A small equation on the lift

As in [the polynomial section construction](moving-geometry.md#4-polynomial-costs-of-the-surface-section),
approximate the normal by a rational maximum-one vector $c_0$
within a sufficiently small inverse polynomial. First note that
the actual omitted weight is bounded below by an absolute
constant by the models. The linear form of the normal vanishes
at the cut, so for $c_0$ close enough the shifted strict cut
is still on the plateau. Thus $\bar\nu_{c_0}(g_0)$ is bounded
below by an absolute positive constant by the boundary formula.
Write $\pi$ for the map of the normalized cover to the refined
smooth base, $L$ for the root hyperplane and $P=P_{c_0}$.
Use the divisor
$$
              D=\pi^*(P-\tau a L)+\tau D_+ ,
$$
where $a>0$ is a sufficiently small absolute rational constant
divided by $\ell$, so $\rho\bar\nu_{c_0}(g_0)\ge 2a$.
Normalizing intersection by $\ell$, the linear term in $D^2$
is at least $2\tau a B_{c_0}$. Its quadratic coefficient has
polynomial size by the interval derivative formula, since the
cover is étale and split along the interior components used
in $D_+$. Choose a sufficiently small inverse polynomial $\tau$
so $D^2$ is bounded below by an inverse polynomial. Take the
approximation to $c$ fine enough also that $\int P\,d\mu\le
\tau a/2$. All choices have polynomial denominators, and the
base subdivision and coefficient bounds of the section proof
apply. The arithmetic evaluation of $D$ is at most $-\tau a/2$.

Here are details on section existence and costs under the
growing cover. Denote by $Y$ the smooth refined base. The
normal cover is finite, and
$$
 \pi_*\mathcal O=\bigoplus_{j=0}^{\ell-1}
            W^j\mathcal O_Y\big(\lfloor j\operatorname{div}(R)/\ell\rfloor\big).
                                                               \tag{3}
$$
This follows by decomposing over algebraically closed constants
under the cyclic action and testing nonnegative order in
codimension one, which suffices by normality. The floor is
coefficientwise. No resolution of this cover outside the split
intervals is needed. The divisors in (3) have polynomially
bounded coefficients on the base boundary since $R$ is a
monomial. Write $D_0=\pi^*(P-\tau a L)$. For sufficiently
divisible $m$ clearing just the polynomial common denominators,
surface Riemann–Roch in (3) gives
$$
       \chi(mD_0)=m^2 D_0^2/2+O(\operatorname{poly}(K)(m+1)).
$$
The second cohomology vanishes for $m$ larger than a polynomial
by the positive base pairing with $L$ and Serre duality on $Y$.
The divisor $m\tau D_+$ is integral effective Cartier in the
smooth locus. Add its components one at a time. Each is a
smooth rational curve with the same intersections locally as
on the base, and the change in Euler characteristic upon
adding $E$ to $A'$ is $(A'+E)\cdot E+1$, by restriction to
$E$. Second cohomology remains zero. Summing gives
$\chi(mD)=m^2D^2/2+O(\operatorname{poly}(K)(m+1))$ since
the component counts, coefficients and self-intersections
are polynomial. Thus a polynomial $m$ suffices for a section.

Write this section as $F=\sum_{j<\ell} W^j F_j$. Bounding
$mD$ above by a polynomial multiple of $\pi^*L$ and using
(3), each $F_j$ can be taken as an affine polynomial of
polynomial degree on the base. Indeed the extra floors can
be bounded above by another polynomial multiple of $L$.
Outside the components with sheet-dependent bounds impose
the order conditions separately on the $F_j$ using (3).
At a split interval with sheet-dependent bounds expand $F$
in the same two node parameters as in the polynomial section
proof. Use the unit series for $W$ from the ordinary ratio
and the indicated root of $\alpha$. Its logarithmic coefficient
sizes and denominator costs through polynomial order are
polynomial, by the simple implicit recursion with derivative
$\ell W^{\ell-1}$, over the cyclotomic field of order $8\ell$.
Only interior components require these extra equations.
The monomial orders and linear conditions are exactly those
of (7) of that proof. All the conditions are invariant over
$\mathbf Q(i)$ and give a polynomial-size system after taking
field coordinates, with polynomial logarithmic costs. For
example powers of the primitive root of unity give a rational
basis through the cyclotomic degree, with change of coordinates
bounded by the trace matrix and minors. Consequently there
is a nonzero such $F$ with Gaussian integer coefficients of
polynomial logarithmic sizes.

The local pole estimate is unchanged for the base conditions:
at a crossing they bound every term by linear interpolation of
the orders including $j\operatorname{div}(R)/\ell$. If either
adjacent bound is sheet-dependent use the full series instead.
The support can be arranged so any such crossing interpolates
only positions of gap fraction at least $u/2$, by including
extra zero breakpoints on both sides. At $p\ne\ell$ the
series are integral at odd places. At $p=\ell$ both node
parameters need not have large order if the position is very
near the midpoint. For clarity use $x,y$ with $v(x)=g$,
$v(y)=k-g$ as in the section proof. The ordinary ratios
differ from their leading constants by multiples of $x^2$,
including for unit $y$. Thus the binomial series
$$
           W=\beta\sum_{j\ge0}\binom{1/\ell}{j}
                                      (R/\alpha-1)^j
$$
at $\ell$ has at worst $2j$ loss in order at its $j$th term,
always accompanied by $x^{2j}$. Here $g\gg H/(K\log\ell)$
by the prime shares, so (2) selects this series. The same
bounds work for its powers $W^j$, $j<\ell$. Consequently
coefficient losses are at most the $x$ index, after clearing
the fixed polynomial pole frame. They cost only a polynomial
in the order estimate: all monomials whose $x$ index exceeds
a sufficiently large polynomial already have value above the
required order by $g\gg k/K$. The remaining indices have
polynomial loss. The argument also covers $v(y)=0$ by first
collecting the $x$ coefficients, which are polynomials in
$y$ since at $x=0$ the ordinary ratios are constant and their
Jacobian is a constant unit away from two. If the midpoint
itself has a sheet-dependent bound, its pure $x$-order
conditions are imposed by these polynomial identities.
At noncenter primes all coordinates including $W$ are integral.
The archimedean costs are polynomial by modulus one.
The product formula with the negative arithmetic evaluation
now forces $F(P,W)=0$ for polynomially large $H$.

## 3. The exceptional equation cannot account for the missing sheets

Take the norm of $F$ down to the base, a nonzero polynomial
function of polynomial degree and height, by $W^\ell=R$.
Apply [the small-equation argument](moving-geometry.md#3-recovering-the-marked-boundary-at-polynomial-precision)
to a component $X$ through $P$. It is a nonunit primitive
character fiber and its geometric marks match the arithmetic
ones within any prescribed inverse polynomial precision for
polynomially large $H$.

In particular both singleton vertices occur as **full geometric
vertices**. Indeed near each there is a geometric mark by
matching. If it is on a strict cut then at least two distinct
ordinary marks occur at the same orientation by the nonunit fiber distribution
or [the local theorem](local.md). Their separation, and their
masses, are at least inverse polynomial by the degree bound
on $X$. Taking the matching precision smaller would require
two primes in a singleton neighborhood. Thus the geometric
mark is full. Here and below a matching precision smaller
than any needed inverse polynomial is chosen before imposing
the polynomial threshold on $H$. There is also a geometric
mark near the selected repeated cut, with the same ordinary
sign and gap fraction at least $u/2$.

At one of the two full vertices the product of corner signs
is $-\sigma$ by inspection of both models. At this vertex
$R$ has a pole or zero of order $2m_Q$ on the normalization,
with $m_Q$ the hyperplane multiplicity. We show $m_Q\le17$.
On the full vertex curve the monomial of the geometric
character is nonconstant by the ordinary zeros. This curve
has genus one by Riemann–Hurwitz on the degree-eight ordinary
ratio cover, ramified with index two at the four slot zeros.
The monomial's zeros and poles lie among the sixteen points
over those zeros. Thus by Riemann–Hurwitz for the monomial
itself the total ramification away from zero and infinity is
at most sixteen. Since the full point lies away from the slot
zeros, the intersection multiplicity of the character fiber
and the full vertex is the local multiplicity of this monomial
at the given nonunit value, at most seventeen. It bounds
$m_Q$ even if the fiber is singular there.

It follows that $W^\ell=R$ on $X$ is geometrically integral,
since $\ell>17$ is odd. Its normalization has all $\ell$
distinct sheets above the chosen geometric repeated mark,
where $R$ is a unit with leading value $\alpha$. Compare the
resulting heights on this curve to the lifted grid as in
[the curve height estimate](moving-geometry.md#2-heights-on-a-curve-cut-out-by-a-small-equation).
All bounds there remain polynomial. Indeed the affine curve
is finite over $X$ and integral by the monic equation and
generic integrality. The samples lift with polynomial height.
Include $W,W^{-1}$ in the lists. They do not increase the
maximum pole since $|\operatorname{ord} R|\le 2m_Q$ at every
boundary point and $\ell>2$. Thus the degree with this
embedding is $\ell\deg X$ and the arithmetic height is $H$.

Use the tent of §3 of that estimate around the chosen geometric
repeated mark, with radius small compared to $u$ and the other
geometric separations but large enough to include the matching
arithmetic position. This is possible by taking the initial
matching error much smaller than the inverse polynomial
separation bound. Put
$$
      L'=\max(0,\text{normalized pole order of }
                      Z_a(W-\beta)),\qquad
      J=\max(0,1-\lceil 2/u\rceil(1-L')) .
$$
On the geometric mark $J$ is one on each nondistinguished
sheet and zero on the distinguished one by the ordinary
contact at the cut and simplicity of the power map. At the
arithmetic position $J$ likewise detects the nondistinguished
case by (2), since the drop in actual pole order in the
distinguished case is at least $g$. Take the minimum of the
tent with $J$ if the distinguished sheet is used arithmetically,
and with $\max(0,1-J)$ otherwise. This vanishes arithmetically
and is one on each geometric sheet of the unused set.
There is no other arithmetic place in the marked
support. In both cases the geometric integral is bounded
below by an inverse polynomial. The same maximum-of-lists
conversion as in the curve estimate compares the two integrals
to smaller error, a contradiction. This proves (1).

Finally take $A\ge1$ and $u\ge H^{-1/(3A)}$. For $R=V^d$
and $j_p$ the order of $V^4$ at either Gaussian place over a
group prime, [the order estimate (4)](arithmetic-powers.md#3-exact-orders-and-a-cyclotomic-inequality)
gives $j_p\mid d$ and $d/j_p\ll 1/u$, since the actual gap
times $\log p$ is $\gg uH$ and $\log d=O(\log H)$.
By (1) every prime factor of $d$ is $\gg uH^{1/A}$,
which exceeds this upper bound for large $H$. Thus $j_p=d$,
giving the congruence.
