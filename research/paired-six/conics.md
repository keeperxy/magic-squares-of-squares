# Three conic tangents in the two exceptional elliptic rows

**AI-generated, unrefereed proof, 2026-12-27.** This completes rows
8 and 15 of the [elliptic argument](elliptic.md). We use tangent forms
as in Cassels' work on 2-descent, surveyed by [Fisher][fisher].
The local and global conditions used here are derived below.

## 1. Square classes on a covering

Write $e_0=0,e_1=-1,e_2=-t$, and let $P=(x,y)\in E(K)$ with $y\ne0$
have classes $d_0,d_1,d_2$ in its three differences. We use the same
symbols for representatives, with $d_0d_1d_2$ square. Then
$$
 x-e_i=d_i u_i^2,\qquad
 d_i u_i^2-d_j u_j^2=c_{ij}=e_j-e_i.
$$
For each $ij=01,02,12$ take a point $(a,b)$ over $K$ on the
corresponding conic $d_i a^2-d_j b^2=c_{ij}$ and put
$$
 L_{ij}=d_i a u_i-d_j b u_j-c_{ij},\qquad
 F_0=L_{01}L_{02},\qquad F_1=L_{01}L_{12}.
$$
We compare the square classes of $F_0,F_1$ with possible global
classes. At a zero of a tangent form take its class after removing
a square locally on the curve. Indeed
$$
 L_{ij}(L_{ij}+2c_{ij})=d_i d_j(a u_j-b u_i)^2
$$
gives the replacement class $[2c_{ij}d_i d_j]$ there.

The [certificate](verify.gp) stores a small set of norm witnesses for
the conic points. In each list the entries are ordered
$1,\kappa,\nu,\kappa\nu$ or just $1,\kappa$. Bitwise addition of their
zero-based indices multiplies the classes. If $\delta$ represents
$d_j/d_i$ and $w^2=d_j/(d_i\delta)$, seek a product $A+B\sqrt\delta$
of the listed elements and possibly $\sqrt\delta$, such that
$$
 s^2=\frac{c_{ij}}{d_i(A^2-\delta B^2)}
$$
has a root in $K$. Then $(sA,sB/w)$ is a conic point. In the equal
case use $(1\pm c_{ij}/d_i)/2$ as the two coordinates. The script
checks the conic equations in $K$ itself. Finding the witnesses used
arithmetic in quadratic extensions. No class group assumption for
those extensions enters verification.

### A factorization and odd prime orders

In a field containing square roots of the $d_i$ write
$$
 A=\sqrt{d_i}\,a,\quad B=\sqrt{d_j}\,b,\quad
 r_i=\sqrt{d_i}\,u_i,\quad r_j=\sqrt{d_j}\,u_j.
$$
Since $A^2-B^2=r_i^2-r_j^2=c_{ij}$,
$$
 2L_{ij}=(A-B)(r_i+r_j)
 \left(1-\frac{A+B}{r_i+r_j}\right)^2.                 \tag{1}
$$
This gives the same square class at a zero by the replacement rule.

At an odd prime $\mathfrak p$ outside the elliptic $S$, the
$d_i$ have even orders and the $c_{ij}$ are units. Adjoining the
square roots is unramified there, so integer orders are unchanged.
The orders of $A+B,A-B$ are opposite. Their minimum equals
$\min(0,v(A))$ since 2 is a unit. Likewise the order of $r_i+r_j$
is congruent modulo two to $\min(0,v(x)/2)$, common to all three
pairs. Here the minimum is zero for integral $x$, and for a pole
the order of $x$ is even. It follows that
$$
 v(L_{ij})\equiv \min(0,v(a)+v(d_i)/2)+\min(0,v(x)/2)
 \pmod 2.                                                \tag{2}
$$
Use zero for the first minimum if $a=0$. The last term cancels in
each product $F_i$. This also explains why a pole of a conic witness
must be accounted for even at a prime of good reduction.

## 2. Row 15

We are at a step where all dyadic reference classes are zero. After
the global torsion adjustment of [§2](elliptic.md#2-global-points-and-local-halves),
$P$ equals the reference point at each dyadic place. Its abscissa
there has the form $1/(4^j u)$ with $j\ge2$ and $u\equiv1\bmod8$.
In particular $y\ne0$. Let $d_0,d_1$ run through the four-element
list $\mathcal D$ of that proof, taking $d_2$ from their product
class. We exclude all 15 choices other than $(1,1)$.

All $d_i$ are squares above 2 and at the real places. Fix one square
root of each in each completion, using positive roots over the reals.
Let $B_{ij}=A-B$ with $A,B$ from (1), and write $C$ for the class pair
$$
 ([B_{01}B_{02}],[B_{01}B_{12}]).
$$
By (1) the local class pair of $F_0,F_1$ equals $C+\delta(Q)$,
where $Q$ is a half of $P$. Indeed the remaining factors are just
$(r_0+r_1)(r_0+r_2)$ and $(r_0+r_1)(r_1+r_2)$ in the halving formula.
A simultaneous sign change of all $r_i$ leaves these products
unchanged. Thus the product condition on the roots for halving
imposes no extra restriction.

At the dyadic places $\delta(Q)$ is either the next reference vector
or that vector plus a choice of 2-torsion classes, independently
at each place. The next reference vector is zero for $j>2$ and is
$\Lambda$ for $j=2$. At the real places apply the real equation
of the elliptic proof to $\delta(Q)$. The sign of $A-B$ is the sign
of $a$ if $c_{ij}>0$, and the sign of $-b$ otherwise.

### The two comparisons

Enlarge $S$ to $S'$ by adjoining the primes over 7 and 29. The
verification checks that $d_i a^2,d_j b^2$ are integral outside
$S'$ for each conic. By (2) both product classes lie in $V_{S'}$.
For primes over 7 and 29 their exact order parities are given by
(2) with the common term dropped in the products.

Use the same comparison matrix as in the elliptic proof with
$V_{S'}$ in the two global blocks and with the independent dyadic
torsion columns. Append rows for the order parities at all primes
over 7 and 29, putting zeros in the torsion columns. The necessary
target has three parts.

* Use $C$ above 2, adding $\Lambda$ if $j=2$.
* Apply the real equations to $C$.
* Use the computed odd order parities.

The matrix has rank 26. In `case15` each of the 15 choices gives
rank 27 on adjoining **either** target, for each $\epsilon$.
Consequently the adjusted point must have trivial Kummer class
and admits a global half. This proves the passage used at every
zero step in row 15. The final nonzero target is already excluded
by the elliptic matrix.

## 3. Row 8

Here the obstruction comes after the last half in the elliptic table.
The defining polynomial of `witness8` gives $K$ with generator $\xi$
and $b_0=1+\xi^2/2$. This field has no real places. The second list
is $(1,d)$ with $d$ a unit. For $\epsilon=1$ and $-1$ respectively
take the triples
$$
 (d,1,d),\qquad(d,d,1).
$$
The certificate shows the first two classes differ from $\Lambda$
locally only by the indicated torsion spaces. Since $\dim\ker M=2$,
every global point compatible with $\Lambda$ has these classes after
a global torsion translation. The two dyadic places have residue
degrees 2 and 3.

### Fixing a reference modulo four times the group

Before the last half the reference abscissa is $1/\tau^2$ with
$\tau^2=16u,\ u\equiv1\bmod8$. We can choose $\tau/4\equiv1\bmod4$.
Up to negation this reference point differs from the one with
$\tau=4$ by an element of $8E(K_P)$ at each dyadic place.
Here are details valid also in ramified fields.

The integral Weierstrass equation has formal parameter $-x/y$ at
infinity. Its value up to sign is
$$
 \frac{\tau}{\sqrt{(1+\tau^2)(1+t\tau^2)}}.
$$
The root near 1 is 1 modulo 8, since $t$ is a unit and
$4\mid\tau$. Thus the parameters agree modulo 16 with a compatible
choice of signs. Formal subtraction gives a parameter in
$16\mathcal O_P$. The integral doubling series starts with $2Z$
and has only odd powers since negation sends $Z$ to $-Z$.
Consequently doubling maps $2^h\mathcal O_P$ onto
$2^{h+1}\mathcal O_P$ for $h\ge1$. After division by $2^{h+1}$
and substitution $Z=2^h V$ the series is $V$ plus terms divisible
by 2, giving the assertion by Hensel lifting. The formal group at
infinity is defined for this integral equation even at bad reduction.
This gives the claimed factor of eight.

After halving we can therefore work modulo $4E(K_P)$ with a half
$H$ of the fixed point, up to 2-primary torsion and negation. Its
abscissa is
$$
 h=(1+\sqrt{17})(1+\sqrt{1+16t})/16
$$
using roots equal to 1 modulo 4. We need only the following torsion
choices, checked by `local8`.

* At residue degree 2 the reference and required Kummer classes
  agree. The two points of order two used in the elliptic table have
  independent classes, so no nonzero 2-primary translation is possible.
* At residue degree 3 let $\lambda^2=t$ with the sign giving the
  required Kummer difference for $L=(\lambda,\lambda(1+\lambda))$.
  Since $2L=D$ and the local 2-primary group has order eight,
  the possible translations are $L,-L$.

The abscissas of $H\pm L$ are computed by the ordinary secant formula.
Using both also handles negation of $H$. None of these abscissas
is a branch point. The points under investigation cannot be torsion
since a nonzero formal parameter of valuation at least two at the
preceding step has infinite order, by the doubling series and its
analogue for odd integers.

### Why these representatives suffice for the tangent products

Over the completion $F=K_P$ let $C$ be the projective curve with
coordinates $(u_0,u_1,u_2,Z)$ and equations
$d_i u_i^2-d_j u_j^2=c_{ij}Z^2$. Two equations imply the third.
It is a smooth intersection of two quadrics. At most one $u_i$ can
vanish and direct differentiation gives rank two. Over an algebraic
closure its function field is obtained by adjoining the three square
roots of $x-e_i$, independent modulo squares by their orders at the
$e_i$. Thus it is geometrically integral, and has genus one by
adjunction.

There is a map $\pi:C\to E$ of degree four given at $Z=1$ by
$x=d_0u_0^2+e_0,\ y=\sqrt{d_0d_1d_2}\,u_0u_1u_2$. With any local lift
of a reference point as origin and the image subtracted in $E$, this
map is an isogeny. Its deck transformations change an even number of
signs. They are translations since the difference with the identity
maps into the finite kernel. They therefore give the full 2-torsion
and the translated map is doubling followed by an isomorphism
$C\cong E$ over $F$.

Each $F_i$ has even divisor on $C$. A tangent cuts twice a point on
the smooth conic and pulls back to an even zero divisor. The two
denominators $Z$ give an even pole divisor in the product. For any
rational function with even divisor on this elliptic curve, its square
class at a point is constant on cosets modulo $2C(F)$. In fact half
the divisor represents a rational 2-torsion class. Under the
isomorphism with $E$, this class is zero or represented by a branch
point minus infinity. Thus the function is a constant times a square,
possibly times one $x-e_i$, by the identification of an elliptic curve
with its degree-zero Picard group. The assertion follows from the
Kummer map, with the usual removal of square factors at zeros and poles.

If an image differs from a reference by $4E(F)$, a lift differs from
a reference lift by $2C(F)$ after changing the reference lift by a
kernel point. Hence evaluating at the reference abscissas with all
signs of the three roots suffices.

### The last comparison

For each dyadic place the code computes both product classes for every
reference lift. It takes their affine span by keeping one pair and
all differences from it. Formula (2) puts both global product classes
in $V_S$. The code checks the conic denominators, including at the
primes over 5 where $t$ is a unit. Concatenate the two global
localization blocks with all local difference columns, supported
independently at the two places. The matrix has rank 18 and appending
the chosen pair at both places raises it to 19. This excludes every
lift and finishes row 8.

## 4. Precision at 2

The routine `root2` checks each approximate square root by squaring,
with residual of relative valuation at least 50. Hensel's lemma
gives a true root within relative valuation 49. In row 15 the roots
of the $d_i$ are units. The code checks that the error in each
$A-B$ has valuation more than two above that of the result, so the
class is stable.

In row 8 even relative precision 48 suffices. The two numerator
factors in $h$ have valuation one, so $h$ has valuation $-2$ with
absolute precision at least 45. Its ordinate has valuation $-3$,
with absolute precision at least 42 by taking a square root of the
cubic. The secant denominator $h-\lambda$ has valuation $-2$ and
the numerator valuation $-3$. The squared slope and resulting
abscissa therefore have absolute precision at least 40. The three
shifted abscissas are checked to have valuations of absolute value
at most two. Dividing by units and taking their roots retains absolute
precision at least 35. The coefficients $a,b$ have valuations at
least $-2$, and each evaluated tangent has valuation at most 10.
All retained square classes are consequently exact.

[fisher]: https://doi.org/10.1007/s40993-022-00376-z
