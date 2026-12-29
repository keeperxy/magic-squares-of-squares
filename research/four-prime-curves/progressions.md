# Square gcds among the eight progressions

**Proposed results, 2026-12-29. AI-generated and unrefereed.**
Use the [six-prime theorem](six.md) for primitive grids of
Gaussian rank three. Work in coefficient order, writing the
nine signed integer roots as $x_{ij}$ with
$$
      x_{ij}^2=e^2(1+ia+jb),\qquad i,j\in\{-1,0,1\}.
$$
The four central progressions have opposite slots
$a,b,c=a+b,d=a-b$. The other four are the outer rows and
columns. Write $g_T$ for the positive gcd of the three integer
roots on a progression $T$.

**Theorem.** With six distinct center primes, above an effectively
computable bound on $e$, take either repeated row in the
[six-prime description](six.md#2-statement-for-moving-weights).
It omits an edge $o\in\{c,d\}$. Let $o'$ be the other edge.

* At most one of $g_a,g_b$ is a square.
* At most one of the following **five** gcds is a square.
  They are $g_{o'}$ and the four outer gcds.

In particular **at least three of the four outer progressions**
each require a prime to odd order in their gcd. These are
distinct primes outside the center. Some singleton in the
six-prime description must omit a corner, with odd gap in its
actual row before normalization. If the two repeated rows omit
different edges, all four outer gcds must be nonsquares unless
both edge gcds are nonsquares.

The theorem is effective finiteness for violations. The estimates
do not assert that every configuration meeting these conditions
is possible. The proof uses square roots from the
[progression cover](../global-descent/progression-cover.md#1-the-full-cover-and-its-half-hyperplane-bundle).
We give the local calculation directly so no assertion about
the full fundamental group is needed.

## 1. A quadratic cover at a pair of progressions

For a line $T$ with normalized consecutive roots $x,y,z$
write
$$
        L_T=\big((1+\mathrm i)x+(1-\mathrm i)z\big)/2,
             \qquad L_T^*=y^2/L_T .
$$
The second form is given by changing $\mathrm i$ to $-\mathrm i$.
We may use either order of the endpoints. All coordinates here
are in units of $e$. The center primes are odd, and all roots
are odd by the opposite-pair equations. If an odd rational
prime divides a progression gcd it cannot divide another one.
In fact the three squared forms on that progression force
the coefficient vector $(e^2,e^2a,e^2b)$ modulo the prime onto
one line in the three-dimensional vector space. The lines for
the eight progressions are distinct in odd characteristic,
and a zero vector would violate primitivity. In particular
all central gcds divide $e$ and the outer gcds are prime to $e$.

At any odd Gaussian place the minimum order of $eL_T,eL_T^*$
equals the order of $g_T$. This follows from invertibility
of the change from the two integral endpoints and
$2y^2=x^2+z^2$. The two orders have the same parity by
the product. At $1+\mathrm i$ the two forms in integral
units are integral and have unit product. Therefore if the
gcds of two different progressions $T,U$ are squares, there
is a Gaussian rational $V$ satisfying
$$
               V^2=\gamma L_T L_U,\qquad \gamma\in\mu_4 .
                                                               \tag{1}
$$
This follows by Gaussian factorization. It allows arbitrary
global sign conventions for the nine roots. Moreover $eV$
is integral and $|V|^2=|y_T y_U|\le 2$, where $y_T,y_U$
denote the normalized middle roots.

On the surface over algebraically closed constants of
characteristic zero, the class of $L_T L_U$ is nontrivial.
On the resolved projective surface the double cover branches
at the exceptional conics of exactly the two indicated node
types. Indeed where the triple does not vanish, one of the
two forms is nonzero and the other differs from its inverse
by a square, in a local projective frame. At a node of type
$T$ the three roots of $T$ vanish to order one generically
along the exceptional conic of the quadratic cone. A nonzero
linear form in these roots also vanishes to order one since
the conic spans its plane. The other triple does not vanish.
The same reasoning applies to $U$. In passing between
normalized and homogeneous coordinates the product changes
by a square.

## 2. The two groups at an edge omission

Fix an oriented edge omission $o$ and one signed node at
the center boundary there. The vanishing entries at the node
are the center and the endpoints of $o$. Scaling a nonzero
corner root to one, the four roots in slots $a,b$ lie in
$\mu_4$ and the other two nonzero roots lie in $\sqrt2\mu_4$.
Thus the field is $F=\mathbf Q(\mathrm i,\sqrt2)$.
For every line except $o$ choose the nonzero form $L_T$ or
$L_T^*$ at the node. In $F^\times/F^{\times 2}$ their classes
are
$$
\begin{array}{c|c}
 \text{line} &\text{class of the nonzero form}\\ \hline
 a,b & [1+\mathrm i]\\
 o'\text{ and the four outer lines}&[(1+\mathrm i)/\sqrt2].
\end{array}                                                     \tag{2}
$$
Indeed on a central line with nonzero endpoints they are in
ratio $\pm\mathrm i$. The nonzero form is $1+\mathrm i$
times one endpoint up to a fourth root of unity. On each
outer line one endpoint vanishes and the other belongs to
$\sqrt2\mu_4$. This gives the second class in (2), also
valid for $o'$ since 2 is a square in $F$. All fourth roots
of unity are squares in $F$.

Consequently any two lines in a common row of (2) give a
split double cover over this node, with the two values
distinguishable over $F$. We can use the indicated nonzero
forms in (1) from the start. In a homogeneous frame divide
$V$ by the chosen corner root in normalized units. Its two
leading values are opposite, and the initial square is a unit
away from 2. The other node over the same ordinary corner
ratio is conjugate under $\sqrt2\mapsto-\sqrt2$. The four
lifted points form **two** orbits over $\mathbf Q(\mathrm i)$
since the new value lies in $F$ at each node. Fix one global $V$ and transport the sheet assignment to the
conjugate node by Galois conjugation, which may change the sign
of the chosen leading square root. A prime of this signed type
can choose only one orbit. Indeed it is an odd
split prime, the normalized leading roots determine its node
over the residue field, and (1) gives a single choice of sign
there. The two orbits stay disjoint in odd characteristic
by the explicit values. Equivalently compare $V$ in the fixed
frame with either of the two predicted values expressed
using the leading roots that already specify $\sqrt2$.

## 3. Separating a repeated row away from the limit vertices

Suppose first that the parameter $t$ in either model of
§2 of the six-prime description stays in an effectively
specified closed subinterval of $(0,1)$. Each repeated row
then has a gap fraction bounded below by a positive constant.
A fixed sign in such a pair is represented by a **single**
prime of weight bounded below, with no other prime near its
signed interval position. We prove that (1) for two lines
in a common row of (2) is impossible at sufficiently large
height.

Use the [boundary calculation](boundary.md#1-functions-on-the-boundary)
over $\mathbf Q(\mathrm i)$, keeping both conjugate places of
a center prime with weight $w_p/2$ each. Normalize
intersections on a smooth model of (1) by dividing by two.
The pullback of a boundary function has its original pairing.
Near the entire conic and the two crossings over our chosen
node the double cover is étale and split on the conic by §2.
A rational piecewise linear function supported in the interior
of this interval with rational breakpoints can therefore be
put on one sheet and its negative on the other. Use the Galois transport of this
assignment on the conjugate node over $\mathbf Q(\mathrm i)$.
By the [subdivision formula](boundary.md#1-functions-on-the-boundary)
this gives a rational divisor $D$ after finitely many blowups,
orthogonal to all pullbacks by the sheet involution.

Here are details on the height assertion for this divisor.
Choose the function to be one around the selected cut, zero
outside a small neighborhood and between zero and one. At
the oriented place its evaluation on the lifted row carries
the sign of the sheet. No estimate at the opposite orientation
is needed since its test is zero. Write $I_D$ for the average
of these signed values with the weights above. Then for any
fixed rational $\eta>0$, outside computable proper equations
and bounded height,
$$
                            |I_D|<\eta .                         \tag{3}
$$
In fact the [positive-square perturbation](boundary.md#3-uniform-control-of-the-prime-distribution)
works for the pullback of $P_c=|c\cdot r|$ perturbed by
$\tau(\pm D+\eta/4)$ in function notation. Its square has
positive first derivative at zero since $D$ is orthogonal
to pullbacks. Approximate $P_c$ by the pullback of a rational
test as there. The product formula uses sections over
$\mathbf Q(\mathrm i)$, counting each Gaussian orientation
separately. The same local estimates apply since the new
intervals are étale copies with unchanged orders. In particular
the sign of the normalized square root distinguishes the copies
also after subdivision. One can first normalize the double
cover of the resolved surface and then resolve it. The model
is smooth near the split intervals. A rational section without
affine poles is integral over the affine coordinate ring by
normality and finite descent. This bounds all its archimedean
values and the denominators at noncenter primes by fixed
monic equations. The finite chart argument in the boundary
proof handles the remaining bounded errors. Project the zero
loci to the signed surface and use
[effective finiteness on fixed curves](six.md#1-on-a-fixed-curve).
This proves (3), uniformly by the same finite-cover argument.

Choose the neighborhoods sufficiently small to separate all
six base orbits as in [the interior count](six.md#3-away-from-the-ends).
Only the selected prime contributes to $I_D$, by an amount
of absolute value $w_p/2$. This contradicts (3) for small
enough $\eta$. The choices can be made on finitely many
neighborhoods of the compact parameter interval.

## 4. Approaching either end

At the ends we must distinguish signs converging to the same
vertex. The [interpolation on signed fibers](progression-ends.md)
does this for the same two lines. It gives the same impossibility
of (1) for large height near $(1,1,1,1)$ and permutations of
$(1,1,0,0)$. Take these effective neighborhoods first and then
apply §3 on the compact complement as in [the six-prime proof](six.md).
This proves the two assertions. Finally the actual prime order
in a central progression gcd is its gap from the extreme
magnitude by [local factorization](../prime-support/block-balance.md#3-exact-local-valuation-spectrum).
Only the singletons can omit corners, so one of those gaps must
be odd.
