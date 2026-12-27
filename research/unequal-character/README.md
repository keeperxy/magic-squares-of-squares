# Three offsets with multiplicative weights $1,k,k+1$

**Proposed theorem, 2026-12-27.** This is an AI-generated,
computer-assisted proof. It has not been peer reviewed.

Let three phases on the rational unit circle be squares on that circle,
with real parts $1\bmod 4$ at 2. Their imaginary parts must be nonzero
and distinct in absolute value. Suppose these imaginary parts satisfy
a linear relation with coefficient magnitudes $(1,1,1)$ or $(2,1,1)$.

**Claim.** For $2\le k\le19$ the phases cannot have a multiplicative
relation with coefficient magnitudes $(1,k,k+1)$, in any order and with
any signs. This applies to the three offsets alone. There is no bound
on their heights, prime exponents or numbers of supporting primes.

In particular **every $(0,1,3,4)$ character is excluded** for the signed
phases of a magic square. This covers all cases of that character in
rank three with normalized widths $(2,2,1,1)$, including arbitrary
disjoint groups of primes in the four rows. A [hand verification](k3.md)
supplies all the finite calculations
for $k=3$. The theorem also applies without either the rank or width
hypothesis.

For $k=1$ see [Long's doubled-coefficient argument][doubled]. Together
the results exclude the entire family when every normalized width is
at most 10. A [class-number and index criterion](one-place.md) treats
some patterns without a cutoff on $k$. The [fourth-power argument](fourth-power.md)
gives restrictions on the prime supports, also without a cutoff.
In particular, for additive magnitudes $(1,1,1)$ the three phases
[require at least three distinct primes](two-prime.md) for all $k\ge2$.

## Reproduction

Run [verify.gp](verify.gp) from the repository root with PARI/GP
2.19.0 or later. The first command checks $k=3$ alone.
The second includes the entire range and takes longer to certify the
larger number fields.

~~~sh
gp -fq -s 64M research/unequal-character/verify.gp
UNEQUAL_FAMILY=1 gp -fq -s 384M research/unequal-character/verify.gp
~~~

There are 16 signed coefficient patterns per $k$. Each row of the table
gives counts **per value** of $k$.

| $k$ | Direct at 2 | First decisive half | One more half | Real place |
| --- | ---: | ---: | ---: | ---: |
| 3, 5, 7, 15 | 3 | 9 | 4 | 0 |
| 2, 8, 10, 14, 18 | 3 | 12 | 1 | 0 |
| 4, 12, 16 | 3 | 12 | 0 | 1 |
| 6, 9, 11, 13, 17, 19 | 3 | 13 | 0 | 0 |

The proof uses the [Gaussian phase conventions][phase] and the
[physical triples][width] of this project. Christopher D. Long
[passes from a primitive character to an exact angular relation][short]
and [uses a common angle for repeated weights][equal]. Here the
unequal weights give a trinomial. Factoring its norm supplies a point
over a number field. Successive local halves of that point eventually
have square classes that a global point cannot have. We use the
[split cubic halving formulas of Bekker and Zarhin][halving] and the
[PARI number-field routines][pari]. The proof requires neither a
Mordell–Weil rank computation nor a conjecture on class groups.

## 1. Signs, placements and the relative phase

For a magic square write the four normalized offsets as
$(a,b,a+b,a-b)$. The relations on omitting each slot in order are

$$
 (0,2,-1,1),\quad (2,0,-1,-1),\quad
 (1,-1,0,-1),\quad (1,1,-1,0).
$$

Take the phases whose imaginary parts are these **signed** offsets.
In the [Gaussian encoding][phase] the valuations of each phase
are twice the corresponding signed local indices. A relation on
the index columns thus gives a product of phases with zero valuations.
It is a Gaussian unit, and the normalization at 2 forces it to be $1$.
Row scaling, inversion and removal of duplicate normalized rows
preserve this reasoning.

Put $n=k+1$. Invert phases individually and relabel so the character
becomes
$$
 U V^k=W^n .
$$
Each inversion negates the corresponding imaginary part. After updating
the linear coefficients and possibly negating their whole row, write
$$
 u\operatorname{Im}U+v\operatorname{Im}V+w\operatorname{Im}W=0,
 \qquad w>0.
$$
The possibilities for $(|u|,|v|,w)$ are $(1,1,1),(2,1,1),(1,2,1)$
and $(1,1,2)$. Each allows both signs of $u$ and both signs of $v$.
This accounts also for a doubled additive coefficient on either of
the two smaller multiplicative weights.

Set $T=W/V$. We have
$$
 U=VT^n,\qquad W=VT,\qquad
 q=V f(T)\in\mathbb Q,\qquad f(Y)=uY^n+wY+v.                 \tag{1}
$$
Here $q\ne0$. A vanishing sum of three unit vectors would require a
primitive cube root of unity in $\mathbb Q(i)$. For lengths $2,1,1$
equality in the triangle inequality would identify absolute imaginary
parts. Also $T\ne\pm1$ by distinctness.

The phase $T$ has a rational unit square root $(X+iY)/D_0$ in lowest
terms. The primitive Pythagorean triple has $D_0$ odd, $X$ odd by the
real-part normalization of $T$, and $4\mid Y$. In fact $T$ and $V$
have real parts $1\bmod32$ and imaginary parts $0\bmod8$ by squaring
their respective roots. Thus
$$
 T=\frac{X+iY}{X-iY},\qquad x=(X/Y)^2,\quad
 x+1=(D_0/Y)^2,\qquad 1/x=4^b U_0,\quad b\ge2,\quad U_0\equiv1\bmod8.
                                                               \tag{2}
$$
Both $X$ and $Y$ are nonzero.

**When $f(1)=0$**, factor $f(T)=(T-1)(u\sum_{j=0}^{n-1}T^j+w)$.
The real part of $(T-1)/\operatorname{Im}T$ equals
$-\operatorname{Im}T/(1+\operatorname{Re}T)$ and is divisible by 4
at 2. Its imaginary part is 1. After multiplication by $V$ the
respective residues are still $0\bmod4$ and $1\bmod32$. The second
factor has real part $nu+w\bmod32$ and imaginary part $0\bmod8$.
Taking the imaginary part of (1) divided by $\operatorname{Im}T$ forces
$$
                     32\mid nu+w .                           \tag{3}
$$
This fails for the three patterns with $f(1)=0$ at every stated $k$.

## 2. One factor of the norm

Assume $f(1)\ne0$. For each root $r$ of $f$, counted with multiplicity,
put $\lambda_r=(1+r)/(1-r)$. Since
$T-r=(1-r)(X+i\lambda_rY)/(X-iY)$, taking the product of (1) with
its complex conjugate gives
$$
 \prod_{f(r)=0}(x+\lambda_r^2)
 =\frac{q^2}{f(1)^2}(x+1)^n\in\mathbb Q^{\times 2}.           \tag{4}
$$
Conjugation permutes the roots. In particular (4) makes sense without
choosing a real embedding of a root field.

Choose a root $r$ on a largest irreducible factor, set
$K=\mathbb Q(r)$, $\lambda=(1+r)/(1-r)$ and $\beta=\lambda^2$.
The verifier checks $[K:\mathbb Q]=\deg g>1$ for the primitive minimal
polynomial $g$ of $\beta$. In particular $\lambda\ne0,\pm1$. Form
$$
 H(Z)=\operatorname{Res}_Y(f(Y),(1+Y)^2-Z(1-Y)^2)
     =f(1)^2\prod_r(\lambda_r^2-Z).
$$
The quotient $H/g$ divided by its leading coefficient is checked to be
$Z^e L(Z)^2$, $e=0$ or $1$. Thus the remaining factors in (4) give
$x^e L(-x)^2$, a nonzero square. Consequently
$$
                     N_{K/\mathbb Q}(x+\beta)\in\mathbb Q^{\times2}.
                                                               \tag{5}
$$

### Odd primes

Every valuation of $x+\beta$ over an odd prime is even outside an
explicit exceptional set. It matters here that several prime ideals
may lie over the same rational prime.

For an odd $p$, the leading and constant coefficients of $g$ are never
both divisible by $p$, as checked by their gcd. Choose $\eta=\beta$
if the leading coefficient is a unit, and $\eta=\beta^{-1}$ otherwise.
In the second case use the reciprocal polynomial. Both polynomials
have the same discriminant. The element $\eta$ is integral at $p$.
Except at primes dividing $\operatorname{disc}(g)/\operatorname{disc}(K)$
the local order $\mathbb Z_p[\eta]$ is maximal, by the index-discriminant
formula after division by the unit leading coefficient.

In the first case consider $X^2+\eta Y^2$, and in the second
$Y^2+\eta X^2$. Both differ from $x+\beta$ by a square factor in $K$.
When the order is maximal, at most one prime over $p$ divides the
chosen element, and that prime has residue degree one. Indeed its
reduction specifies the value of the generator $\eta$ in $\mathbb F_p$
uniquely since $\gcd(X,Y)=1$. If the multiplier of $\eta$ vanishes,
the constant term is a unit. The norm in (5) now gives even valuation.

At each odd prime dividing the discriminant ratio the verifier
requires the leading coefficient of $g$ to be a unit. For every
residue $t$ with $g(-t^2)=0\bmod p$ it puts **all** primes $P\mid p$
with $\beta\equiv-t^2\bmod P$ in the exceptional set. This covers
every possible divisor of $X^2+\beta Y^2$, even if the order fails
to be maximal. For example, at $k=19$ and $(u,v,w)=(2,-1,1)$ the
residues $t=\pm3\bmod17$ lead to a prime of residue degree two.
The exceptional set is empty at $k=3$.

### Primes over 2

All congruences from here on at 2 are in the product of the integer
rings of the completions $K_P$ for $P\mid2$, unless a single place
is specified. We check that $2\lambda$ is integral there. Define
$m=2$ if $\lambda$ is integral at every such place and $m=3$ otherwise.
In the latter case the verifier checks $N(1+16\beta)\not\equiv1\bmod8$.
If $b=2$ in (2), then $1+\beta/x\equiv1+16\beta\bmod8$ and its norm is
a unit square by (5), a contradiction. Thus $b\ge m$ in all cases.

It follows that $1+\beta/x$ is $1\bmod16$ everywhere above 2, hence
a local square by Hensel's lemma. So $x+\beta$ is locally a square
at these places. We next show that the necessary localization map
is injective, which makes $x+\beta$ a square in $K$.

## 3. Comparing local and global square classes

Let $S$ consist of the primes of $K$ over 2, the exceptional primes
of Section 2 and all primes with nonzero valuation of $\lambda$ or
$\beta-1$. Write $V_S$ for the subgroup of
$K^\times/K^{\times2}$ with even valuations outside $S$. We use
additive notation for vectors of square classes, so $[1]=0$.

For each field the program certifies class number one. Thus $V_S$
has dimension $d=r_1+r_2+|S|$, by the [unit theorem][units] and one generator
of each prime in $S$. Here $r_1,r_2$ count real embeddings and conjugate
pairs of complex embeddings. The verifier checks a list of $d$ such
elements, including a generator of the roots of unity. It checks the
principal ideals of the entries and computes their columns under
$$
 A: V_S\longrightarrow\bigoplus_{P\mid2} K_P^\times/K_P^{\times2}.
$$
The columns have rank $d$. This proves both that the list is a basis
and that $A$ is injective. In particular (5) and Section 2 yield
$x+\beta\in K^{\times2}$.

For the arithmetic, [PARI/GP][pari] supplies an integral basis checked
by `nfcertify` and `bnfcertify(K,1)` certifies that the class group is a
quotient of the computed trivial group. Independence via $A$ avoids
any assumption that a unit search found a full set of generators.
At $P\mid2$ of ramification index $e_P$, use valuation parity and
the residue of the unit part modulo $P^{2e_P+1}$ up to squares.
This suffices by Hensel's lemma. The unit part uses the fixed local
multiplier of valuation $-1$ in `nfeltval`. The routines `idealstar` and
`ideallog` give its class in the finite unit group modulo squares.
All rank and image computations are over $\mathbb F_2$.

### The curve and its torsion

We now have a point $P_0$ of abscissa $x$ on
$$
 E:\quad y^2=x(x+1)(x+\beta)
$$
over $K$. Use the square-class map
$$
 \delta(P)=([x(P)],[x(P)+1]).
$$
At infinity use $(0,0)$ in additive notation. At a root $e_i$ of the
cubic replace a zero factor $x-e_i$ by $\prod_{j\ne i}(e_i-e_j)$.
The omitted third class is the sum of the first two. This map is a
homomorphism over $K$ and each $K_P$. Indeed substituting the line
through three points into the cubic and evaluating at $e_i$ shows
that the three factors have square product. For a line through
$(e_i,0)$ divide out $x-e_i$ first and evaluate the quotient there.
Vertical lines give equal classes on opposite points.

Its kernel is $2E$. In particular, when all three differences are
squares, take roots $r_i^2=x-e_i$ with $r_1r_2r_3=-y$. A half has
abscissa $x+\sum_{i<j}r_i r_j$ by the [halving formula][halving].
For $e_1=0$ this is $(r_1+r_2)(r_1+r_3)$. For a nonzero abscissa one
may prescribe the signs of both ratios $r_2/r_1,r_3/r_1$, using a
simultaneous sign change to meet the product condition.

For any global point, $\delta$ lies in $V_S^2$. At a prime outside
$S$ the three roots are integral and distinct modulo that prime.
A negative valuation of $x$ is shared by all three differences and
must be even. Otherwise at most one difference has positive valuation,
again even by the curve equation. At an odd prime with positive
valuation of $\lambda$, the second class still has even valuation,
since $-1$ is isolated from the other roots. The convention for a
zero factor gives the same conclusions.

Put
$$
 D=(0,0),\quad J=(-1,0),\quad L=(\lambda,\lambda(1+\lambda)).
$$
Here $2L=D$ by duplication. The set of points whose doubles are
$O$ or $D$ is generated by $J,L$ and has order eight. We have
$$
 \delta(D)=0,\quad
 \delta(J)=([-1],[1-\beta]),\qquad
 \delta(L)=([\lambda],[1+\lambda]).                       \tag{6}
$$

### Independent choices at different primes

For $g_2$ places over 2 form a matrix $M$ with $2d+2g_2$ columns.
The first $2d$ apply $A$ to each of two global classes. At each
place add two columns supported **only there**, equal to the two
pairs in (6) for $J,L$. Append a row for each odd prime with
$v_P(\lambda)>0$ setting the corresponding prime exponent of the
second global class to zero. Append zeros in these rows to every
local target. The verifier checks
$$
                    \dim\ker M=2.                        \tag{7}
$$
Two independent kernel vectors are already known. Use the same
choice $J$ at all places together with its global class, or use $L$
throughout. Thus (7) says these constant choices generate the kernel.
In particular, local signs at split places have not been assumed
to agree.

Suppose we choose local halves successively, starting with the
localizations of $P_0$. As long as each local point at the current
step has class zero, we can maintain a global point differing from
the local points by $O$ or $D$ independently at each place. This
holds initially. Such a global point has zero class by injectivity
of $A$, so it has a global half. Its difference from the chosen next
local half doubles to $O$ or $D$. Thus the new local class vector
must be in the image of $M$. If it is zero, (7) allows subtraction of
one global combination of $J,L$ from the global half, leaving just
$O$ or $D$ at each place. This proves the induction. In particular
a first vector outside the image is a contradiction.

There is one more obstruction. If $K$ has a real embedding and the
target differs from the localization of $([1],[-1])$ by a sum of the
local torsion columns alone, then (7) implies that a global half,
after a global torsion translation, has class $([1],[-1])$. That is
impossible over the reals. A positive first coordinate makes $x+1$
positive too, and neither infinity nor any cubic root has this pair.

## 4. A bounded calculation for arbitrarily many halves

At a local point with abscissa $1/z$ suppose
$$
 z=4^j u_0,\qquad j\ge m,\qquad u_0\equiv1\bmod8 .
$$
This holds initially by (2). Take square roots $R=\sqrt{1+z}$ and
$S'=\sqrt{1+\beta z}$ congruent to 1 modulo 4. They exist since both
radicands are $1\bmod16$. The formula in Section 3 gives the following
abscissa for a local half,
$$
                     h=\frac{(1+R)(1+S')}{z}.
$$
For $c\equiv0\bmod16$ the chosen root satisfies
$(1+\sqrt{1+c})/2\equiv1+c/4\bmod8$. This follows by squaring
$1+c/2$ and using that the sum of the two approximations to the root
has valuation one with $v(2)=1$. Consequently
$$
 \begin{aligned}
 4^{j-1}h &\equiv 1+4^{j-1}(1+\beta)\pmod8,\\
 4^{j-1}(h+1)&\equiv 1+4^{j-1}\beta\pmod8 .
 \end{aligned}                                               \tag{8}
$$

For $j>m$ both right sides are $1\bmod8$, so the local class is zero
and $1/h$ has the required form with $j$ decreased by one. Section 3
therefore allows passage all the way to $j=m$ irrespective of the
starting valuation $b$. At $j=m$ the two right sides in (8) are units,
and determine the two classes since $1+8\mathcal O_P$ consists of
squares. The first image test uses precisely this pair. There is no
enumeration up to a fixed number of halvings.

### The last half

Whenever the first target is in the image the verifier checks that
it is zero, $m=2$, and each dyadic place is unramified with even
residue degree and integral $s=(\beta-1)/4$. Thus $4h\equiv1\bmod8$
and $1/h=4u_1$ with $u_1\equiv1\bmod8$.

At each place choose $A,B$ satisfying
$$
 A^2+A=u_1,\qquad B^2+B=\beta u_1,\qquad B\equiv A\bmod2 .
$$
The common reduction can be either primitive cube root of unity in the
residue field. Both lift by Hensel's lemma. Subtraction gives
$(B-A)(B+A+1)=4s u_1$, so $B-A\equiv4s\bmod8$.
Use $1+2A$ and $1+2B$ for the next two square roots. The next abscissa is
$$
 h'=\frac{(1+A)(1+B)}{u_1}=\frac{1+B}{A}.
$$
Its two classes are represented by
$$
            1+4sA,\qquad \frac{1+2A+4s}{A}.                  \tag{9}
$$
Indeed $(1+A)/A=u_1/A^2$ is a square. The residual factor of $h'$
is $1+(B-A)/(1+A)\equiv1+4sA\bmod8$. The second expression comes
from $h'+1$ directly. Both are units. Only $A\bmod8$ matters, so the
verifier lifts a residue root to $A^2+A\equiv1\bmod8$ by applying
$a\mapsto1-a^2$ twice. Each application gains at least one bit.

In all remaining cases (9) is outside the image of $M$ or has the
real obstruction from Section 3. This finishes the proof subject to
the finite computations.

## 5. Applying the proof to $(0,1,3,4)$

For a relation $h$ on the signed phases, take the physical row
of Section 1 omitting the zero slot of $h$. In increasing order of the
three nonzero magnitudes, multiply its entries by the corresponding
signs of $h$, then negate the last one. Negate the whole triple if
necessary to make its last entry positive. This is $(u,v,w)$. The
original signs that converted the columns to signed phases must not
be applied a second time.

For example, $h=(0,4,3,-1)$ uses $(0,2,-1,1)$. The active slots
in order are the difference, the sum and the second corner. The
new triple is $(1,1,2)$, the first case of field C in the
[hand calculation](k3.md). More generally the three patterns with
$u+v+w=0$ fail (3). The other nine patterns with a doubled weight
fail (8), and all four patterns with unit weights fail (9).

## 6. Consequence for normalized widths

For any row of width $d$ in the Gaussian encoding of a full square,
at least three of its four entries have magnitude $d$. In the order
$V,W,U$ the active entries after the switches in Section 1 have the
form
$$
                        t,\quad t+j,\quad t+nj .
$$
If $j\ne0$, the middle entry lies strictly between the endpoints.
At least two of the three entries are extreme, so the endpoints must
be opposite extremes and $n\,|j|=2d$. If $j=0$ on every row, $T=1$,
which was excluded. On any row with $j\ne0$ the fourth entry must
also be extreme. Thus $\gcd(d,j)=1$ by primitivity, so each such row
has exact normalized width $n/\gcd(n,2)$.

In particular, when all widths are 1 or 2 the only possible $n$ are
2 and 4. The former is [Long's case][doubled] and the latter is proved
here. More generally the finite range above and Long's case exhaust
the family for maximum normalized width at most 10. For unrestricted
widths, (3) and the norm and halving criterion remain available beyond
the verified range. See also Section 7, the [one-place argument](one-place.md)
and the [fourth-power restrictions](fourth-power.md). The unrestricted
family beyond $k=19$ remains open here.

## 7. Additional restrictions for $f(1)=0$ at any $k\ge2$

The direct test (3) already excludes $(-2,1,1)$ for every $n$.
Here are stronger necessary conditions in the two other cases.

| $(u,v,w)$ | Necessary divisibility | Every prime factor of $d$ must be $1$ or $7\bmod8$ |
| --- | --- | --- |
| $(-1,-1,2)$ | $64\mid k-1$ | $d=k$ |
| $(1,-2,1)$ | $1152\mid k+2$ | $d=k+1$ |

Write $Z=e^{i\theta}=(X+iY)/D_0$ as in (2), and define $(d,j,H)$
in the two rows respectively by
$$
 (n-1,n-2,VZ^n),\qquad (n,n+1,VZ^{n+1}).
$$
By (3), $d$ is odd, $j$ is even and $H=e^{i\phi}$ is a normalized
square phase. Taking the mean of the two singly weighted sines and
using the difference of two cosines in the additive equation gives
$$
         2\sin(d\theta)\sin\theta\,\tan\phi=\pm\sin(j\theta).
                                                               \tag{10}
$$
The signs are respectively plus and minus. No nonzero power of $Z$
is real since $T\ne\pm1$ and the only roots of unity in $\mathbb Q(i)$
are the fourth roots. In particular neither side vanishes.

Write $b=v_2(\sin\theta)\ge2$. The binomial expansion for odd
multipliers followed by doubling gives
$v_2(\sin(h\theta))=b+v_2(h)$ for $h>0$. Hence
$$
                 v_2(j)=1+b+v_2(\sin\phi)\ge b+4 .
$$
In the second row $n$ is odd, which makes $Z$ itself a square on
the rational circle. Indeed at any Gaussian prime with nonzero
valuation $a$ on $T$, the valuations on $V,W,U$ are $t,t+a,t+na$.
The maximum absolute valuation must occur twice. The prime is odd
and split, and a phase of nonzero valuation has imaginary part of
valuation minus its absolute valuation, so a unique maximum would
contradict the additive equation. Thus $2t=-na$, and $4\mid a$ since
$V$ is a square. All valuations on $Z$ are even. Extracting the
corresponding powers of $\pi/\bar\pi$ leaves a real unit up to
squares by the odd real part, and both real units are squares.

Consequently $b\ge3$ in the second row. Also $Z,H$ reduce to $\pm1$
modulo 3, since the norm-one group has order four there. For any odd
$p$ dividing $Y$, write $s=v_p(\sin\theta)>0$. The usual lifting
formula applied to $Z^2$ gives $v_p(\sin(h\theta))=s+v_p(h)$.
At 3, (10) in the second row therefore gives
$v_3(j)=s+v_3(d)+v_3(\tan\phi)\ge2$, proving $128\cdot9\mid j$.

Finally let $p\equiv3,5\bmod8$ be prime. The tangent of a rational
square phase is integral at $p$. At a pole the real and imaginary
parts have the same valuation. Otherwise a vanishing real part
modulo $p$ would make a square in the norm-one group have order
four, impossible since the group has order $p+1$ or $p-1$ respectively,
both $4\bmod8$.

As in the [sine quotient argument][sine], for any prime $\ell\mid d$
consider $G_\ell=\sin(\ell\theta)/\sin\theta$. No such $p$ divides
its numerator. For $p\mid D_0$ its valuation is
$-(\ell-1)v_p(D_0)$. For $p\mid Y$, (10) forces
$v_p(j)\ge s+v_p(d)$, so $p\nmid d$ and $v_p(G_\ell)=0$.
Otherwise a numerator divisor gives $Z^{2d}=1$ modulo a prime
over $p$, and (10) then forces $Z^{2j}=1$ there too. Since
$\gcd(d,j)=1$ this would give $p\mid Y$. Thus all prime factors
of the numerator are $\pm1\bmod8$, and the denominator is an odd
square. But $G_\ell\equiv\ell\bmod8$ by expansion, proving the
claimed restriction.

[phase]: ../laurent-certificates/proof.md#1-from-offsets-to-phases
[width]: ../width-six/README.md#2-height-of-an-oriented-triple
[short]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#from-prime-valuations-to-angles
[doubled]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#a-doubled-coefficient
[equal]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-zero.md#2-the-common-angle-and-a-denominator-lemma
[halving]: https://arxiv.org/abs/1702.02255
[pari]: https://pari.math.u-bordeaux.fr/dochtml/ref/General_number_fields.html
[units]: https://kconrad.math.uconn.edu/blurbs/gradnumthy/unittheorem.pdf
[sine]: ../three-offsets/angular-relations.md#5-the-remaining-sum-case-for-111
