# A polynomial bound for the logarithmic height

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
With the [three intermediate Hadamard rows](README.md) write
$s=\min_i\alpha_i$. The following strengthens the
[effective bound](effective.md).

**Theorem.** For $s\ge3$ one has
$$
                          \log e=O(s^7)
$$
with an absolute effectively computable constant. In particular
$\sum_i n_i\log P_i=O(s^6)$, since $n_i\le k_i/s$.
This argument uses §§1–2 of the effective proof, replacing its
last section. The estimate does not supply an upper bound on $s$.

## 1. Keeping the first equation small

All degrees and logarithmic coefficient bounds below have effective
absolute constants. For polynomials with Gaussian rational coefficients
use a common Gaussian integer denominator, counting the logarithm
of the larger of its absolute value and the sum of absolute values
of the Gaussian integer numerator coefficients, with a floor of one.
For matrices, use one denominator for the whole family. In products
one can add the bounds, allowing a logarithm of the inner dimension
for matrix entries. Clearing a common denominator specializes over
$\mathbf Z[\mathrm i]$. Heights of numbers are absolute logarithmic
heights.

Here is the elementary small-vector estimate we will use twice.
For a matrix with $n$ columns and rank $r<n$ over $K=\mathbf Q(\mathrm i)$
whose cleared entries have logarithmic bound $B$, there is a nonzero
Gaussian integer kernel vector of logarithmic size
$$
           O\left(1+\frac{r}{n-r}(B+\log(2n))\right).
$$
Keep just $r$ independent rows. For inputs with real and imaginary
coordinates in $[0,Z]\cap\mathbf Z$ the number of images is at most
$(6n\exp(B)Z)^{2r}$ for integral $Z\ge1$. Choose $Z$ to make this
less than $(Z+1)^{2n}$ and subtract two inputs. The same proof with
ordinary integers works for rational equations.

Use [§1 of the effective proof](effective.md#1-a-nonconstant-integral-expression-for-each-unit-interval).
There $L=\lfloor2s-1\rfloor$, $R=12$, $T=12L$. All exponent vectors
have sum of absolute values $O(s)$. Every cancellation coefficient
has logarithmic size $O(s)$ with a common denominator of that
size. Here are details. In expansion (1) of the
[local calculation](README.md#2-an-identity-for-a-whole-unbounded-interval)
all terms needed after removing the initial monomial have total
degree $O(s)$. The $K_j$ and their inverses have integral coefficients
and are bounded on an absolute complex bidisc about zero. Explicitly
on $|X|,|Q|\le 1/256$ their defining iteration is a contraction of
$|K_j-1|\le1/2$ into itself, using $|\beta_j|\le4$, $\delta_j\le16$.
Thus Cauchy's coefficient bound on the smaller bidisc of radius
$1/512$ costs only $\exp(O(s))$ even for powers with exponents
$O(s)$. The initial dyadic factors have both size and denominator
at most $2^{O(s)}$. The bound for $\beta_j$ can also be read from
the ratio of two determinants of the physical forms.

The rank is at most $456L+129$ against $528L-154$ unknowns, so
the first small-vector bound gives a nonconstant integer expression
of coefficient logarithm $O(s)$. At the point in question its
integer level also has logarithm $O(s)$. Subtract that level and
take the norm to $K[a,b]$ on the affine phase surface. This gives
a **nonzero** equation $H(a,b)=0$ of degree and logarithmic size
$O(s)$. Indeed the coordinate algebra is free of rank 16 with basis
the squarefree products of the four $w_j$. Multiplication by
$w_j$ or its inverse has matrix entries of bounded degree and size,
by $w_j^2=2\mathrm iD_jw_j+1$. The norm is a determinant of order
16, nonzero by geometric integrality.

## 2. A plane model and a matrix for each component

Remove repeated factors of $H$ and factors on which some
$1-D_j^2$ vanishes identically. These latter lines contain no
allowed point since one cell would be zero. The degree and
logarithmic size remain $O(s)$. We give the factor estimate used
here and below. A primitive factor over the Gaussian integers of
a polynomial of total degree $d$ and logarithmic size $h$ has
logarithmic size $O(h+d+\log(2+d))$ in two variables. Indeed,
at each unit value of one variable outside the finite set of
degree drops, the one-variable coefficient bound in terms of
Mahler measure is $2^d$ times that measure. Integrating the logs
in the other variable gives the same bound on the Mahler measures
of the coefficient polynomials, then another factor $2^d$ bounds
their coefficients. The one-variable bound follows by factoring
into linear factors and using Jensen's formula, equivalently
the circle average of $\log|z-a|$ is $\log\max(1,|a|)$.
The multivariate measure is multiplicative and at least one for
nonzero Gaussian integer polynomials by successively taking leading
coefficients. The original measure is bounded by the coefficient
sum. Gauss's lemma after clearing denominators gives the assertion.
Making a factor monic when its leading coefficient is constant
costs at most the same order in denominator size.

Use $X,Y$ for $a,b$ in either order. Here $X$ is unrelated to
the local expansion variable. Write $H$ after the removals as a
product of its distinct $K$-irreducible factors. Work separately for each such
factor $H_0$ containing the point, choosing $Y$ so
$d=\deg_Y H_0>0$. Write $l(X)$ for its leading coefficient.
For any actual point with $l(X)=0$, the height of $X$ is $O(s)$
by the polynomial root bound. The specialization $H_0(X,Y)$
cannot vanish identically, by primitivity in $Y$. It bounds
$h(Y)=O(s^2)$, already sufficient. Below, exclude these points.

Use the $K(X)$-algebra
$$
 \mathcal B=K(X)[Y,w_0,\ldots,w_3]/
 (H_0,\ w_j^2-2\mathrm iD_jw_j-1\ (0\le j\le3)).
$$
It is separable of dimension $D_0=16d$, since $H_0$ is separable
in $Y$ and the four radicands do not vanish generically.
A basis consists of $Y^r$ for $0\le r<d$ times the 16 squarefree
monomials. Multiplication matrices for $Y,w_j,w_j^{-1}$ have
polynomial numerators and a common denominator in $X$ of degrees
and logarithmic size $O(s)$. In fact after the quadratic reductions
only a bounded number of reductions of powers of $Y$ are needed,
using powers of $l$.

Choose a separating element $Z$ that is a linear combination of
$Y,w_0,\ldots,w_3$ with integer coefficients of logarithmic
size $O(\log(2s))$. Coefficients $1,t,\ldots,t^4$ work after
avoiding at most $4\binom{D_0}{2}$ integer values by pairwise
comparison of the geometric points of the generic fiber.
Write $P(X,z)$ for the characteristic polynomial of $Z$ cleared
of denominators and made primitive in $K[X][z]$. It is squarefree
and has degree and logarithmic size $O(s^2)$ by the determinant
bound. All its factors have these same bounds. The leading
coefficient in $z$ divides a power of $l$ up to constants.
Zeros of its discriminant give a further exceptional set of
$X$-values of height $O(s^3)$ by the Sylvester determinant of
order $O(s)$. At these values $h(Y)=O(s^4)$.

Outside these exceptional values, each point belongs to a unique
factor $F$ of $P$ irreducible over $K$. At a $K$-point this factor
is absolutely irreducible. Otherwise its distinct absolute factors
are permuted transitively and would vanish together, contradicting
the discriminant condition. The corresponding curve $C$ in the
phase coordinates is geometrically irreducible since $Z$ separates
the geometric generic fiber. More explicitly, over $K(X)$ the map
$z\mapsto Z$ identifies the polynomial quotient by $P$ with
$\mathcal B$, by the distinct eigenvalues. The same identification
holds after specialization at all values still under consideration
and after extension of constants.

Write $W$ for the multiplication matrix of $Z$. Use the matrix
$$
                       U=(P/F)(X,W).
$$
It is zero on all other factors and invertible on the $F$-part.
Its rank is $d_F=\deg_z F$, also at all the retained specializations.
Its entries have common denominator and numerators of degree
and logarithmic size $O(s^2)$, by the bounds on $P/F$, using
at most $D_0$ matrix multiplications and one common denominator.
A Laurent expression $f$ vanishes on the selected curve precisely
when its multiplication matrix times $U$ is zero.

On the smooth projective model of $C$, let $b_Q$ be the four
integer pole orders of $w$ at a boundary point $Q$ and
$t_Q=\max_j|b_{Qj}|$. Then
$$
                            D=\sum_Q t_Q=O(s).
$$
Indeed $t_Q$ equals the largest pole order of the four $D_j$,
hence the maximum pole order of $a,b$. The total is the degree
of the map to the plane curve $H_0=0$ times the degree of that
curve, by pulling back the line at infinity. The map has degree
at most 16. At least three coordinates of $b_Q$ have absolute
value $t_Q$, since any two physical forms span $a,b$.

## 3. Six spaces of monomials

Take the six signed vectors $v=\pm(H_i-\lambda_i e_{o_i})$ at
the actual point, $\lambda_i=1/\alpha_i$. These vectors are used
to prove a bound uniform in their coefficients. For a positive
integer $N$ let
$$
 V_v(N)=\operatorname{span}_K\{w^u:\|u\|_1\le N,\quad u\cdot v\le0\}
          \quad\text{on } C.
$$
All six spaces are in the common space of functions with poles
bounded by $N\sum_Q t_Q Q$, of dimension at most $ND+1$.
For one orientation $v$ take the four functions
$w_j^{-\operatorname{sgn} v_j}$ and the constant. Their pole
divisor, taking the pointwise maximum, has degree
$$
 d_v=\sum_Q \max(0,\max_j(-\operatorname{sgn}(v_j)b_{Qj})).
$$
The functions generate the function field since each $w_j$ is
recovered by inversion if needed. Two generic linear combinations
give a plane curve of degree $d_v$, birational to $C$. Indeed
choose the first with the entire pole divisor, so its map has
degree $d_v$ and is generically separable. The second separates
the points of its generic fiber, by avoiding finitely many linear
conditions over an infinite field. The line at infinity pulls
back to the same divisor. In particular $1\le d_v\le D$.
Counting polynomials in the two functions of degree at most $N$
modulo the single plane equation gives, for $N\ge D$,
$$
                     \dim V_v(N)\ge Nd_v-d_v^2.            \tag{1}
$$

At any $Q$, **at most one** of the six vectors fails to contribute
$t_Q$ to $d_v$. Failure requires matching the signs at all
coordinates with absolute value $t_Q$. There are at least three
such coordinates and distinct oriented Hadamard rows disagree
in at least two slots. In particular $\sum_v d_v\ge5D$.

Set
$$
 q=4D+2\lceil208s\rceil+6,\qquad N=q(12D^2+20).
$$
We claim that unless $M$ is constant on $C$, the sum of the six
dimensions exceeds $5(ND+1)$ by at least $N/(2q)$.
If $\sum d_v>5D$ this follows from (1). In the equality case
every $Q$ misses exactly one contribution, for a vector $v$ whose
four selected functions all have no pole there. If there exists
even **one** such pair $Q,v$ and integral $u$ with
$$
            \|u\|_1\le q,\qquad v\cdot u\le0,\qquad b_Q\cdot u>0,   \tag{2}
$$
then the first $N/q$ positive powers of $w^u$ add that many
independent functions to the plane space counted in (1). They
have distinct positive pole orders at $Q$. This also proves the claim.

### Why there must be a monomial as in (2)

Suppose there is none. Write $v=R-\lambda_i R_o e_o$ with
$R=\pm H_i$ and $o=o_i$. At least two ordinary extreme slots are
different from $o$. Choose one, $j$. For any $k\ne o$ the vector
$R_j e_j-R_k e_k$ has dot product zero with $v$. Failure of (2)
gives $R_k b_{Qk}=t_Q$. Write $R_o b_{Qo}=t_Q-g_Q$.
The test $2R_j e_j-3R_o e_o$ has dot product $3\lambda_i-1\le0$
with $v$, so $0\le g_Q/t_Q\le1/3$.

There is only one possible value of $g_Q/t_Q$ for each label $i$,
even across the two orientations. Otherwise the mediant $a/b$
of two distinct values lies strictly between them with $b\le2D$.
The vector $(b-a)R_j e_j-bR_o e_o$ has dot product $b\lambda_i-a$
with $v$ and $bg_Q-at_Q$ with the branch vector. At the larger
value it works if $\lambda_i\le a/b$, and at the smaller value
use its negative otherwise. Either has length at most $4D$.

Moreover a label with $\alpha_i\le208s$ cannot give $g_Q=0$.
Use $d=\lceil208s\rceil$ and the vector
$dR_o e_o-(d-1)R_j e_j$, whose dot product with $v$ is
$1-d\lambda_i\le0$. Its length is $2d-1<q$ and it has positive
order of pole at a full ray.
Thus at most one label can have a full boundary ray by the
[second-slope comparison](../three-near-full/README.md#5-comparing-the-three-gap-powers).

If all three labels occur, these conclusions contradict the
[four-residue obstruction](effective.md#2-boundary-rays-that-no-complete-curve-can-have).
If a label $h$ is absent, use that same argument with this $h$.
Each zero of the nonconstant $M$ contributes an off-diagonal
column in (3) of that proof. There is no diagonal term to
eliminate. At any full ray the $H_h$ product is a unit.
Thus independence of the same four columns again contradicts
the residue theorem. This proves the claimed dimension surplus.

## 4. A common function and its height

Assume first that $M$ is nonconstant. Choose independent monomial
bases of the six spaces $V_v(N)$, each containing the constant.
Seek an expression in each basis, all six equal on $C$. Impose
also that the constant coordinate in the first basis be zero.
If $n$ denotes the total number of coordinates, the rank of the
equations of equality is at most $5(ND+1)$ by taking differences
with the first expression. Thus $n=O(Ns)$ and the nullity after
the extra equation is at least $N/(2q)-1$, of order at least
$N/s$. Any nonzero kernel vector gives a **nonconstant** common
function, by independence in each basis.

These are linear equations over $K$. Use the multiplication
matrices times $U$ of §2, clear denominators and compare all
polynomial coefficients. Entries have a common denominator and
numerators of degree and logarithmic size $O(Ns)$ since
$N\ge s$, $U$ costs $O(s^2)$ and at most $N$ basic matrices
are multiplied. Common powers of the same denominator for the
basic matrices suffice. The small-vector estimate of §1 now
gives coefficients in $\mathbf Z[\mathrm i]$ of logarithmic size
$$
                       O(s^2\cdot Ns)=O(Ns^3).
$$

At the actual grid point this common function has a Gaussian integer
value $c$. Indeed the six representations certify nonnegative order
at every place over a center prime by the corresponding halfspace
condition. All other places are automatic. At the complex place
each monomial has modulus one, so $\log\max(1,|c|)=O(Ns^3)$.
Let $J$ be the multiplication matrix of the first expression.
Then $(J-cI)U$ has generic rank $d_F$ since the function is
nonconstant on $C$. At the point its rank drops because one of the
$d_F$ distinct eigenlines in the selected factor has zero value,
and all other factors are annihilated by $U$. A generically
nonzero minor of order $d_F$ gives a nonzero polynomial vanishing
at $X$ with logarithmic coefficient size $O(Ns^4)$ after clearing
denominators, by $d_F=O(s)$. Hence
$$
                             h(X)=O(Ns^4)=O(s^7).
$$
Here and in §2 one may use the elementary polynomial root bound
over $K$. At an archimedean place take twice the maximum of one
and the absolute coefficient ratios to the leading coefficient,
and at finite places omit the two. The product formula cancels
the leading coefficient.

It is unnecessary to lose an extra factor of $s$ when recovering
the center from $X$. At each center prime, $X$ is one of the
two corner offsets. It has a pole of order at least $2uk_i(2/3)$,
including when it is the exceptional offset. Thus $h(X)\ge
(4/3)\log e$. This observation also handles every exceptional
$X$-value of §2.

Finally, if $M$ is constant on $C$, its value is a root of the
characteristic polynomial of its multiplication matrix over
$K(X)$. Clear denominators and take any nonzero coefficient in
$X$ of this polynomial in two variables. This gives a univariate
equation for the constant with logarithmic size $O(s^2)$.
Hence $h(M)=O(s^2)$. The orders at the center give
$h(M)=\sum n_i\log P_i$. In the group of smallest slope,
$\log B_i=s n_i\log P_i$, and $e<B_i^{14}$ proves the desired
bound here too.

The proof bounds every allowed point, even when the choice of
halfspaces depends on that point. All polynomial and dimension
estimates are uniform in that choice. In particular there is no
need to enumerate the larger slopes in order to use the bound.

## 5. One explicit constant

For clarity, a generous explicit version is
$$
                  \boxed{\log_2 e < 2^{200}s^7}.
$$
Here are details tracking the losses. In this section all sizes
use base-two logarithms. A size bound $B$ means that after using
the indicated common denominator its absolute value and each polynomial
coefficient sum in absolute value are bounded by $2^B$ (using the coefficient sum for a
polynomial denominator). For a product of $m$ matrices of order $b$ add at most
$m\log_2 b$ to the sum of the sizes. For a determinant of order
$b$ use $b(B+\log_2 b)$. A primitive factor of a cleared
two-variable polynomial of degree $d$ and size $B$ costs at most
$B+2d+2\log_2(d+1)$ by §2. Unless stated otherwise all bounds in
the following list are upper bounds.

1. In (1) of the effective proof each exponent vector has length
   at most $4T+26\le128s$. The starting $Q$ degrees have absolute
   value at most $T$ by using both orientations. Throughout the
   cancellation matrix the series coefficients after removing the
   starting monomial have total degree at most
   $2R+T+(L+1)R\le64s$. The initial dyadic powers have absolute
   exponents at most $256s$ since $|A_j|$ is $1/2,1$ or 2.
   Clearing the common power of two, multiplying by
   $2^{128s}512^{64s}$ from Cauchy's estimate, and adding at
   most 40 terms gives size at most $2^{11}s$ per entry.
   There are at most $2^{11}s$ columns and
   $r/(n-r)\le(456L+129)/(72L-283)<32$. In the box argument
   take $Z=\lceil(6n2^B)^{r/(n-r)}\rceil+1$.
   This gives size $2^{17}s$ for the first vector.
2. The level and the expanded Laurent polynomial each have size
   at most $2^{18}s$. The basic 16 by 16 matrices over the offset
   plane have degree at most one and coefficient sums at most
   eight. Substituting at most $128s$ factors per term, clearing
   the 2 in the imaginary part and taking the determinant gives
   degree at most $2^{11}s$ and size at most $2^{23}s$ for $H$.
   Use size $2^{25}s$ for the cleared primitive factor $H_0$.
3. Both $D_0$ and $D$ are at most $2^{15}s$. In each basic
   multiplication matrix of §2 a basis monomial requires at most
   one quadratic reduction for multiplication by $w_j$ or its
   inverse, and then at most one replacement of $Y^d$.
   With common denominator $l$, use degree at most $2^{13}s$
   and size at most $2^{27}s$ for the numerators and denominator.
   The separating coefficients with $t\le4D_0^2$ allow
   $2^{29}s$ for the size of the matrix of $Z$.
   Before taking primitive parts the characteristic determinant
   has degree and size below $2^{45}s^2$ using $z l I$ for
   the variable term. Allow degree and size $2^{50}s^2$ for
   the primitive polynomial, its factors, and $P/F$, by taking
   each as a primitive factor of the original determinant.
   The Sylvester matrix for the discriminant test has order at
   most $2D_0$, giving size below $2^{70}s^3$ for the resultant
   with the derivative. The evaluation of $P/F$ at the matrix
   of $Z$ costs at most $2^{53}s^2$ in degree and size, using
   one denominator $l^{D_0}$ and summing at most $D_0+1$ terms.
4. We have $q\le2^{18}s$ and $s\le N\le2^{53}s^3$.
   The equations of §4 have degree and size at most $2^{56}Ns$
   before comparison of polynomial coefficients, using
   $l^{N+D_0}$ throughout. There are at most
   $6(ND+1)\le2^{18}Ns$ columns, and the rank to nullity
   ratio is at most $4nq/N\le2^{38}s^2$. The same choice of
   $Z$ in the box argument gives size at most $2^{96}Ns^3$
   for the common-function vector, hence $2^{97}Ns^3$ for
   its value. Use size $2^{99}Ns^3$ for the entries of
   $(J-cI)U$ with the common denominator and $2^{116}Ns^4$
   for its minor. The root bound adds at most one bit to
   the size of a cleared polynomial. This bounds the height
   of $X$ by less than $2^{170}s^7$, including the two simpler
   exceptional tests.
5. For constant $M$, four basic matrix multiplications and one
   characteristic determinant give size below $2^{50}s^2$.
   Thus the bound $\log_2 e<14s\,h(M)$ with heights in bits
   is also within the displayed constant.

## 6. Consequences for exhaustion by height

Set $h=\log_2 e$ and $G=\sum_i n_i\log_2 P_i$. In particular
$$
 \log_2(P_0P_1P_2)\le G\le h/s < 2^{200/7}h^{6/7}.
$$
Every prime exponent in $e$ exceeds $(h/2^{200})^{1/7}$. Also
$\log_2 B_i=h/3+O(h^{13/14})$ for each of the three blocks.
Indeed the [Vieta estimate](../three-near-full/README.md#3-keeping-the-gap-contribution-throughout-vieta-iteration)
is homogeneous after changing logarithm base throughout. It gives
$|z_i-z_j|=O(\sqrt{h(G+1)})$ and the differences of the gap
logarithms are bounded by $G$.

Consequently up to $e\le X$, $X\ge2$, the number of grids in
this case is at most
$$
 O\big(Y(1+\log X)^8\big),\qquad
 Y=2^{2^{200/7}(\log_2 X)^{6/7}}.
$$
This is also an effective candidate count without a prime oracle.
Enumerate triples of nonzero Gaussian integers $\gamma_i$ with
norm product at most $Y$, retaining the allowed coprime bases
$P_i=\mathrm N\gamma_i\ge5$. There are $O(Y(1+\log Y)^2)$ triples:
a norm range $[2^j,2^{j+1})$ has $O(2^j)$ lattice points, and
one can sum over triples of indices with bounded sum. For each
triple the six integers $k_i,n_i$ are bounded by $\log_2 X$.
For each placement and signs use
$$
 w_j=\epsilon_j\prod_i
 \left(\gamma_i/\bar\gamma_i\right)^{2(k_i H_{ij}-n_i [j=o_i])},
 \qquad \epsilon_j\in\{1,-1\}.
$$
Indeed the generators can be oriented for the prescribed poles
and the quotient of two circle squares with equal valuations
is a Gaussian unit that is a square in $\mathbf Q(\mathrm i)$.
This leaves just the displayed two signs per slot. Check the
offset equations and the resulting nine entries directly. This
gives a subpolynomial candidate count as $X$ tends to infinity,
although with the explicit constant in §5 the asymptotic saving
starts far beyond presently practical ranges.

There is also a simultaneous bound on ordinary common divisors.
Let $g$ be the gcd of the two integer corner offsets and let $L_0$
be the product of the four gcds of the roots along the outer
progressions. Explicitly, in the coefficient grid
$e^2(1+ma+nb)$ with $m,n\in\{-1,0,1\}$ these are the lines
$m=1$, $m=-1$, $n=1$, $n=-1$. Then
$$
                g^2+L_0^2\le 2^{4G}.
$$
Indeed $2^{2G}M$ has integral coordinates by its valuations, and
neither coordinate is zero. Since $g$ is prime to $e$ and every
offset numerator is divisible by $g$, the imaginary coordinate
is divisible by $g$. If $p^l$ divides an outer progression gcd,
then $p$ is odd and prime to $e$. Indeed all roots are odd and
an outer progression meets at least two ordinary slots at each
center prime. Modulo $p^{2l}$ one normalized corner offset is $\pm1$
and the other is zero. Both edge offsets are $\pm1$.
Thus three real parts are divisible by $p^l$ by the circle equations,
and the remaining imaginary part is divisible by $p^{2l}$.
Expanding the product shows $p^l$ divides the real coordinate.
The four outer gcds are pairwise coprime by the four distinct
specializations of the corner offsets modulo any odd prime.
The claim follows from the norm.
