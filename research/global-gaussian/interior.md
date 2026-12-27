# A quadratic height bound for intermediate Gaussian exponents

**AI-generated working proof, 2026-12-27.** The argument is unrefereed.
The height statement is unconditional with an exceptional polynomial
and a height cutoff, neither computed here. The numerical deductions
from the inequality are exact. They do not require a bound on the
exponents or a relation among the four phases.

[Long's fourfold inequality, (6)][fourfold] has a term for the primes
in each signed orbit above a boundary node. It uses the order of the
exceptional conic after resolving that node. We retain all further
intersections between boundary components. Their combined contribution
is explicit, even when the exponents and the number of primes vary.
For one prime the conic term proportional to $(1-|t|)^2$ increases to
a term proportional to $1-t^2$. The change is largest in relative terms
when a row is close to a full sign vector.

## 1. Statement

Use $H=\log e$ for the center root, and $D=(a,b,a+b,a-b)$ for the
offsets divided by $e^2$. As in [the signed-root calculation][boundary]
put $x_j^2=1+D_j$, $y_j^2=1-D_j$ and
$z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2$. At $p^k\parallel e$ write
$b_{pj}=v_{\pi_p}(z_j)/k$ at one prime over $p$, and
$w_p=k\log p/H$. Three or four of the $b_{pj}$ have magnitude one.
Define the normalized moments
$$
 M_{ij}=\sum_p w_p b_{pi}b_{pj},\qquad
 A=\sum_p w_p\prod_j b_{pj}.
$$

If the row is not full, write $j$ for its interior coordinate, choose
one of the two opposite orientations of the three remaining signs
consistently on that projective edge, and let $t_p=b_{pj}$ in this
orientation. The six ordinary roots, reduced projectively at $p$,
specify a signed node up to Galois action. Let $o$ record that orbit.
It includes the label $j$ and the three projective signs. Over a given
orientation its cardinality $d_o$ is one at a corner and two at an
edge slot. In fact the three nonzero squared values on one side of the
grid have the ratios of the [multiplier table](midpoint.md#1-signs-and-prime-powers).
After scaling, their square roots use $\mathrm i$ and at most
$\sqrt2$. Conjugating $\mathrm i$ reverses orientation, and at an edge
slot conjugating $\sqrt2$ switches one relative sign. The orbit has
$2d_o$ nodes over both orientations. The same description by the
reduced roots holds at our odd split primes.

Put $K(s,t)=1-|s-t|-st$ on $[-1,1]^2$. The following sum includes
**ordered** pairs and the diagonal.
$$
 \mathcal E=
 \sum_{i<j} M_{ij}^2+\frac{A^2}{3}
 +\sum_o\frac{16}{d_o}
      \sum_{p,q\in o} w_p w_q K(t_p,t_q). \tag{1}
$$

**Theorem.** For each $\epsilon>0$ there is a nonzero polynomial
$F\in\mathbf Q[a,b]$ and a number $H_0$ such that every primitive
proper grid with $F(a,b)\ne0$ and $H>H_0$ satisfies
$$
 \boxed{\mathcal E\le1+\epsilon.} \tag{2}
$$
The outer-node and common-step terms in [Long, (6)][fourfold] can
also be retained. No sharp height conjecture is used. At slopes
$0,\pm1$ the new and old central terms agree.

## 2. Intersections at successive blowups

On the resolved projective surface of the nine signed roots let $L$
denote the root hyperplane, $L^2=64$. We recall the ingredients from
[Long, §§3–4][fourfold]. For each nonempty even set $S$ of the four
slots, the divisor $V_S$ puts coefficient $\prod_{j\in S}\sigma_j$
on the strict sign curve $C_\sigma$, and the average of the two incident
coefficients on each intervening conic. These classes are perpendicular
to $L$ and the individual conics. They are mutually orthogonal and
$V_S^2=-64(|S|-1)$. Their heights divided by $H$ give $M_{ij}$ and $A$
up to $O(1/H)$. The conics in orbit $o$ have sum $B_o$ with
$B_o^2=-4d_o$. Its height divided by $H$ is
$\sum_{p\in o} w_p(1-|t_p|)+O(1/H)$.

At the chosen place the two intersecting components for $t_p\ne0$
are the conic and the strict curve at the endpoint of sign
$\operatorname{sgn}(t_p)$. Their respective local orders divided by $k$
are $1-|t_p|,|t_p|$. For $t_p=0$ the lift avoids both crossings of the
conic, and a full row avoids all conics. This follows directly by
blowing up the equation $\lambda_j\lambda'_j=e^2$, where
$\lambda_j=e z_j$ and $\lambda'_j=e/z_j$. The minimum order is
$k(1-|t_p|)$. After removing it the order on the strict curve is the
remaining $k|t_p|$, with the branch fixed by the sign.

Blow up **both crossings of every boundary conic**, then both new
crossings above each previous one, for $N$ generations. At a given
crossing with orders $(X,Y)$ in units of $k$, the new exceptional order
is $m=\min(X,Y)$. The new pair is $(X-m,Y)$ or $(X,Y-m)$ in the
corresponding chart, recording which coordinate was larger. If equal,
the point avoids subsequent crossings. This is ordinary division of one
regular local coordinate by the other. The construction uses only
transverse intersections. Distinct conics remain separately labelled,
and each new crossing orbit has the same size $2d_o$ as its initial
node orbit. The two endpoints are distinguished by orienting the
three other signs. Each automorphism fixing the node fixes its branches,
and the two children are distinguished by their old components.

Use total pullbacks for all earlier classes. Each new orbit of exceptional
curves is orthogonal to them, and has square $-2d_o$, because each
point blowup contributes $-1$. Its height divided by $H$ is at least
the sum of $w_p m_p$ assigned to it, up to $O_N(1/H)$. Indeed the
ideal of the crossing is generated by its two parameters. The local
order is their minimum, and the conjugate places give the same orbit
order with the absolute height normalization. These calculations are
on the odd integral charts with the other roots units. The change to
any fixed choice of metrics costs a bounded amount. The other
effective classes used in [Long, (6)][fourfold] are unaffected.

For clarity, the height argument for a fixed finite set of these classes
uses the following fact. If $D_i$ are orthogonal to $L$ and each
other, $D_i^2=-64c_i<0$, and $h_{D_i}/H=u_i+O(1/H)$, then
$\sum u_i^2/c_i\le1+\eta$ outside a proper equation and bounded
height. For lower estimates on heights of effective classes use
nonnegative $u_i$ and nonnegative coefficients on those classes.
Indeed for rational $q>(\sum c_i v_i^2)^{1/2}$ the divisor
$qL-\sum v_iD_i$ has positive square and positive intersection with
the nef $L$. A large divisible multiple has a section by surface
Riemann–Roch and Serre duality, since the dual divisor intersects
$L$ negatively. Off its support $\sum v_i u_i\le q+O(1/H)$.
The bounded vectors violating the claimed quadratic inequality are
covered by finitely many strict separations of this kind, by compactness
and duality. The exceptional supports project into a proper plane
equation since the map to the offset plane is generically finite.
Taking conjugates gives rational coefficients.

Thus the old orbit term has coefficient $16/d_o$, and each new
exceptional term has coefficient $32/d_o$.

## 3. Summing all generations uniformly

For two primes in an orbit, opposite signs of $t_p,t_q$ give no shared
new crossing. For the same sign put $x=|t_p|$, $x'=|t_q|$. Start with
$(x,1-x)$ and $(x',1-x')$. The sum of products $m m'$ over all
shared crossings is
$$
 J(x,x')=\min\{x(1-x'),x'(1-x)\}. \tag{3}
$$
In general for $(X,Y),(X',Y')$ use $\min(XY',X'Y)$.
When the two larger coordinates differ in position, this is $mm'$
and the paths separate. Otherwise subtraction of $mm'$ gives the
same expression on the new pairs. An equality or zero terminates the
recurrence. This proves (3) at rational slopes.

The discarded tail after $N$ shared crossings is at most $1/(N+1)$.
For one path, the minima are nonincreasing and have sum at most one,
since the sum of the two coordinates decreases by the minimum. The
remaining product $X_NY_N$ is at most the next minimum. Apply
$\min(X_NY_N',X_N'Y_N)\le\sqrt{X_NY_N X_N'Y_N'}$ for two paths.
Paths already separated give zero tail. The total error in (1)
is therefore at most $32/(N+1)$, independently of the primes and
exponents. Choose $N$ before applying the fixed-surface estimate.

Finally
$$
 (1-|s|)(1-|t|)+2\mathbf1_{st>0}J(|s|,|t|)=1-|s-t|-st .
$$
This supplies the coefficient in (1) and proves (2). In particular
the extra term is nonnegative, and is strictly positive on every
individual intermediate prime.

## 4. Consequences for four prime divisors

We may group full primes of a common direction and, for interior rows,
primes of identical oriented slope in the same signed orbit. Write
$w_i$ for the resulting masses, $r_i=|t_i|$ for the interior rows
and $r_i=1$ for full rows. Let $c_i=\pm1$ be the parity of the nearer
endpoint, chosen arbitrarily at a midpoint. Then $A=\sum c_iw_ir_i$.

Split each mass between the two endpoints in proportions
$(1\pm t_i)/2$, obtaining the eight weights $q_\sigma$. Orthogonality
of the eight even characters gives
$8\sum q_\sigma^2=1+\sum M_{ij}^2+A^2$.
Squaring the endpoint masses before combining can only decrease this
sum. Keep just the diagonal in each nonnegative orbit kernel. This gives
the finite inequality
$$
 \mathcal E\ \ge \sum_i\left(8+(16/d_i-4)(1-r_i^2)\right)w_i^2
       -1-\frac23\left(\sum_i c_iw_ir_i\right)^2 . \tag{4}
$$
For full rows one can set $d_i=2$. All conclusions below are necessary
outside a fixed proper equation and bounded height for each tolerance.
They apply in particular to four distinct prime divisors of $e$.

**Two nearer endpoints of each parity.** For four masses with this
choice of signs put
$$
 Z=8\sum_i(w_i-1/4)^2+4\sum_i w_i^2(1-r_i^2).
$$
Then $\mathcal E\ge1+Z/3$. Indeed
$|\sum c_i(w_i-1/4)|\le2(\sum(w_i-1/4)^2)^{1/2}$.
The difference of the two nonnegative two-term sums of
$w_i(1-r_i)$ has magnitude at most
$\sqrt{2\sum w_i^2(1-r_i^2)}$. Cauchy–Schwarz on the sum of these
bounds gives $A^2\le Z$. Use (4). In particular $Z\le3\epsilon$.
The only limiting distribution has all $w_i=1/4$, all $r_i=1$ and
distinct nearest endpoints. A collision of endpoints at the limit
would incur a strictly positive discarded cross term in $8\sum q^2$.
This conclusion needs no estimate for a radical. The exactly full
two-and-two case is excluded at every height by
[Long's matching argument][matching].

**Interior exponents.** In increasing order the four $r_i$ satisfy,
up to an arbitrarily small fixed tolerance,
$$
 r_{(2)}\ge\frac13,\qquad
 r_{(3)}\ge\frac{8\sqrt6-3}{25},\qquad
 r_{(4)}\ge\sqrt{3/5}. \tag{5}
$$
For $m=2,3$ suppose the first $m$ are at most $r$ and have combined
mass $x$. Using $d_i\le2$ and $|A|\le1-x+rx$, (4) gives
$$
 \mathcal E-1\ge
 \frac{12-4r^2}{m}x^2+\frac8{4-m}(1-x)^2
    -2-\frac23(1-x+rx)^2.
$$
The discriminants of these convex quadratics are respectively
$16(r+1)(3r-1)/3$ and $16(25r^2+6r-15)/9$.
Below the indicated thresholds these are negative, giving a uniform
strict gap for any fixed tolerance. For $m=4$ the bound is
$1-5r^2/3$. For example, when two rows satisfy $r_i\le1/4$,
the minimum of the two-row quadratic is $5/114$. The estimates allow
arbitrary other exponents. At the threshold $r=1/3$ the two-row
quadratic is $4(8x-3)^2/27$. Equality requires two edge exceptions
of mass $3/16$ each, two full rows of mass $5/16$ each, the same
nearest parity throughout and no shared endpoint.

The earlier conic term alone gives no such positive lower margin near
a full row. Conversely (1) still allows four equally weighted,
mutually orthogonal full directions, with $\mathcal E=1/3$. These
bounds do not dispose of that case or of the exceptional curves.

[fourfold]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/fourfold.md
[boundary]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/gaussian-section.md
[matching]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/balanced-directions.md

## 5. A rigidity consequence at arbitrary prime support

The extra product terms survive even when there are arbitrarily many
small prime factors. For each of the four central progressions $I$
let
$$
 \Delta_I=\sum_{p\text{ interior at }I} w_p\min(|t_p|,1-|t_p|).
$$
Here a balanced exception contributes zero. The increase from the old
kernel to (1) is at least $\sum_I\Delta_I^2$. Indeed for the same
nonzero sign,
$$
 J(x,x')\ge\min(x,1-x)\min(x',1-x').
$$
There are $n_I=16/d_o$ old orbits for this progression. Summing
squares separately over the two signs in each orbit with coefficient
$2n_I$ gives the assertion by Cauchy–Schwarz.

In particular, suppose the canonical-height Gram matrix of
[Long's eight elliptic marks][marks] has a null vector. These are
the marks of the eight three-term progressions, and this hypothesis
is distinct from a relation among the four Gaussian phases.
For every $\epsilon>0$, outside a fixed proper equation and bounded
height,
$$
                  \sum_I\Delta_I^2\le\epsilon,
 \qquad \sum_I\Delta_I\le 2\sqrt\epsilon . \tag{6}
$$
In fact the additional classes in §2 are orthogonal to the total
pullbacks of the pairing classes on the cover for the marks. Take a
common smooth model. Every new exceptional curve maps to a point on
the original signed resolution. Each mark divisor $f_i^*[O]$ is
numerically a pullback from there by
[the mark calculation][marks], so has zero degree on this curve.
Hence every mark is constant on it, and so is each sum of two marks.
Their polarization classes have degree zero.
Thus the increase is additive to
the Gram matrix bound. In the normalization by $H^2$, the squared
Frobenius distance from the identity of the Gram matrix divided by
$H$ is at least one by the null vector. The orbit variances and
other terms in that bound are nonnegative. This proves (6).

Equivalently, writing $g_j$ for the gcd of the integer roots in slot
$j$, the weighted total of
$\min(v_p(g_j),v_p(e)-v_p(g_j))\log p$ over the four slots is at
most $2\sqrt\epsilon\log e$. Individual diagonal improvements alone
would give a sum of squares over primes and would lose this uniformity.

[marks]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/eight-marks.md
