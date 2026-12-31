# A genus-eight obstruction for the reciprocal fifth pair

**2026-12-31. Proposed computer-assisted proof, AI-generated and
unrefereed.** This note treats the reciprocal square conditions for
two partial sides of equal share $1/5$, obtained by the
[reciprocal reduction](../third-pair/README.md#3-two-points-on-one-curve)
and the [unit calculation](../third-pair/units.md). It uses the polynomial
reduction and the class-group approach communicated by Christian.
It contains no search for grids and no height bound.

## Statement and normalization

Write
$$
 D=x^2-2,\qquad U=x^2+2,\qquad
 Z=[1]\big((1+\sqrt2)(x+\sqrt2)^{10}\big),
$$
where $[1]$ denotes the coefficient of $1$ in the basis
$1,\sqrt2$. Define
$$
 H_5=\frac{2D^{10}+Z^2}{U},\qquad
 R_5=\frac{H_5-D^9}{2},\qquad S_5=\frac{H_5+D^9}{4}.
$$
Equivalently the numerator in $H_5$ is
$(3D^{10}+[1]((1+\sqrt2)^2(x+\sqrt2)^{20}))/2$
by the quadratic norm. The [model](model.gp) verifies that
$f=S_5$ is monic of degree 18 with $f(0)=256$ and
$$
 4U f= Z^2 + D^9(3x^2-2),\qquad
 R_5(x)=\frac{x^{18}}{2^8}f(2/x).
$$
Thus the two square conditions on $R_5,S_5$ at any nonzero
rational $x$ are precisely the ones below. The scalar in the
reciprocal identity is itself a square.

**Class-group calculation.** For $K=\mathbf Q[\theta]$ with
$f(\theta)=0$ the required assertion is
$$
                \operatorname{Cl}(\mathcal O_K[1/6])[2]=0.       \tag{C}
$$
Equivalently, the four primes above 2 and 3 span
$\operatorname{Cl}(\mathcal O_K)/2$. No regulator, fundamental
unit index or class-group order is needed in the local certificate.
The separate [generation certificate](class.gp) verifies that
the two primes over 2 alone generate the full ideal class group.

**Theorem.** Neither $S_5(x)$ nor $R_5(x)$ is a rational
square at any $x\in\mathbf Q^\times$. In particular there is
no such $x$ with $S_5(x)$ and $S_5(2/x)$ both squares.
For the smooth complete model $C$ of $y^2=S_5(x)$ and its
genus-eight Jacobian $J$ one has
$$
 \boxed{\ C(\mathbf Q)=\{(0,16),(0,-16),\infty_+,\infty_-\},
         \qquad \operatorname{rank}J(\mathbf Q)=6.\ }
$$

The proof first treats the reciprocal pair, then strengthens
the result to a complete determination of rational points.

* The [local descent](descent.gp) together with (C) gives
  $\operatorname{rank}J(\mathbf Q)\le6$.
* A reciprocal pair forces $\operatorname{rank}J(\mathbf Q)\ge7$.
  This [calculation modulo 361](directions.gp) uses five rational
  classes and the two additional directions at zero and infinity.
  It needs no class-group input.
* A [sixth rational class and four residue disks](points.gp)
  give the exact rank and the stronger conclusion in §5.

Run the certificates from the repository root with PARI/GP
2.17.3. The second command includes the five-class calculation.
The first two calculations are short. The last takes several
minutes on a single core.

~~~sh
gp -q -s 128000000 research/fifth-pair/descent.gp
gp -q -s 128000000 research/fifth-pair/points.gp
gp -q -s 256000000 research/fifth-pair/class.gp
~~~

## 1. The even-degree descent

Write $K_k=K\otimes_{\mathbf Q}k$. The two points at infinity are
rational. Use the descent map
$$
 \delta_k:J(k)/2J(k)\longrightarrow
            K_k^\times/(K_k^{\times2} k^\times)
$$
given on degree-zero divisors away from the branch points and
infinity by evaluating $x-\theta$, taking norms from closed points
and multiplying with the divisor multiplicities. The norm down
to $k$ is a square. By [Stoll, *Implementing 2-descent for Jacobians
of hyperelliptic curves*, §5, Lemmas 5.1, 5.6 and 5.7](https://www.impan.pl/shop/en/publication/transaction/download/product/83397#page=13)
the kernel has dimension at most one over $\mathbf F_2$.
It has dimension one if all irreducible factors have even degree
and no quadratic extension of $k$ embeds into every field
factor of $K_k$. The required divisor-class
hypothesis holds since $C$ has a rational point.

For $k=\mathbf Q_p$ with $m$ factors of $f$ all of even
degree, the same lemmas give, since the genus $8$ is even,
$$
 \dim J(k)/2J(k)=m-1+8[p=2].
$$
We need just $\mathbf Q_2,\mathbf Q_3$.

The [field calculation](field.gp) uses the defining polynomial
$G$ of smaller coefficient height provided by Christian and checks an explicit
root $\theta$ of $f$ in the resulting field. Both polynomials
are irreducible. The calculation verifies the integral basis,
signature $(0,9)$ and
$$
 \operatorname{disc}(K)=-2^{35}3^7\cdot1001587\cdot4301395523,
 \qquad
 \operatorname{disc}(f)=2^{346}\operatorname{disc}(K).
$$

**Generation proof for (C).** The [class script](class.gp)
uses the candidate presentation returned by PARI's
$\mathrm{bnfinit}(G,1)$. It has two generators represented
by ideals $\mathfrak g_1,\mathfrak g_2$. For each of the two
primes $\mathfrak p_i$ above 2 the script obtains a candidate
$t_i$ for a generator of $\mathfrak p_i/\mathfrak g_i$
and verifies the equality
$\mathfrak p_i=t_i\mathfrak g_i$ directly by integral-basis
ideal arithmetic. These equalities alone would be insufficient
if further generators were needed.

The call [bnfcertify with flag 1](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#bnfcertify)
certifies that the actual class group is a quotient of the
computed presentation. Thus the indicated generators suffice
unconditionally. The checked identities replace both generators
by primes over 2, so even $\operatorname{Cl}(\mathcal O_K[1/2])$
is trivial. This proves (C) without assuming that the candidate
group of order four has the correct order.

## 2. The local images

At 2 the two factors have $(e,f_{\rm res})=(2,1),(8,2)$.
For a local prime $\mathfrak p$ of ramification index $e$,
record the valuation modulo two and the unit part modulo
squares in $(\mathcal O_K/\mathfrak p^{2e+1})^\times$.
Hensel's lemma makes this exact because a unit congruent to
one modulo $\mathfrak p^{2e+1}$ is a square.
The [certificate](descent.gp) uses these coordinates through
PARI's [idealstar](https://pari.math.u-bordeaux.fr/dochtml/html-stable/General_number_fields.html#idealstar)
and ideallog in the exponent-two quotient.

On the rational square-class group with basis $-1,2,5$ the
two restriction maps have kernels generated by $10$ and $5$,
respectively. The scalar image therefore has dimension three.
In particular there is no common quadratic subfield.
Section 1 gives dimension $9-1=8$ for the image of
$\delta_{\mathbf Q_2}$. Its inverse image in
$K_2^\times/K_2^{\times2}$, including scalars, has dimension
eleven, where here $K_2=K\otimes\mathbf Q_2$.

A basis of that eleven-dimensional space consists of
$$
 -1,\quad 2,\quad 5,\quad -\theta,\quad 2-\theta,\quad
 4-\theta,\quad q_i(\theta)\quad(1\le i\le5).
$$
The last five polynomials and exponents are

| $i$ | $q_i(x)$ | $k_i$ |
| --- | --- | ---: |
| 1 | $x^2+8x+22$ | 12 |
| 2 | $x^2+8x+70$ | 12 |
| 3 | $x^2+4x+10$ | 8 |
| 4 | $x^2+6$ | 12 |
| 5 | $x^2+4x+6$ | 10 |

Here is a direct check of membership. For $t=0,2,4$ one has
$f(t)/256\equiv1\bmod8$. Each $q_i$ is Eisenstein at two.
At its root $\alpha$ with normalized valuation $v(\alpha)=1$
one has
$$
 f(\alpha)/2^{2k_i}-(1+\alpha)^2\in(\alpha)^5 .
$$
Indeed reduction modulo $q_i$ gives a constant coefficient
divisible by 8 and a linear coefficient divisible by 4.
Hensel's lemma applies since $v(2(1+\alpha))=2$.
The conjugate points thus give the norm $q_i(\theta)$.
To make all these divisors degree zero one may subtract the
corresponding number of copies of a point over $x=2^{-m}$
for sufficiently large $m$. Its descent value is scalar
modulo squares by monicity and the integrality of $\theta$.
The certificate verifies rank eleven of the displayed columns,
so these generators exhaust the local image including scalars.

At 3 the factors have $(e,f_{\rm res})=(8,1),(1,10)$.
The scalar $-1$ stays nonsquare in the first residue field
and $3$ has odd valuation in the second field. Thus the
rational square classes inject here too. Section 1 gives
dimension $1-1=0$ for the image modulo scalars. We will
only need the restriction at two.

## 3. Global support and the upper bound

Every global descent class has a representative whose valuations
are all even outside the four primes over 2 and 3.
Here are details including the two large primes of bad
reduction. For an odd prime $p\ne3$, evaluate a closed point
over a finite extension $F/\mathbf Q_p$. If $x$ is nonintegral,
$x-\theta=x(1-\theta/x)$ is scalar times a square locally,
and taking the norm preserves this property. Suppose $x$ is
integral. Wherever its residue meets a simple root, the
other root differences are units, so
$v(x-\theta)=2v(y)$ in that factor over $F$. The valuation
stays even under the norm back to $K\otimes\mathbf Q_p$.
Where the residues differ, the root difference is a unit.

If $p$ divides the discriminant, its exponent is one.
Since $f$ is monic and the field discriminant also has
exponent one, there is just one ramified factor of degree
two and residue degree one, and all other factors have
simple roots after unramified extension. Indeed the index
is prime to $p$ and the different exponent is at least
$e-1$ at each prime. The total norm of the descent value is
a square, so the valuation at this sole remaining factor is
even too. Multiplying by a rational scalar corrects all the
local scalar parities simultaneously, using a product of
finitely many rational primes.

Let $\Sigma$ be the four primes over 2 and 3. Under (C) an
element whose valuations are even away from $\Sigma$ is a
$\Sigma$-unit times a square. Its fractional ideal away from
$\Sigma$ is a square whose square root has class of order
dividing two, hence is principal in the localization.
This step allows **all valuations over 2 and 3**. No separate
parity assertion there is necessary.

By the unit theorem the $\Sigma$-units modulo squares have
dimension $9+4=13$. The certificate exhibits five integral
elements with norms $4,6,59049,1,1$, so each is a $\Sigma$-unit.
Their columns increase the local rank from eleven to sixteen.
Consequently the preimage of the allowed dyadic subspace in the
thirteen-dimensional space has dimension at most eight.
It contains the three independent rational scalars $-1,2,3$,
since $3$ has dyadic class $-5$. Therefore
$$
 \dim_{\mathbf F_2}\operatorname{im}\delta_{\mathbf Q}
             \le 13-5-3=5,\qquad
 \operatorname{rank}J(\mathbf Q)\le5+1=6 .
$$
The five columns need not generate the unit group or any
finite-index subgroup of it.

## 4. The reciprocal pair forces seven directions

Write $I=\infty_++\infty_-$, with signs given by $y/x^9$.
Use the five rational classes in the table. On a quadratic
row the indicated divisor is the sum over both roots minus
$I$.

| Class | Divisor or equation | Ordinate |
| --- | --- | --- |
| $D_0$ | $2(0,16)-I$ | |
| $D_\infty$ | $2\infty_+-I$ | |
| $D_2$ | $x^2=2$ | $4096(1+x)$ |
| $D_3$ | $3x^2=2$ | $Z/(4x)$ |
| $D_6$ | $x^2=-6$ | $4096(1-x)$ |

The three ordinate identities follow by reduction of $f$ modulo
the indicated quadratics. At the last pair of roots, for example,
$f=-33554432x-83886080=4096^2(1-x)^2$.

The curve has good reduction at $19$. Set $N=11359051376$.
The [first-order certificate](directions.gp), justified in
[the interpolation note](interpolation.md), puts all $N D_i$
in the kernel of reduction at $19$. Their directions modulo
$19^2$, divided by $19$, are the following rows over $\mathbf F_{19}$,
using $\omega_j=x^{j-1}dx/y$ for $1\le j\le8$.
$$
 \begin{pmatrix}
 1&16&0&2&4&11&3&4\\
 8&7&6&18&12&13&11&17\\
 4&16&10&11&3&1&18&6\\
 0&0&17&4&6&4&7&13\\
 12&14&17&14&8&4&5&11
 \end{pmatrix}
$$
Together with the first and last coordinate vectors these
have rank seven.

The finite residues where $f$ is a square modulo 19 are
$0,7,8,11,12$. The four nonzero ones are taken by $x\mapsto2/x$
to $3,5,14,16$, respectively, all excluded. A reciprocal pair
must therefore reduce at zero and infinity, in some order.
Change ordinate signs to meet $(0,16)$ and $\infty_+$.
Each new rational point differs from its indicated lift because
the two abscissas are finite and nonzero. The two differences
in $J(\mathbf Q)$ have first nonzero directions proportional
to the first and last coordinate vectors. Indeed at zero use
the parameter $x$, and at infinity use $t=1/x$, where
$\omega_j=-t^{8-j}(1+O(t))\,dt$ on the positive branch.
These are the differentials of the Abel map, so the same
directions hold at any positive depth in the reduction kernel.

For completeness a nonzero first direction at depth $m\ge1$
is the formal coordinate vector divided by $19^m$ modulo 19.
Multiplication by 19 raises the depth by exactly one and
preserves the direction. The linear term is $19X$, the
quadratic term is divisible by 19 since its coefficient is
$\binom{19}{2}$ times the bilinear term of the formal group
law, and all higher terms have depth at least $m+2$.
A nonzero integer relation on the seven classes, examined at
the least depth of its summands, would thus give a nontrivial
linear relation on the seven displayed directions.
This is impossible, proving the lower bound and excluding the
reciprocal pair.

## 5. All rational points

Christian suggested one more class $D_{-3}$, the sum of the
points with $3x^2=-2$ and $y=4096(1-x)/81$, minus $I$.
The [additional certificate](points.gp) checks the ordinate
identity and computes the direction of $N D_{-3}$ as
$$
                  (5,1,14,9,11,11,15,0).
$$
The six rational directions span a six-dimensional space
$W\subset\mathbf F_{19}^8$. This proves the exact rank by §3.
Indeed their middle six columns have determinant $14\bmod19$,
and the following matrix annihilates all six directions,
viewed as column vectors,
$$
 A=\begin{pmatrix}
 1&10&18&16&14&7&18&0\\
 0&10& 8& 5& 4&13& 3&1
 \end{pmatrix}.
$$
Thus $W=\ker A$. The first and last coordinate vectors map to
a basis. Consequently the disks above zero and infinity
contain only the four known rational points. Any further point
in one of them would give a seventh independent direction by
subtracting the known point in that disk, as in §4.

It remains to consider four nonzero finite residues $t$.
Work modulo $361$, writing $P_t=(t,h)$ for the lift in the
table. The same [interpolation argument](interpolation.md)
applies to classes defined over this ring. The degree-two
divisor $2P_t$ has equations
$$
             (x-t)^2=0,\qquad
             y=h+\frac{f'(t)}{2h}(x-t).
$$
The certificate checks $h^2=f(t)\bmod361$ and verifies that
$N[2P_t-I]$ reduces to zero modulo 19. Write $c_t$ for its
direction.

| $t$ | $h$ | $c_t$ |
| ---: | ---: | --- |
| 7 | 126 | $(4,16,15,2,6,9,18,7)$ |
| 8 | 68 | $(3,11,3,9,5,7,13,16)$ |
| 11 | 103 | $(10,17,8,5,17,5,14,0)$ |
| 12 | 7 | $(1,2,17,4,15,17,4,8)$ |

Let $v_t=(1,t,\ldots,t^7)$. In the order of the table,
the four determinants $\det(A v_t,A c_t)$ are $1,11,16,10$
modulo 19. In particular the six directions spanning $W$,
together with $v_t,c_t$, have rank eight in every row.
If a rational point $P$ reduces above $t$, choose its sign so
its ordinate is $h\bmod19$. Then $N[2P-I]$ lies in the kernel
of reduction with direction modulo $19^2$ in the affine line
$$
                         c_t+\mathbf F_{19}v_t .
$$
Indeed variation inside that disk changes $[P-P_t]$ to first
order by the tangent of the Abel map. Its coordinates are
proportional to $v_t$ since $h$ is a unit. Multiplication by
$2N$ preserves this containment. The line is disjoint from
$W$, so the resulting rational class would give a seventh
independent direction, again impossible.

This accounts for every residue disk. The reciprocal identity
then gives the assertion for $R_5$ as well.

**Sharpness of the descent.** The global image in §3 has
dimension exactly five since the rank is six and the kernel
on $J(\mathbf Q)/2J(\mathbf Q)$ has dimension at most one.
In fact the support argument and the five unit constraints
apply to any global square class that belongs to the descent
image at every place. Thus the fake 2-Selmer group also has
dimension five. By [Stoll, Proposition 5.5](https://www.impan.pl/shop/en/publication/transaction/download/product/83397#page=16)
the 2-Selmer group has dimension at most six, hence exactly
six by the Mordell–Weil lower bound.
