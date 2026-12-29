# A quantitative alternative for each repeated width

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [moving models](six.md#2-statement-for-moving-weights),
the [power saving for singletons](moving-geometry.md) and the
[small character interpolation](arithmetic-widths.md). All
grids are proper and primitive of Gaussian rank three with six
distinct center primes. Write $H=\log e$.

**Theorem.** There are effective absolute constants $C,A$ such
that either repeated width $b$ satisfies, above a fixed effective
bound,
$$
                        \log H\le C b^A .                    \tag{1}
$$
There is a stronger alternative. Pin that repeated row by taking
the model parameter $\tau=(1-r_o)/2$ from its actual omitted
entry $r_o$, and let $h$ be the resulting primitive nonnegative
model normal, in the slot order and switches of the model.
Write $G_y=2h_{\rm abs}(Z^h(P))$. Then
$$
          H\le C b^A\qquad\text{or}\qquad G_y\le C b^A .   \tag{2}
$$
Thus the small-width alternative forces a small *absolute* height
of a specified nonunit Gaussian rational. In particular a prime
in any group not annihilated by $h$ has $\log p\le C b^A$
in the second alternative. We do not obtain a power of $H$
as lower bound for both repeated widths.

The issue in making the fixed-rational interpolation quantitative
is the splitting cover of the moving points on the full sign
curves. We track **one point at each end** instead. This loses
a factor of order $b$ in the saving. A sorting argument pairs
the pole levels across different points over the two ends. All
degrees of the auxiliary covers and fields used for arithmetic
can then be kept polynomial.

## 1. Pinning one repeated row

Label the pinned row $q_1$, interchanging the descriptions if
necessary. Let $n$ be the denominator of $\tau$ in lowest terms,
so $b\le n\le 2b$ and $\max h_j=n$. Use the model multiplicities
$m_s=2\sum h_j$, $m_q=4n$, $M=\sum_i m_i$ for the four groups,
as in [the width proof](arithmetic-widths.md#1-the-small-character).
All $m_i\asymp n$. Throughout the proof a polynomial bound means
$C_0 n^{C_1}$ with effective absolute constants, allowed to
increase finitely many times. A condition requiring $H$ to exceed
such a bound is legitimate for (2).

Let $c'$ be the actual normal scaled to have the same entry as
$h$ in slot four of the paired model (pin the omission in slot
three), or in slot one of the three-weight model. Denote the
actual oriented rows by $r_i$, their group shares by $w_i$ and put
$$
       y=Z^h(P),\qquad a_i=|h\cdot r_i|,\qquad
       G_y=H\sum_i w_i a_i .
$$
Here $a_{q_1}=0$. The pinned row together with the two model
singleton signs determines $h$ up to scale, with a minor of
absolute value four after deleting the specified scaling column.
The [singleton bound](moving-geometry.md#5-conclusion) therefore
gives
$$
    \|h-c'\|\ll n H^{-\eta},\qquad
    \max_i a_i\ll\max_s a_s\ll n H^{-\eta}.                 \tag{3}
$$
For the middle bound use the same minor with the two **actual**
singletons on $h-c'$ and $r_{q_1}\cdot(h-c')=0$. The maximum
is positive, since otherwise the actual normal is exact model,
already effectively bounded. Thus $y$ is a nonunit.

We also have
$$
                       w_i=m_i/M+O(n H^{-\eta}).              \tag{4}
$$
Indeed the two omitted entries are within $O(H^{-\eta})$ of
each other. At the pinned model the four projective groups have
separation $\gg 1/n$, even near coalescence. This also separates
the two marks of a repeated group in the signed graph. Use
piecewise linear tests equal to one on a small ball and zero
outside a ball of twice the radius, of radii a small constant
times $1/n$, with bounded number of pieces and slopes $O(n)$.
Include the conjugate assignments. Compare first to the actual
normal by (1) of the power saving proof, then to $h$ by its
pairing estimate (5) with slopes $O(n)$ and (3). At $h$ the
group masses are exactly $m_i/M$ by
[the boundary count](six.md#3-away-from-the-ends).
This proves (4), also with half the predicted mass for each
individual repeated prime.

For use after (2) we record
$$
                         G_y\gg\log H                          \tag{5}
$$
when $H$ exceeds a sufficiently large polynomial in $n$. If
$a_{q_2}>0$, the two distinct primes in that group give two
positive powers $p^{|v_{\pi_p}(y)|}$ whose logarithms differ
by $O(nH^{-\eta}G_y)$, by the individual shares just proved.
If $a_{q_2}=0$, both omitted entries are exactly equal. Hence
$c'_3=c'_4$ in the paired model or $c'_4=0$ in the three-weight
model. The two full model singleton signs have equal absolute
evaluation $D$ on $c'$, with $D>0$ since otherwise the actual
normal would be exact model. Both actual singletons must omit
slots of positive $c'$ weight. These have positive $h$ weight
too, by (3) and the displayed equalities. Thus
$a_s=D h_o/c'_o=D(1+O(nH^{-\eta}))$ at each singleton,
by exact orthogonality at its actual row. Use these two primes
and (4) instead. In both cases the logarithms of two distinct
positive integer powers of different primes are at most $G_y$
and differ by at least $\exp(-G_y)$. This proves (5).

## 2. A small cover of the parameter line

We prove (2) by excluding $H$ and $G_y$ simultaneously above
sufficiently large polynomial bounds. Take $L$ the product of
the positive $h_j$, let $z^L=y$ and set
$$
      G=G_y/L,\qquad \lambda_i=a_i/L,\qquad
      \Lambda=G/H=\sum_i w_i\lambda_i .
$$
The value $z$ has polynomial degree, height $G/2$ and all
conjugates of modulus one. We can make $G$ larger than any
needed polynomial and $\Lambda$ smaller than any needed inverse
polynomial by the two assumptions and (3).

Use $Z$ as a scalar parameter with character value $Y=Z^L$,
as in [the arithmetic charts](arithmetic-widths.md#3-specialization-and-arithmetic-charts).
Choose a singleton $s_*$ with largest $\lambda_s$, hence
$\lambda_{s_*}\gg\Lambda$ by (3). For each positive rate orient
the group to have $h\cdot r_i<0$ at the zero of $Z$ and use the
opposite orientation at infinity. Take the two full sign curves
of $s_*$ in these orientations, with the functions
$$
                Y=\prod_{j\ne l} X_j^{s_j h_j},\qquad
                X_j^2=s_js_l D_j/D_l
$$
in leading offset ratios, $l$ an active reference. Each is a
connected cover of degree $m_{s_*}$ of the $Y$-line by
[the full-vertex count](arithmetic-widths.md#2-a-connected-generic-fiber-and-its-points).
After base change $Y=Z^L$ each remains connected over algebraically
closed constants. Indeed the zeros and poles of the monomial
have orders $h_j$ in absolute value, with gcd one, so adjoining
its $L$th root has degree $L$ by taking norms as in
[the nonunit degree calculation](moving-geometry.md#1-the-degree-of-a-nonunit-fiber).

Use the normalization of any geometric component $\mathcal T$
of the fiber product of the two covers over $Z$. Its degree
$D_0$ over $Z$ is at most $m_{s_*}^2$, and both projections are
surjective. Over zero and infinity it is unramified with simple
expansions by the indicated base change. Each point over zero
therefore tracks one of the $m_{s_*}$ choices on the first
cover, uniformly with multiplicities, and similarly over
infinity on the second. At the grid take any lift $P_*$ of $z$
to $\mathcal T$. Its two tracked points are now **fixed points
on the boundary of the actual character fiber** $Y=y$, in
the two full orientations. All jets will be frozen on that
actual fiber.

At each end call a point of $\mathcal T$ good for the count if
its tracked choice is excluded by the singleton prime. In detail
at $Z=0$ put $v_0=Z$, at infinity $v_0=1/Z$, and use
$\varepsilon=1,-1$ respectively. The choices over this end on
the indicated full sign cover are given by an omitted slot
$o$ with $\varepsilon s_o=1$ and $h_o>0$, two independent
ordinary signs and $h_o$ choices of the leading unit of
$X_o/v_0^{L/h_o}$ in a frame with $l\ne o$. This follows by the
full-vertex formula, or by solving the monomial and the ordinary
squares at the slot zero. The actual singleton uses one slot and
one specified ordinary sign of a ratio in $\mu_4$. The other
sign is unrestricted. Thus at most $2h_o\le m_{s_*}/2$ choices
are possible. Each end has at least $D_0/2$ good points.
At a good point omit just the **one** tracked frozen point in
that orientation from the jet conditions. At all other places
in the construction keep the whole list for each positive
rate. This requires no ordering of the other points on a
splitting cover.

## 3. Quantitative data for the parameter cover

We detail the size bounds for this smaller cover. Write $P(n)$
for polynomial bounds, which may change between occurrences.
A finite list of exceptional algebraic values of polynomial
height for $Z$ or $Y$ may be discarded, since $G$ can be taken
larger than the polynomial. All bounds below can be obtained
using just the monomial and the ordinary square equations.

Use the three ratios $X_j$ on each factor in a frame with
active reference slot. These have poles only at slot zeros of
the reference, hence only over zero and infinity. Their pole
orders on $\mathcal T$ are polynomial by the map degrees.
The expansions in $v_0$ have logarithmic conjugate sizes and
common denominator costs through index $k$ at most
$P(n)(k+1)$, allowing a polynomial initial pole. To see this,
use the slot vanishing at the end as $o$ and a different
reference. Substitute $X_o=v_0^{L/h_o}V$. The ordinary squares
and the monomial in $V$ and the ordinary units have invertible
constant Jacobian. Negative powers can be cleared by units.
All leading constants lie in the field generated by roots of
unity of order dividing $8L$ and $2^{1/(2L)}$, of polynomial
degree. Indeed the ordinary square roots are fourth roots of
unity times powers of $\sqrt2$, and the remaining unit is an
$h_o$th root of a monomial in them. The equations have polynomial
degrees, logarithmic sizes and inverse Jacobian costs. The
implicit recursion has at most $O(k)$ factors per term at
order $k$ after removing its linear part, by counting nodes
of positive parameter order and nodes with multiple children.
The number of terms is at most $\exp(P(n)(k+1))$ by the same
ordered-tree expansion. Inversion of a unit and a change of
reference after removing monomial factors satisfy these same
bounds. In particular at a finite place the loss per index
plus one can be taken to be the order of one rational integer
of logarithm $P(n)$, by clearing the finite list of constants
in this recursion. This last assertion also holds for the
two-variable expansions below.

For a concrete integral basis in the sense of a field basis
of integral functions, multiply a small integer linear
combination of the six ratios by a sufficiently large polynomially
bounded power of $Z$ to remove all finite poles. Choose the
combination separating the generic sheets even of the whole
fiber product, possible by avoiding polynomially many linear
equations, for instance on a moment curve of fixed dimension.
Denote this function by $E$ and scale further by an integer
of logarithm $P(n)$ for arithmetic integrality. Indeed its
monic polynomial given by the product over the generic sheets
has polynomial coefficients in $Z$ of polynomial degree and
logarithmic size, over $\mathbf Q(i)$. For the size assertion
expand the symmetric expressions at infinity through polynomial
order using the preceding bounds. This also bounds the integer
needed for scaling. The first $D_0$ powers $E_\nu$ starting
at one give a field basis on $\mathcal T$, with poles bounded
by $C_0$ times the infinity fiber, $C_0=P(n)$. Their scaled
inverse-chart functions $Z^{-C_0}E_\nu$ are integral over the
inverse polynomial ring over Gaussian integers by the same
monic equation after increasing $C_0$. The genus is polynomial,
by the plane equation for $E,Z$. The discriminant of the whole
separable monic polynomial is a nonzero polynomial of polynomial
degree and logarithmic size. Its zeros include all possible
finite branch values, and we take $z$ away from them.

There is a nonzero integer polynomial $\Pi$ of polynomial
degree and logarithmic size so that, with
$\partial_i f=[v^i]f(Z(1+v))$, the functions
$\Pi^i\partial_i(Z^j E_\nu)$ are integral over the finite
chart and have pole bound $j+C_0+C_1 i$ at infinity
in units of that fiber, $C_1=P(n)$. At $Z=z$ their archimedean
logarithmic sizes from above are $O(P(n)(1+i+j))$.
For details use the monic polynomial and its derivative in
$E$. The reciprocal derivative is a polynomial in $E,Z$
divided by the discriminant by the resultant identity.
After the linear term is removed the implicit recursion
through positive index $i$ has at most $2i$ inverse-derivative
factors per term. Clear with a fixed power of the discriminant
times its conjugate, and use the preceding tree count and
the integral bounds on $E$. The powers of $Z$ use ordinary
binomial coefficients. This gives the assertions including
$\Pi(z)\ne0$. The pole bound holds on all conjugate sheets.
Multiplying the cleared derivative by $Z^{-(j+C_0+C_1 i)}$
therefore gives integrality over the inverse chart as well.
Indeed after this scaling the monic polynomial formed from all
conjugates has coefficients in the inverse polynomial ring,
with integral arithmetic coefficients from the finite chart.

## 4. Frozen jets with polynomial costs

Use the actual nonunit curve $X$ of $Y=y$, which is integral
by [the degree proof](moving-geometry.md#1-the-degree-of-a-nonunit-fiber).
Its root hyperplane $D$ has degree $d=2M$ by the boundary
calculation there, or by the counts below. The full points
are simple for $G$ large. In fact the leading monomial maps on
the four full sign curves have all branch values of polynomial
height, as seen by the construction of §3 on each full sign
curve separately. Values from zero-weight slot zeros also have
polynomial height. At a strict cut of reduced denominator
$b_i$ there are $m_i/b_i$ points of multiplicity $b_i$ per
orientation. At a full point take $b_i=1$. These are exactly
[the chart counts](arithmetic-widths.md#2-a-connected-generic-fiber-and-its-points):
the same argument applies at our $y$ since the leading unit
power equations at strict cuts are simple. They exhaust the
degree, by §1 of the power saving proof and the support of the
model measure.

Take $B$ polynomially large in $n$, as specified below. Use
as column $\Phi$ **all monomials** through degree $B$ in the
eight affine coordinates, of length $N=P(n)$, including $1$.
At each boundary point the jets are the coefficients in the
ordinary frame $T^{Bb_i}\Phi$ with $T$ the uniformizer of
[the charts](arithmetic-widths.md#2-a-connected-generic-fiber-and-its-points).
Frame and parameter changes preserve the spans of initial
segments. We recall how to get independence despite using
polynomials on a possibly singular model.

Project the image curve birationally to a plane using two
generic affine linear combinations $U,V$, each with pole
divisor $D$. Such a projection is available by taking $U$
first and separating a general fiber with $V$. Let $p(U,W)$
be the monic degree $d$ equation of $V$ over $U$, of total
degree $d$, and $\Delta=p_W(U,V)$. Every
$f\in\mathcal L((B-d)D)$ has $\Delta f$ represented by
a polynomial in $U,V$ of total degree at most $B$. Indeed
take the trace over $U$ of
$$
                    f\,p(U,W)/(W-V)
$$
coefficientwise in $W$, then set $W=V$. This gives
$\Delta f$ by separation of the generic roots. The coefficients
are polynomial by integrality at finite $U$, and that of $W^j$
has degree at most $B-d+d-1-j$ by its bound at infinity.

At a point $Q$ remove the prefix of jet indices below
$j_0(Q)=d b_i+\operatorname{ord}_Q\Delta$ by projecting the
dual column space modulo their combined span over all points.
These indices are nonnegative and $O(d^2)$ by the degree of the
pole divisor of $\Delta$. After projection, initial jet lists
at distinct points with combined original length
$\le (B-d)d-2g_X$ are independent after deleting their removed
prefixes. Indeed the polynomials $\Delta f$ annihilate all
prefixes and the remaining conditions on $f$ are independent
by Riemann–Roch, up to invertible triangular transformations.
Here $g_X\le(d+1)^2$. The actual evaluation column survives
projection by its entry for $1$ once $B$ exceeds all $j_0(Q)$.

For the arithmetic use the scaling of
[the specialization proof](arithmetic-widths.md#3-specialization-and-arithmetic-charts).
At either end write $v_0=Z$ or $1/Z$, respectively, with
$\varepsilon=1,-1$. At an oriented strict cut with omitted
entry $m/b_i$ use the chart
$$
   u=Z_l^{-s_l}=T^{b_i},\quad X_j=u Z_j^{s_j},\quad
   X_o=T^{b_i-s_o m} v_0^{\varepsilon L/(s_o h_o)} V_0 ,
$$
taking $s_o=1$. At a full vertex use $m=s_o$, choosing
$\varepsilon s_o=1$ for the vanishing slot. Set
$T=v_0^{C_2}T'$ for a polynomially large integer $C_2$.
The character equation for $V_0$ is a unit equation and in
the two ordinary squares the terms $X_o^2,u^4/X_o^2$ vanish
at the origin in $T',v_0$ by this choice. The leading Jacobian
is invertible with polynomial costs exactly as in §3.
For straightforward use of the frozen columns choose a
**single reference $l$ for each full vertex** away from the
actual omitted slot when that group has positive rate. At
other vanishing slots change back to this reference. The
following equivalent convention avoids changes of $T'$ in the
conditions: at a given pole level impose the whole initial
segment of jets at each retained point with the same order
condition on the coefficient of that level. Its span is unchanged
by any invertible triangular frame change **after freezing**.
Thus at the actual prime one can always use the local reference.
At strict cuts the different choices of $T$ over $u$ only
rescale the jets.

The series for $v_0^{C_3}(T')^{Bb_i}\Phi$ are regular for
polynomial $C_3$, since the monomials have pole order at most
$Bb_i$ and the substitutions have polynomial exponents. The
two-variable recursion gives the coefficient and common
denominator bounds of §3 with total index. At a place with
$\lambda_i>0$ put $m_v=|v(z)|=k\lambda_i$. Then
$$
             v(T')=m_v l_i,\qquad l_i=1/(b_i\lambda_i)-C_2 .
                                                               \tag{6}
$$
All $l_i$ are larger than one by (3). At good arithmetic
places the expansions converge and identify the actual point
and the tracked points for every $m_v>0$. At bad places it
suffices to require $m_v$ larger than the order of an integer
of logarithm $P(n)$ as in §3. To justify exhaustion, the
ordinary squares put the ordinary units within order at least
$m_v-O_v(1)$ of their leading choices, by factoring the two
linear factors. The last equation for the leading power of
$V_0$ then puts it near one of its roots by factoring the
power difference. The numbers of factors, inverse Jacobian
costs and separation costs of these roots are polynomial,
with finite-place losses bounded by orders of integers of
polynomial logarithm. Increasing that integer by a polynomial
power gives uniqueness by the simple implicit equations.
The unramified end expansions for the tracking cover exhaust
its degree, so the actual lift determines one of its end
points. In particular an incompatible tracked point cannot
supply the singleton expansion.

At the fixed $z$ every jet needed through polynomial index has
height $\le P(n)(1+G)$, and each separately belongs to a
field of polynomial degree over $\mathbf Q(i,z)$. Indeed the
leading ratios on a full vertex are solutions of the finite
monomial map of polynomial degree, with height bounds from §3
and the monic equations. The same holds for the strict leading
powers directly. Recursing in $T$ at the fixed $z$ uses the
same tree estimate, with the inverse linear part now of height
$P(n)(1+G)$ by taking minors. Polynomially many jets therefore
have a common rational integer denominator of logarithm at most
$P(n)(1+G)$ and the same bound on all conjugate logarithmic
sizes from above. We will not need their joint field to have
polynomial degree.

## 5. Sorting the pole levels

Put $\theta=c_0/n$ with a sufficiently small positive absolute
rational $c_0$, in particular $\theta<1/1000$. Define
$$
      S_0=\sum_{\lambda_i>0}\frac{m_i}{b_i l_i}.
$$
By (3), (4) and (6), and $\lambda_{s_*}\gg\Lambda$, we may
assume
$$
         S_0\le (1+\theta/100)M\Lambda,\qquad
         1/l_{s_*}\ge 40\theta M\Lambda .                    \tag{7}
$$
This takes $H$ greater than a polynomial in $n$. Choose
$B$ polynomially large so that $\theta B d$ dominates
$1000(d+1)^2$ and all prefix requirements of §4. Put
$$
       Q=\lfloor (1+\theta)2B/\Lambda\rfloor,\qquad
       A=\lceil(1+0.9\theta)Q\rceil,\qquad
       r=\lfloor\gamma Q\rfloor
$$
for a sufficiently small inverse polynomial $\gamma>0$.
We may take $Q$ greater than any required polynomial.

Use vectors of $N$ functions on $\mathcal T$ with poles bounded
by $A$ times the infinity fiber. At each point over either end
in its regular frame impose vanishing to order
$\max(0,\lceil Q-jl_i\rceil)$ on the contraction with each
retained frozen jet of index $j$ in group $i$. Use the lists
of §2, omitting only the tracked point at good points of the
parameter cover, and skipping zero rates. The indices needed are
polynomial since $Q/l_i=O(B b_i)$ by the positive lower bound
on every group share.

We claim that the first $r$ ordinary scalar Taylor coefficients
at $P_*$ of the contraction with the **constant** evaluation
column $\Phi(P)$ range over the full space. Otherwise take
the [dual differential](../hadamard-intermediate/interpolation.md#3-the-dual-differential)
with principal part at $P_*$ nonzero in that column direction.
Project it as in §4. Its principal part there survives. At an
end point and pole level $k=1,\ldots,Q$ its allowed coefficient
space is the projected span of the initial segments of lengths
$\lceil(Q-k+1)/l_i\rceil$ at the retained points. To such a
level assign the score
$$
           x=\frac{Q-k+1}{Q}\ \times
           \begin{cases}
              1-20\theta & \text{at a good point},\\
              1          & \text{otherwise}.
           \end{cases}
$$
The total original length is at most
$$
                  (1+\theta/100) Q M\Lambda\, x + d          \tag{8}
$$
by (7), paying one rounding per boundary point. Lists in
opposite fibers of the parameter cover use disjoint points
of the actual curve since their orientations are opposite.

There are $D_0 Q$ levels, counting all points, on each side.
Discard the largest $\lceil0.8\theta D_0 Q\rceil$ scores on
each side and pair the others in reverse sorted order. Each
pair has score sum at most $1-1.5\theta$ for sufficiently large
$Q$. Indeed, before discarding, the increasing score at fractional
rank $t=j/(D_0 Q)$ is at most
$$
              f(t)+O(1/Q),\qquad
              f(t)=\max\{t/(1+5\theta),\ 2t-1\}.
$$
At least half the levels have the good multiplier. Thus below
$1-20\theta$ the fraction through $x$ is at least
$x(1+5\theta)-1/Q$, and above it at least $(1+x)/2-1/Q$.
These give the bound by inversion. The two retained fractional
ranks sum to at most $1-0.8\theta+1/(D_0Q)$. By convexity
and monotonicity of $f$ the maximum sum is bounded by the value
at this last upper bound plus $f(0)=0$, giving the assertion.

By (8) the combined length for each pair is at most
$$
         (1+\theta/100)(1+\theta)(1-1.5\theta) B d+2d
                          \le (B-d)d-2g_X .
$$
Thus the two projected spans are disjoint by §4. For the
minimal constant span of the projected differential, of
dimension $w$, the two intersection dimensions sum to at
most $w$. Charge $w$ for each discarded level individually.
The [Wronskian inequality](../hadamard-intermediate/interpolation.md#4-counting-orders-with-a-wronskian)
divided by $D_0 w$ now gives
$$
                  A\le(1+0.8\theta)Q+r+P(n).
$$
All fixed costs are polynomial by the genus bound and
$w\le N$. This is impossible for $\gamma<\theta/100$ and
large $Q$. This proves the claimed rank. In particular there
is no requirement of a saving at every end point.

## 6. Arithmetic of the interpolation

Restrict each component to $Z^j E_\nu$ for $0\le j\le A-C_0$,
with the notation of §3. Riemann–Roch bounds the dimension lost
by $P(n)$ altogether, since the functions are independent by
the field basis and the full scalar dimension is at most
$A D_0+1$. The rank is still at least $r/2$. We describe
the small-vector step explicitly to check the dependence on
$n$.

Use a coefficient field $K_0$ containing $i,z$, the leading
constant field of §3 and the two tracked points at $P_*$.
It has polynomial degree. The components of the parameter
fiber product and the labels of its points at the ends can
be taken over the leading constant field. Indeed all local
branches over zero are rational there, and each component
contains such a smooth point on the normalization, so is
fixed by the absolute Galois group of that field. At every
end point the coefficient equations in the monomial basis
use expansions through $O(Q)$ of that basis and frozen jets
from §4. They have logarithmic sizes and common denominator
cost at most
$$
                          P(n)(Q+G).                           \tag{9}
$$
They descend to $K_0$ with this same bound, enlarging the
polynomial. Here are details. In each initial segment one can
use the original $T$ frame and reference, with a choice of
$T$ at strict cuts. Include all root choices over $u$, as
this merely repeats the same subspaces. Include all the
untracked points except for the one specified deletion when
applicable. The resulting collection of conditions is stable
under conjugation over $K_0$. For a row defined over an individual
extension, include the traces of its multiples by a field basis
over $K_0$. These conditions are equivalent over the complex
numbers to the conditions on all conjugate rows by separability.
The individual extensions have polynomial degree and a basis
of polynomially many products of the leading ratios and powers
used in §4, with exponents bounded by the degree. They have
logarithmic sizes and denominator costs $P(n)(1+G)$, using
the same generators for all jet indices of a given point.
Thus this descent costs only (9), including for a common
denominator. In particular it uses no basis for the simultaneous
splitting field of the frozen points.

There are at most $P(n)Q$ unknowns. Expand each in an integral
rational vector-space basis of $K_0$ of logarithmic sizes
$P(n)(1+G)$, obtained by clearing denominators of products
of the polynomial-degree generators just described. Taking
traces against this basis and clearing the common denominators
gives rational integer equations of logarithmic size at most
(9) in at most $P(n)Q$ unknowns. After complex extension their
kernel maps onto the chosen kernel in the original coordinates:
the restriction of scalars splits into the kernels in all
embeddings. Thus the vanishing of the first $r$ scalar jets
at $P_*$ still has codimension at least $r/2$ inside that
kernel.

It follows that there are algebraic integer coefficients of
logarithmic sizes at most (9) in the original variables giving
a constrained vector $F$ for which
$$
          I=\Pi(z)^j\Phi(P)^{\mathsf T}
                    (\partial_j F)(P_*)\ne0,\qquad j<r .      \tag{10}
$$
For clarity, with $m$ integer unknowns, equation rank $u$ and
entry bound $D_1$, take integer vectors in $[0,T]^m$ and
group by their images under $u$ independent rows. There are
at most $(2m D_1 T+1)^u$ images. If every within-group
difference lay in the forbidden subspace, a group would have
at most $(T+1)^{m-u-r/2}$ elements by projection onto independent
coordinates. Taking $\log T$ a sufficiently large multiple of
$(1+m/r)\log(2mD_1+2)$ contradicts this. Here $m/r$ is
polynomial, proving the bound. The divided derivatives give
the scalar coefficients up to nonzero powers of $z$, with
$z$ away from branch and clearing values as above.

The archimedean logarithmic sizes of (10) from above are
$\le P(n)(Q+G)$ by §3. At a place of positive rate the
regular-frame coefficients of the vector after divided
differentiation still satisfy the frozen conditions. This
is because the derivative multiplies the Laurent coefficient
of exponent $a$ by the integer $\binom a j$, including at
infinity before changing frames. In (6) the term of $T'$ index
$m$ in the scaled column therefore gains at least
$$
                m_v\big(\max(0,\lceil Q-ml_i\rceil)+ml_i\big)
                             \ge Qm_v .
$$
This holds in the compatible actual chart since its frozen
jets are among those retained. At good arithmetic places it
holds without loss. At bad places write $c_v$ for the order
of a common rational integer of logarithm $P(n)$ dominating
all end-series losses per index plus one, increasing it as
needed for the separation costs in §4. For $m_v>2c_v+2$
the same estimate loses at most $O(c_v(Q+1))$: in the regular
frame the parameter coefficients of index $a$ lose at most
$c_v(a+Q+1)$ by §3, and a frozen jet of index $m$ loses at most
$c_v(m+1)$ by convergence of the two-variable series in §4.
The slopes $m_v$ and $l_i m_v$ absorb the losses beyond the
required starting indices, which are at most $Q+1$. For the
smaller $m_v$ at bad places forgo the entire gain using
integrality of the cleared derivatives on both charts and
the trivial monomial cost $Bk$. This costs $O((c_v+1)Q)$
besides the same frame and derivative costs. Summed with
absolute place weights these extra losses cost $P(n)(Q+1)$
since the bad primes divide the common integer. At places
of zero rate and outside the center the integral estimates
alone suffice.

Undoing the frame $(T')^{Bb_i}$ costs at most $Bk$ by (6),
and $v_0^{C_3}$ costs $C_3 m_v$. The infinity frame and
derivative clearing cost $(A+j\deg\Pi)m_v$ over the two
ends together. Consequently the product formula as in
[the width proof](arithmetic-widths.md#5-the-product-formula)
gives
$$
              (2Q-A-r\deg\Pi)G-2BH\le P(n)(Q+G).             \tag{11}
$$
Choose $\gamma$ also so $\gamma\deg\Pi<\theta/100$.
Then $2Q-A-r\deg\Pi$ exceeds $2B/\Lambda$ by at least
$0.05\theta Q$ for sufficiently large $Q$. This contradicts
(11) once $Q,G$ exceed polynomial bounds. All choices preceding
this last increase are polynomial or inverse polynomial in $n$.
By (3), $Q$ exceeds the required bound when $H$ is polynomially
large, and $G=G_y/L$ does so when $G_y$ is polynomially large.
This proves (2). Combining it with (5) and $n\le2b$ proves (1).
