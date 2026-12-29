# An effective height bound from just one normalized width

**Proposed proof, 2026-12-29. AI-generated and unrefereed.** One
finite check of signed coefficients uses exact rational arithmetic.
The argument also uses the prior sign-pair and gap bounds.

**Theorem.** Under the [three-group hypotheses](README.md), let
$k,\ell$ be the two intermediate rows' normalized widths, in either
order, and let $e^2$ be the center of the primitive square. Then
$$
                        \log_2 e < (512\ell)^{39}.
$$
In particular, fixing an upper bound on **one** of the widths gives
an effectively finite problem, with no restriction on the other
width, the prime multiplicities or the numbers of primes in the
three groups. The numerical bound is too large for a practical
search. The theorem leaves open simultaneous growth of the two
widths.

Two ingredients allow us to drop dependence on $k$.

1. For the projected relation in two variables, no factor has a
   rectangular Newton polygon. The proof compares just two mixed
   coefficients of a formal logarithm. A nonrectangular factor has
   fewer terms to cancel at one of the two $X$ ends than its full
   degree in $Y$ would suggest.
2. We construct auxiliary polynomials by these cancellations. The
   exponents in $X$ may be large. We arrange that after translation
   each uses just bounded combinations of two integers. A separation
   argument in the resultant then gains the **gap** in the large
   row, with a separate change of variable for close rational
   approximations. The latter idea is related to the
   [paired-weight argument](../paired-wide/interior.md#3-choosing-weights).

## 1. Parameters and projection

Write the intermediate magnitudes as $k-n,\ell-r$, respectively.
Use the [normalization of the width-four proof](README.md#1-the-projected-equation)
with the second width now arbitrary. In particular
$e=P^k Q^\ell R$ and the three corresponding circle generators are
$X,Y,Z$. Put
$$
 M=2k,\quad N=2\ell,\quad U=256N.
$$
The [sign-pair reduction](../two-wide-full/) and
[gap comparison](../near-full/) give
$$
 M\ge8n,\qquad N\ge8r,\qquad M/n\le32N,\qquad
                  Q^r<P^{16n}.                              \tag{1}
$$
Indeed $k/n<32\ell/r-13/2$. We will bound $n\log_2 P$ in terms
of $N$. The argument below does not require the strict improvement
in the width-four proof.

Use the same four patterns and signed minors as in that proof. Use
formal monomials $L_j$ with the exponent pairs for the two markers
given by
$$
                 a\longmapsto ([a>0],[a=-1]-[a=1]).
$$
The first pair is evaluated on $X^M,X^n$, the second on $Y^N,Y^r$.
This gives the projection
$$
                  H=\sum_{i\ne j} d_{ij}L_i/L_j=0.            \tag{2}
$$
For the last three patterns invert $Y$ as a coordinate, negating
both its formal exponents and using the inverse phase for its value.
This convention serves only to place the two mixed coefficients at
the same corner.

We need (2) also with parameters
$$
 X^M, X^n \longmapsto C x^m, D x^s,\qquad
 Y^N,Y^r \longmapsto y^N,y^r,\qquad m\ge8s>0,               \tag{3}
$$
where $C,D$ are nonzero constants. Initially $C=D=1$ and
$(m,s)=(M,n)$. Denote the resulting Laurent polynomial by $H(x,y)$.
Its extreme $x$ exponents are $\pm m$ and its extreme $y$ exponents
are $\pm N$. We can multiply by a monomial to make the least
exponents zero. A factor will always be normalized in this way.

### A few facts on the support

The four exponent points of the $L_j$ are the vertices of a rectangle
of sides $m,N$ with a displacement of $s$ in the first coordinate at
one vertex and of $r$ in the second coordinate at one vertex. Each
displacement is inwards. By $m\ge8s$, $N\ge8r$ the quadrilateral
is strictly convex, with no two parallel sides. Indeed the two
nearly horizontal sides have horizontal lengths at least $m-s$,
with vertical changes 0 and $\pm r$. The nearly vertical sides have
vertical lengths at least $N-r$ and horizontal changes 0 and $\pm s$.
Thus a supporting linear form that attains its maximum on an edge
attains its minimum at a single vertex, and conversely. In the
polygon of differences every edge therefore has just the two
endpoint monomials of (2), with nonzero coefficients.

It follows that $H$ is squarefree in the Laurent ring over
$\mathbf C$. For any nonconstant factor with a positive-dimensional
polygon take a supporting direction with a positive-dimensional
maximal face. For a segment take a perpendicular direction.
The maximal parts multiply, by taking the terms of largest weight.
A repeated factor would give a repeated nonmonomial factor of an
edge binomial. This is impossible in characteristic zero, by writing
the binomial in one primitive Laurent monomial. There are also no
nontrivial factors in just one coordinate. The coefficient at
$y^r$ is a single monomial in $x$ and likewise for $x^s$ in $y$,
as is also checked in [corners.py](corners.py).

## 2. A factor cannot have a rectangular Newton polygon

We mean a rectangle parallel to the coordinate axes. The following
calculation works even after the constant twists in (3).

First take $C=D=1$. At the positive $x$ end, after division by
a monomial, the two highest $x$ levels in $H$ have the form
$$
 a y^d+b + x^{-s} y^{u d-r}(c y^d+f),\qquad
              d\in\{N,N-r\},\quad u=\pm1.
$$
All other levels have $x$ degree at most $s-m<-2s$ in this
normalization. Put
$$
 \lambda=-b/a,\qquad A=(c/a)\lambda^u,\quad
 B=(f/a)\lambda^{u-1},\quad J=A+B,\quad
 K=(1-2u)J-2A.                                               \tag{4}
$$
Use the same definitions at the positive $y$ end, with the
coordinates and their parameters interchanged. The
[coefficient check](corners.py) verifies the displayed form in both
directions, $J\ne0$ in both, and
$$
                              K_x\ne K_y.                    \tag{5}
$$
It uses the four formal exponents, so this check for each of the
192 signed placements is uniform in all four positive integers.
For example the shift $u d-r$ is checked as an equality of pairs of
coefficients of $N,r$.

Restore the twists. At the $x$ end let $V=y^d/\lambda$. At the $y$
end $V$ instead denotes $C D^{-j} x^{m-js}/\lambda$, where
$j=0$ or 1 according to whether the corresponding length is $m$ or
$m-s$. Put $z=D^{-1}x^{-s}y^{-r}$. At either end the two levels
just described, divided by a nonzero monomial and constant, are
$$
                         V-1+z V^u(A V+B).                   \tag{6}
$$
This follows by substituting the formal powers, including their
constant factors. In particular (4) and (5) do not change.

Suppose a factor $F$ has a rectangle of degrees $a_0,b_0>0$.
Divide it by its top right term. This gives a polynomial in
$x^{-1},y^{-1}$ with constant coefficient 1, so it has a formal
logarithm there. Compute the coefficients of $x^{-s}y^{-r}$ and
$x^{-2s}y^{-2r}$ in two ways.

At $x=\infty$ the leading coefficient of $F$ as a polynomial in
$x$ has full $y$ degree $b_0$ and nonzero constant term. Its roots
$\zeta$ are simple, since it divides the leading binomial up to a
monomial. Each thus gives one series $y_\zeta(x)$ in $x^{-1}$
starting with $\zeta$, by solving one coefficient at a time with
nonzero derivative. These series give all $b_0$ roots. Each solves
(2), so put $w=D^{-1}x^{-s}\zeta^{-r}$ in (6). With
$V=(y_\zeta/\zeta)^d$ this gives
$$
   V=1-w V^{u-r/d}(A V+B)+O(x^{-2s-1})
    =1-Jw+J((u-r/d)J+A)w^2+O(x^{-2s-1}).
$$
The factorization in $y$ shows that the mixed logarithmic
coefficients come from the sum of
$\log(1-y_\zeta(x)y^{-1})$. The leading coefficient in $y$
contributes no mixed terms. For $j=1,2$ take degree $x^{-js}$ of
$$
                    -\frac{\zeta^{jr}}{jr} V^{jr/d}.
$$
The powers of $\zeta$ cancel. The two coefficients per root are
$$
                    \frac{J}{dD},\qquad
                    \frac{J K}{2dD^2}.                       \tag{7}
$$
At the $y$ end the computation is identical, with the new length
$d=m-js$ from (6) and the root divided by its own initial value.
The same $D^{-1}$ occurs in $z$ at both ends. The ratio of the two
mixed coefficients of the single logarithm must therefore be both
$K_x/(2D)$ and $K_y/(2D)$, contradicting (5). This proves the claim.

In particular for **each** irreducible factor of bidegree $(a,b)$
over $\mathbf Q(i)$, one can orient $x$ by inversion if necessary
so that the $y$ length of its highest $x$ face is at most $b-1$.
Otherwise the factor has all four corners. This choice of orientation
may differ between factors.

## 3. Linear conditions at the two poles

Use either orientation of $x$ and denote the cleared polynomial
$x^m y^N H$ in that orientation by $H_0$. Its bidegree is
$(2m,2N)$. Write
$$
 L=32mN,\qquad R_0=U^2 .
$$
We will have $8\le m/s\le32N+1$ and $N\ge8$. The coefficients
of $H$ will be integers of magnitude one or two times powers of
a Gaussian rational unit-circle value $T$. In the untwisted case
$T=1$. In the twisted case $C=T^u,D=T^v$ with $|u|,|v|\le m$.
Thus individual terms use $T$ exponents of magnitude at most $2m$.

Seek polynomials $E$ over $\mathbf Q(i)$ in the box
$$
                   0\le i\le L,\qquad 0\le j<2N
                    \quad\text{for }x^i y^j.                \tag{8}
$$
At the $x$ end reduce each term successively by the highest $x$
face of $H$, as in the [width-four proof](README.md#at-a-pole-of-x).
Keep degrees $i>-m$. A term at such a degree with $j$ outside
$[0,d_x)$ is replaced by translating $H$ to it and solving for
the high or low term in the face. Here $d_x$ is the $y$ length
of the face, either $N$ or $N-r$. At equal $x$ degree this moves
$j$ one step of length $d_x$ towards the required interval. Other
terms drop in $x$ by at least $s$. Require the entire retained
remainder to vanish. At the $y$ end interchange coordinates,
keeping $j>-N$ and reducing $i$ to $[0,d_y)$ with
$d_y=m$ or $m-s$. Let $\mathcal K$ be the common kernel.

For use below, the first condition is equivalent to an expression
$E=H_0 A+B$ with Laurent polynomials $A,B$ and $\deg_x B\le-m$.
Indeed reduction gives such an expression. Conversely, a nonzero
retained remainder with highest degree above $-m$ could not differ
from $B$ by a multiple of $H_0$. Its top coefficient has $y$ length
less than $d_x$, whereas the length of the leading coefficient of
any nonzero multiple is at least $d_x$. The same statement holds at
the other end. This reasoning applies to any factor using its own
face length. For length zero the leading monomial eliminates every
term at that degree and no conditions are needed.

### Many independent solutions modulo a specified factor

Fix an irreducible factor $F$ of bidegree $(a,b)$, orienting $x$
as at the end of Section 2. Let $G=H_0/F$ have bidegree $(a',b')$.
The image of $\mathcal K$ modulo $F$ has dimension at least $L/2$.
To prove this take $E=G V$ with
$$
                   \deg_x V\le L-a',\qquad \deg_y V<b .
$$
Apply the reductions using $F$ to $V$, targeting degrees at most
$-m-a'$ and $-N-b'$, respectively. Multiplication by $G$ gives
both required representations of $E$. There are at most
$(b-1)(L+m)$ conditions at the first end, and at most
$a(b-1+N+b')\le 3aN$ at the second. The resulting dimension is
at least
$$
 b(L+1-a')-(b-1)(L+m)-3aN\ \ge\ L-12mN\ >\ L/2 .
$$
No nonzero such $E$ is divisible by $F$, since $F$ and $G$ are
coprime and $\deg_y V<b$. These factor-dependent polynomials are
used only to count dimensions. The actual equations for
$\mathcal K$ use the small coefficients of $H$.

### Length, size and shifts of the reductions

Each path of substitutions has length at most $R_0$. At the
$x$ end there are at most $(L+m)/s+1$ steps that strictly drop
the $x$ degree. Each increases $|\lfloor j/d_x\rfloor|$ by at
most three, since $|\Delta j|\le2N$ and $d_x\ge7N/8$.
The starting value is at most three and each equal-degree step
decreases it by one. At the $y$ end there are at most $3N/r+1$
strict drops, and the same argument starts with
$|\lfloor i/d_y\rfloor|\le 40N$. Both estimates are below $U^2$.

Each step produces at most eleven terms and each multiplier is
a signed power of two of magnitude between $1/2$ and 2 times
a power of $T$ of absolute exponent at most $4m$. In particular:

* Every matrix entry of the two systems, multiplied by $2^{R_0}$,
  is Laurent in $T$ with integral coefficients of absolute sum
  at most $2^{6R_0}$ and exponents of magnitude at most $4mR_0$.
  The same bounds apply to the discarded tails per input monomial.
* Every output $x$ exponent differs from the input by
  $a_1 m+b_1 s$ with $|a_1|,|b_1|\le2R_0$. This follows from
  subtracting two exponents in (2) at each step. It holds also
  for the $y$ reduction and after reversing $x$.

## 4. Separating the two powers of X

Take
$$
                      Q_0=U^6,\qquad \eta=U^{-32}.
$$
Here $Q_0$ is an approximation cutoff and $Q$ is the second prime
group base. We distinguish two cases.

**Separated.** Suppose
$$
              |q M/n-p|\ge\eta
         \quad (1\le q\le Q_0,\ p\in\mathbf Z).
$$
Use $m=M,s=n$, $C=D=T=1$ and $x=X$. Write $h=1$ and $w=0$
for the estimates below.

**Grouped.** Otherwise choose coprime $1\le q\le Q_0,p>0$
with $|q M/n-p|<\eta$. Thus $8\le p/q\le32N+1$ and
$p\le U^7$. Choose $u,v$ with $qu-pv=1$, $|u|\le p$,
$|v|\le q$, and put
$$
 w=qM-pn,\qquad h=un-vM=(n-vw)/q\ge n/(2q).
$$
Then $M=ph+uw$, $n=qh+vw$, $|w|<\eta n$. Use
$$
 m=p,\quad s=q,\quad x=X^h,\quad T=X^w,\quad C=T^u,\quad D=T^v.
$$
This is exactly (3) at the point, and the small powers will cost
little even after clearing their denominators. In either case
inverting the $x$ coordinate also inverts its value.

### A short interval in a cyclic order

In the separated case $m$ need not be bounded in terms of $N$.
We now restrict the input columns in (8) without losing too much
dimension modulo $F$. Put $B_0=U^4$ and $g=\gcd(m,s)$.
Within each residue $\rho$ modulo $g$ order the residue classes
modulo $s$ cyclically by
$$
                   i\equiv\rho+A m\pmod{s},
             \qquad A\in\mathbf Z/(s/g)\mathbf Z.
$$
This labels every integer $i$, including output exponents outside
(8). Each substitution path moves by at most $2R_0$ in this
cyclic order and preserves $\rho$.

If the cycle length is at most $B_0$, take it all as one block.
Otherwise cut into consecutive intervals of length $B_0$, with
possibly one shorter interval. Rotate the partition uniformly and
delete input columns within $2R_0$ steps of either side of a cut.
Each column has deletion probability at most
$2(4R_0+2)/B_0$, using at most $2(s/g)/B_0$ cuts. Thus some
choices delete at most
$$
                 2N(L+1)\,2(4R_0+2)/B_0 < L/8
$$
columns. The remaining columns in different blocks have disjoint
output rows since no remaining column can reach a different block.
This applies to both systems simultaneously, labeling an output
row by its $x$ exponent.

Setting the deleted coordinates to zero loses at most $L/8$ in
the dimension of the image modulo $F$. The restricted kernel is
a direct sum over blocks. Hence some block of $t>0$ columns has
image dimension at least $t/(16N)$ modulo $F$, by summing dimensions
and using $2N(L+1)$ for the total number of inputs. This block has
$$
                   t\le 2N B_0(1+L/s)\le U^{10}.
$$
After a common translation, all its $x$ exponents are
$a_1 M+b_1 n$ with $|a_1|< B_0$. Indeed subtract a representative
of the first residue class in the block and lift the cyclic
interval consecutively. A bound on $b_1$ is unnecessary.

In the grouped case use the entire box (8) as a single block.
There are again $t\le U^{10}$ columns since $m\le U^7$, and the
dimension modulo $F$ is at least $t/(16N)$ by Section 3.

## 5. A small polynomial for each factor

Use the selected columns for $F$. For either case, after multiplication
by $2^{R_0} P^{8m R_0 |w|}$, the matrix of Section 3 has Gaussian
integer entries of ordinary absolute value at most
$$
                         B=2^{6R_0}P^{8m R_0 |w|}.
$$
Indeed $X$ and its inverse have denominators dividing $P^2$ and
$|T|=1$. Put $h_P=\log_2 P$ and
$$
                 V_0=U^4(1+m|w|h_P).
$$
There is a polynomial $E$ in the selected kernel with Gaussian
integer coefficients, not divisible by $F$, and
$\log_2\|E\|_1\le V_0/2$.

Here are details. Keep a maximal independent set of $j$ equations
over $\mathbf Q(i)$. Take real and imaginary parts of the coefficients
in $[0,H_1)$ with
$H_1=(8tB)^{16N}$. There are $H_1^{2t}$ vectors and at most
$(4t B H_1+1)^{2j}$ images. If all differences in each fiber were
multiples of $F$, the fiber would lie in an affine space of dimension
at most $t-j-t/(16N)$. Projecting injectively onto a subset of the
coordinates gives at most $H_1^{2(t-j-t/(16N))}$ vectors there.
Multiplication contradicts the total count, since
$H_1^{t/(16N)}=(8tB)^t>(5tB)^j$. A suitable difference has
$\|E\|_1\le2tH_1$, which gives the claim by
$t\le U^{10}$, $R_0=U^2$, $U=256N$.

### Nonzero evaluation

If this $E$ is nonzero at the point, take a pole of the chosen
$x=X^{\pm h}$ over each $p^l\parallel P$. The discarded $x$
terms in Section 3 have degree at most $-m$ and the powers of $T$
cost at most $4m R_0|w|$ in units of $2l$. Thus the order there
is at least
$$
                 2l(mh-4mR_0|w|)\ge 2ln.
$$
In the grouped case use $mh\ge4n$, $m\le U^7$ and
$|w|< U^{-32}n$. At the other place over $p$, (8) gives integrality
directly. At the $y$ poles use the other reduction, where $T$ is
a unit, and at the $y$ zeros use (8). Everywhere else the original
integral polynomial has no denominator. In particular there is no
loss at 2 from the intermediate dyadic computations.

Taking the Gaussian norm gives
$$
                 n h_P\le \log_2\|E\|_1\le V_0 .
$$
This bounds $n h_P$ by $2U^4$ in both cases since $w=0$ or
$m|w|<U^{-25}n$.

## 6. If all evaluations vanish

For every factor take one $E$ as in Section 5. We may suppose they
all vanish at the point. Restore the common $x$ orientation, and in
the separated case translate each $x$ support as in Section 4.
These monomial changes preserve vanishing, the coefficient sums
and nondivisibility by the respective factors in the Laurent ring.
There are at most $2N$ factors because each has positive $y$ degree.
Some linear combination $E_*$ with coefficients in
$\{0,1,\ldots,2N\}$ avoids **all** the factors. For each factor the
bad combinations lie in a proper linear subspace, which occupies
at most a $1/(2N+1)$ fraction of the grid by solving for one
coordinate. We have $\log_2\|E_*\|_1\le V_0$.

The resultant
$$
                    S(x)=\operatorname{Res}_y(H_0,E_*)
$$
is a nonzero Laurent polynomial vanishing at $x=X^h$.
Indeed $H_0$ has no coordinate factor and the inputs have no common
factor of positive $y$ degree, by clearing Laurent monomials and
Gauss's lemma. Specialization gives a common nonzero root $y$,
so the Sylvester determinant vanishes there. The same conclusion
holds for $E_*$ of $y$ degree zero.

Multiply $S$ by $P^{8N m|w|}$, obtaining $S_0$ with Gaussian
integer coefficients. Each term in the determinant uses at most
$2N$ coefficients of $H_0$, each with a power of $T$ of magnitude
at most $2m$ and hence denominator dividing $P^{4m|w|}$.
The determinant size is at most $4N$ and $\|H_0\|_1\le14$, so
$$
 \log_2\|S_0\|_1
 \le 8N m|w|h_P + \log_2((4N)!)+4N(V_0+4)
 \le U^6(1+m|w|h_P).                                       \tag{9}
$$

In the separated case every exponent of $S_0$ is $a_1 M+b_1 n$
with $|a_1|\le4N(B_0+2)$. This uses the translated supports and the
clearing monomial of $H_0$. Since $8N(B_0+2)\le Q_0$, any two
distinct exponents differ by at least $\eta n$. For equal $a_1$
this is automatic. At the poles of $X$, divide the vanishing sum
by the highest power. The leading nonzero Gaussian integer
coefficient then has order at least $2l\eta n$ above each
$p^l\parallel P$. Its absolute value is at least $P^{\eta n}$
by its norm. By (9), $n h_P\le U^{38}$.

In the grouped case distinct exponents differ by at least one,
and $x=X^h$ with $h\ge n/(2q)$. The same calculation gives
$$
                   n h_P\le 2q U^6(1+m|w|h_P).
$$
As $q\le U^6$ and $m|w|<U^{-25}n$, this yields
$n h_P\le4 U^{12}$. This completes the proof that in every case
$$
                          n\log_2 P\le U^{38}.               \tag{10}
$$

## 7. Recovering the center

From (1) and (10),
$$
                 \log_2(P^k Q^\ell)\le 24 N U^{38}.
$$
To include the full group, take one of the three-term offset
relations after orienting by the full row. It says $Z S$ is real
where $S$ is a signed sum of three $X^{x_j}Y^{y_j}$ of absolute
value one, with $|x_j|\le k$, $|y_j|\le\ell$. It is nonzero because
three unit vectors summing to zero would have a primitive cube
root of unity as a ratio, impossible in $\mathbf Q(i)$.
The Gaussian integer $S(P^k Q^\ell)^2$ has magnitude at most
$3(P^k Q^\ell)^2$. Above every $p^l\parallel R$ it has order at
least $4l$ at the pole of $Z$, since the two orders of $ZS$ agree
and $S$ is integral at the other place. Its norm gives
$R^2\le3(P^k Q^\ell)^2$. Thus
$$
               \log_2 e\le 48 N U^{38}+1<U^{39},
$$
as asserted. For example, enumeration through this bound can recover
the primitive squares directly, as all nine roots are at most
$\sqrt{2}e$.

## Reproduction

The sole finite step here is the signed support and coefficient
calculation in Section 2. Run from the repository root with Python
3.11 or newer and the standard library.

~~~sh
python3 -B research/two-intermediate-full/corners.py
~~~

For the inputs to (1), see the reproductions in
[the sign-pair proof](../two-wide-full/) and
[the gap comparison](../near-full/). All these arguments remain
subject to mathematical review.
