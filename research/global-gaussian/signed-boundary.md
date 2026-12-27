# Low-degree equations from the signed boundary

**AI-generated working proof, 2026-12-27.** The conclusions concern
existence and degree of polynomials. The coefficients in the general
construction have not been computed. The [one-direction proof](one-full.md)
uses smaller polynomials and computes their values explicitly.

Use the signed roots $x_j^2=1+D_j$, $y_j^2=1-D_j$ of
$D=(a,b,a+b,a-b)$ in center-one coordinates. Take a set of projective
full sign directions and a set of **marked midpoint orbits** as in
[the interior calculation](interior.md#1-statement). The markings
include the ratios of the six nonvanishing signed roots. Each orbit
has cost $d_o=1$ for an omitted corner and $d_o=2$ for an omitted
edge. Let $D_*=\sum_o d_o$ count each distinct orbit just once.

## 1. Degree bounds

Write $n,h$ for the numbers of **unselected** full directions of
the two parities. If
$$
 D_* < \frac{2nh(nh-4)}{nh+n+h}, \tag{1}
$$
there is a nonzero polynomial function $f$ in the eight signed roots
with integral coefficients such that
$$
                      f(P)\in e\mathbf Z \tag{2}
$$
for every primitive signed grid $P$ of center root $e$ supported on
the selected full directions and midpoint orbits. There is no bound
on the number of primes in any one orbit or full direction. With
$n,h$ in increasing order the allowable costs include

| Unselected counts | Selected full counts | Maximum $D_*$ |
| --- | --- | ---: |
| 4, 4 | 0, 0 | 15 |
| 3, 4 | 1, 0 | 10 |
| 2, 4 | 2, 0 | 4 |
| 3, 3 | 1, 1 | 5 |
| 2, 3 | 2, 1 | 2 |

In particular a squarefree center root with **four** prime divisors
of Gaussian rank four either has a distribution below, or it has
three full directions of the same parity. The table gives upper
bounds on the total degree of $f$. It applies equally to arbitrary
powers with only full or balanced rows. Two full directions of
different parities are distinguished from two of the same parity.

| Full directions | Midpoint orbits at most | Degree at most |
| --- | ---: | ---: |
| None | 4 | 9 |
| One | 3 | 15 |
| Two of opposite parity | 2 | 25 |
| Two of the same parity | 2 | 61 |
| Three split by parity | 1 | 95 |

Here the remaining possibility of four full directions split two
and two is already impossible by [Long's matching proof][matching].
The first two rows also have the arithmetic exclusions in
[the four-prime theorem](midpoint.md) and [the one-direction proof](one-full.md)
under their respective hypotheses.

In (2) $f$ does not vanish identically on the surface. If $B$ is the
sum of the absolute coefficients with the coefficient in degree $j$
weighted by $2^{j/2}$, then $|f(P)|\le B$. Thus **above $B$ the
polynomial itself vanishes**. At all heights it suffices to take
the finitely many levels $f=c$ for integers $|c|\le B$. These are
proper curves or lower-dimensional sets. Equivalently one can take
norms down to the offset plane. This is a reduction to finitely many
equations, with no assertion that the resulting curves have been
solved. The degree table concerns a single polynomial on the signed
surface before taking norms or products over levels.

## 2. Positive square on the unselected boundary

Use the smooth resolution $Y$ of the projective surface of the nine
signed roots, with root hyperplane $L$. We recall the geometry from
[Long's signed boundary calculation][boundary] and the
[orthogonal divisor calculation][fourfold]. The surface is the complete
intersection of six quadrics in $\mathbf P^8$. Its affine ring over
the center-one chart is integral by independence of the eight distinct
linear radicands modulo squares. The singularities are ordinary double
points where three cell forms vanish. The resolution is crepant and
the nodes are rational singularities. Thus $K_Y=3L$, $L^2=64$ and
$\chi(\mathcal O_Y)=112$. For the last value, the complete intersection
has irregularity zero, and $h^0(3L)=165-6\cdot9=111$ by the Koszul
resolution.

The pullback of the zero center consists of 16 strict curves $C_s$
and 128 exceptional conics $B$ with coefficient one. Four conics
join each adjacent pair of oriented sign curves, meeting each once
and no other strict curve. The conics are disjoint, $B^2=-2$,
$C_s^2=-12$, $L\cdot C_s=4$, $L\cdot B=0$.

Assign each unselected projective direction a positive even coefficient
$p_i$, used on both orientations. Put $p_i=0$ on selected directions.
Give each unmarked conic between $i,j$ coefficient $(p_i+p_j)/2$
and each marked conic zero. Write $P$ for the resulting divisor,
$E,O$ for the sums of the $p_i$ in each parity and $T=E+O$. Summing
the intersections gives
$$
 \begin{aligned}
 L\cdot P&=8T,\\
 Q=P^2/2&=4EO-4\sum_i p_i^2
       -\frac12\sum_{o\ \mathrm{marked}}d_o(p_{i(o)}+p_{j(o)})^2 .
 \end{aligned} \tag{3}
$$
Indeed at the average coefficient one conic contributes
$(p_i+p_j)^2/2$ to the square, and each orbit removed accounts for
$2d_o$ conics. The graph on projective directions is $K_{4,4}$.

Taking constant coefficients $x,y$ in the two unselected sets gives
$$
 Q\ge 4nhxy-4nx^2-4hy^2-\tfrac12 D_*(x+y)^2 .
$$
The quadratic on the right is positive for some positive rational
ratio $x/y$ under (1), by its discriminant. Scale to even integers
and then to large multiples. In particular $T>32$ and
$$
 \chi(P-L)=240+Q-20T>0. \tag{4}
$$
The Serre dual $4L-P$ has negative intersection with the nef $L$,
so there is a nonzero section of $P-L$. The divisor is Galois
invariant, hence the space has a rational section by base change.
In divisor notation the section is a rational function $f$ with
$(f)+P-L\ge0$. It vanishes to order at least one on every selected
component. For $m=\max_i p_i$, we have $P-L\le(m-1)L$ using the
zero center representative of $L$. All sections of $(m-1)L$ come
from homogeneous forms of degree $m-1$ on the original projective
surface by normality and the Koszul resolution. On dehomogenizing
and clearing rational denominators this gives the claimed integral
polynomial.

Here are explicit choices for the degree table. Within each parity
put the incident unselected directions first, padding this first
group to the number of possible marked orbits or to the size of the
parity set if smaller. The last two columns use the worst case that
every orbit has cost two and joins two of the first group. All other
incidences can only increase $Q$.

| $n,h$ | Coefficients in first parity | Coefficients in second parity | $Q$ at least | $\chi(P-L)$ at least |
| --- | --- | --- | ---: | ---: |
| 4, 4 | 10, 10, 10, 10 | 10, 10, 10, 10 | 1600 | 240 |
| 3, 4 | 16, 16, 16 | 14, 14, 14, 16 | 1988 | 108 |
| 3, 3 | 20, 20, 26 | 20, 20, 26 | 2416 | 16 |
| 2, 4 | 62, 62 | 36, 36, 60, 60 | 6104 | 24 |
| 2, 3 | 74, 96 | 52, 82, 82 | 7628 | 148 |

For (2), a grid at a full prime specializes away from all boundary
crossings. At a midpoint prime the lift specializes on the marked
conic away from its two crossings because the exceptional phase is
a unit. In either case the local boundary parameter has order $k$
at $p^k\parallel e$. To check integrality even at primes dividing
constants in a chosen model, use the [root expansions](one-full.md#3-integral-functions-from-specified-signed-roots).
The coefficients of every power through $T^0$ vanish identically
on the specified branch by the order of $f$. The expansion at an
actual grid has integral coefficients, since $p$ is odd and all
radical denominators for the ordinary slots are units. For the
exceptional slot this is specialization in the free module on
$1,x_o,y_o,x_oy_o$ over the polynomial ring in $D_o$, using the two
monic square equations. Thus $p^k\mid f(P)$ at every center prime
and all other primes are automatic. This also gives a way to obtain
$f$ by rational linear algebra, demanding cancellation through the
constant term. The expansion test imposes no extra conditions on this
space if one works with the actual algebraic leading roots, reducing
the squarefree masks and scalar factors in their function fields.

## 3. Three full directions of one parity

For rank four, three full directions of one parity preclude even a
nonconstant regular function with **nonnegative** orders at the
specified directions and signed midpoint orbits. This holds also for
intermediate rows when orders are tested at the corresponding divisors
after blowing up the crossings. Both conjugate orientations must be
tested. The obstruction does not rule out extra cancellation at
particular residue values.

Here is the extension of [the phase-surface argument](runge.md).
For a regular function write $v_s$ for its order on a strict curve and
$w_B$ for its order on a conic between $s,u$. The residual zero divisor
is effective. Intersection gives
$$
 2w_B\ge v_s+v_u,\qquad 12v_s\ge\sum_{B\sim s} w_B,
 \qquad 2v_s\ge\sum_{u\sim s} v_u .
$$
Let $a_i=(v_s+v_{-s})/2$ and let $E,O$ now denote the sums of these
averages. Then $2a_e\ge O$, $2a_o\ge E$, $E\ge2O$, $O\ge2E$,
so both sums are nonpositive. Suppose three even directions are
selected. They give $E\ge O/2$, forcing $O=2E$. If $E<0$ the
three selected averages vanish, the last even average equals $E$,
and every odd average equals $E/2$. Every odd line attains equality
in the last intersection inequality, forcing equality at all incident
conics, hence at **every** conic. The residual zero divisor therefore
misses the conics. Any chosen midpoint has a strictly negative average
order over its two conjugate orientations. At a crossing the local
function is a unit times the two boundary parameters to their signed
orders, so any intermediate order is obtained by linear interpolation
and again has negative average. The remaining full directions have
negative averages as well.

If $E=0$ all inequalities are equalities. As in [the cube argument](runge.md#2-intersections-force-the-negative-case),
$v_s=c\cdot s$ by the eigenvalues of the cube. All the other orders
are linear interpolations. The spanning condition forces $c=0$ and
the regular function is constant by projectivity. This proves the
obstruction, including the case of additional marked branches of
arbitrary denominators.

[matching]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/balanced-directions.md
[boundary]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/gaussian-section.md
[fourfold]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/fourfold.md
