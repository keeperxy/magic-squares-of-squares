# Finite Gaussian valuation lattices and primes shared by the steps

**AI-generated working proof, 2026-12-27.** This is an arbitrary-rank
height inequality, subject to a fixed proper equation and bounded
height for each chosen modulus and tolerance. No finiteness input for
the equation is used. It applies also in the entirely ordinary case,
where the [central half-angle refinement](half-angle.md) gives no
extra term.

Let $e$ be the center root, $H=\log e$, and
$D=(a,b,a+b,a-b)$ in center-one units. Put $U_j=e^2D_j$.
All the $U_j$ are nonzero and $|U_j|<e^2$. The phases are
$z_j=((1+\mathrm i)x_j+(1-\mathrm i)y_j)/2$ for the eight normalized
signed roots, chosen $1\bmod4$. Form the integer matrix $A_e$ with
one row $(v_{\pi_p}(z_j))_j$ for each $p\mid e$. For a **fixed**
integer $n\ge1$ put
$$
 h_n=|\ker(A_e:(\mathbf Z/n)^4\to(\mathbf Z/n)^{\omega(e)})|,
 \qquad \Gamma_n=\max\left(1,\frac{2h_n}{\varphi(4n)}\right).
$$
Neither quantity depends on the orientation of any prime.

For $p\mid g=\gcd(U_a,U_b)$ put
$$
 m_p=\min_j v_p(U_j)\frac{\log p}{H},\qquad
 M_p=\max_j v_p(U_j)\frac{\log p}{H}.
$$
These primes do not divide $e$. For each of the four outer
progressions $I$ in the coefficient grid $e^2+iu+jv$, where
$(u,v)=(U_a,U_b)$, let $G_I$ be the gcd of its three integer roots.
The outer progressions are the rows and columns away from the center.

## 1. Statement

Let $\mathcal E$ be the normalized Gaussian moment and central
crossing expression of [the intermediate exponent bound](interior.md).
One may instead use its [half-angle refinement](half-angle.md).
For every $\epsilon>0$, outside a fixed proper equation in the
normalized offsets and bounded height,
$$
 \boxed{\displaystyle
 \mathcal E+64h_n m_2 M_2
   +64\Gamma_n\sum_{\substack{p\mid g\\p\ne 2}}m_p M_p
   +16\Gamma_n\sum_I\sum_{p\mid G_I}
       \left(v_p(G_I)\frac{\log p}{H}\right)^2
    \le 1+\epsilon .} \tag{1}
$$
This version separates primes for simplicity. In [Long, (6)][fourfold]
primes in the same signed orbit are combined before squaring.
Terms in a single refined orbit can still be combined. Weighted
Cauchy–Schwarz recovers the earlier aggregate bound across different
refined orbits. This gives both bounds separately. It does not justify
adding the old cross terms to the strengthened individual terms.

Two inputs account for the difference. Successive blowups at the
smooth signed points replace $m_p^2$ by $m_p M_p$. A cover determined
by the exponent lattice splits these points and the outer nodes into
orbits of bounded cyclotomic degree. The lift at two always selects
one rational point.

For example, take $n=4$ and suppose every prime has a full row, with
all rows of the same parity. The four projective directions of that
parity give mutually orthogonal sign rows of length two. For the
resulting integral $4\times 4$ matrix $R$, $RR^{\mathsf T}=4I$,
so its row lattice contains $4\mathbf Z^4$ and has index 16.
The actual rows lie in this lattice. Thus $h_4\ge16$ and
$\Gamma_4\ge4$. Since the fourfold sign moment has magnitude one,
(1) gives
$$
    (\min_j v_2(U_j))(\max_j v_2(U_j))
         \left(\frac{\log 2}{\log e}\right)^2
        \le \frac1{1536}+\epsilon .
$$
For arbitrary ordinary sign rows one always has $h_2\ge8$ and
$\Gamma_2\ge4$. If $\log g\ge\delta H$, the ordinary case in
particular gives $\omega(g)\ge256\delta^2/(1+\epsilon-\mathcal E)$
by Cauchy–Schwarz. For $n=1$ the new product $m_p M_p$ alone is
available with no congruence assumption.

## 2. A cover with a specified rational lift

Write $K=\ker(A_e\bmod n)$ and let $\Lambda$ be the lattice
$\mathbf Z^4+\widetilde K/n$ where $\widetilde K$ is the preimage
of $K$ in $\mathbf Z^4$. On the affine signed-root surface adjoin
the monomials $z^b$ for a lattice basis $b$ of $\Lambda$, with the
multiplicative relations from the inclusion $\mathbf Z^4\subset\Lambda$.
Here each coordinate is represented on the norm-one torus, so this
cover is defined over $\mathbf Q$. It is étale on that affine surface
because every $z_j$ is a unit. The [irreducibility calculation for
torus covers](runge.md#3-units-and-covers), applied to the full
$n$th-root cover of the $z_j$ and its intermediate covers, gives
geometric integrality and degree $h_n$.

For an actual grid fix $\pi_p$ with odd real part above each center
prime and set $\beta_p=\pi_p/\bar\pi_p$. As in
[the half-angle calculation](two-edges.md#1-the-lift-and-a-congruence),
$z_j$ and all $\beta_p$ are $1\bmod4$. Therefore for each
$b\in\Lambda$ the prescription
$$
               z^b=\prod_{p\mid e}\beta_p^{(A_e b)_p}
$$
is a compatible lift in $\mathbf Q(\mathrm i)$ with rational real
and imaginary parts and value $1\bmod4$. This only uses integrality
of $A_e b$. For any fixed $n$ there are only finitely many possible
$K$, so the covers are from a fixed finite collection.

Consider on the resolved signed surface the following places.

* At a signed smooth point over $a=b=0$ the phases are fourth roots
  of unity. Every lifted point has coordinates in the real subfield
  of $\mathbf Q(\zeta_{4n})$, since each new phase has order dividing
  $4n$. Its orbit size $d$ is at most $\min(h_n,\varphi(4n)/2)$.
* At an outer node one of $a,b$ is zero and the other is $\pm1$.
  The phases have order dividing eight, and the original signed node
  has orbit size two over $\mathbf Q$, from the sign of $\sqrt2$.
  Each lift has orbit size $d\le\min(2h_n,\varphi(8n)/2)$.
  The extra coordinates are constant on the exceptional conic.
  Indeed the finite étale cover near the singular point pulls back
  under resolution to the same étale cover, with the conic itself
  replaced over the algebraic closure by disjoint copies.

On blowing up the smooth points and taking the above conics, the
respective orbit classes have squares $-d$ and $-2d$. Dividing intersection
numbers by $64h_n$ as in the orthogonal height argument gives
reciprocal coefficients $64h_n/d$ and $32h_n/d$. These are at least
$64\Gamma_n$ and $16\Gamma_n$, since
$\varphi(8n)=2\varphi(4n)$. They are orthogonal to the Gaussian
classes and the central conic classes. Projection gives the same
conclusion on a common smooth model with the other covers. All
supports here project into the center-one chart.

The lifted smooth point used at two has $d=1$. Indeed the signed
roots approach the all-ones point if $v_2(g)$ tends to infinity.
The new phase coordinates are $1\bmod4$, and the only torsion unit
of $\mathbf Q_2(\mathrm i)$ in $1+4\mathbf Z_2[\mathrm i]$ is one.
For this last assertion, raising a nontrivial $1+4x$ to an odd
power preserves the order of its difference from one, and squaring
increases that order by exactly one. Thus by compactness every
such lift is near the rational identity lift once $v_2(g)$ is large.
Bounded $v_2(g)$ costs only a bounded term in any fixed system of
local height estimates.

## 3. The second order at a shared prime

At a smooth signed point the offsets $a,b$ are regular parameters.
The order of its blowup at a prime of $g$ is $v_p(g)$.
The four step lines have distinct tangent points on the exceptional
curve. If $M_p>m_p$, choose one slot $j$ attaining the maximum.
At odd $p$ it is unique since the determinants of pairs of step
forms are units. In the corresponding chart the two crossing
parameters can be taken to be one step of minimum order and the
ratio of the maximal step to that step. Their normalized orders are
$m_p$ and $M_p-m_p$.

At two these parameters need only be regular over $\mathbf Q_2$,
and the two diagonal directions can coincide after reduction.
For a largest step choose a minimum step making determinant a unit
if possible. More explicitly, for a largest diagonal use an axial
step of minimum order. For a largest axial step take the other
axial step, which must have minimum order. If the two diagonal orders
both exceed the minimum their smaller excess is exactly one, by
addition and subtraction. Choosing just the larger one is enough
for a lower bound. On every fixed finite tower the same local
height estimates hold up to bounded error.

Blow up these crossings, then all subsequent crossings, on every
sheet as in [the interior calculation](interior.md#2-intersections-at-successive-blowups).
The successive orbits have the same size $d$ as the initial point
orbit since each step is defined over $\mathbf Q$ and the two
crossing components are distinguished. The original points and
the successive exceptional classes, taken as total pullbacks, are
mutually orthogonal. Assign each prime a lifted point orbit $R$,
and a maximizing step when its excess is positive. Write
$g_R=\sum_{p\in R}m_p$. Then the joint contribution for this orbit is
$$
 \frac{64h_n}{d_R}\left[
 g_R^2+\sum_j\ \sum_{p,q\in(R,j)}
   \min\{m_p(M_q-m_q),\ m_q(M_p-m_p)\}
 \right]. \tag{2}
$$
This is [the same subtraction identity](interior.md#3-summing-all-generations-uniformly)
with initial pairs $(m_p,M_p-m_p)$. The truncation after $N$ generations
has total error at most $64h_n(\sum_p M_p)^2/(N+1)$. Indeed one
can divide each pair by its own sum $M_p$ before applying the uniform
tail bound. We have $\sum_{p\mid g}M_p\le8$ by the four integer
step sizes. Thus $N$ can be chosen uniformly for fixed $n$.

At a lifted outer node orbit $R$ use
$$
 \frac{32h_n}{d_R}\left(\sum_{p\in R}
       v_p(G_I)\frac{\log p}{H}\right)^2 . \tag{3}
$$
Here the ideal of the node is generated by its three vanishing roots,
so the local order is the indicated minimum. The outer node primes
are disjoint from the shared primes and the center primes.

For precision about the local assignments, outside a fixed finite
set of places the covers are finite étale in these neighborhoods
over the integral base. Reduction picks the unique lifted orbit
hit by the point, and the same parameters pull back to every sheet.
At a fixed bad place the same inequality up to a bounded error
follows by compactness in the local analytic topology. Close enough
to a point in the fibre, all the other disjoint fibre components
are bounded away, and the pullback of the base ideal is the local
ideal of that point or conic. If no such neighborhood is approached,
the base contribution is bounded. This argument also applies to the
successive crossings on any fixed finite model, using the same
sheet. At two, if $v_2(g)$ is bounded, all contributions for a
fixed number of generations are bounded, even if $M_2/m_2$ is
large. The uniform tail estimate is applied only after establishing
the finite-height inequalities.

Apply [the orthogonal divisor bound](interior.md#2-intersections-at-successive-blowups)
on a common smooth model, dividing intersections by its degree over
the base, and then take a sufficiently long fixed truncation. This
proves the asserted inequality with (2) and (3). Within one old
orbit, the sums of the new orbit sizes are $h_n$ for a smooth point
and $2h_n$ for an outer node. Weighted Cauchy–Schwarz therefore recovers
the old squared total as well. In (2) a prime contributes on the
diagonal $m_p^2+m_p(M_p-m_p)=m_p M_p$. Keeping only diagonal terms
and using the orbit-size bounds proves (1).

## 4. A modular consequence

If $A_e$ has rank below four modulo each prime dividing a fixed odd
squarefree integer $n$, then $h_n\ge n$ by the Chinese remainder
theorem. Thus $\Gamma_n\ge n/\varphi(n)$. For any $\delta>0$ one may
choose $n$ to be a sufficiently long product of odd primes so that,
outside a fixed proper equation and bounded height,
$$
  \sum_{p\mid g}m_p M_p+\sum_I\sum_{p\mid G_I}
       \left(v_p(G_I)\frac{\log p}{H}\right)^2<\delta
$$
under these modular rank conditions. Indeed $n/\varphi(n)$ is
unbounded on those products by the usual Euler product argument
for divergence of the harmonic sum.

The modular hypotheses allow Gaussian rank four over $\mathbf Q$.
In rank three itself the divisor-limit method in
[Long's Gaussian section proof][section] is stronger for the outer
gcds. Its argument also applies after a fixed blowup of the affine
smooth points since the polar divisor remains over the boundary.
The point of the finite-lattice estimate is its applicability
without an exact multiplicative relation.

[fourfold]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/fourfold.md
[section]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/gaussian-section.md
