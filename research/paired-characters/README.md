# Two pairs of phase coefficients, with larger weight four

**Proposed computer-assisted proof, 2026-12-27.** This argument is
AI-generated and has not been peer reviewed.

Let $A,B,C,D$ be squares in the group of rational points of the unit
circle, with imaginary parts $a,b,a+b,a-b$ respectively. Suppose those
four numbers are nonzero and pairwise distinct in absolute value.

**Theorem.** There is no relation

$$
 A^{K_1}B^{K_2}C^{K_3}D^{K_4}=1
$$

whose coefficient magnitudes, sorted, are $(1,1,4,4)$ or $(3,3,4,4)$.
The positions and signs are unrestricted.

This excludes both primitive relation types for a magic square of nine
distinct positive squares. It applies to rank-three systems of widths
$(2,2,1,1)$ whose primitive relation has either of these two magnitude
lists, including arbitrary numbers of primes in each group. Other
relations and the general existence problem remain open here.

To pass from a grid with center $e^2$ to the theorem, take its four
opposite offsets divided by $e^2$. The row and column sums give the
displayed pattern, with the corners first. For roots $u,v$ with
$u^2,v^2=e^2\pm D$, the rational circle point
$(u+v+i(u-v))/(2e)$ has square with imaginary part $D/e^2$.
Replacing that square by its negative conjugate if necessary preserves
the imaginary part and makes the phase $1\bmod8$ by the parity
calculation below. This gives the [normalized phases][phases].
Their valuations are twice the local Gaussian indices up to column
signs, so a relation on the signed columns gives a Gaussian unit.
The congruence at 2 makes the unit 1. Dividing a valuation row by
its gcd or grouping equal rows up to sign preserves the relation.

The starting point is Christopher D. Long's
[paired-coefficient note][long]. Its §1 gives the two determinant
identities and §§4–5 already exclude both aligned placements of $3,4$.
The new calculations here address the other aligned ratio and the
mixed placements, including exceptions in **both** heavier columns.
We use odd-degree hyperelliptic curves, explicit descent and local
arguments in the spirit of [Stoll's Selmer group Chabauty][chabauty].

## 1. From paired phases to curves

For two offsets $l_i,l_j$ with phases $U_i,U_j$ and relative coefficient
sign $\epsilon$, put $P=U_iU_j^\epsilon$, $x=\epsilon\Re P$. Expanding
the imaginary part of $P$ gives

$$
 l_i^2+2x l_i l_j+l_j^2=1-x^2.
$$

Do the same for the second pair, with cosine parameter $y$. Invert its
product if necessary so that the two products satisfy $P^m=Q^n$,
where $m,n$ are the respective weights. For $nr+ms=1$ the circle
square $q=P^r Q^s$ satisfies $P=q^n$, $Q=q^m$. Write $z=\Re q$,
$s_0=\Im q$. Thus

$$
 x=\pm T_n(z),\qquad y=\pm T_m(z),\qquad
 (1+z)/2,\ (1-z)/2,\ 1-z^2=s_0^2\ \text{are rational squares}.
$$

Here $T_j$ is the Chebyshev polynomial of the first kind. The two
coordinates of a rational circle point have odd reduced common denominator,
with one numerator divisible by 4 and the other odd. Squaring shows
$z\equiv\pm1\bmod32$ and $8\mid s_0$ in $\mathbb Z_2$. Modulo 3 the
circle consists of $\{\pm1,\pm i\}$, so $z\equiv\pm1\bmod3$. Also
$z\ne0,\pm1$. A real $q$ or a real pair product would identify two
absolute offsets. In particular $1-x^2$ and $1-y^2$ are nonzero squares.

When equal weights occupy corners and edges separately, take the
corners first and call the placement **aligned**. Otherwise take the
smaller weight $k\in\{1,3\}$ first. A corner exchange negates $a-b$,
and negating $b$ exchanges the edges. These operations, allowing phase
inversions, put the light pair at $a,a+b$ and the heavy pair at
$b,a-b$ in every **mixed** placement.

Each pair gives a quadratic form in $(a,b)$ of value one. Write its
matrix as $L/(1-x^2)$ or $R/(1-y^2)$. In the two placements the
numerators are

$$
\begin{array}{c|cc}
 & L & R\\ \hline
\text{aligned}&
 \begin{pmatrix}1&x\\x&1\end{pmatrix}&
 \begin{pmatrix}2+2y&0\\0&2-2y\end{pmatrix}\\[3pt]
\text{mixed}&
 \begin{pmatrix}2+2x&1+x\\1+x&1\end{pmatrix}&
 \begin{pmatrix}1&y-1\\y-1&2-2y\end{pmatrix}.
\end{array}
$$

The difference is isotropic over $\mathbb Q$. Its negative determinant
times $(1-x^2)(1-y^2)$ must therefore be square. Expansion gives

$$
 \Delta_{\rm aligned}=4x^2+y^2-1,\qquad
 \Delta_{\rm mixed}=(1+x-y)^2+4(1+x)(1-y).
$$

In particular, for corner and edge angles oriented as $u\pm v$ and
$w\pm t$, the first condition is exactly that
$4\cos^2(2u)-\sin^2(2w)$ be square, with $mu\pm nw=0\bmod\pi$.

### Aligned curves

Write $u=1-z^2$.

* **Corner weight 4, edge weight $k=1$ or $3$.** Dividing $\Delta_{\rm aligned}$
  by $4z^2$ gives $1-4ku+8(k+1)u^2-16u^3$. Since $X=1/u$ is a square,
  multiplication by $X^3$ gives a finite point on
  $Y^2=X^3-4kX^2+8(k+1)X-16$. Section 3 excludes both curves.
* **Corner weight 1, edge weight 4.** Now $\Delta/4=F(u)$ with
  $F(u)=(1-8u+8u^2)^2-u/4$. Set $X=4/u$ and $H(X)=X^4F(4/X)$.
  Then $X$ is square and $v_2(X)\le-4$. We obtain a point on
  $Y^2=XH(X)$, excluded in Section 5.
* **Corner weight 3, edge weight 4.** As in [Long, §4][long], write
  $r=z^2$. The polynomial $\Delta_{\rm aligned}$ factors as
  $(4r-3)(64r^3-76r^2+17r-1)$. The second factor at $3/4$ is $-4$.
  Every odd prime in the numerator of $4r-3$ must therefore occur to
  even exponent. Denominator exponents are even, and $4r-3\equiv1\bmod8$.
  Hence $1-4s_0^2$ is a positive square. This and $1-s_0^2=z^2$ give
  a point with nonzero ordinate at $X=4s_0^2$ on
  $Y^2=X(X-1)(X-4)$, excluded in Section 3.

### Mixed curves

Negate $q$ if needed so that $y=T_k(z)$. This preserves the circle
square condition since $-1=i^2$, and it leaves $x=\epsilon T_4(z)$
unchanged. Let

$$
 F(z)=z^{\epsilon-1}\big((1+x-y)^2+4(1+x)(1-y)\big).
$$

For the minus sign, $1+x$ is divisible by $z^2$ and $y$ by $z$.
Thus $F$ is a polynomial of degree $d=6$ for minus and $d=8$ for
plus. It must take a square value. We use $Y^2=XH(X)$ as follows.

| $(k,\epsilon)$ | $X$ | $H(X)$ | Local condition |
|---|---|---|---|
| $(1,-)$ | $1/(2(1+z))$ | $X^6 F(1/(2X)-1)$ | $v_2(X)\le-2$ |
| $(3,-)$ | $(1+z)/(1-z)$ | $(X+1)^6 F((X-1)/(X+1))$ | $v_3(X)\ne0$ |
| $(1,+),(3,+)$ | $(1+z)/(1-z)$ | $(X+1)^8 F((X-1)/(X+1))$ | $\lvert v_2(X)\rvert\ge4$ |

In every row $X$ is a nonzero square, and the factor multiplying $F$
is a square. The conditions follow from the congruences for $z$.
The first two rows are settled by rank one in Section 4. For the last
row we work in the two disks at zero and infinity in Section 5.

## 2. The finite descent computation

From the repository root, with PARI/GP 2.19.0 or later, run

~~~sh
gp -q -f -s 128M research/paired-characters/verify.gp
~~~

The [verification script](verify.gp) builds the polynomials from the
substitutions above. Success requires the final line
“All paired-character calculations verified.” The computation uses
certified class groups and units, including a full *bnfcertify* call
with its default flag. It makes no GRH assumption.

We recall the descent inputs to specify exactly what is being checked.
Use $f=H$ in the two cubic cases and $f=XH$ otherwise. Here $H$ is
monic, integral and irreducible. Let $J$ be the Jacobian of $Y^2=f(X)$,
of genus $g$, and $K=\mathbb Q[\alpha]$ for a root of $H$.

### Kummer coordinates

We use the odd-degree 2-descent of [Schaefer][schaefer] and
[Stoll, §4, Lemmas 4.1, 4.3 and 4.4][descent]. Over $\mathbb Q$ and
each completion $L$, it
embeds $J(L)/2J(L)$ into the square classes of $L[X]/(f)$ with square
norm. For a point minus infinity the map is the class of $X(P)-X$
in this algebra, extended by products and field norms for closed
points. At a root one replaces the vanishing coordinate by the
derivative of $f$. In the case $f=XH$ it suffices to keep the $H$
component since the missing component equals its norm modulo squares.
In particular $T_0=[(0,0)-\infty]$ then has class $-\alpha$.

The dimension of $J(L)[2]$ is the number of irreducible factors of
$f$ over $L$ minus one, by the description by branch subsets. For
$L=\mathbb Q_p$ denote this number by $r_p$. The local image has
dimension $r_p+g$ at 2 and $r_p$ at odd $p$, since $J(\mathbb Q_p)$
has an open subgroup isomorphic to $\mathbb Z_p^g$. Over $\mathbb Q$
the dimension is the Mordell–Weil rank plus $\dim J(\mathbb Q)[2]$.

### Where odd valuations can occur

Take $S$ to consist of the primes of $K$ over 2, adding those over 5
for mixed plus. The quotient $\operatorname{disc}(f)/\operatorname{disc}(K)$
is the square of the index of the polynomial order in the full
integer ring of the algebra. The script checks that its prime divisors
are confined to the indicated rational primes.

At any other $p$ all Kummer coordinates have even valuation. Here
are details covering ramification as well. Write $f=\prod h_j$ over
$\mathbb Q_p$. Maximality of the order means that the factors have
coprime reductions in pairs, and a root $\alpha_j$ generates the full
integer ring of its factor. In particular its reduction generates
the residue field, of degree $d_j$. This follows also by reducing the
product of the local integer rings modulo $p$.

Represent a divisor away from the branch points and infinity by the
moving lemma. Consider one point with abscissa $b$ over a finite local
extension $M$ of residue degree $d_M$. If $v_M(b)<0$, it is even by
the monic odd-degree equation. The factors $1-\alpha_j/b$ are units,
so the norm of $b-\alpha_j$ from $M$ has even valuation in each factor.
For integral $b$ at most one $h_j(b)$ can have positive valuation.
That valuation must be even. In this case $d_j\mid d_M$ since the
reduction of $b$ is a root of the residual irreducible polynomial.
Taking norms in the two orders shows that the valuation of the
$j$-th coordinate is $d_M v_M(h_j(b))/d_j$, as required.

Thus a global Kummer class in the retained component belongs to
$K(S,2)$, the classes with valuations even outside $S$. An
$S$-unit basis modulo squares, including $-1$, suffices when the
$S$-class group is trivial. In general the quotient by these units
is the 2-torsion of the $S$-class group, by taking the square root
of the ideal away from $S$. The only nontrivial case here is mixed
$(3,-)$, with $S$-class group of order two. For its generator $I$
the script checks $I^2\mathfrak p=(a)$ at the unique prime over 2
and appends $a$. The functions used are described in the
[PARI number field manual][pari].

### Restrictions and dimensions

At real roots of $f$ in increasing order, the first coordinate must
be positive and the signs at positions $2j,2j+1$ must match. Indeed
an abscissa to the left of the first root or between the roots in
such a pair would give $f<0$. These conditions persist under
multiplication, and complex conjugate points give positive products.
The script isolates the roots and uses Sturm counts for signs. In the
cubic cases it also requires positive norm with even valuation at 2.

At a prime $\mathfrak p$ of ramification index $e$ we record valuation
parity and the unit part modulo squares using
$(\mathcal O_K/\mathfrak p^{2e+1})^\times$. This precision is sufficient
by Hensel's lemma. When imposing a full local condition, the script
exhibits the required number of independent local classes. The entries
in this table are abscissas or monic polynomials giving all the
abscissas of one divisor.

| Curve | Prime | Local divisors used |
|---|---:|---|
| Both cubics | 2 | $-27$ |
| Mixed $(1,-)$ | 2 | $-3,4,5,X^2-11X-5,X^2-10X-3$ |
| Mixed $(3,-)$ | 2 | $1,4,X^2-6X+1,X^3-21X^2-125X-423$ |
| Mixed $(1,+)$ | 5 | $-5,-10$ |
| Mixed $(3,+)$ | 5 | $0,-10,10,-22$ |

For a polynomial $l$, the script checks that $f(X)\bmod l$ is square
in every factor over the local field. Taking one ordinate in each
factor gives the Kummer class $(-1)^{\deg l}l(\alpha)$. For the
abscissa zero use $T_0$. Full dimension proves that the displayed
columns span the local image. Membership is checked by annihilating
the columns with the left kernel over $\mathbb F_2$.

Let $C$ be the subspace of $K(S,2)$ allowed by the real restrictions
and **only** the full local conditions in this table. It contains the
global Kummer image. The verified dimensions are

| Curve | $\dim K(S,2)$ | $\dim C$ |
|---|---:|---:|
| Aligned $(4,1)$ | 3 | 0 |
| Aligned $(4,3)$ | 4 | 0 |
| Aligned $(1,4)$ | 6 | 4 |
| Mixed $(1,-)$ | 6 | 2 |
| Mixed $(3,-)$ | 6 | 2 |
| Mixed $(1,+)$ | 9 | 7 |
| Mixed $(3,+)$ | 11 | 6 |

## 3. The elliptic curves

The two irreducible cubics have rank zero by Section 2. Their good reductions at
3 and 5 have orders $(2,3)$ and $(1,8)$ respectively, by direct
counting. At these odd primes the kernel of reduction is torsion-free
by the formal logarithm. The two orders in each pair are coprime,
so only infinity is rational. This excludes the aligned cases with
corner weight four.

For completeness, on $Y^2=X(X-1)(X-4)$ retain the Kummer coordinates
at 0 and 1. Off the branch points the first class is 1 or 2, and the
second belongs to $\{\pm1,\pm3\}$ modulo squares. Indeed $X$ is
positive, denominator valuations are even, and a prime occurring
to odd positive valuation in one factor must divide a difference
of roots involving that factor. If $X=2r^2/s^2$ in coprime integers,
then

$$
 (Ys^3/(2r))^2=2r^4-5r^2s^2+2s^4.
$$

The right side is $7\bmod8$ for two odd inputs and $2\bmod4$
otherwise. Thus the first class is 1. The four points of order
dividing two already realize all four allowed images, by the
derivative rule. This gives rank zero and excludes order four.
The good reduction at 5 has eight points by direct count, excluding
odd torsion. This proves the aligned $(3,4)$ exclusion.

## 4. Rank one for the mixed minus signs

Each of these genus-three Jacobians has one dimension of rational
2-torsion. The bound $\dim C=2$ gives rank at most one. For any prime
$p$ the abelian logarithms of rational points on the Jacobian therefore
span at most a line over $\mathbb Q_p$. We evaluate them using
regular differentials on the curve, identified by pullback under
$P\mapsto[P-\infty]$. In a smooth residue disk based at a point the
logarithm of the difference is given by the termwise local integral.
See [Stoll, §3][chabauty] for the formal group argument, including at
bad reduction.

### A parameter at infinity

For $Y^2=XH(X)$ write $r=1/X$, $B(r)=r^{2g}H(1/r)$ and
$t=X^g/Y$. With $w=Y/X^{g+1}$ we have $w^2=rB(r)$, smooth at
$(0,0)$ since $B(0)=1$. Here $t=w/B(r)$ is a regular parameter and
$r=t^2 B(r)$ determines a series in $t^2$ with integral coefficients.
For $0\le j<g$,

$$
 \omega_j=\frac{X^{g-1-j}dX}{2Y}
          =-\frac{r^j\,dt}{1-t^2 B'(r)}.                       \tag{1}
$$

The integrated series at $p=2$ have integral coefficients because
only odd denominators occur.

### Mixed $(1,-)$

The required $v_2(X)\le-2$ puts $t$ in $2\mathbb Z_2$ and $t\ne0$.
Integrating (1), the component for $j=0$ is $-t$ times a unit. The
ratio of the component for $j=1$ to that for $j=0$ has the form

$$
 R(t^2),\qquad R(v)=v/3+v^2 G(v),\quad G\in\mathbb Z_2[[v]].
$$

This is injective in $v$ on $4\mathbb Z_2$, since the difference
quotient is a unit. The curve has the rational point
$(1/4,1/128)$ with $t=2$. Its logarithm is nonzero. Collinearity
forces $t^2=4$ and hence $X=1/4$, giving the forbidden $z=1$.

### Mixed $(3,-)$

Use the prime 3, of good reduction, and the differentials
$X^j dX/(2Y)$ in order $j=0,1,2$. By Section 1 the point reduces
to $(0,0)$ or to infinity. In the first disk use parameter $Y$ and
write the differentials as $X^j dY/f'(X)$, with $f'(0)=1$. In the
second disk use (1) in reverse order. Thus a point different from
the base point gives a nonzero logarithm whose leading direction
modulo 3 is $(1,0,0)$ or $(0,0,1)$, respectively. Indeed the constant
coefficient gives this direction, and a term of integrated degree
$n\ge2$ in a parameter of valuation $b\ge1$ has valuation at least
$nb-v_3(n)>b$. Both base points have torsion image.

Now put

$$
 h=X^3-55X^2+23X-1,\qquad V=-366X^2+156X-6.
$$

The script verifies $h\mid f-V^2$ and that $h$ stays irreducible
modulo 3. The sum of the three points $(\beta,V(\beta))$ for
$h(\beta)=0$, minus $3\infty$, gives a rational divisor class.
Over the unramified cubic each point reduces to a branch point since
$3\mid V$. Lift the branch point with ordinate zero by Hensel's lemma.
Its image is torsion, so the same expansion in $Y$ gives the logarithm
of the divisor divided by 3, modulo 3, as

$$
 \left(\operatorname{Tr}_{\mathbb Q[X]/(h)\,/\,\mathbb Q}
        \frac{X^j V(X)}{3 f'(X)}\right)_{j=0,1,2}
        \equiv (2,1,1).
$$

This is the exact trace check in the script. Neither required direction
is collinear with it, a contradiction.

## 5. Three exclusions by division at 2

This section handles aligned $(1,4)$ and both mixed plus cases. Let
$W$ be the localization of $C$ at 2, and $T$ the Kummer image of
$J(\mathbb Q_2)_{\rm tors}$. Write $\lambda$ for the square class

$$
 1+4(\operatorname{Tr}_{K/\mathbb Q}\alpha-\alpha).
$$

The script checks the following dimensions. In every row the class of
$T_0$ at 2 is nonzero.

| Curve | $\dim C=\dim W$ | $\dim T$ | $\dim(W+T)$ | $\dim(W+T+\langle\lambda\rangle)$ |
|---|---:|---:|---:|---:|
| Aligned $(1,4)$ | 4 | 2 | 5 | 6 |
| Mixed $(1,+)$ | 7 | 3 | 9 | 10 |
| Mixed $(3,+)$ | 6 | 2 | 7 | 8 |

Consequently localization is injective on $C$, and $W\cap T$ is
exactly the line generated by the class of $T_0$. In particular the map

$$
 J(\mathbb Q)/{\rm tors}\longrightarrow
 L=J(\mathbb Q_2)/{\rm tors}
$$

is injective modulo 2. Indeed a global class mapping to $2L$ has
Kummer image at 2 in $T$, so its global Kummer class is either trivial
or that of $T_0$. Subtracting the appropriate rational torsion point
makes it twice a rational point. By induction, divisibility of the
image by $2^j$ in $L$ implies the same divisibility in the global free
group, since $L$ is torsion-free.

### Why the last column gives a contradiction

Let $I(t)$ denote the class of the point in the disk (1) minus infinity.
For $t$ of valuation one, $X=t^{-2}+\operatorname{Tr}\alpha+O(t^2)$.
Its Kummer class is represented by $t^2(X-\alpha)$, congruent to
$1+4(\operatorname{Tr}\alpha-\alpha)$ modulo 8 at each place over 2.
Thus its class is $\lambda$.

For the mixed plus curves a point near zero is treated by
$X'=25/X,\ Y'=Y(X')^5/25$. The new monic factor is
$(X')^8H(25/X')/25$ since $H(0)=25$. Its coefficients are integral,
and infinity in this chart maps to $(0,0)$. Take $I(t)$ to be the
class relative to that base point, on the original Jacobian.
For $v_2(t)=1$ the original $X$ is $25t^2+O(t^4)$. Its class relative
to $T_0$ is represented by $1-X/\alpha$, since
$(X-\alpha)(-\alpha)=\alpha^2(1-X/\alpha)$. Here $\alpha$ is a
unit at 2. The script checks that $1-100/\alpha$ gives the very same
$\lambda$. In either chart a required point has $m=v_2(t)\ge2$,
since the large abscissa has valuation at most $-4$.

For any $v_2(t)=j\ge1$ we have

$$
 2I(t)-I(2t)\ \in\ 2^{3j-1}J(\mathbb Q_2).                   \tag{2}
$$

This is [Stoll, Corollary 3.5][chabauty]. To see the precision directly,
the smooth chart maps to the Néron model by the mapping property.
The logarithm in integral formal coordinates is an odd power series
with integral coefficients, since the involution negates $t$ and
termwise integration divides by odd integers. The class $I(t)$ is in
the first reduction kernel. Both terms on the left of (2) lie in the
second, on which the logarithm identifies the kernel with
$4\mathbb Z_2^g$. The linear terms cancel and the rest have valuation
at least $3j+1$, giving (2).

Writing $t=2^m u$ with $u$ odd, iteration gives

$$
 I(t)\equiv 2^{m-1}I(2u)\pmod{2^m J(\mathbb Q_2)}.
$$

If $I(t)$ is rational, pass to $L$ and divide by $2^{m-1}$. The
divisibility result above puts the quotient in the image of the
global free group. Reducing modulo 2 now forces $\lambda\in W+T$.
This contradicts the last column of the table.

### Certifying the local torsion space

The image $T$ has dimension $r_2$ since the torsion subgroup injects
modulo 2 and its quotient by doubling has the same size as its
2-torsion. In these cases $r_2$ equals the number of primes of $K$
over 2. We give $r_2$ independent classes, starting with $T_0$.

For mixed $(1,+)$ the other two are branch divisors from monic
factorizations $f=hk$ over $\mathbb Z_2$ with $h$ quadratic. The sum
of the branch points for $h$, minus $\deg(h)\infty$, has retained
class $h(\alpha)-k(\alpha)$. Indeed at roots of $k$ one obtains
$h(\alpha)$, and at roots of $h$ the derivative rule gives
$-k(\alpha)$ modulo squares.

For the other two curves one more class is needed. It comes from a
half of a branch divisor. The certificate gives monic $h,k,u,b$ and
a polynomial $c$ over $\mathbb Z_2$ satisfying

$$
 f=hk,\qquad u^2=kb^2-hc^2,\qquad
 \deg h=2e+1,\quad \deg b=e<g,\quad
 \deg u=g,\quad \deg c<g-e,\quad \gcd(u,fb)=1.
$$

The function $Yb-hc$ has norm $-hu^2$ and its only pole is at
infinity. Each root of $h$ gives one simple branch zero. At each
root of $u$ just one sheet gives a zero, with twice the multiplicity
in $u$, by coprimality. Thus the divisor above $u$, with these
undoubled multiplicities and $g\infty$ subtracted, has double equal
to the negative of a 2-torsion class. Its Kummer image is
$(-1)^g u(\alpha)$.

The integer lists at the end of the script supply approximations
modulo $2^n$. Take $k$ initially as the polynomial quotient of $f$ by
$h$. For the coefficient equations $hk=f$ the determinant of the
Jacobian in the nonleading coefficients is, up to sign, the resultant
of $h,k$. When a half is needed there is a second diagonal block,
whose columns are the coefficients of

$$
 2uX^i\ (0\le i<g),\qquad -2kbX^i\ (0\le i<e),\qquad
 2hcX^i\ (0\le i<g-e).
$$

Let $l$ be the sum of the determinant valuations. The script checks
the congruences and $n>2l$. Multivariate Hensel lifting gives exact
polynomials agreeing modulo $2^{n-l}$. Indeed the first Newton
correction loses at most $l$ bits by the adjugate, the new residual
has valuation at least $2(n-l)>n$, and the determinant valuation
is unchanged. The pairs $(n,l)$ are $(50,10)$ for aligned $(1,4)$,
$(56,20),(56,12)$ for mixed $(1,+)$ and $(128,51)$ for mixed $(3,+)$.

The coprimality resultants have valuation below $n-l$. For the
displayed Kummer representative $a$ the script also checks at each
$\mathfrak p\mid2$ that
$v_{\mathfrak p}(a)+2v_{\mathfrak p}(2)<(n-l)v_{\mathfrak p}(2)$.
Consequently the lift preserves the square class. This verifies the
torsion inputs and completes the proof at every height.

[phases]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#from-prime-valuations-to-angles
[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
[schaefer]: https://doi.org/10.1006/jnth.1995.1044
[descent]: https://doi.org/10.4064/aa98-3-4
[chabauty]: https://arxiv.org/abs/1506.04286
[pari]: https://pari.math.u-bordeaux.fr/dochtml/ref/General_number_fields.html
