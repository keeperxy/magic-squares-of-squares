# Local and global classes for the two Prym isogenies

Use the notation of [the halving proof](prym.md). We establish its
four local assertions. The [finite calculations](prym-computation.md)
supply the field data and the exact dyadic witnesses used below.

## 1. Kummer classes by evaluation

Here is the rule for $\pi\colon C\to H$. Interchange the two covers
for the rule on $C'$. Temporarily write the six branch points on $H$
as $B_i$ and their ramification points on $C$ as $R_i$.
The corresponding abscissas are the six roots of $g$.

Over an algebraic closure, a two-torsion element of $P$ has a
degree-zero representative $D$ disjoint from the ramification, with
$$
      2D=\operatorname{div}m,\qquad
      \pi_*D=\operatorname{div}F,\qquad F^2=N_{C/H} m
$$
after a constant adjustment. Attach to it the six signs
$F(B_i)/m(R_i)$ up to simultaneous change of sign. Replacing $D$ by
$D+\operatorname{div}u$ multiplies $F$ by $Nu$ and $m$ by $u^2$,
so the signs are well-defined. This gives a homomorphism trivial
on $K$ by taking pullbacks from $H$.

It is useful to describe certain representatives meeting the
ramification. For any two indices $i,j$, choose a divisor $E$ on $H$
with
$$
              B_i+B_j+2E=\operatorname{div}F.
$$
This is possible over the algebraic closure by divisibility of the
Jacobian. Then $D=R_i+R_j+\pi^*E$ represents a point of $P[2]$.
In this formula one can take $m=\pi^*F$. Moving $D$ away from
ramification changes the ratio by $\iota u/u$, which specializes
to $-1$ where $u$ has odd order and to $1$ where it has even order.
Thus the sign vector changes sign at exactly $i,j$. These pairs
generate the even sign vectors modulo simultaneous sign change, a
group of order 16. Since $|P[2]/K|=16$, the sign map identifies this
quotient with that group.

Under $\alpha$ this identification is the usual description of
$K'=\pi'^*J_{H'}[2]$ by even subsets of the roots of $g$ modulo
complement. Indeed the pair of points on $C'$ associated to $R_i$
is the pullback of the Weierstrass point over $t(B_i)$, as follows
also by specializing the correspondence. The image of $\pi^*E$
is linearly equivalent to $(\deg E)\pi'^*F'$ for a hyperelliptic
fiber $F'$ on $H'$. Indeed the two points above a generic point of
$H$ give together the full fiber on $C'$ above its $t$-coordinate.
Here $\deg E=-1$, giving the required fiber subtraction. The same holds for
$\beta$ with the roots of $f$. In particular the branch labels
on either cover agree with the labels of the two-torsion downstairs
on the other cover.

For $X\in P(k)$ represented by a divisor $D$ over $k$ disjoint from
ramification, take $F$ over $k$ with $\pi_*D=\operatorname{div}F$.
The class $\delta_\beta(X)$ is given by the signs of Galois action
on a choice of square roots of the six $F(B_i)$, up to simultaneous
sign. In fact take a half of $X$ in $P$ with representative $D_0$
and write
$$
   2D_0=D+\operatorname{div}m,\qquad
   \pi_*D_0=\operatorname{div}F_0,\qquad F_0^2=F\,Nm.
$$
Use $F_0(B_i)/m(R_i)$ as the roots. The preceding sign calculation
applied to the Galois differences of $D_0$ gives the assertion,
since $\alpha[D_0]$ is a $\beta$-preimage of $X$.
In particular the product of the six values is a square in $k$.

The entries as square classes are understood up to one common scalar.
They are determined by the cocycle class. Indeed a coboundary changes
the chosen roots by a sign vector, and a remaining simultaneous
Galois sign is a quadratic character of $k$, corresponding to such
a scalar. When there is a rational branch point, division by its
value loses no information. To see the last statement, if all
ratios are squares in their fields, the roots after removing the
scalar form an invariant tuple up to fixed choices of signs. An
odd choice of signs may be made even by toggling the rational
branch index. Hence in this case the cocycle is a coboundary.

If $D$ meets a ramification point with coefficient one and $F$ has
a simple zero there, use the value of $F/(-j)$ at the branch
point. This is the adjustment by the norm of $1/z$ when moving the
divisor, up to a local square. Here the abscissa is a local parameter
downstairs and $j$ has a simple zero. Thus one may evaluate by the
ratio of first derivatives, with a minus sign. The same rule with
$j'$ applies on the other cover.

### Rational divisors

The curve $C$ has rational ramification points. For $C'$ one can
also use rational divisors to represent the points of the Jacobian
over $\mathbb Q$ and $\mathbb Q_2$. Here are details of the descent
of divisor classes. At the real place use $t=b_0$, where
$T=24395/64>0$. At the primes dividing $2\operatorname{disc}(f)
\operatorname{disc}(g)$ the [checker](prym-check.gp) exhibits local
points with $y'w'\ne0$. At every other prime $H'$ has smooth reduction
and the six branch sections of $C'$ are disjoint over an unramified
extension. Indeed the abscissas are the roots of $f$, and
$y'=-T/(2t^7)$ there with $t$ a unit. The function $j'$ has vertical
order zero since $g$ is nonsquare modulo the prime and $2$ is a unit.
After removing square factors in each regular local ring the cover
is étale or given by a unit times the parameter of one smooth branch
section. This proves good reduction of the normalized double cover.
Its special fiber is geometrically connected since the cover is
branched. By the Weil bound over sufficiently large finite extensions
and smooth lifting there are local divisors of degree one, using
two consecutive extension degrees. This suffices to kill the
[divisor-class obstruction in the Brauer group][brauer] by restriction
and corestriction. The global obstruction is zero by
[Brauer–Hasse–Noether][hasse].

## 2. Parities away from 2

We use the following local observation at odd primes. Work on the
usual two charts of the hyperelliptic model of the base curve.
Suppose the special fiber is geometrically integral and a branch
point $B$ of the double cover specializes to a smooth point distinct
from all other branch sections. Extend scalars to the local field
of definition of $B$. Suppose the defining function $j$ of the cover
has vertical order zero. In the regular local ring there it is a
unit times a local equation of the branch section times a square
in the fraction field. This follows by unique factorization since
the other horizontal components of odd order are absent there.

For $\pi_*D=\operatorname{div}F$ with $D$ moved away from the
ramification, the valuation of $F(B)$ equals the vertical order
of $F$, up to an even integer. Indeed the other contribution is
the intersection of the horizontal divisor $\pi_*D$ with the
section. For any point of $D$ specializing over that section, the
local equation of the section takes a value of even valuation in
the point field, by the cover equation. Taking norms preserves the
parity. One may also move $D$ away from the other components in
the square factor. Under a ramified extension the vertical order
is multiplied by the ramification index. Thus the parity from
the vertical order is that of a *common rational scalar*. The
same proof applies if an extra fixed divisor in the pushforward
avoids this section on reduction.

In the present application the vertical orders of $j,j'$ vanish at
every odd prime. Both hyperelliptic models have geometrically integral
special fibers there. For $f$ the bad odd primes are $3,1709$, and
the reductions have factors of odd multiplicity. For $g$ the bad odd
primes are $3,5,7,13,17,41,137,1009$ and again the reductions are
nonsquares. The norm formulas in [Sections 1 and 2](prym.md#1-the-curve-needed)
show the asserted vertical orders, since all the norms are primitive
at odd primes.

For the first cover the sections over the roots of $a$ and over
$b_0$ stay smooth and separate from the other branch sections at
every odd prime. For the roots of $c$ the same assertion holds
outside $3,5$. Here is one way of checking these details.

* The sheets over $a,b,c$ have $h$ respectively
  $-(t^4-2t^3+5t^2-4t+4)/(t-2)$,
  $(8t^4-(t^4-2t^3+5t^2-4t+4))/(t-2)$ and $-19t/4-16$.
  At the roots of $b$ use the explicit values at $B_0,B_1$.
  For $a$ the formula reduces to $(199t-494)/25$.
* The only possible singular abscissas on $H$ are $-1$ at 3 and
  $-761$ at 1709. None of the required sections meet them. At 3
  this assertion omits the roots of $c$.
* The roots of $a$ stay distinct, and one goes to infinity at 5.
  The two roots of $b$ meet only at 7 where the $h$ values differ.
  The roots of $c$ are distinct away from $3,5$. Common abscissas
  of $a,b$ lie over $5,13,17,41$ and the two sheets have $q=0,1$.
  Common abscissas of $a,c$ lie over 1009 where $q=0$ forces
  $v=-t/(2-t)\ne0$. Those of $b,c$ lie over 137 where the value of
  $v$ on the $b$ branch is nonzero. These checks use homogeneous
  abscissas at infinity.

For the second cover the sections over roots of $f$ are distinct
away from $3,1709$ at odd primes. They specialize to smooth points
there since $f,g,dg/dt$ have no common root in these reductions.
At 1709, one pair of roots of $f$ coalesces, with the other four
distinct. The primes of $K_f=\mathbb Q[t]/(f)$ at 1709 have
$(e,f_{\rm res})=(2,1),(1,2),(1,2)$ by the discriminant valuation
one and the factorization. After removing the vertical scalar the
two unramified parities vanish. The square norm of the tuple in
Section 1 then forces the remaining parity to vanish too. At 3
the pairs are $(3,1),(1,3)$, by the factorization and Dedekind's
index criterion using $f(-1)=12$. The two parities agree by the
square norm, so multiplication by 3 if necessary removes them.

## 3. Localization for the second cover

Apply Section 1 to $\pi'$ to compute $\delta_\alpha$. The classes
have representatives in $K_f^\times$ of square norm and even
valuation at all odd primes by Section 2. We use the following
facts verified in [the field calculation](prym-computation.md#1-fields).
The field $K_f$ has two dyadic completions of degrees two and four.
The only rational dyadic square class becoming square at both is
the trivial one. Global classes of the indicated support and norm
that become scalar times a square at 2 are already rational scalar
times a square globally.

For completeness, passage to classes up to scalars can lose one
bit of the cocycle. When the values are globally scalar times a
square the remaining cocycle is the Galois difference of a fixed
sign vector, with simultaneous signs disregarded. An even vector
gives zero and all odd vectors give the same possible extra class.
It is $\kappa(e)$ since a half of $e$ is $\infty_+-W$ for any
Weierstrass point $W$ of $H$. This class stays nonzero at 2.
In fact no odd subset of the six roots is invariant up to complement.
An invariant subset has even size by the two factor degrees.
An invariant pair consisting of a subset and its complement, if
interchanged by Galois elements, would give a quadratic character
trivial on every root stabilizer. The corresponding nontrivial
rational square class would become square at both completions.
This proves localization injective even after adjoining $\kappa(e)$.

The two local factors of $f$ also give $\dim K(\mathbb Q_2)=1$.
An even subset cannot be taken to its complement by a permutation
of six letters since it would need size three. Thus the nontrivial
point is represented by the two roots of the degree-two factor
$f_2$ with their Weierstrass points, minus the two infinities.
The pushforward of its pullback has defining function $f_2(t)$.

## 4. Restrictions on the first cover

Apply Section 1 to $\pi$ and divide the branch values by the one
at $B_0$. The fields of the two quadratic pairs are
$$
       K_a=\mathbb Q(i),\qquad K_c=\mathbb Q(\sqrt{-15}).
$$
By Section 2 the component in $K_a$ has even valuations away from 2,
and the one in $K_c$ has even valuations away from $2,3,5$. Each
of these groups of square classes injects into its dyadic image by
[the field calculation](prym-computation.md#1-fields). Denote the latter
images by $U_a,U_c$. The last value over $b_1$ is determined up to
squares by the product condition of Section 1. The rational index
$b_0$ ensures no further ambiguity. Thus localization on the global
image of $\delta_\beta$ is injective. The same finite calculation
with $f_2(t)$ from Section 3 gives $\delta_\beta(K(\mathbb Q_2))=0$.

Write $\rho_0(X)$ for the $K_c$ component of $\delta_\beta(X)$.
For $d$ with $\pi_*d=e$ take a representative $D$ and function
$F$ such that
$$
      \pi_*D=\infty_+-\infty_-+\operatorname{div}F .
$$
Define $\rho(d)$ by the $c$ values of $F$ divided by $F(B_0)$,
again modulo squares. Changing representatives changes these ratios
only by squares by the norm rule of Section 1. The extra fixed divisor
avoids the $c$ and $b_0$ sections at all primes outside $2,3,5$.
Thus for rational $d$ we have $\rho(d)\in U_c$ at 2. Multiplication
of functions gives $\rho(d+X)=\rho(d)\rho_0(X)$.

## 5. Torsion and the terminal points

All local functions invoked below are constructed in
[the polynomial calculation](prym-computation.md#2-four-functions).

* On $H'$ use function 0, whose divisor is $B'_1+B'_2+2E$ with
  $B'_1,B'_2$ the branch points over the two local roots of $f_2$.
  Then $S=[R'_1+R'_2+\pi'^*E]\in P'[2](\mathbb Q_2)$ maps to
  the nontrivial point of $K(\mathbb Q_2)$ under $\beta$ by Section 1.
  Its six values for $\delta_\alpha$ are outside the possible
  localized global classes even up to a scalar. Every other local
  lift of that point in $P'[2]$ differs by $K'(\mathbb Q_2)$.
* The polynomial $g$ has four irreducible factors over $\mathbb Q$
  and five over $\mathbb Q_2$, where $c$ splits. Hence
  $K'(\mathbb Q_2)$ is generated by $K'(\mathbb Q)$ and the pair
  consisting of $b_0$ and the root of $c$ of valuation three. For
  this extra element $S_0$, function 1 on $H$ has divisor
  $B_0+B_c+2E-3\infty_+-3\infty_-$, where $B_c$ is the branch
  point at that root. Put
  $$
           d_0=[R_0+R_c+\pi^*(E-\infty_+-2\infty_-)].
  $$
  This gives $\pi_*d_0=e$ with the function just specified, and
  $\alpha d_0=S_0$ by the incidence description of ramification
  points. Therefore $\delta_\alpha(S_0)=\kappa(e)$ locally.
  Its six classes up to a scalar are trivial, so adding $S_0$ to
  the lift in the previous paragraph cannot remove the obstruction.
  Adding rational torsion cannot remove it either. This proves
  the local torsion assertion. The calculation of function 1
  also gives $\rho(d_0)\notin U_c$.
* For $i=0,1$ the functions numbered $2+i$ on $H$ have divisor
  $B_i+\pi(R_*)+2E$, where the poles are included in $2E$.
  Thus $X_*=[R_i+R_*+\pi^*E]$ belongs to $P(\mathbb Q_2)$ and
  $\alpha X_*=\alpha[R_*-R_i]$ since $2R_i=\pi^*B_i$.
  The evaluations give $\rho_0(X_*)\in U_c$ and Gaussian class
  $3\notin U_a$. This supplies the two terminal obstructions.

[brauer]: https://www.math.canterbury.ac.nz/~b.creutz/Papers/GeneralizedJacs.pdf#page=9
[hasse]: https://ncatlab.org/nlab/files/HuybrechtsLecturesOnK3.pdf#page=390
