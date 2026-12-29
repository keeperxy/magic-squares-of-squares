# Counting through the exceptional curves

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [one-balanced hypotheses](README.md), at all heights and
with arbitrary numbers of primes in the full directions.
The number of primitive proper grids with center root $e\le H$
is at most
$$
 \boxed{\quad H^{2/19+o(1)}\quad\text{for an omitted corner},\qquad
             H^{2/11+o(1)}\quad\text{for an omitted edge}.\quad}
$$
For $m=1$ the edge count improves further to $H^{2/27+o(1)}$.
This argument alone gives no pointwise lower bound of $P^{19/2}$
or $P^{11/2}$ for $e$. The independent [corner certificate](advance-corner.md)
gives a stronger count and a pointwise tenth power there. The argument uses the [half-angle height inequality](../global-gaussian/half-angle.md)
including its uncomputed exceptional equation. We bound the
contribution of **every** fixed proper equation separately. The
constants in this argument are ineffective.

## 1. Outside the exceptional equation

Put $u=\log P/\log e$ and $w_i=\log Q_i/\log e$ for the three
full blocks. Write $r$ for the balanced row, $s_i$ for the full
directions. In the six coordinates of pair products, the vectors
for $s_i$ have Gram matrix with diagonal 6 and off-diagonal $-2$.
The vector for $r$ has squared length 3, and its dot product
with each of the others is
$((r\cdot s_i)^2-3)/2\ge-1$. The fourfold sign moment has
absolute value $1-u$. The three slots ordinary at $P$ have
opposite-pair gcds one, so the single exceptional prime acquires
the full label multiplier of [the half-angle inequality, (1)](../global-gaussian/half-angle.md#1-statement).
Its diagonal contribution is at least $C u^2$, with $C=32$ for
a corner and $C=16$ for an edge. In particular for every
$\epsilon>0$, outside the corresponding proper equation and bounded
height,
$$
 \begin{aligned}
 1+\epsilon
 &\ge 8\sum_i w_i^2-\tfrac53(1-u)^2-2u(1-u)+(3+C)u^2\\
 &\ge 1-4u+(6+C)u^2 .
 \end{aligned}
$$
This gives $u\le4/(6+C)+O(\epsilon)$.
For $m=1$ retain $8u w_z$ on the first line since
$|r\cdot s_z|=3$. Completing the square gives
$$
     1+\epsilon\ge 1-\tfrac43u+(C+2)u^2 .
$$
Indeed $\sum w_i^2+u w_z\ge (1-u+u/2)^2/3-u^2/4$.
This gives $u\le2/27+O(\epsilon)$ for the edge in this case.
For fixed $P$ the [completion bound](../four-prime-endpoints/count.md#1-candidates-and-result)
is $H^{o(1)}$, uniformly. Sum over $P$ up to the indicated power
of $H$. Since $\epsilon$ can be arbitrarily small, it remains to
bound the count on each fixed proper equation.

## 2. Passing to the four block parameters on a curve

Fix any nonzero polynomial in the two normalized offsets.
Take the [physical phases](advance.md#1-putting-the-ordinary-triple-in-one-form)
and fix row signs and orientations, of which there are only finitely
many choices. Work on the rational norm-one torus, writing its
points as Gaussian phases. The four block parameters are
$\beta=\alpha_P/\bar\alpha_P$ and
$\beta_i=\alpha_{Q_i}/\bar\alpha_{Q_i}$ for the three full
directions. We can invert any chosen parameters when also reversing
their rows. The phases $W_j$ are monomials with exponent rows twice
the four sign rows. The map to the $W_j$ is finite since the rows
have rank four. The $W_j$ in turn are finite over the two offsets,
by $W_j-W_j^{-1}=2\mathrm iD_j$. Thus imposing the polynomial and
the grid equations puts the block parameters on finitely many
curves and points over $\mathbf Q$. One can equivalently use real
and imaginary coordinates on each circle.

Pass to the smooth projective normalizations, ignoring finitely
many points. Only geometrically irreducible curves defined over
$\mathbf Q$ need be considered, since distinct conjugate components
meet in a finite set. Every block parameter must be nonconstant on
a curve supporting infinitely many grids. A constant $\beta$ gives
fixed $P$ and hence [finitely many completions](../four-prime-endpoints/count.md#1-candidates-and-result).
A constant full phase fixes its block product and bounds $P$ by
[the unequal-pole argument](../four-prime-endpoints/effective.md#5-three-full-directions-and-one-midpoint).
Here we use the reduced Gaussian denominators, whose norms recover
the block products exactly.

For genus at least two use Faltings's theorem. For genus one, a
single rational point identifies the curve with a fixed elliptic
curve. The abscissa on a fixed Weierstrass model is a rational
function of the block coordinates, hence has exponential height
$H^{O(1)}$ outside a finite set. The Mordell–Weil theorem and the canonical height give
$O((1+\log H)^{r/2})$ possibilities in rank $r$. Indeed on this
fixed curve the canonical height differs from half the logarithmic
abscissa height by a bounded amount and is positive definite on
the free lattice. We need only treat genus zero.

With one rational point take a rational parameter $[u_0:v_0]$ on
the normalization. Write $d_P,d_i$ for the positive degrees of
the four circle maps, using the isomorphism
$$
   [x:y]\longmapsto (x+\mathrm i y)/(x-\mathrm i y)
$$
from the projective line to the projective norm-one conic. Write
$D=d_P+\sum d_i$, $M=\max(|u_0|,|v_0|)$ with coprime coordinates.
Then along the grids on this curve
$$
                P\asymp M^{2d_P},\qquad
                Q_i\asymp M^{2d_i},\qquad e\asymp M^{2D}.       \tag{1}
$$
Indeed use two coprime integral binary forms of degree $d_j$ for
each map. Their values have bounded gcd by the resultant and sum
of squares comparable to $M^{2d_j}$ by compactness. For a primitive
pair $x,y$ the Gaussian numerator and denominator share at most a
factor above two. Thus the number of grids is $O(H^{1/D})$.

There is also a disjointness condition on the **functions**.
No two of the four phases have a zero or pole at the same complex
point of the parameter line. Otherwise the two corresponding sums
of squares of the binary forms have a common nonconstant integral
factor. It has no real projective zero, so its values grow at least
as a positive power of $M$. The bounded cancellations in (1)
would contradict coprimality of the two block products along
infinitely many grids.

## 3. Low degree at the balanced block

For a corner we show $D\ge10$, and for an edge $D\ge16$.
Write $t=\beta$ or its inverse, chosen so that the three oriented
ordinary phases $V_j=r_j W_j^{r_j}$ have poles at each zero of
$t$. The full phases are finite and nonzero there by disjointness.
They are rational functions over $\mathbf Q(\mathrm i)$.
The omitted offset is integral there. The leading coefficients of
the $V_j$ therefore have the ratios of the ordinary multipliers,
namely $1,1,1$ for a corner or $1,1,2$ for an edge. By
[the common-phase expression (1)](advance.md#1-putting-the-ordinary-triple-in-one-form)
these ratios are fourth powers in the residue field times
the relative signs of $r$. Neither $-1$ nor $\pm2$ is a fourth
power over $\mathbf Q(\mathrm i)$. More precisely $X^4\pm2$
are irreducible there. In a factorization into two monic quadratics
with linear coefficients $c,-c$, either $c=0$ and $\pm2$ is a
square up to sign, or the constants are equal and $\pm2$ is a
square. Both are impossible, as is a linear factor.

At an edge the residue field of a zero must therefore have degree
at least four over $\mathbf Q(\mathrm i)$, so $d_P\ge4$. Hence
$D\ge4d_P\ge16$ by [the three-slot bounds](advance.md) and (1).
At a corner with $d_P\ge2$ we have $D\ge7d_P\ge14$ by the same
argument. For $d_P=1$ we may use $t$ as parameter, and the zero
is rational over $\mathbf Q(\mathrm i)$. Thus all three ordinary
signs agree.

In that last case $G>P^8/16$ by [the corner calculation](advance.md#2-a-corner-and-a-sixth-order-cancellation).
For $m=1$ the additional full factor $Q_z$ gives $D\ge10$
immediately. For $m=3$ we have $D\ge9$. The following argument
excludes equality.

## 4. No degree-nine rational family at an all-equal corner

Take $m=3$ and suppose $d_a+d_c+d_d=8$, indexing the full
parameters $X_a,X_c,X_d$ as in the three-slot proof. Put
$T=X_a X_c X_d$. There are signs $r,\epsilon$ such that
$$
 V_j=r t^{-2}X_j^4/T^2\quad(j=a,c,d),\qquad
 V_b=\epsilon T^2 .
$$
Indeed orient the missing row to restrict to the balanced signs
and use its fourth sign $\epsilon$ on $b$ just as in
[the edge product](advance-edge.md#1-five-cases-and-two-phase-equations).
Thus $V_b-V_b^{-1}=2\mathrm i b$. Choose fourth roots of unity
so that
$$
    x=\eta X_c/X_a,\qquad y=\theta X_d/X_a,\qquad x(0)=y(0)=1.
$$
Write $h=x-1$, $k=y-1$, $z=V_a^{-2}=O(t^4)$.
The relations $c=a+b$, $d=a-b$ yield
$$
 \begin{aligned}
 x^4-1-z(x^{-4}-1)&=(V_b-V_b^{-1})/V_a,\\
 y^4-1-z(y^{-4}-1)&=-(V_b-V_b^{-1})/V_a .
 \end{aligned}                                                    \tag{2}
$$
In particular $h,k=O(t^2)$. Neither vanishes identically since
$b$ is nonzero on proper grids. Expanding their sum equation gives
$$
             k=-h-3h^2+O(h^3)+O(zh^2).
$$
Indeed after division by $4(1+z)$ the series on the left of the
first equation is $h+(3/2+O(z))h^2+O(h^3)$ and likewise for $k$.
More precisely
$$
       h+k=-(3+O(z))(h^2+k^2)/2+O(h^3+k^3)+O(h^4).
$$
Here the cubic terms have the same coefficient. Since
$k=-h+O(h^2)$ their sum has order at least four in $h$.
Using $h^2+k^2=(h+k)^2-2hk$ it follows that
$$
   \frac{x+y-2xy}{x+y-2}
       =-1-\frac{2hk}{h+k}=-\frac53+O(t^4).                       \tag{3}
$$

For a polynomial $F$ of degree at most $d$ write
$F^*(t)=t^d\bar F(1/t)$, conjugating the coefficients.
Each $X_j$ has modulus one on $|t|=1$, since the original circle
parameter map of degree one is a real isomorphism. As it has no
zero or pole at zero or infinity, we can write
$X_j=F_j/F_j^*$ with both polynomials of degree $d_j$,
allowing constant complex rescaling. Then
$$
    x+y-2=\frac{N(t)}{F_a F_c^* F_d^*},\qquad \deg N\le8.
$$
The numerator has order at least four at both zero and infinity
as a binary form. At zero this follows from $h+k=O(t^4)$.
At infinity use the same estimate for $1/x+1/y-2$ at zero
and conjugate reciprocity. Thus $N=K t^4$ for a nonzero constant
$K$ by (3) and the nonvanishing of $h$. Taking the reciprocal
conjugate of the last display gives
$$
       \frac{x+y-2xy}{x+y-2}
       =\frac{\eta\theta\bar K}{K X_a}.
$$
By (3), $X_a(t)=\lambda+O(t^4)$ with $|\lambda|=3/5$.
Nonconstancy forces $d_a\ge4$ and likewise $d_c,d_d\ge2$
since both $X_c,X_d$ differ from their initial values by $O(t^2)$.
Hence the degrees are exactly $4,2,2$.

Put $F=\eta X_c=X_a x$. This degree-two circle function takes
the value $\lambda$ at zero with multiplicity two. Thus
$(F-\lambda)/(1-\bar\lambda F)$ is a constant of modulus one
times $t^2$, by its double zero at zero and double pole at
infinity. The coefficient of $t^2$ in $F$ has magnitude
$1-|\lambda|^2=16/25$. But $|T(0)|=|\lambda|^3$. By (2) and
$X_a=\lambda+O(t^4)$ the magnitude of the same coefficient is
at least
$$
          \frac{|\lambda|^3}{4}
                \left(|\lambda|^{-6}-|\lambda|^6\right)>1 .
$$
This is impossible. It proves the claimed degree lower bounds.

In particular the entire exceptional locus contributes at most
$O(H^{1/10})$ for corners and $O(H^{1/16})$ for edges, with constants
depending on that locus. The exponents for corners and edges
are strictly below $2/19$ and $2/27$, respectively. This completes the count.

## 5. A thin case for each choice of a large block

The same argument gives a stronger reduction when one full
block $Q_i$ satisfies
$$
                  P Q_i>\tfrac12\prod_{j\ne i}Q_j .             \tag{4}
$$
In this section the omission is a corner. **All such grids lie
on a fixed proper equation in the offsets.** For $m=1$
there are only finitely many, with the explicit bound $e<2^{1125}$.
For $m=3$ the count up to $H$ is $O(H^{1/11})$ when all three
ordinary signs agree, and $O(H^{1/20})$ otherwise.
These bounds use the [pointwise corner certificate](advance-corner.md)
in addition to the tools of §§1–3.

First let $m=1$ and put $s_j=\log Q_j$, $g=\log P$,
$\delta_j=[j=z]$. The [Vieta recurrence](advance-outer.md#4-the-balanced-row-restricts-the-direction-indexed-by-a)
uses the three heights $g+4s_j+2g\delta_j$, with $g$ a lower
bound throughout iteration. Pair $i$ with each $j\ne i$ and
make three replacements, starting with $i$. We obtain
$$
        s_i\le\tfrac43 s_j+
             (1+\tfrac23\delta_j-\tfrac12\delta_i)g+\log5 .
$$
Adding and using (4) gives
$s_i<6g+3\log5+2\log2$, so
$$
        2^{-216}P^{17}<e<2P^2 Q_i^2<2^5 5^6 P^{14}.
$$
Hence $P<2^{79}$ and the stated bound follows.

For $m=3$, (4) gives $w_i>1/2-u-O(1/\log e)$. Outside the exceptional
equation of §1 at a sufficiently small fixed tolerance, $u<1/5$
for large $e$. In minimizing the first line of the height bound
we thus incur an extra
$$
       8\sum_j(w_j-(1-u)/3)^2\ge
       12(w_i-(1-u)/3)^2\ge (1-4u)^2/3-o(1).
$$
Even taking $C=32$, the
excess above 1 is at least
$$
                (1-20u+130u^2)/3-o(1)\ge 1/13-o(1).
$$
This is impossible for a sufficiently small tolerance. Include
the finitely many remaining bounded-height grids in the proper
equation. Now use §2 on this fixed equation. By §3, $d_P\ge2$
unless the signs are all equal. Comparing the pointwise bounds
against (1) gives $D\ge10d_P$, improved to $11d_P$ for $m=3$
with equal ordinary signs.
This proves the counts.

For example, take $m=3$ with one prime per full direction.
If $r_c=r_d$ and $L_b$ is square, or if $r_c\ne r_d$ and $L_a$
is square, then (4) holds for $i=a$. In the first case use
the ordinary middle and in the second use the exchanged
middle. In both, the two full blocks $Q_c,Q_d$ have opposite
edge signs in these coordinates, one of each type, while $Q_a$
has equal edge signs. Thus $(Q_cQ_d)^2\mid eT$ for some
$0<T<2$ by [the axial construction](advance-outer.md#1-which-center-primes-impose-a-sign).
This proves (4), again requiring only the common sign condition
within each of $Q_c,Q_d$. In particular outside a fixed proper
equation we get a **specified** nonsquare product also for $m=3$.
