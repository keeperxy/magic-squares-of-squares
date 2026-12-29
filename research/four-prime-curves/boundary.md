# Exceptional curves for varying Gaussian relations

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Work with the [signed roots and the Gaussian index rows](../global-gaussian/interior.md#1-statement)
of primitive magic squares of nine distinct positive squares.
Write $e^2$ for the center, $Z_j$ for the four Gaussian circle
points and $D=(a,b,a+b,a-b)$ for the offsets divided by $e^2$.
Thus $Z_j^2-Z_j^{-2}=2\mathrm i D_j$. As usual we may replace
$Z_j$ by $\mathrm i/Z_j$ to switch a column without changing
$D_j$. A relation is a nonzero real vector $c$ perpendicular
to every normalized index row. We normalize $\max|c_j|=1$.

**Theorem.** Fix any rational $\epsilon>0$. With at most five
distinct primes in $e$, all the signed points having a relation
at sup distance at least $\epsilon$ from the permutations and
independent sign changes of
$$
                  (1,1,1,1),\qquad (1,1,0,0)                 \tag{1}
$$
lie on an effectively computable finite list of proper curves
or points. The list is independent of the widths and of the
primes. This is a reduction, with no claim here that the curves
have been solved.

More generally, every limit of the weighted prime distributions
away from exceptional curves, with limiting relation $c$, has
a prescribed discrete distribution on the signed boundary.
We give the precise finite-tolerance assertion in §3. It includes
arbitrary numbers of primes. The proof uses the intersection
form of the signed surface studied by [Long][boundary] and
the [successive blowups of its boundary](../global-gaussian/interior.md#2-intersections-at-successive-blowups).

## 1. Functions on the boundary

Start with the sixteen vertices $s\in\{\pm1\}^4$. Join adjacent
vertices by **four** intervals, each of length two. On each interval
three signs stay fixed and the other coordinate $t$ runs from
$-1$ to $1$. Write $r(x)$ for the resulting point of the cube
at any position $x$ on this graph. The intervals distinguish
the four choices of relative signs of the three ordinary
square roots at a node. Use the Galois action described in
[the signed orbit calculation](../global-gaussian/interior.md#1-statement).
Opposite orientations are identified by conjugation. Over a
chosen orientation there are four orbits of size one for a
corner omission, and two of size two for an edge omission.
In the latter case the two ordinary corners distinguish the
orbits. All functions below are Galois invariant on this graph.

For $p^k\parallel e$ place a mass $k\log p/\log e$ at the
position given by its normalized row and its ordinary leading
signs, distributed uniformly over its Galois orbit. At a full
row only the vertex is needed. Denote the probability measure
by $\mu$. Thus one rational prime occupies a **single** orbit.
For a rational piecewise linear function $h$ with rational
breakpoints define the bilinear pairing
$$
 \langle h,g\rangle =
       4\sum_s h(s)g(s)-\sum_I\int_I h'(t)g'(t)\,dt.          \tag{2}
$$
The second sum is over the individual intervals.

This is the intersection pairing for divisors on the refined
boundary. Here are details of the normalization. The root
hyperplane $L$, represented by the vanishing center root,
has square 64. On the resolution it has multiplicity one on
the strict vertex curves and on the conics at the interval
midpoints. It has degree four on a strict curve and zero
on a conic. Each conic meets its two strict curves once.
See [the signed boundary calculation](../global-gaussian/signed-boundary.md#2-positive-square-on-the-unselected-boundary).
Give each component $E$ coefficient $m_E h(x_E)$, where $m_E$
is its multiplicity in the pullback of $L$. At a blowup of
adjacent components of multiplicities $u,v$, the inserted
component has multiplicity $u+v$ and position the weighted
average with weights $u,v$. The old interval of length $1/(uv)$
splits into lengths $1/(u(u+v)),1/(v(u+v))$. These subdivisions
reach any rational breakpoint by the Euclidean algorithm.
Linear interpolation is exactly pullback.

Indeed $L\cdot E$ determines $m_E E^2$ by subtracting the
multiplicities of the neighbors. Expanding the intersection of
the two divisors then gives $4\sum_s h(s)g(s)$ minus
$\sum uv(h(x)-h(y))(g(x)-g(y))$ over adjacent components at
positions $x,y$. This is (2). The constant function 1 gives $L$.

**Section criterion.** Suppose
$\langle h,h\rangle>0$ and $\langle h,1\rangle>0$.
There are a computable proper equation on the affine surface
and a computable constant $C_h$ such that off the equation
$$
                         \int h\,d\mu\ge -C_h/\log e .         \tag{3}
$$
In fact a sufficiently divisible positive multiple $N$ of the
divisor has a section by surface Riemann–Roch. Its Euler
characteristic has positive quadratic term, and the Serre
dual has negative intersection with the nef $L$ for large $N$.
The section is a nonzero rational function $F$ regular on
the affine surface, with poles bounded by this multiple, allowing
negative coefficients. It is a polynomial in the signed roots.
For instance bound the divisor above by an integral multiple
of $L$ and descend the section to the normal complete
intersection as in the signed boundary calculation. All the
data are rational by Galois invariance. One can enumerate
degrees, multiples and rational linear conditions on the orders
in the finite list of boundary charts until a nonzero section
is found. Take $F=0$ for the exceptional equation.

For the local bound, the coordinates of a lift at a boundary
crossing of multiplicities $u,v$ have orders $a',b'\ge0$ with
$ua'+vb'=k$. Thus $x$ has barycentric weights $ua'/k,vb'/k$.
This holds initially by the chart
$(e Z_j)(e/Z_j)=e^2$ of the exceptional pair in homogeneous
coordinates and after each blowup by subtraction of the smaller
order from the larger. If only one component is met, its weight
is one. This is exactly the [local subdivision rule](../global-gaussian/interior.md#2-intersections-at-successive-blowups).
Consequently
$$
                    -v_p(F(P))\le Nk h(x)+O_p(1).
$$
Here valuations are normalized by $v_p(p)=1$. To see explicitly
that the errors are effective and have finite support, take
projective coordinates for the fixed sequence of blowups,
with a finite affine cover on which the boundary components
have local equations. Multiply $F$ by the local equations
raised to the prescribed integral coefficients. The products
are regular. Clear denominators in these identities and the
transition units. On a projective chart with a largest
coordinate normalized to 1 the coordinates are integral.
A cover by principal opens on that chart has defining functions
generating the unit ideal over the number field. A polynomial
identity for 1 bounds the cost of inverting the largest of
their absolute values at each place, with zero cost outside
finitely many primes after clearing denominators. This gives
the stated errors. Equivalently, on the odd charts at infinity
normalize the homogeneous coordinates by an ordinary unit root.
At a node write $\lambda\lambda'=E^2$ with $E$ the homogeneous
center root. Choose the factor $\lambda$ of smaller order.
Then $\lambda,E/\lambda$ have orders $k(1-|t|),k|t|$.
The ordinary branch factors and sums with the chosen nonzero
leading roots are units. Each further division by a parameter
of smaller order preserves integrality. Thus these are the
orders used on the refined charts even at odd primes dividing
constants in the section. Outside
the center primes use integrality of the signed roots after
clearing the polynomial denominators. At infinity their
absolute values are at most $\sqrt2$. The product formula for
$F(P)\ne0$ gives (3).

## 2. A positive measure from the relation

For any normalized real vector $c$ put $P_c(x)=|c\cdot r(x)|$.
Extend (2) to real piecewise linear functions. Integration by
parts gives
$$
     \langle P_c,h\rangle=\int h\,d\nu_c,                     \tag{4}
$$
where $\nu_c$ is the following positive atomic measure.

* Each strict vertex $s$ with $c\cdot s=0$ has mass
  $4\sum_j|c_j|$.
* Each individual interval in slot $o$ with opposite **strict**
  signs of $c\cdot r$ at its ends has mass $2|c_o|$ at its
  unique interior zero.
* There is no other mass, including in the interior of an
  interval where $c\cdot r$ vanishes identically.

Indeed the contribution at a vertex is $4P_c(s)$ plus the sum of
the outgoing derivatives. At a nonzero vertex those derivatives
sum to $-4P_c(s)$. At a zero vertex there are four copies of
each absolute slope. The interior contributions are jumps of
the derivative. In particular
$$
 \langle P_c,P_c\rangle=0,\qquad
 B_c:=\nu_c(1)=4\sum_s|c\cdot s|>0 .                         \tag{5}
$$
Write $\bar\nu_c=\nu_c/B_c$. This distribution is continuous
in $c$ for integration against a fixed piecewise linear test
function, directly by (2). All such integrals against rational
piecewise linear tests are computable piecewise rational functions
of $c$. For the derivative term one can just evaluate $P_c$ at
the breakpoints of the test.

## 3. Uniform control of the prime distribution

**Claim.** Given a rational piecewise linear invariant test $g$
and rational $\delta>0$, there is an effectively computable
proper exceptional equation such that
$$
        \left|\int g\,d\mu-\int g\,d\bar\nu_c\right|<\delta     \tag{6}
$$
for every point off the equation and every one of its normalized
relations $c$. No assumption on the number of primes is needed.

At a fixed real $c$, put $b=\int g\,d\bar\nu_c$. For both signs
the functions
$$
             P_c+\tau\big(\pm(g-b)+\delta/4\big)
$$
have strictly positive square and positive pairing with 1 for
all sufficiently small $\tau>0$. Indeed the first derivative
of the square at zero is $\delta B_c/2$ by (4). Use rational
$\tau$ and approximate each function by a rational piecewise
linear invariant $h_\pm$, preserving strict positivity and
with uniform error below $\tau\delta/8$. This is possible
by taking nearby rational $c$ and $b$, since $P_c$ varies
continuously also for the integral of the squared derivative.
On an interval this follows by bounded convergence, even for
an identically zero limit where the slopes tend to zero.

For every normalized $c'$ sufficiently close to $c$ these same
functions satisfy
$$
       h_\pm\le P_{c'}+\tau\big(\pm(g-b')+\delta/2\big),
       \qquad b'=\int g\,d\bar\nu_{c'} .
$$
Choose a neighborhood giving strict inequalities. For a point
with relation $c'$, $\int P_{c'}\,d\mu=0$ exactly. The two
applications of (3) now give (6) off their equations once
$\log e>2\max C_{h_\pm}/(\tau\delta)$. Bounded $e$ leaves
only a finite, computable set of primitive grids. Compactness
of the normalized vectors gives finitely many such neighborhoods.
There is an effective version without any specified modulus of
compactness. Enumerate pairs of rational tests and rational
$\tau>0$ with the two strict positivity conditions. Check whether
the displayed strict inequalities for the pairs so far cover
the normalized vectors. These are real semialgebraic conditions,
including the universal quantifier over the finite intervals.
The preceding argument proves termination. One can also take
the product of all the exceptional equations since the affine
surface is integral.

## 4. Counting the necessary cuts

The supports of $\nu_c$ in cube coordinates are exactly the
vertices of the three-dimensional polytope
$$
                       [-1,1]^4\cap c^\perp .
$$
Indeed at least three independent cube constraints are needed.
Three fixed signs give a vertex precisely when the remaining
coefficient is nonzero, or the remaining sign is also extreme.
An interior cut thus supplies a vertex of valency three, and
has at least two signed orbits up to reversal. A full vertex
pair supplies one orbit.

If there are only three opposite vertex pairs, the polytope
is a linear image of an octahedron. Every vertex then has
valency four, so all are full. Also, three distinct full
directions force $c$ to be of type (1). To see this, orient
the three sign rows to agree in one column. They are independent
since three distinct vertices in that face cannot be collinear.
Up to column signs the four possible columns of length three
are the four projective sign triples. A repetition forces the
unique relation to have two nonzero weights of equal magnitude.
With no repetition the four columns give the Hadamard matrix
with one row removed up to switches, and the missing row gives
the constant absolute weights.

Thus away from (1) there are at least four opposite vertex
pairs and at most two are full. In particular **at least six
Galois orbits** carry positive mass. For each such $c$ choose
six nonnegative rational piecewise linear invariant tests with
disjoint supports around six of these orbits, each having
integral greater than $2\delta$ against $\bar\nu_c$ for some
rational $\delta>0$. The six strict inequalities persist on
a neighborhood. The closed set at distance at least $\epsilon$
from (1) has a finite subcover, again found by rational enumeration
and real quantifier elimination. Apply (6) to these finitely
many tests. Off the resulting equations **six distinct rational
primes** are needed. This proves the theorem.

The proof also gives information in the two excluded neighborhoods.
At $(1,1,1,1)$ the three projective full vertices have mass
$1/3$ each. At $(1,1,0,0)$ the four have mass $1/4$ each.
Disjoint neighborhoods of these vertices therefore carry these
fractions to any fixed tolerance for sufficiently close relations,
outside a computable exceptional set. This estimate by itself
does not distinguish directions converging to the same vertex.

[boundary]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/gaussian-section.md
