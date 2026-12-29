# A uniform estimate for at most three formal elliptic logarithms

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
This is the interpolation input to the [missing direction](missing.md).
All implied bounds here are effective. We only need a polynomial
bound and make no attempt to give a practical exponent.

We use the auxiliary polynomial and extrapolation method of
[Fuchs and Pham, §§4.4–4.7](https://arxiv.org/pdf/1404.4209).
Their stated semistability hypothesis is inconvenient for a rational
hyperplane on a power of one elliptic curve. We give the argument
needed here, including a dimension reduction in the multiplicity
step. In particular no unspecified dependence on the elliptic
curve, quadratic field or rational prime is used.

## 1. Statement

Let $E:y^2=x^3+ax^2+bx$ be nonsingular with $a,b\in\mathbb Z$,
and let $p\ge5$ be a prime of good reduction for this equation.
Work over $K=\mathbb Q$ or a quadratic field embedded in
$\mathbb Q_p$. Let $1\le r\le3$, let $P_1,\ldots,P_r\in E(K)$
be independent modulo torsion and in the kernel of reduction at the
chosen place, and let $c=(c_1,\ldots,c_r)$ be a nonzero integer vector.
Use the formal logarithm with differential $-dx/(2y)$. Let $H\ge2$
bound
$$
 \log p,\quad \log |\operatorname{disc} K|,\quad
 \log\max(2,|a|,|b|,\|c\|_\infty),\quad
 h(x(P_i)),\quad h(y(P_i)),
$$
where $h$ is absolute logarithmic Weil height.

**Lemma.** For an absolute effectively computable $C$,
$$
 v_p\left(\sum c_i\ell(P_i)\right)\le C H^C.                  \tag{1}
$$
The sum is nonzero by injectivity of the formal logarithm. The use
of points already in the formal group is important.

We first record that any integer combination with coefficients of
absolute value at most $M\ge1$ has coordinate heights
$O(M^2 H)$ when finite. Indeed the duplication map on projective
abscissas is given by two coprime binary quartics of coefficient
heights $O(H)$. Thus $|h(x(2P))-4h(x(P))|\ll H$. For the lower
inequality express the seventh powers of each variable as linear
combinations of the quartics times cubics by inverting the Sylvester
matrix. Its fixed size gives coefficient heights $O(H)$, so the local
inequalities sum to the stated one. Telescope, use the quadratic
canonical height and then the equation for $y$. This argument works
over either field and includes projective infinity.

For $r=1$, the logarithm has valuation $-v_p(x(P_1))/2$, bounded
by the coordinate height times $[K:\mathbb Q]/(2\log p)$.
The integer coefficient adds at most $H/\log p$. For $r\ge2$
assume the result in smaller dimensions. Divide $c$ by its gcd,
at a cost of at most $H/\log p$. Use integral $H$ and increase it
to a sufficiently large absolute constant if necessary. Put
$$
 u=(\ell(P_i))_i,\quad P=(P_i)_i,\quad W=\ker c\subset\operatorname{Lie}(E^r).
$$
Use the same invariant differential to identify all tangent lines
with the ground field. A basis of $W$ consists of
$c_j e_i-c_i e_j$ for $i\ne j$, choosing $c_j$ a $p$-unit.
Denote differentiation in these invariant directions by $\partial$,
with multiindices for iterates.

## 2. Heights of the vanishing conditions

Embed $G=E^r$ by the product of the plane cubics and Segre, with
line bundle $\mathcal L=\boxtimes_i\mathcal O_E(3O)$. On the
$Y\ne0$ chart put $z=X/Y,w=Z/Y$, using homogeneous
coordinates $[X:Y:Z]$. At the identity $z=w=0$,
$$
 F=w-z^3-az^2w-bzw^2=0,\qquad
 \mathcal D=F_w\partial_z-F_z\partial_w.
$$
This is the invariant derivative since $dz/F_w=-dx/(2y)$.
Consider the $(D+1)^r$ independent sections of $\mathcal L^D$
given on these charts by $\prod z_i^{j_i}$, $0\le j_i\le D$,
with denominators homogenized using $Y_i$. They are independent
because each $z_i$ is nonconstant on its own factor.

For coefficients of a linear combination $f$, requiring vanishing
along $W$ at $sP$ to order $T$ means that the derivatives of
orders $<T$ of a local representative along $W$ vanish. One can
impose this by one linear equation per multiindex with row entries
having a common denominator and numerators of logarithmic size
$$
 O\big(D(s+1)^2 H + T(H+\log(D+T))\big).                       \tag{2}
$$
Here and below sizes of algebraic integers bound all complex
embeddings. It matters that the term with $T$ does not have a
factor $s^2$.

To see this, translate each coordinate by $sP_i$ **before**
differentiating at the identity. There is a representative of
this translation near the identity in homogeneous coordinates
by polynomials in $z,w$ of bounded absolute degree, coefficients
of heights $O((s+1)^2 H)$, nonvanishing as a tuple at the identity.
For $s=0$ this is immediate. Otherwise write $sP_i=(A,B)$,
$w=z^3v$, $v=(1-az^2-bzw)^{-1}$. In the chord law put
$$
 R=\frac{1-Bz^3v}{1-Az^2v},\quad
 x'=\frac{R^2-1/v}{z^2}-a-A,\qquad
 y'=R(A-x')/z-B .
$$
Here $R/z$ is the chord slope. Cancel the indicated powers of
$z$ using $v-1=(az^2+bzw)v$ and $w=z^3v$.
In particular $x'=A-2Bz+O(z^2)$. The remaining denominators
are units at the identity and clearing them gives the asserted
representative. The coefficients have the claimed heights by
the first paragraph after (1).

Substitute these polynomials into the homogeneous sections.
The coefficients in each whole row use common denominators
obtained by taking the bounded list of translation denominators
to power $D$. The coefficient sums grow by at most
$\exp(O(D(s+1)^2H))$. Every invariant differentiation now
increases degrees by a bounded amount and multiplies coefficient
sums by at most $O((D+T)\exp(O(H)))$. Evaluation at zero proves
(2). For quadratic $K$ these are at most two rational integer
equations per row after clearing denominators and expanding in
the usual integral basis. Indeed an algebraic number of height
$h_0$ in degree at most two has denominator at most $\exp(2h_0)$,
and the integral basis and its coordinate maps cost at most
$O(H)$ in log size here.

We will also use (2) for the value of the **first nonzero**
derivative of a chosen section with integral coefficients. In
the original chart representative $f$, the only change at this
order is division by the values of the translated $Y$ coordinates
to power $D$, since lower derivatives vanish. They are nonzero
because $sP_i$ is formal. The height bound (2) thus applies
with the added log coefficient bound and $O(\log(D+1))$ for
summation. This avoids assigning a small height to every high
derivative in a fixed chart at a moving point.

## 3. Extrapolation

Choose integers
$$
 D=H^{30},\qquad S_0=H^3,\qquad S=H^4,\qquad
 T=\left\lfloor\frac1{32}(D^r/S_0)^{1/(r-1)}\right\rfloor.
$$
In particular $T/D\gg H^{13}$ and $T\le H^{57}$.
Impose order $2T$ along $W$ at $sP$, $0\le s<S_0$.
There are at most $2S_0(2T)^{r-1}$ integer rows, less than
half the number of columns. Pigeonholing vectors of bounded
nonnegative integer coefficients by their row images gives a
nonzero integral solution with log coefficient bound $O(TH)$,
by (2). In detail, for $n$ columns and row entries at most $B_0$
in absolute value, the box of side $4nB_0+2$ already suffices
when there are at most $n/2$ rows. Call the resulting nonzero
section $f$.

Suppose $v_p(cu)>H^{80}$. We claim that $f$ vanishes along $W$
to order $T$ at $sP$ for every $0\le s<S$.
For any $|\alpha|<T$ consider the chart function
$$
 g(z)=(\partial^\alpha f)(\exp_E(zu)),
$$
where the exponential is componentwise in the formal groups.
On the closed disk $|z|_p\le p^{1/2}$ this is analytic of norm
at most one. Indeed $|u_i|_p\le p^{-1}$ and the exponential
series for the chart functions is obtained by iterating the
integral invariant derivation and dividing by factorials.
Since $1/(p-1)\le1/4$, these series converge there with the
stated bounds. The $W$ derivatives also have integral coefficients.

At $0\le s<S_0$, the first $T$ Taylor coefficients of $g$
have valuations at least $H^{80}-T$. For the coefficient of
degree $k<T$, take the $k$th directional derivative along $u$
at $sP$ and divide by $k!$. Replacing that direction by
$u-(cu/c_j)e_j$ gives zero by the imposed jets. The error before
division is a multiple of $cu$ in $\mathbb Z_p$, by integrality
of the derivatives.

For clarity, interpolate these Taylor coefficients by a polynomial
of degree $<S_0T$. At each node $s$, multiply the prescribed
truncated series by the inverse of
$\prod_{t\ne s}(z-t)^T$ modulo $(z-s)^T$, truncate and multiply
back by that product, then sum over the nodes. This costs at most
$2S_0T\log_p S_0$ in coefficient valuation by expansion of the
negative powers, and evaluating on the larger disk costs at most
$S_0T/2$ more. Thus the polynomial has norm below $p^{-S_0T}$
there. The difference with $g$ is divisible analytically by
$\prod_{s<S_0}(z-s)^T$ and has norm at most one. By
multiplicativity of the disk norm, the quotient has norm at most
$p^{-S_0T/2}$. Consequently on the unit disk
$$
                         |g(z)|_p\le p^{-S_0T/2}.
$$
If a required jet at $sP$, $s<S$, fails, take a first nonzero
derivative there. Its height is $O(TH+DS^2H)=O(TH)$ by §2.
The product formula in degree at most two contradicts the last
display for large $H$. This proves the claim.

## 4. A multiplicity argument with a possible short relation

Work now over $\mathbb C$. The jet equalities are algebraic,
so hold after this change of field. Write
$M=\lfloor(S-1)/r\rfloor$, $t=\lfloor(T-1)/r\rfloor$.
For $0\le i\le r$ let $X_i$ consist of $x\in G$ where $f$
vanishes to order at least $1+it$ along $W$ at every
$x+jP$, $0\le j\le iM$. These are descending closed sets,
all containing the identity by §3. Since $X_0$ is proper, two
consecutive sets $X_i,X_{i+1}$ have the same dimension. Take
a component $Y$ of $X_{i+1}$ of that dimension. All $Y+jP$,
$0\le j\le M$, are top-dimensional components of $X_i$.
Write $c'=\operatorname{codim}Y$.

Here are details on degrees and multiplicities. Each $X_i$ is
the common zero set of sections of $\mathcal L^{2D}$,
independently of the jet order. Indeed for any section $f'$ of
$\mathcal L^D$ the product
$$
                      f(x+y)f'(x-y)
$$
is a section of $\mathcal L^{2D}\boxtimes\mathcal L^{2D}$
in $(x,y)$. On one elliptic factor this line bundle identity
follows by taking the divisor of the difference of the two
abscissas, with zero divisors the diagonal and antidiagonal
and double poles on the two origin fibers. Take the third
power and then the product over factors. Thus taking the indicated
jets in $y$ at $jP$ gives sections in $x$ of the asserted degree.
As $f'$ varies it can be chosen nonzero at $x-jP$, giving
exactly the desired zero set. At a point of any of the displayed
translates of $Y$, these defining sections still vanish along
$W$ to order at least $t$, by the extra orders in $X_{i+1}$
and the product rule in both variables.

Intersect $c'$ general linear combinations of the defining
sections. The base locus has codimension $c'$, so these intersect
properly by successively avoiding the finitely many components
of smaller codimension. The resulting total degree is
$(2D)^{c'}\deg G$ by Bézout, with $\deg G=r!3^r$.
In particular $\deg Y\ll D^{c'}$. If $W$ projects onto the
normal space of $Y$ at a general point, each displayed translate
counts with multiplicity at least $\binom{t+c'-1}{c'}$.
Indeed each equation belongs generically to the $t$th power
of the ideal of that component. A lowest nonzero normal form
of degree below $t$ would be detected by differentiating along
$W$ since it surjects onto the normal space. The regular local
ring at the component modulo that ideal power has the indicated
length, a lower bound for the intersection length.

For a point component surjectivity fails, but $\dim W=r-1$
still gives multiplicity at least $\binom{t+r-2}{r-1}$ by
restricting the local quotient to the smooth formal leaf
along $W$. In characteristic zero we may do this in analytic
logarithm coordinates. The $M+1$ points are distinct as $P$
is nontorsion. This would give $ST^{r-1}\ll D^r$, impossible
since $ST^{r-1}/D^r\gg H$. For a positive dimensional component
with surjectivity we would have $t^{c'}\ll D^{c'}$, also impossible.

Thus $Y$ has positive dimension and its tangent spaces at general
points are contained in the invariant hyperplane $W$. The morphism
$G\to E$ defined by $c$ is constant on $Y$, since its differential
vanishes there. Cut $Y$ down by hyperplanes to an irreducible
curve of degree $\ll D^{c'}$ and normalize it. Let $f_i$ be its
maps to the factors $E$. At least one is nonconstant, and their
degrees are $\ll D^{c'}$ by the product polarization.

On $\mathbb Z^r$, define $q(n)$ as the degree of the line bundle
$(\sum n_i f_i)^*\mathcal O_E(O)$. This includes the case of a map
constant at $O$ and gives a nonnegative quadratic form. The same line bundle identity
above gives the parallelogram law. Its matrix has half-integral
entries bounded by $O(D^{c'})$ by Cauchy–Schwarz. This matrix
is nonzero, and annihilates $c$ since $q(c)=0$. Twice a nonzero
row gives a nonzero integer vector $v$ with
$$
                cv=0,\qquad \|v\|_\infty\ll D^{c'}.
$$

## 5. Dimension reduction

Choose $j$ with $v_j\ne0$. Replace the points by
$Q_i=v_j P_i-v_iP_j$ for $i\ne j$. These $r-1$ points are
independent modulo torsion and still formal. Their coordinate
heights are bounded by a fixed polynomial in $H$ by §1.
At least one remaining $c_i$ is nonzero, and
$$
            \sum_{i\ne j} c_i\ell(Q_i)=v_j\sum_i c_i\ell(P_i).
$$
The induction hypothesis bounds the valuation on the left by
a polynomial in $H$, as required. If the supposition in §3 fails
we already have the bound $H^{80}$. All dimension and degree
constants above are absolute for $r\le3$, and every threshold
comes from polynomial inequalities with effective constants.
This completes the proof.
