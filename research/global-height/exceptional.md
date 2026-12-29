# How to bound the points on the exceptional curves

This is a proposed proof in ordinary mathematics. It uses two results from
the external Lean projects cited below. The projection, bounds on factors,
and treatment of singular rational points are part of the argument here.

Write $h$ for absolute logarithmic height, with natural logs. For a rational
number written in lowest terms, it is the log of the larger of the absolute
numerator and the positive denominator. For the projective class of a
primitive integral vector, it is the log of its largest absolute coordinate.
Write $\|F\|_1$ for the sum of absolute coefficients.

**Proposition.** Let $z$ be nine primitive integer roots of pairwise distinct
positive squares satisfying the Lucas equations in the [overview](README.md).
Set $u=z_1/z_0$ and $v=z_2/z_0$. Suppose a nonzero $F\in\mathbb Z[U,V]$
satisfies

$$
 F(u,v)=0,\qquad \deg F\le B,\qquad \|F\|_1\le 2^B,\qquad B\ge128,
$$

where $B$ is an integer. Then

$$
 h([z]) < (128 B)^{2\cdot 10^{15}+2}.
$$

The bound depends only on the size of one relation. It allows arbitrary
multiplicities in $F$, and does not require the rational point to be smooth.

## 1. The curve through the point

Work over $k=\overline{\mathbb Q}$. Choose an irreducible factor $G$ of $F$
vanishing at $(u,v)$. In the affine chart $z_0=1$, adjoin to
$k[U,V]/(G)$ six roots $W_3,\ldots,W_8$ of the monic equations
$W_i^2=L_i$, in order with

$$
 (L_3,\ldots,L_8)=
 (2-U^2,\ 2-V^2,\ U^2+V^2-1,\ 3-U^2-V^2,\
 1+U^2-V^2,\ 1-U^2+V^2).
$$

Take an irreducible component $C$ containing our normalized point. Every
component dominates $G=0$. Indeed the algebra just constructed is finite
free of rank 64 over the integral base, with squarefree monomial basis.
By going down for flat extensions a minimal prime contracts to the zero
ideal. Thus $C$ is a curve, even if the chosen point lies on several
components. Its coordinate functions will also be denoted $U,V,W_i$.

**Genus input.** The smooth projective model of $C$ has genus at least two.
Here is the precise use of Lavault's work.

1. The factors excluded in
   [SpecialLines.lean](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/Finiteness/SpecialLines.lean#L19)
   divide one of $U^2-1,V^2-1,U^2-V^2,U^2+V^2-2$.
   Each would force two entries at our point to coincide.
2. The lift above is precisely the chart in
   [CarlsonLift.lean](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/Finiteness/CarlsonLift.lean#L12).
   The axis used there is $U$ unless $G$ is vertical, when it is $V$.
   It is transcendental on $C$ by dominance. All nine squared functions
   are nonzero and pairwise distinct in $k(C)$ because this holds at the
   chosen point.
3. These are the hypotheses on the curve in
   [Carlson.high_genus](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/Finiteness/Jalon4.lean#L30).
   The two family hypotheses are discharged by
   [regularity](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/Finiteness/CarlsonRegFinal.lean#L23)
   and [elimination](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/ConditionalFiniteness.lean#L36)
   for the same nine symmetric differentials. The genus
   in that theorem is expressed using large divisors. Riemann–Roch
   identifies it with the genus of the smooth projective model, as in
   [BridgeMordell.lean](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/paper/finiteness_unconditional/stage2_pkg/UnconditionalFiniteness/BridgeMordell.lean#L31).

## 2. A plane model with an equation of bounded size

We bound each of $h(u),h(v)$ separately. Denote the selected function by
$X$, the other by $Y$, and their values at the point by $x,y$. Reorder
$F,G,L_i$ accordingly.

If $X$ is constant on $C$, the function $Y$ is transcendental. Every
coefficient of $F(X,Y)$ as a polynomial in $Y$ vanishes at $x$. Applying
the rational root theorem to any nonzero coefficient polynomial gives
$h(x)\le B\log 2$, also when $x=0$.

Otherwise let $d=[k(C):k(X)]\le64B$. The plane base has degree at most $B$
over $k(X)$ and the six square roots cost at most 64. Put $D=128B$.
For some integer $0\le c\le6\binom d2\le D^2$ the function

$$
 T_c=Y+\sum_{j=1}^6 c^j W_{j+2}
$$

generates $k(C)$ over $k(X)$. For any two of the $d$ embeddings fixing
$k(X)$, equality of the two images is a polynomial condition in $c$ of
degree at most six. It is nonzero because the generators separate the
embeddings. Avoid all these roots. In particular the plane coordinates
$(X,T_c)$ give a birational image of $C$, and the displayed polynomial
function has a rational value $t$ at our point with no division.

To bound an equation, form

$$
 P(X,Y,T)=\prod_{\varepsilon\in\{\pm1\}^6}
 \left(T-Y-\sum_{j=1}^6 c^j\varepsilon_j W_{j+2}\right)
 \quad\text{with }W_i^2=L_i(X,Y).
$$

Independent sign changes in the formal variables before substitution
ensure that only even exponents survive. Thus $P$ has integer coefficients,
is monic of degree 64 in $T$, and has total degree at most 64. Since
$\|L_i\|_1\le5$, taking norms before and after the substitution gives

$$
 \|P\|_1\le(8D^{12})^{64}5^{32}\le 2^{64(5+12D)}.
$$

Now $R=\operatorname{Res}_Y(F,P)\in\mathbb Z[X,T]$ is nonzero. Over
$k(X)$ the polynomial $F$ has positive $Y$-degree. At every root in
$Y$, $P$ remains monic in $T$. The leading coefficient formula for the
resultant therefore gives a nonzero polynomial in $T$, including if
$P$ is independent of $Y$. On $C$ the two polynomials have a common root
after substituting $T=T_c$, so $R(X,T_c)=0$.

The Sylvester determinant uses at most 64 rows from $F$ and $B$ from $P$.
Consequently

$$
 \deg R\le D,\qquad
 \log_2\|R\|_1 \le (B+64)^2+64B+64B(5+12D)\le D^3.
$$

Here $n!\le 2^{n^2}$ suffices. Take a primitive irreducible factor
$H\in\mathbb Z[X,T]$ of $R$ vanishing identically on the image of $C$.
One exists because the function field is a domain. It satisfies
$H(x,t)=0$ and $\deg_T H>0$.

The substitution $(X,T)=(q,q^{D+1})$ preserves the coefficient list up
to inserted zeros for every polynomial of total degree at most $D$.
In particular $H^*$ divides $R^*$ in $\mathbb Z[q]$, by Gauss's lemma.
The leading coefficient of $H^*$ has absolute value at most $2^{D^3}$,
and all its roots have modulus at most $1+2^{D^3}$ by the Cauchy bound
for $R^*$. Multiplying its linear factors gives the useful coarse estimate

$$
 \log_2\|H\|_1=\log_2\|H^*\|_1\le D^3+D(D+2)(D^3+2)\le D^6.
$$

## 3. Two cases for the rational equation

**Absolutely irreducible.** Over $k$ the equation $H$ is a plane model
of $k(C)$ by the separating choice of $c$. The genus input in §1 applies.
Use Sernau's
[effective Mordell theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Mordell.lean#L103)
over $\mathbb Q$, with degree bound $D$, coefficient height bound $D^6$,
field degree one and discriminant one. In particular its
[plane model version](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/New/Corollaries/Mordell/PlaneCurve.lean#L235)
takes the genus of the very function field $k(C)$ used in §1. It bounds coordinates of points
on the plane equation itself, including singular points. Thus

$$
 h(x)\le(15D)^{2\cdot10^8}D^6+(15D)^{10^{15}}
 \le D^{2\cdot10^{15}+1}.
$$

**Geometrically reducible.** The absolutely irreducible factors of $H$
form a single Galois orbit up to scalars by irreducibility over $\mathbb Q$.
For example choose the same monomial order to normalize their leading
coefficients to one. Any orbit product is then rational. Since $(x,t)$ is
rational, it lies on all the conjugates. Hence $H_T(x,t)=0$ as well.
In characteristic zero, $H$ is separable in $T$ over $\mathbb Q(X)$ by
Gauss's lemma. It follows that

$$
 J(X)=\operatorname{Res}_T(H,H_T)\ne0,\qquad J(x)=0.
$$

The second assertion also follows from the polynomial Bézout identity for
the resultant if a leading coefficient drops. There are at most $2D$
rows, with $\|H_T\|_1\le D\|H\|_1$. Thus
$\log_2\|J\|_1\le4D^2+2D(D^6+D)\le D^8$. The rational root theorem yields
$h(x)\le D^8\log 2$. This case needs no estimate for a field of definition
or its discriminant.

## 4. Recovering the primitive vector

Apply the argument twice, selecting $U$ and $V$ in turn. This also covers a
vertical or horizontal component, using the constant-coordinate case once.
Let $q$ be the lcm of the reduced denominators of $u$ and $v$. All six
$q^2 L_i(u,v)$ are integers and rational squares, so $qz_i/z_0$ is an
integer for every $i$. Primitivity gives $|z_0|\mid q$. Conversely
$q\mid |z_0|$, hence $|z_0|=q$. Each pair opposite the center has sum of
squares $2z_0^2$. Therefore

$$
 h([z])\le\tfrac12\log 2+\log q\le\tfrac12\log 2+h(u)+h(v)
 < D^{2\cdot10^{15}+2},
$$

as claimed.
