# Which full directions admit a second arithmetic label?

**2026-12-29. Proposed AI-generated proof, unrefereed.** This uses
the [fundamental group computation and pointed domination](../four-prime-curves/moving-arithmetic.md#2-realizing-the-bound-and-twisting-at-a-grid).
It sharpens the sufficient condition in
[§5 there](../four-prime-curves/moving-arithmetic.md#5-full-vertices-including-both-limiting-singletons)
to an exact criterion and determines the number of orbits. The
arithmetic statement concerns the generic points of divisors.

## 1. Statement

Use the [signed affine surface and phases](vertex-norms.md#1-statement),
its smooth locus $U$, and $K=\mathbf Q(\mathrm i)$. Fix a proper
rational grid $P$, signed as in that convention. Its central and
outer root gcds are taken after primitive integral scaling. No
fullness or rank hypothesis on the grid is needed in this note.

For an oriented full boundary curve $C_n$ let
$$
                 j=b\quad(n_c=n_d),\qquad
                 j=a\quad(n_c=-n_d).
$$
Call the two outer progressions with midpoints $1\pm D_j$ the
matching pair. Consider geometrically connected finite étale
covers of $U$ over $K$ with a chosen $K$-point above $P$.
An arithmetic label means a Galois orbit over $K$ of geometric
prime divisors above the generic point of $C_n$ in the normalization.
Equivalently it is one extension of the divisorial valuation over
$K$.

**Theorem.** The maximum number of arithmetic labels is two if
both root gcds of the matching pair are squares, and one otherwise.
In the first case the two labels are already realized by the
[axial double cover](axial-boundary.md#2-splitting-on-the-surface),
with sign (1) there. On a common pointed cover no further refinement
is possible. The theorem includes all degrees of such covers.

## 2. A product identity

For endpoints $x,z$ of an outer progression in units of the center
root, put $L_T=((1+\mathrm i)x+(1-\mathrm i)z)/2$. The form
obtained by reversing endpoints multiplies this to the square
of the middle root. We can therefore choose either order for
square classes. Orient the endpoints of the two outer lines for
$a$ as $(x_c,x_d)$ and $(y_c,y_d)$, writing $x_l^2=1+D_l$ and
$y_l^2=1-D_l$. Write their forms as $L_+,L_-$. Then
$$
 L_+L_-=u+\mathrm iD,\qquad
 D=(R_c-R_d)/2,\quad u=\Re(Z_c Z_d),\quad
 u^2+D^2=R_a^2 .                                                 \tag{1}
$$
This follows by expansion. Exchange $a,b$ and negate $d$ for
the other pair. With $f_+=R_a+D$ the square classes of $L_+L_-$
and $f_+$ coincide. In fact for $Q^2=L_+L_-$ one has
$$
       h=\tfrac12\big((1-\mathrm i)Q+(1+\mathrm i)R_a/Q\big),
                  \qquad h^2=f_+ ,
$$
and $h/Q$ belongs to the base field. Neither factor vanishes at
a proper grid. In particular $f_+f_-=u^2$ with $u\ne0$ there.

At $P$, the class of $eL_T$ over $K$ is that of its positive
integer root gcd $g_T$. Indeed its odd Gaussian orders have
the parity of the corresponding gcd orders by the
[minimum-order argument](../four-prime-curves/progressions.md#1-a-quadratic-cover-at-a-pair-of-progressions).
At two the quotient by $g_T$ is a unit with odd real and even
imaginary part since the endpoints have the same sign convention
modulo four. This rules out the Gaussian unit class of $\mathrm i$
after removing a square. Thus $[f_+(P)]=[g_+g_-]$ over $K$.
The distinct line gcds are pairwise coprime by the same reference.
If both gcds are squares, $h$ is **rational** since $f_+(P)$
is rational and $1\bmod4$ at two, so cannot be the negative of
a rational square. Indeed $R_l\equiv1\bmod 8$ from the root signs,
$R_l^2=1-D_l^2$ and $8\mid D_l$ at two. This also proves the axial
lifting assertion for arbitrary support.

## 3. Dependences at the generic point

Use the [maximal pointed cover of even exponent $N$](../four-prime-curves/moving-arithmetic.md#2-realizing-the-bound-and-twisting-at-a-grid).
It adjoins $N$th roots of $Z_l/Z_l(P)$ and square roots of
$(L_T Z_a)/(L_T Z_a)(P)$ for the four outer progressions.
Every given pointed cover is dominated for a suitable even $N$.
As in the [full-vertex calculation](../four-prime-curves/moving-arithmetic.md#5-full-vertices-including-both-limiting-singletons),
the transverse coordinate gives one totally ramified radical
of degree $N$. Put $X_l=eZ_l^{n_l}$ in homogeneous coordinates
on $C_n$. The remaining residue algebra adjoins

* $N$th roots of the three ratios $X_l/X_a$ for $l\ne a$ divided
  by the values of $Z_l^{n_l}/Z_a^{n_a}$ at $P$,
* square roots of the four $L_T^{\rm hom}/X_a$ divided by
  $(L_T Z_a^{n_a})(P)$.

Here $L_T^{\rm hom}$ uses homogeneous roots. Inverting the chosen
$Z_a$ in a quadratic radicand only changes a square. The unit
radicals are étale over the generic discrete valuation ring, so
counting factors of the residue algebra gives the required number.

The three ratio classes are independent modulo every prime by
simple zeros over the three corresponding zero offsets. Each
outer form has even divisor as a hyperplane section, because
its partner has disjoint zeros and their product is a square.
Thus at the prime two each outer ratio has odd order exactly at
the four zeros of $X_a$. A quadratic dependence can involve no
ratio radical and must involve an even number of outer forms.

**A mixed pair is never a square, even geometrically.** Over
algebraically closed constants the boundary is the smooth
intersection in $\mathbf P^3$ with coordinates $x,y,p,q$ satisfying
$$
                p^2=x^2+y^2,\qquad q^2=x^2-y^2 .
$$
Here the four coordinates are scalar multiples of the four
surviving forms with squares proportional to $a,b,c,d$.
This curve has genus one, as also follows from the degree-eight
multiquadratic projection to the line of squared coordinates
with four simple branch values of index two.

An outer form with middle over $a$ is linear in $p,q$. Its zero
divisor is twice two points over $x=0$ interchanged by the flip
of $y$. In fact it imposes one ratio $p/q$ of the two possible
there, leaving the two signs of $y/q$. The partner is nonzero
at these points. The resulting degree-two divisor is a fiber
of the quotient by the flip of $y$, whose image is a conic.
Similarly the half divisor for a middle over $b$ is a fiber of
the quotient by the flip of $x$. If the mixed product divided
by $X_a^2$ were square, these two degree-two divisors would sum
to a hyperplane class. Twice either also gives the hyperplane
class, so the two would be equivalent. This is impossible since
each complete degree-two system on a genus-one curve is a pencil
and the two quotient involutions are distinct.

**Parallel pairs.** By (1) their classes, including the twists,
are obtained from $f_\delta$ by dividing by the product of the
two gcds and normalizing the pole by the square of a surviving
phase. Either $\delta$ works since the two $f_\delta$ have square
product. For the matching pair (2) of the
[axial calculation](axial-boundary.md#2-splitting-on-the-surface)
gives the constant class $[g_+g_-]$. For the other pair the class
is $[2g_+g_-]$. Indeed on the $a$ axis when $n_c=n_d$ the leading
term $\mathrm i(n_a a+n_c b)$ of $f_+$ differs from the square
of the corresponding surviving edge phase by a factor $\pm1/2$.
The other axis follows on exchange. These computations of
residue classes are legitimate because all functions compared
differ by squares and the normalizations have order zero.

The fourfold product therefore has class $[2\prod_T g_T]$.
No odd factor of odd order can disappear in the constant field
$K$ since it is unramified at odd primes. Also 2 is nonsquare
in $K$. The curve is geometrically integral, so no additional
constant becomes square in $K(C_n)$. Thus the only possible
relation is exactly the matching pair, when both gcds are squares.

The [radical criterion](../four-prime-curves/moving-arithmetic.md#4-arithmetic-transitivity)
now gives a field if there is no relation. Otherwise drop one
of the matching radicals to obtain a field by the same criterion.
Restoring it gives exactly two factors, distinguished by the
normalized axial sign. This proves §1, including the assertion
on refinements by passing to a common maximal pointed cover.
