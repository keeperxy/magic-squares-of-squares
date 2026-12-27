# A fixed signed triple admits at most three common translations

**2026-12-27. Proposed theorem, unrefereed.** This concerns the
Robertson elliptic-curve formulation, described in
[Bremner, §1][B]. [Long][L] excludes simultaneous multiplication
by an integer of absolute value at least two, even allowing an
arbitrary rearrangement of the output. Here we consider common
translation. The argument works already over $\mathbb Q_2$.

## Theorem

Fix $a\ne0$ and three points $P_1,P_2,P_3$ on
$$
 E_a:\quad y^2=x^3-a^2x .
$$
For each choice of middle index, there is **at most one**
$Q\in E_a(\mathbb Q_2)$ such that $P_i+Q$ are finite, their
abscissas $x_i$ form a nonconstant arithmetic progression with
that middle, and all $x_i,x_i\pm a$ are nonzero squares in
$\mathbb Q_2$. Here $a$ and the three points may themselves be
2-adic. The result applies in particular over $\mathbb Q$.

Thus a given signed Robertson triple from a square admits only
the identity translation preserving the middle, and at most two
further translations allowing a new middle. Even with arbitrary
rearrangement of the nine outputs the three abscissas must form
an arithmetic progression. Indeed symmetry of the multiset of
outputs about its mean forces its third central moment to vanish.
Summing the cubic deviations within each three-term block gives
three times the sum for the three abscissas, since the linear
deviations cancel. Three numbers summing to zero have sum of cubes
three times their product, so one abscissa is the mean. This is
the rearrangement obstruction in [Long][L].

A chain of common translations with the same step, allowing
permutation of the three points and simultaneous negation, therefore
gives at most three different unordered sets of abscissas. Such a
chain has composite of the form $\pm P_{\sigma(i)}+Q$ and the
simultaneous sign can be absorbed by negating the whole output.
For each fixed $m$ the same bound applies to translations following
$[m]$ by using $[m]P_i$ as the input. The theorem does not give a
bound uniform over the **union** of all $m$, or cover chains that
independently change the three signs at intermediate steps.

## 1. An additive coordinate

Write $v=v_2$. Rescale $x,a$ by a common power of four and $y$
by the corresponding power of eight so $v(a)=3$ or 4. Every
admissible abscissa has even valuation and $v(x)\le0$. Indeed,
in an arithmetic progression of three nonzero squares in
$\mathbb Q_2$, dividing out the minimum valuation yields three
integral squares, at least one odd. The opposite sum modulo 4
forces all three odd. They are then all one modulo 8, so the step
valuation exceeds the common valuation by at least three. Apply
this to $x-a,x,x+a$.

On the disk $Z\in\mathbb Z_2$ use
$$
 x=Z^{-2},\quad y=Z^{-3}\sqrt{1-a^2 Z^4},\qquad
 u=\int_0^Z\frac{dZ}{\sqrt{1-a^2 Z^4}}
   =Z+\sum_{j\ge1}\frac{\binom{2j}{j}a^{2j}}{4^j(4j+1)} Z^{4j+1}.
$$
The square root has constant one and $Z=0$ gives the identity.
Each admissible signed point is in this chart, choosing the sign
of $Z$ to match the ordinate. The series is bijective on
$\mathbb Z_2$ by strict contraction of its nonlinear part. Its
inverse has the same degree pattern and degree-$4j+1$ coefficient
in $2^{4j}\mathbb Z_2$, by successive coefficient comparison.
Thus the abscissa as a function of $u$ is
$$
 X(u)=u^{-2}+\sum_{j\ge1} c_j u^{4j-2},
 \qquad c_j\in 2^{4j}\mathbb Z_2 . \tag{1}
$$

This disk parametrization is a group homomorphism in $u$.
Near the identity it follows by integrating the invariant
differential $-dx/(2y)$. The identities extend to the full
closed disk by clearing denominators in the chord formulas.
Indeed both sides then have convergent power series on the
bidisk with identical coefficients at zero. Continuity handles
the excluded chords. The parametrization is injective by the
abscissa and the choice of ordinate.

If the same triple has two admissible translates, the differences
between its points in these additive coordinates are the same in
both translates. Fix the middle point and denote the two increments
from it by $\alpha,\beta$. They are nonzero and distinct. We have
to prove uniqueness of $u$ satisfying
$$
 X(u+\alpha)+X(u+\beta)-2X(u)=0 . \tag{2}
$$

## 2. The valuation of the middle is forced

Write $r=v(u)$ and $d=\min(v(\alpha),v(\beta))$. The three
abscissas themselves are squares in arithmetic progression, so
the observation of §1 gives
$v(u+\alpha)=v(u+\beta)=r$, hence $d\ge r+1$.
Set $w=u/2^r$, $A=\alpha/2^r$, $B=\beta/2^r$ and $l=d-r$.
Thus $w$ is odd and $A,B$ are even. Multiply (2) by $2^{2r}$.
The contribution from the pole in (1) is
$$
 -2(A+B)w^{-3}+3(A^2+B^2)w^{-4}
 +\sum_{n\ge3}(-1)^n(n+1)(A^n+B^n)w^{-n-2}. \tag{3}
$$
The analytic part has coefficients $2^{4jr}c_j$ multiplying
the second differences of $w^{4j-2}$. Its linear terms in the
increments have valuation at least $4+v(A+B)$, and its remaining
terms at least $4+2l$. These bounds apply coefficientwise.

* If the two increment valuations differ, $l\ge2$ would make
  the first term of (3) strictly dominant. Thus $r=d-1$.
* If the valuations agree and $l\ge2$, the quadratic term has
  valuation $2l+1$. The tail has strictly greater valuation.
  Hence $v(A+B)=2l$, giving $r=2d-v(\alpha+\beta)$ and
  $v(\alpha-\beta)=d+1$.
* If the valuations agree and $l=1$, the quadratic term has
  valuation 3 and the tail at least 4. Hence $v(A+B)=2$ and
  $v(\alpha-\beta)\ge d+2$, with $r=d-1$.

The last two cases are distinguished by the valuation of
$\alpha-\beta$. Thus $r$ is fixed, or there is no solution.
When $\alpha+\beta=0$ the linear term is absent and the
equal-valuation cases are impossible.

## 3. At most one odd unit

Multiply the normalized equation by $w^4$. Its first term is now
$-2(A+B)w$, and the quadratic term in the increments is constant.
When $l\ge2$ the linear coefficient has valuation $2l+1$ and
every nonconstant term left in the tail has coefficient of larger
valuation. For $l=1$ the linear coefficient has valuation 2 or 3
according as the increment valuations differ or agree. Again
every term in the tail has larger valuation. The coefficientwise
bounds for the analytic part are also strictly larger in all cases.

On odd units, the difference of two values of every integral
power of $w$, including a negative power, is divisible by the
difference of the inputs in $\mathbb Z_2$. Thus the linear term
strictly dominates the difference between the two equation values
at any distinct odd units. There is at most one solution. This
proves uniqueness of the translated middle point and hence of $Q$.

[B]: https://matwbn.icm.edu.pl/ksiazki/aa/aa88/aa8837.pdf#page=1
[L]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/multiplication-obstruction.tex

## 4. A choice of signs that also excludes reordering

For a primitive square choose the three starting ordinates to agree
modulo 3. This is possible since all nine roots are units there.
For these signs **no translation other than the identity works,
even allowing an arbitrary rearrangement**. More generally, after
multiplication by the same nonzero integer $m$ the old middle is
the only possible middle for a successful common translation.

Here is the local argument. Work at 3 and rescale $a,x$ by a
common even power of 3 so $v_3(a)=1$ or 2. Three nonzero squares
in progression have equal 3-adic valuations, with the step
valuation strictly larger. Indeed, after dividing out the minimum,
a zero middle modulo 3 forces all three terms zero and a unit
middle forces all three to be units. Thus all admissible points
again lie on the disk of §1, now parametrized by $\mathbb Z_3$.
The same series proof works since the degree-$4j+1$ coefficient
of the integral there has valuation at least
$2j-v_3(4j+1)\ge2$ for $j\ge1$, tending to infinity.
For example one may invert by contraction in the restricted
series ring, so all $c_j$ in (1) are divisible by 9 and tend to
zero. In the original primitive coordinates all three initial
additive parameters are units congruent to one another modulo 3
by the choice of ordinates. Scaling multiplies them by a common
factor, as is also seen directly in the integral.

Say the parameters are coherent if after removing their common
valuation they are all congruent modulo 3. For an admissible
progression with coherent parameters, let $u$ be its middle
parameter and $\alpha,\beta$ its two increments. With $v=v_3$
we have
$$
 v(\alpha)=v(\beta)=v(\alpha-\beta)=d>r=v(u),\qquad
 v(\alpha+\beta)=2d-r+1 . \tag{4}
$$
In fact the scaled equation (3), now using powers of 3,
first forces $v(A+B)>\min(v(A),v(B))=l\ge1$. Thus both
increments have order $l$ and opposite leading residues. The
quadratic term then has order $2l+1$. The cubic term has higher
order since $A^3+B^3$ is divisible by $(A+B)3^{2l}$, and
all further terms have order at least $4l$. The analytic part
has order at least $\min(2+v(A+B),2+2l)$. Comparing the first
two terms forces $v(A+B)=2l+1$, proving (4).

The three pairwise differences have equal valuation even after
the common multiplication by $m$. In any admissible translate
all parameters again have equal valuation. They must be coherent,
since otherwise two unit residues coincide and the third differs,
giving unequal difference valuations. But changing the middle
replaces $\alpha+\beta$ by $\alpha+\beta-3\alpha$ or
$\alpha+\beta-3\beta$. The new sum has valuation $d+1$, whereas
(4) requires at least $d+2$. Multiplication adds $v_3(m)$ to
both the difference and sum valuations and leaves this obstruction
unchanged. This excludes reordering. For $m=1$ the result now
follows from the 2-adic uniqueness for the original middle.
