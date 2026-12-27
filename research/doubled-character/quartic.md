# Positive sign with $A,D$ at the corners

**Computer-assisted research proof, unrefereed.** This excludes the
positive sign in the last row of the [angular reduction](README.md)
without restrictions on the height or support. The argument gives a
rank-two Jacobian and then uses Chabauty at 11. The
[PARI/GP calculation](quartic-check.gp) verifies the finite data.
It requires version 2.19.0 or later.

## 1. A quartic and two squares

In (3) of the angular reduction we have
$$
                  r(2x-4y^2+2-3y)-s(x+1)=0 .
$$
Set $u=r/(1+x)$, $v=s/(1+y)$, $X=uv$, $Z=u/v$. These are finite
and nonzero. Consider the following homogeneous forms in $(X,Z,W)$.
$$
\begin{aligned}
 A_0&=W^2+XZ,\qquad S=W(X+Z),\\
 Q&=X^2-8XZ+7Z^2+2W(X+Z),\\
 F&=4S^2-A_0Q .
\end{aligned}
$$
Under $x=(1-u^2)/(1+u^2)$, $r=2u/(1+u^2)$ and the analogous
expressions for $y,s$, the left side above is
$2v^2 F(X,Z,1)/(u(1+u^2)^2(1+v^2)^2)$.
On the plane curve $H\colon F=0$, the functions
$$
        A=A_0/W^2,\qquad B=XZ/W^2
$$
must both be squares at the resulting point. Indeed $B=u^2$ and
$A=1+u^2=2/(1+x)$, a square since $U=x+ir$ is a square on the
rational circle. The symbol $A$ here denotes a function on $H$,
independent of the name of the first phase.

We prove that with $W\ne0$ these square conditions allow no rational
points with $XZ\ne0$. Use the following nine points, in this order
throughout. Affine pairs have $W=1$.
$$
\begin{array}{c|ccccc}
       & B_0&B_1&M&N&O\\\hline
 (X,Z)&(0,-2/3)&(2/3,0)&(1,-1)&(-1,1)&(0,0)
\end{array}
$$
$$
\begin{array}{c|cccc}
       & T_0&T_\infty&T_7&T_1\\\hline
 (X:Z:W)&(0:1:0)&(1:0:0)&(7:1:0)&(1:1:0).
\end{array}
$$

## 2. Reduction and Kummer classes

For $F(X,Z,1)$ take its two discriminants in $X$ and in $Z$.
The gcd of their discriminants is
$2^{155}3^3 7^2\cdot3163$. A singular point off the axes would
force a repeated zero in each discriminant. Indeed the leading
coefficients of the cubics are nonzero there in characteristic
different from 7. A triple root makes the discriminant vanish to
order at least two by translation. At a double root the derivative
of the constant term after translation vanishes by singularity, giving
the same conclusion. On either axis the intersections are simple for
the corresponding quadratic outside $2,3$, and the four points at
infinity are distinct simple intersections outside $2,3,7$.

Thus $H$ is a smooth plane quartic of genus three and has good
reduction outside $2,3,7,3163$. At $p=3163$ each discriminant
has linear gcd with its derivative, leaving just one possible
singularity. It is the ordinary node $(762,1780)$, as checked by
the Hessian. The value of $F$ at this integral lift has valuation
one. Hence the model is regular. The special fiber is geometrically
integral, since any decomposition into components of positive degree
would require at least three intersections counted with multiplicity
by Bézout, and the node accounts for only one. Repeated components
would give a positive-dimensional singular locus.

Write $J=\operatorname{Jac}(H)$, $V=J[2](\overline{\mathbb Q})$, and
use the Weil pairing with values in $\mathbb F_2$ in additive notation.
For $k=\mathbb Q$ or $\mathbb Q_p$ denote the Kummer map by
$\kappa_k\colon J(k)/2J(k)\to H^1(k,V)$. It is injective by taking
Galois differences of a half. We use two facts.

* A two-torsion class represented by $D$ with $2D=\operatorname{div}h$
  over $k$ pairs with $\kappa_k([E])$ to give $h(E)$ modulo squares
  for a rational degree-zero divisor disjoint from the support.
  Indeed for $2E'=E+\operatorname{div}m$ the ratio $h(E')/m(D)$
  is a square root of $h(E)$ by Weil reciprocity. Its Galois signs
  give the Weil pairing. Every class here has a rational divisor,
  since $H$ has a rational point, and one can move divisors away
  from finite sets. This also applies over finite extensions. Compare
  [Bruin, Poonen and Stoll on descent by bitangents][bps].
* Kummer classes are unramified outside $2,3,7$, including at 3163.
  In fact over a strict henselization at 3163 the Néron model
  has connected special fiber equal to the degree-zero Picard variety
  of the nodal curve by [Bosch, Lütkebohmert and Raynaud,
  §9.5 Theorem 4][blr5] and [§9.6 Theorem 1][blr6]. It is an extension
  of the Jacobian of the genus-two normalization by one copy of
  $\mathbb G_m$, the choice of gluing across the node. Doubling on
  the special fiber is onto and étale. Hensel lifting therefore
  gives halves over the maximal unramified extension. The same
  argument applies at odd good primes. Also at 3163 the inertia
  invariants $V^I$ have dimension five, since the special fiber has
  $2^5$ points killed by two, each lifting uniquely to two-torsion.

## 3. Twelve lines and a six-element Galois set

The line $W=0$ cuts out $T_0+T_\infty+T_1+T_7$. On $H$ one has
$$
 \operatorname{div}A=2(M+N-T_1-T_7),\qquad
 \operatorname{div}B=2O+B_0+B_1-2T_1-2T_7 .
$$
For the first identity $A_0Q=4S^2$, and $A_0,Q,S$ have no common
zero by smoothness. The zeros of $A_0$ are $M,N,T_0,T_\infty$,
all double. The second follows from the coordinate lines.
The line $L=X-Z-2W/3$ cuts out $B_0+B_1+2T_1$.
The class
$$
             T=[M+N-T_1-T_7]
$$
is nonzero of order two. On the nonhyperelliptic curve $H$ distinct
effective degree-two divisors are never equivalent.

Let
$$
       f(t)=t^6-8t^4-2t^3+18t^2+8t+1,\qquad
       K=\mathbb Q(\theta),\qquad f(\theta)=0 .
$$
The polynomial is irreducible modulo 7. For each of its six roots
$\theta$, the conic $Q+8\theta S+4\theta^2 A_0$ is singular, since
its matrix has determinant $-16 f(\theta)$. Its lines are
$$
\begin{aligned}
 a&=2\theta^2-4,\qquad b=4\theta+1,\qquad
 d^2=D(\theta)=a^2-7,\qquad e=(a-1)b/d,\\
 \ell_{\theta,\pm}&=X+(a\pm d)Z+(b\pm e)W.
\end{aligned}
$$
Here $D(\theta)$ is nonzero and is a nonsquare already in the
degree-two completion of $K$ at 2. Put $E=K(d)$.

On $H$ we have the identity of sections
$$
      A_0\ell_{\theta,+}\ell_{\theta,-}
           =(2S+2\theta A_0)^2 .
$$
The two lines have no common point on $H$. Otherwise both sides
of the identity would vanish there, and the identity with $F$
restored, $(2S+2\theta A_0)^2-A_0\ell_{\theta,+}\ell_{\theta,-}=F$,
would imply singularity. Nor can lines from different pairs share a
point on $H$, as this would force $S=A_0=Q=0$. Consequently all
twelve lines have intersection divisor $2D_\ell$ for some effective
divisor $D_\ell$ of degree two.

Define, for each such line,
$$
      h_\ell=\ell B/L,\qquad t_\ell=[D_\ell+O-2T_1-T_7].
$$
Then $\operatorname{div} h_\ell$ is twice the displayed divisor.
These twelve vectors in $V$ are distinct, and the two in each
pair sum to $T$ by the conic identity. Their pairings with $T$ are
constant by transitivity on roots and invariance under adding $T$.

Let $\Omega$ be the set of six roots. There is a Galois isomorphism
$$
 \mathcal M=T^\perp/\langle T\rangle
     \ \simeq\ \{\text{even subsets of }\Omega\}/\text{complement}.
                                                               \tag{1}
$$
Indeed send an even subset to the sum of the corresponding vectors
$t_\ell$ modulo $T$, choosing either line at each root. The image
is in the left hand side by constant pairing. The kernel cannot
contain a pair by distinctness. If it contains a four-element set,
the conjugates of its complementary pair must be equal or disjoint,
since an intersection of size one would give a kernel element of
size two by symmetric difference. Transitivity would give a partition
into pairs. This is impossible by the factor degrees $1,2,3$ of
$f\bmod11$, since the square of that Frobenius permutation is a
single three-cycle. Thus the kernel of this map from a space of
dimension five to one of dimension four consists precisely of the
empty and the full set. This proves (1).

In fact $\mathcal M$ is a direct summand of the permutation module
$\mathbb F_2^\Omega$. The element
$-\theta^5+8\theta^3+\theta^2-18\theta-4$ squares to $-2$, so the
roots split into two conjugate triples. Each class of (1) has a
unique representative even on both triples. Those representatives
form a complement to the space of functions constant on each triple.

[bps]: https://math.mit.edu/~poonen/papers/genus3.pdf#page=40
[blr5]: https://www.math.stonybrook.edu/~kamenova/homepage_files/Bosch_Raynaud_Neron_Model_tc.pdf#page=274
[blr6]: https://www.math.stonybrook.edu/~kamenova/homepage_files/Bosch_Raynaud_Neron_Model_tc.pdf#page=281

## 4. A localization lemma

We claim that
$$
          J(\mathbb Q)/2J(\mathbb Q)\ \longrightarrow\
          J(\mathbb Q_2)/2J(\mathbb Q_2)
                                                               \tag{2}
$$
is injective. We first specify some local facts used in the proof.

**At 2.** The factor degrees of $f$ are 2 and 4. Since the two
triples are exchanged over $\mathbb Q_2$, or equivalently using
the even-on-each-triple representatives, $\mathcal M^{G_2}$ has
dimension one, generated in (1) by the two-element orbit.
Here $G_p$ denotes a local absolute Galois group. The two-element orbit class lifts
to a $G_2$-invariant vector in $T^\perp$. Indeed the product of the
two $D(\theta)$ for this orbit is a unit congruent to $1\bmod8$.
Thus the product of the chosen square roots $d$ is fixed, so the
sum of the two chosen $t_\ell$ is fixed, since line switches add $T$.

Every invariant vector in $V$ is orthogonal to $T$. To see this,
an element fixing a root in the two-element orbit can exchange its
two lines since $D(\theta)$ is a nonsquare in that completion.
An invariant vector must pair equally with the two lines, whose
sum is $T$. We obtain $\dim V^{G_2}=2$.

**At 7.** Here $\mathcal M^{G_7}=0$ since Frobenius acts by a
six-cycle. In particular $\dim V^{G_7}\le2$. Pairing the local
Kummer group with $T$ by the function $A$ gives two independent
square classes. First $A(T_0)=4/7$, as is seen by expanding
$X=-3W^2/7+O(W^3)$ with $Z=1$. Second, a lift of $(1,2)$ modulo 7
with $X=1$ has $A\equiv3\bmod7$, a nonsquare unit. Indeed
$F(1,2,1)=-21$ and $F_Z(1,2,1)=-61$. Use $O$ as base point
for both evaluations. Since
$$
 \dim J(\mathbb Q_p)/2J(\mathbb Q_p)
       =\dim V^{G_p}+\begin{cases}3&p=2,\\0&p\ne2,\end{cases}
$$
we have equality at 7 and pairing with $T$ is injective on the
local Kummer group. The dimension formula follows from an open
subgroup isomorphic to $\mathbb Z_p^3$ via the formal logarithm
and the kernel and cokernel of doubling on the finite quotient.
Also there exists a $G_7$-invariant vector pairing nontrivially with
$T$, since $(T^\perp)^{G_7}=\langle T\rangle$.

**At 3163.** Inertia is nontrivial on $\mathcal M$. Indeed
$\operatorname{disc}f=-2^9 3^3\cdot3163$ and there is exactly
one double root at this prime, so inertia exchanges two roots.
This transposition acts nontrivially in (1). As $\dim V^I=5$,
some vector outside $T^\perp$ is fixed by inertia, and any inertia
coboundary on $V$ is already a coboundary on $T^\perp$ if it takes
values there. Moreover an inertia coboundary on $V$ with values in
$\langle T\rangle$ is identically zero. Indeed $V/V^I$ has dimension
one and some coboundary has nonzero image in $\mathcal M$.

**Proof of (2).** Represent a class in the kernel by a global
Kummer cocycle $z$. Its pairing with $T$ is a rational square
class unramified outside $2,3,7$, trivial at 2. This class is
positive. On the real affine curve $A<0$ would imply $XZ<-1$
and $Q>0$, using $X^2+2X\ge-1$ and $7Z^2+2Z\ge-1/7$. This
contradicts $A_0 Q=4S^2$. Thus evaluation of $A$ on divisors
away from the exceptional points is positive, as nonreal conjugate
pairs give positive products as well. Of the square classes supported
on $-1,2,3,7$ only $1,-7$ are locally trivial at 2. Positivity
leaves $1$. Hence $z$ takes values in $T^\perp$.

Subtract a global coboundary with values in $V$ so that $z$ itself
vanishes on a chosen decomposition group at 2. Its values remain in
$T^\perp$ since the quotient is trivial as a Galois module.
Project to $\mathcal M$. The resulting class is unramified outside
2 and 3. At 3163 use the coboundary observation above. At 7 inertia
acts trivially on $\mathcal M$ by (1), so the restriction of the
cocycle to inertia factors through its maximal elementary
2-quotient of order two, from tame inertia. Its image is therefore
$G_7$-invariant, hence zero. At other odd good primes inertia is
trivial on $V$ and the original class is unramified.

By the direct summand description and Shapiro's lemma,
$H^1(\mathbb Q,\mathcal M)$ injects into
$H^1(K,\mathbb F_2)=K^\times/K^{\times2}$. The resulting class
has even valuation away from 2 and 3 and is trivial at both
dyadic completions. Indeed the Shapiro map restricts the cocycle
to a root stabilizer and takes its coordinate at that root.
The [field calculation below](#5-field-calculation-and-rank)
shows such classes are trivial. Thus, subtracting a coboundary in
$T^\perp$, we obtain a cocycle $\chi T$ for a quadratic character
$\chi$.

Its restriction to the dyadic group is still a coboundary in
$T^\perp$. It must be zero there since every invariant in
$\mathcal M$ lifts to an invariant in $T^\perp$. At 7 the Kummer
class is zero by injectivity of pairing with $T$ on the local
Kummer group. Pairing with an invariant vector nonorthogonal to
$T$ then shows that $\chi$ itself is zero locally at 7. At 3163 the
last inertia observation shows that $\chi$ is unramified. It is
also unramified at all other odd primes except possibly 3 by good
reduction. The classes supported on $-1,2,3$ inject at 2, so
$\chi=0$. This proves (2).

## 5. Field calculation and rank

The following data are verified by [the calculation](quartic-check.gp).
For the degree-twelve field $E$ the script exhibits $\theta,d$
in the field with defining polynomial
$$
 g=t^{12}-2t^{10}-2t^9+t^8+2t^7+9t^6+2t^5+t^4-2t^3-2t^2+1.
$$
Since $f$ is irreducible and $D(\theta)$ is a local nonsquare,
the two elements generate the field. The prime decompositions at 2,
in pairs of ramification index and residue degree, are $(2,1),(2,2)$
in $K$ and $(2,2),(2,4)$ in $E$. The norm of $D(\theta)$ from
the degree-two completion used above is checked by a resultant.
The monic quadratic approximation divides $f$ modulo $2^{60}$.
The valuation of the resultant with the complementary quotient is
less than ten, so Hensel lifting the two monic factors changes the
coefficients by multiples of $2^{50}$ at least. Indeed the derivative
matrix of multiplication on the coefficient vectors is the Sylvester
matrix up to ordering. This suffices for the stated norm modulo eight.

Both class numbers are one, certified unconditionally by PARI's
`bnfcertify`. Thus classes with even valuations outside the indicated
set of primes are represented by $S$-units. The script uses a torsion
generator, fundamental units and the valuation generators from
`bnfsunit`. For each dyadic prime of ramification index $e_p$, take
the parity of the valuation, remove the uniformizer to that valuation
and use the parity of the cyclic coordinates of the unit modulo the
$(2e_p+1)$-st power of the prime ideal. All the cyclic orders used
are even. This detects squares by Hensel's lemma.

| Field | Rational primes below $S$ | $S$-unit dimension modulo squares | Dyadic rank | Rank after adjoining the two classes below |
|---|---|---:|---:|---:|
| $K$ | $2,3$ | 9 | 9 | |
| $E$ | $2,3,7$ | 14 | 12 | 14 |

Take $\ell=\ell_{\theta,+}$. The image under $h_\ell$ of
$J(\mathbb Q)$ consists of classes in the second row before
adjoining the extra classes. Indeed the image is the restriction
of a Kummer cocycle to $E$ paired with $t_\ell$. Its unramified
property outside the indicated primes follows from Section 2.

For the two extra classes take points $P_i\in H(\mathbb Q_2)$
with $Z$ as in the table, and $X$ a root near $X_0$.

| $X_0$ | $Z$ | $v_2(F)$ | $v_2(F_X)$ | lower bound on $v_2(X-X_0)$ |
|---:|---:|---:|---:|---:|
| 1846 | $-22$ | 14 | 1 | 13 |
| 1101 | $-21$ | 18 | 4 | 14 |

These bounds are the ordinary Hensel inequalities. For both
$P_i$ evaluate $h_\ell(P_i)/h_\ell(M)$ in the dyadic completions of
$E$. Using $X_0$ gives the same square classes. The valuations
of $X_0$ and $X_0-Z-2/3$ are at most two for the rational valuation
$v_2$, hence at most four in either extension with $v(2)=2$.
The line values at the approximations have valuation at most twelve
in that latter normalization. Thus each relative error has valuation
strictly greater than $2v(2)$.

The final column shows two independent obstructions to coming from
the global group. Since the local dimension is five, (2) bounds the
global dimension by three. The nonzero rational two-torsion $T$
therefore gives
$$
                  \operatorname{rank}J(\mathbb Q)\le2 .
$$

## 6. Two logarithms at 11

Use the logarithm on $J(\mathbb Q_{11})$ paired with the basis
$$
             \boldsymbol\omega=(X,Z,1)\,dX/F_Z(X,Z,1).
$$
For the logarithm as a sum of integrals in residue discs see
[McCallum and Poonen][chab]. By adjunction these forms give a regular
basis at 11. In either other affine chart use cyclic permutation
of the coordinates, keeping the three components in the original
order. Interchanging the parameter with the implicit coordinate
introduces a minus sign.

For a cubic $G$ let $n_i$ be the contact orders modulo 11 at the
nine points $P_i$ of Section 1. We use cubics with $\sum n_i=12$
and rational classes
$$
       D_G=\left[\sum n_i P_i-\operatorname{div}_H(G)\right],
$$
where the second term is the intersection divisor. The following
table gives cubic coefficients in the order
$W^3,ZW^2,Z^2W,Z^3,XW^2,XZW,XZ^2,X^2W,X^2Z,X^3$.

| Coefficients | $n_i$ in the order of Section 1 | $(\log D_G)/11\bmod11$ |
|---|---|---|
| $(0,5,0,0,1,1,8,7,6,1)$ | $(0,7,0,0,1,3,0,1,0)$ | $(4,2,10)$ |
| $(8,5,9,10,4,6,1,0,1,0)$ | $(5,0,1,2,0,0,2,2,0)$ | $(6,1,10)$ |

Here is the finite calculation, including the multiple contacts.
In a disc of order $n>0$, choose a parameter $w$ centered at the
rational point, using a local equation with unit implicit derivative.
Write
$$
 G(w)=11 h(w)+w^n U(w),\qquad \deg h<n,\qquad U(0)\text{ a unit},
 \qquad \boldsymbol\omega=\boldsymbol a(w)\,dw .
$$
The contribution to the last column is
$$
                  [w^{n-1}]\,\boldsymbol a(w) h(w)/U(w)
                          \pmod {11}.                         \tag{3}
$$
In fact let $P(w)=\prod_{j=1}^n(w-w_j)$ be the monic Weierstrass
polynomial of $G$. Then $P=w^n+11b(w)$ with
$b\equiv h/U\bmod(11,w^n)$. This follows by comparing $G$ with
its Weierstrass factorization modulo 121. Write $S_m=\sum w_j^m$.
In the formal variable $q$ we have
$$
 -\sum_{m\ge1} S_m q^m/m
   =\log(1+11q^n b(1/q))
   \equiv 11q^n b(1/q)\pmod{121},
$$
since $j-v_{11}(j)\ge2$ for $j\ge2$. The coefficients on the
left tend to zero 11-adically. Applying the formula to the negative
sum of the integrals from 0 to $w_j$ gives (3), even when roots
lie in ramified extensions. The script computes the local equation
through degree $2n-1$ by successive linear correction and uses (3).

The two rows are independent, so the rank bound gives an annihilating
differential whose coefficients reduce to $(10,9,3)$, their cross
product. The corresponding linear form is nonzero at all nine points
modulo 11. Hence each of these discs contains just its given rational
point. Indeed the integral of the differential from the center to
any other rational point in that disc would have to vanish. Its
linear term has strictly smaller valuation than all higher terms,
since the parameter lies in $11\mathbb Z_{11}$ and the differential
has integral expansion with unit constant coefficient.

Finally, enumerating affine zeros of $F\bmod11$ with $A,B$ both
squares or zero gives exactly $(0,0),(0,3),(8,0)$. These are the
reductions of $O,B_0,B_1$. All four points at infinity are also
among our nine centers. Thus an admissible affine rational point
has to equal $O,B_0$ or $B_1$, each with $XZ=0$. This proves the
exclusion.

[chab]: https://archive.math.arizona.edu/wmc/Research/Chabauty.pdf
