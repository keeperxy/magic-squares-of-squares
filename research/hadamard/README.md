# Four full directions of the same parity

**Proposed theorems and computer-assisted exclusions, 2026-12-27.**
AI-generated research, unrefereed. This case is still open.

For a primitive magic square of nine distinct positive squares
with center $e^2$, suppose all Gaussian rows are full and exactly
four directions of the same parity occur. A block comprises the
prime powers in one direction. The common divisor and individual
block results allow arbitrary multiplicities and any number of
primes in a block.

**Update of 2026-12-29.** With four prime divisors,
[every whole prime power exceeds one hundred million](../axial-integers/#corollary-for-four-prime-divisors).
The lists below record intermediate results. With arbitrarily many
primes the same bound holds on each block if neither axis product
is square. The [two squarefree parts](twist-pairs.md) then have
product at least 59,335,489. Any [two oriented blocks](axial-twist.md)
determine the two axis products exactly, even when either is a square.

**Seven roots.** The [one-block recovery](axial-recovery.md)
only uses the three full slots $a,c,d$. If the product on that
axis is square and the two matching projected blocks have coherent
signs, both other projected blocks must exceed $10^9$.
The omitted slot can be nonfull or absent altogether.

**One deficient midpoint.** If the slot $a$ instead has index
zero at one prime and the endpoints are full throughout, a
[square axis at this midpoint](midpoint-axis.md) still requires
both nonmatching projected blocks of full primes, provided each
matching block has at most one prime. For three full primes in distinct
directions of the same parity and one balanced prime omitting $a$, the
[product on this axis cannot be square](split-y-last.md), with
no restriction on the exponents. The proof excludes successively
[equal edge signs](split-x.md), [opposite signs with exponents
$(1,-3)$](split-y-13.md), and the [first](split-y-31.md) and
[last](split-y-last.md) relative signs for $(3,-1)$.
For odd balanced exponent the missing vertex denominator must
therefore exceed $10^8$.

**Axial bounds.** [Removing a pole of order three](axial-poles.md)
bounds the other three block products in terms of the distinguished
one under the indicated square hypothesis. In the all-full case
this improves the exponent 104
of the explicit axial bound to 28. With a fourth integral function,
[a short certificate gives 11 and a longer one gives 7](axial-full.md).

**All heights.** Form one Gaussian integer $\alpha_i$ of norm $B_i$
from each block, with the orientations specified below. Define
$$
 K_i=\Re(\alpha_i^{16}),\qquad
 d_3(k)=\prod_{q\equiv5,7\bmod12}q^{v_q(k)}
$$
over primes $q$. Then the four $d_3(K_i)$ must be **identical,
including all exponents**. In fact, if $L$ is the product of the
four outer progression gcds, any three of the $K_i$ have gcd $L$,
and $d_3(K_i)=d_3(L)$. For the proof, a signed refinement and a
general restriction modulo 3, see [the common divisor theorem](common-parts.md).
In particular $e\equiv1\bmod3$.

**Four prime divisors.** The [integer obstruction](../axial-integers/)
of 2026-12-29 forces **both products of opposite outer gcds to
be nonsquares**. This applies at every height and allows arbitrary
exponents. At least one prime on each axis occurs to odd order in
an outer gcd. More generally, if either product is square, one of
the corresponding matching blocks must have primes carrying
opposite axial signs. See the [earlier gap argument](axial-gap.md)
for a separate calculation with a square product.

**Individual blocks.** With two nonsquare axis products
[every whole block exceeds one hundred million](hundred-million.md).
This gives $p^k>10^8$ for each $p^k\parallel e$ and $e>10^{32}$
in the four-prime
case, using the independent [axial integer obstruction](https://github.com/uwe-schwarz/magic-squares-of-squares/blob/248c6841c40b3d9beb5884a60bae8d9cbd101562/research/axial-integers/README.md#1-statement).
No upper bound on the other prime powers is imposed. The
four-prime case at larger block norms remains open.

**The earlier 10000 bound without axis assumptions.** With
multiple primes per direction, at most one block can be
below 10000. It forces $L=|K_i|$ and its norm must be **7529**.
In this case its aligned partner must have at least two distinct
prime divisors, and a mixed partner exceeds $10^{880}$.

These restrictions build on the [previous nineteen blocks](../four-prime-endpoints/quartic.md#1-consequences-for-four-full-directions).
The local calculation in §3 forces nineteen distinct values of $L$.
A separate character argument excludes 1249. Sections 4 and 5
exclude nine blocks using elliptic curves with a rank-two subgroup.
The [Gaussian descent for 1217](block-1217.md) and
[seven signed curves for four more primes](signed-blocks.md)
exclude 1217, 2113, 2593, 3089 and 4993 without an axis assumption.
The [composite block tests](composite-blocks.md) exclude
5809, 6649 and 8473 under the same hypotheses.
The [outer gcd and slope calculation](residual-slopes.md)
gives the intermediate finite sets, including the remaining slopes
for 7529.

The [mixed-point square class](mixed-class.md) gives
$\delta(R+P_B)=K/L$ modulo Gaussian squares at every height.
In particular $|K|=L$ gives a rational half without computing a
rank bound or a list of descent classes. The
[valuation formula for the half](half-support.md) determines the
parities of its Gaussian orders at all primes over $K$, also
when the half is defined over a real quadratic field.

At each of the four blocks [neither factor is square](fourth-vertex.md)
in $K=(A+B)(A-B)$, where $A+\mathrm i B=\alpha^8$.
Thus a square $|K|/L$ forces both factors to contain primes of
odd valuation in $L$. This uses a rank-one curve over
$\mathbb Q(\sqrt2)$ and reduction at 11.

The [simultaneous rank argument](vertex-ranks.md) extends the
class calculation to all eight projective vertices of a primitive
proper grid, including intermediate indices. The eight two-mark
and 32 signed curves have distinct $j$-invariants. At least 36
must have rank at least three, and at least 16 must have rank at
least four. This uses a [separate classification](vertex-17.md)
of the only exceptional circle parameter and a
[rank-one argument](vertex-five.md) at denominator five. The
[twist test](vertex-twists.md) extends the local argument to
other square classes.

**The two aligned quartics.** A [binary matrix](aligned-matrix.md)
restricts the two square classes simultaneously for every primitive
Pythagorean triple, including composite denominators. A proper
grid with $|K|/L$ square imposes [additional restrictions](aligned-support.md)
from its axis gcds and its center primes. Two distinct parameters
in a common class force rank at least two by a
[uniform argument over a quartic field](uniform-aligned.md).
A [one-quartic variant](one-aligned.md) gives a related test
over a real quadratic field.
The [edge denominator](edge-denominator.md) obeys additional
quadratic and fourth-power tests shared by all vertices. A
[comparison of the two-isogeny Selmer spaces](aligned-selmer.md)
bounds the number of twists for a given assignment of the outer
primes. With one square axis it often suffices to test a single
reference curve.

The [joint matrix](joint-aligned.md) combines the edge and axis
conditions, including [parity tests on the supports](support-parity.md).
An [affine version](affine-aligned.md) tests nontrivial norm classes.
For 1,327 of the 1,593 normalized triples through $n=10^4$, the
[rank test with a fixed axis](cube-rank.md) forces rank at least two
on both signs over the indicated quadratic and quartic fields.
This uses a third reference parameter for the cube signatures.

**All primitive grids.** At most [one of the eight vertex
denominators](variable-keys.md) can be at most $10^8$. The
[signature classification](variable-denominators.md) that gives this
bound includes both parities, arbitrary intermediate indices and
both square and nonsquare axes. A denominator in this range requires
two individually square outer gcds on one axis, a nonsquare product
on the other, and square central gcds at both edges.

**Cube relations.** If [one vertex is the cube of another](cube-relations.md),
exactly three signs must change and the center root must be the
square of the smaller denominator. All [six possible primitive
rows](cube-relations.md#2-all-six-rows-are-necessary) must occur,
all of width two. The smaller denominator
[exceeds $10^{28}$](cube-height.md) and even $10^{30}$ if
the unchanged slot is an edge. The exclusion of
one sign change uses two independent descents with the doubled
coefficient on [an edge](edge-1112.md) or [a corner](corner-1112.md).
Both exclude the corresponding relation at every height.
In the remaining case the [six row products](cube-balance.md)
are all between $N^{1/7}/7$ and $4N^{1/5}$, where $N$ is the
smaller denominator. Their base-two logarithms differ from
$(\log_2 N)/6$ by at most $18\sqrt{\log_2 N}$.

**Square denominators.** When one vertex denominator is square,
all eight are squares. In that case at least seven are
[greater than $10^{16}$](square-denominators.md). If both axial
products are nonsquares, all eight exceed this bound. For exactly
four distinct prime divisors of $e$, all full, this gives
$e>10^{35}$ in the three-to-one split. Together with the
[same-parity calculation](hundred-million.md), this forces
$e>10^{32}$ across both splits, with arbitrary prime multiplicities.

**Composite denominators.** The [one-sign calculation](composite-cm.md)
excludes 42 specified vertex representations, beginning with
$(77\pm36\mathrm i)/85$. It uses a single aligned quartic and
allows all center primes and all intermediate indices. The
[paired calculation](paired-composite.md) also excludes the other
representations at **325 and 533**. At **85**, two independent
[tests of local halves](eighty-five.md) exclude the remaining
representation $(13\pm84\mathrm i)/85$. This rules out all three
denominators entirely.

**Prime denominators 53 and 73.** At [53](fifty-three.md),
the same choice of edge signs controls the support at 53 and 73.
A tangent pairing lowers the dimension bound by two in each
of the two remaining twists. At [73](seventy-three.md),
two inert primes identify the exceptional corner even though two
is a fourth power at the center prime. Both exclusions use the
[prime-denominator descent](../prime-vertices/) and apply with
arbitrary center support.

**Prime denominator 89.** A [rational tangent calculation](eighty-nine-rational.md)
recovers the doubling coset. The [pairing with a class from the base field](pure-isogeny.md)
then needs only two conics over the cyclic quartic, even when the
first class lies in a quadratic extension. This gives
[rank at most one for both twists](eighty-nine.md) and excludes 89
at every height.

**Denominator 65.** The [two cyclic quartic tests](sixty-five.md)
and an [additional test of a local half](sixty-five-halves.md)
leave only $(-63\pm16\mathrm i)/65$ with both 5 and 13 dividing
the edge denominator. The [omitted place lemma](relaxed-halves.md)
permits a comparison class which fails the local condition at
the dyadic place. A [further descent](sixty-five-residual.md)
forces a global point of class 221 locally divisible by four.
A [single pairing on the dual curve](sixty-five-dual.md) excludes
both of its possible lifts, ruling out denominator **65** entirely.

**Denominator five at arbitrary support.** The
[two simultaneous quartics](five-dyadic.md) have exactly four
rational parameters. This [real quadratic descent](five-classes.md)
and a comparison at the two places above two exclude **every**
vertex of least denominator five. This is independent of the
earlier [conditional sign obstruction](mixed-five.md).

**Denominator thirteen at arbitrary support.** A
[second pair of quartics](thirteen-dyadic.md) rules out this
denominator as well. Here the elliptic cover uses a Gaussian
factor over $\mathbf Q(\mathrm i,\sqrt{53})$ and the obstruction
occurs at a single dyadic place. The finite arithmetic can be
checked with [Python](thirteen-injection.md) or PARI/GP.

**Denominator twenty-five at arbitrary support.** Put the
deficient corner at $b$. A [cyclic quartic cover](twenty-five.md)
excludes equal edge signs. For [opposite signs](mixed-twenty-five.md),
a local test detects successive global halves. A product of Hilbert
symbols on two tangent lines then contradicts reciprocity.

**Denominator twenty-nine at arbitrary support.** In this case
[a single quartic](twenty-nine.md) suffices. A two-isogeny over
$\mathbf Q(\sqrt5)$ and a comparison at two give a proof by
hand, including the local character matrices.

For the last step, [four halving tests](halving-7529.md)
put the 7529 block in row $+-+-$ with outer gcds 1 at the
midpoints $1\pm a$. The block in row $++++$ exceeds $10^{880}$.
If the aligned partner in row $+--+$ is a prime power, the
[explicit axial bound](axial-bound.md) puts this same $++++$
block below $10^{445}$, a contradiction. Both arguments use
the same normalization. The sign choice in the upper bound is
the step that can fail with several primes in the aligned partner.

**Smaller certificates on two nonsquare axes.** The
[ten-million calculation](ten-million.md) introduces the test on
the rational half and the
[million bound](million.md) uses three separate final tests.
For just the earlier 10000 bound,
[the four individual gcd characters](outer-classes.md) exclude
all nineteen parameters in the earlier list, including composite
blocks. Combining this computation with that list, every block
must be at least 10000. For a squarefree center root with exactly
four prime divisors, a [short proof for 1217](outer-characters.md)
uses only six test primes and works without the small-block lists.

## 1. Orientation

Use the [signed convention](common-parts.md#1-statement) with
$Z_j$ and $W_j=Z_j^2$, in slot order $(a,b,c,d)=(a,b,a+b,a-b)$.
Interchange $a,b$ if necessary. This reverses $d$ and hence
switches parity. Orient each row to start with a plus sign. The
ordered list of rows can now be taken to be
$$
 (+,+,+,+),\quad (+,+,-,-),\quad (+,-,+,-),\quad (+,-,-,+).
$$
For each block take the product $\alpha_i$ of the Gaussian prime
powers oriented to give its row $s_i$. Rotate to odd real part
and write $\beta_i=\alpha_i/\bar\alpha_i$. Equivalently,
$$
 Z_j=\prod_i\beta_i^{s_{ij}},\qquad
 U_i=\prod_j Z_j^{s_{ij}}=\beta_i^4=\alpha_i^8/B_i^4,\qquad
 H_i=\Re U_i^2=K_i/B_i^8 .
$$
Here orthogonality gives the middle equality. These are precisely
the four vertex products of the common divisor theorem. In
particular its two separate factors are
$\Re\alpha_i^8\pm\Im\alpha_i^8$. Its formula (7) shows that the
ordered pair of $d_3$ values on these factors is identical within
each pair of rows with the same sign at $b$.

The [oriented quartic rule](../four-prime-endpoints/quartic.md)
gives $8\mid\Im\alpha_i$ and $B_i\equiv1\bmod8$. For any one
block being tested we may take $\alpha_i$ with both coordinates
positive, since a unit sign does not matter and conjugating every
parameter negates all the offsets. This last operation permutes
the outer progressions and preserves $L$.

## 2. Two separate squares on an aligned pair

Write $\ell=(-1)^{(L-1)/2}L$, so $\ell\equiv1\bmod4$. Choose
either of the two aligned pairs of rows, i.e. those agreeing on
$a,b$ and disagreeing on $c,d$. Denote their ordered vertex
products by $U,V$, their block products by $B,B'$, and put
$$
 X=\Re(UV),\qquad Y+\mathrm i h=U/V.
$$
We claim that
$$
 \boxed{\quad (X+h/2)/\ell,\quad (X-h/2)/\ell
            \text{ are rational squares.}\quad}
 \tag{1}
$$

The [aligned determinant](common-parts.md#2-denominators-and-a-norm-identity)
makes their product a square. Let $N=(BB')^4$. Both
$N(X\pm h/2)$ are integers congruent to 1 modulo 4 by the
normalizations at 2. At any prime of $N$ the numerator $NX$ is a
unit since $UV$ has a pole of full order in one split component.
At a center prime outside $N$, simultaneous vanishing of the two
integers would give $X=0$, $Y=\pm1$ in the residue field and
contradict fullness by the second pair equation (5) in the linked
proof. Away from the center, the same equations show that simultaneous
vanishing at an odd prime occurs precisely at a prime of $L$.

At $q^v\parallel L$, use the expansion in
[the common divisor proof](common-parts.md#3-where-the-common-factors-occur).
The corner product $UV=W_a^{s_a}W_b^{s_b}$ has real part of order
at least $v$, and $U/V=W_c^{s_c}W_d^{s_d}$ has imaginary part of
order at least $v$. Both orders exceeding $v$ would give
$r_m=0$ and $r_l=\pm r_n$ in that proof, contrary to its conic
$2r_m^2=r_l^2+r_n^2$ with the three coordinates not all zero.
Hence the two integer factors have gcd exactly $L$. Dividing them
by $\ell$ gives coprime integers with square product, both
$1\bmod4$, and therefore both positive squares. This proves (1).

## 3. Recovering the outer product from one small block

The [local certificate](common_parts.py) takes the nineteen
possibilities from the [earlier calculation](../four-prime-endpoints/quartic.md#6-several-primes-per-direction).
For each $B$ its Gaussian orientation is determined up to a unit
and conjugation. For the two-prime products this uses $8\mid\Im\alpha$.
The certificate verifies the complete factorizations of $|K|$.
Every one is squarefree. For primality it factors $q-1$ by trial
division and exhibits an element of order $q-1$ modulo $q$.

Initially $L\mid K$ and $d_3(L)=d_3(K)$. For each of the four rows
we retain possible $\ell$ by the following rule at the primes
$$
 5,\ 11,\ 13,\ 17,\ 19,\ 41,\ 43,\ 73,\ 89.
$$
None divides the center. For split primes this is checked by the
[ordinary local filter](../four-prime-endpoints/quartic.md#6-several-primes-per-direction).
Also none divides $K$ in these nineteen examples.

For such a prime $q$, enumerate all norm-one $Z=r+\mathrm i t$
modulo $q$, working in the split algebra when appropriate. The
group order is $n=q-(-1/q)$. All four $Z_j^{n/2}$ coincide, since
they are products of the same four $\beta_i^{n/2}=\pm1$. Within
each class of this sign, group the corresponding $W_j=Z_j^2$ by
their imaginary parts. Take all four-tuples satisfying the two
offset equations and the specified value
$$
 T_s=\prod_j W_j^{s_j}=\alpha^{16}/B^8
$$
for the row being tested. The corner and edge pairs give $X,h$
as in §2. At least one of $X\pm h/2$ is nonzero modulo $q$ since
$q\nmid L$. By (1) its character must be $(\ell/q)$. The certificate
uses just the first nonzero value and keeps every character so
obtained.

In each case and each row only $\ell=K$ survives. Since the nineteen
$K$ are distinct, no two of the blocks can occur together. In
comparison the $d_3$ parts alone separate every pair except
1249 and 5569, for which these parts are both one.

### The exclusion for 1249

Suppose $p=B=1249$. Its $|K|$ has prime factors
$191,7352355649,3142099616639$, all quadratic residues at $p$.
Thus every outer progression gcd is a quadratic residue at $p$.

Use integral offsets $A=e^2a$, $B_0=e^2b$, $C=A+B_0$, $D=A-B_0$.
All are nonzero fourth powers modulo $p$. In fact $2e^2R_j$
at $p$ is the fourth power of the surviving one of a Gaussian
parameter and its conjugate, and equals $\pm2\mathrm i e^2D_j$.
Here $-1,2,\mathrm i$ are fourth powers. Moreover $AB_0CD$
is an eighth power. In the product of the four surviving parameters,
the chosen factor over $p$ occurs four times and each other block
occurs twice in each orientation by orthogonality. Unit factors
can be omitted in their fourth powers. The four signs have product
one and $2^4$ is an eighth power. Consequently $t=B_0/A$ has
$t,1+t,1-t$ nonzero fourth powers and $t(1-t^2)$ an eighth power.

For integer roots $u,v,w\equiv1\bmod4$ in an outer progression
with midpoint $v^2$ and gcd $G$, the integer
$(2v+u+w)/4$ has square class $\pm G$. Indeed put
$z=(u+w)/2$, $z'=(u-w)/2$. Then $v^2=z^2+z'^2$,
$\gcd(v,z)=G$ and the two integers $(v\pm z)/2$ have gcd $G$
and product $(z'/2)^2$. This is the
[progression square-class calculation][progressions].

Apply it to the line with midpoint $e^2+A$. Modulo $p$, its
signed middle root is a square because $A$ is a fourth power.
The endpoint ratios $r,s$ to the middle root satisfy
$r^2=1+t,s^2=1-t$. Thus $2+r+s$ must be a square and cannot
vanish, since $r^2+s^2=2$ and $t\ne0$. At the line about
$e^2+B_0$ the same test applies to $1/t$. The certificate finds
18 initial slopes and none passing both tests, allowing all signs.

## 4. Two elliptic curves on a single block

Suppose only that $\ell/K$ is a rational square for the selected
block. This includes the conclusion of §3. Write
$$
 n=B^4,\qquad x+\mathrm i y=\alpha^4,\qquad
 A+\mathrm i b=\alpha^8,\qquad
 U=(A+\mathrm i b)/n,\qquad K=A^2-b^2 .
$$
Here $b$ is a coordinate, distinct from the offset in §1.
For each sign $\sigma=\pm1$ put
$$
 C=3n-2(A-\sigma b),\qquad D=5n^2+8\sigma Ab,
 \qquad E_\sigma:\quad Y^2=X(X^2-4K^2D).
$$
There are marked points $P,Q$ with
$$
 \begin{aligned}
 X_P&=-4K^2/n,& Y_P/X_P&=-(4Ab+\sigma n^2)/\sqrt n,\\
 X_Q&=-4KCx^2/(x+\sigma y)^2,&
 Y_Q/X_Q&=K\sqrt n/(x(x+\sigma y)).
 \end{aligned}
 \tag{2}
$$
Indeed $X-4K^2D/X$ equals the square of the stated ratio in each
case, using $A=x^2-y^2$, $b=2xy$, $n=x^2+y^2$.
All denominators are nonzero since $\alpha$ has nontrivial
Gaussian valuations and $n$ is odd.

**Obstruction.** For either curve, let $T=(0,0)$ and
$H=\langle P,Q,T\rangle$. The two marked points are independent
modulo torsion. For every prime $p\mid B$, a proper grid requires
rank at least three, or rank two with
$$
 \gcd([E_\sigma(\mathbb Q):H],\#E_\sigma(\mathbb F_p))>1.
 \tag{3}
$$
In the latter case the common divisor is odd.

**Proof.** By (1), with $V$ the other aligned vertex, the Gaussian
number
$$
 2K\big((2A+\sigma b)+\mathrm i(2b+\sigma A)\big)V
        =r^2+\mathrm i t
$$
has rational $r,t$. Its real part is
$4Kn(X+\sigma h/2)$ in the notation of §2. Its norm is $4K^2D$.
Since $D\equiv5\bmod8$ this norm is nonsquare, so $r\ne0$. Therefore
$$
 R=(-r^2,rt)\in E_\sigma(\mathbb Q).
$$
Its abscissa has square class $-1$ and is integral at $p$ because
$V$ has denominator coprime to $B$.

Under the [abscissa homomorphism](../four-prime-endpoints/README.md#4-independence-for-every-rational-circle-parameter)
the classes of $P,Q,T$ are $-1,-KC,-D$ respectively. These
are independent. Indeed $K\equiv C\equiv1\bmod8$ and
$D\equiv5\bmod8$. Also $C$ is positive and nonsquare by
[the signed-coordinate lemma](../four-prime-endpoints/signed.md#3-independence)
applied to the real coordinate $A/n$ and complementary coordinate
$\sigma b/n$ of the circle square $U$. It is coprime to $K$.
An odd common prime would have $A=\pm\sigma b$ with $A,b,n$
units there. For $A=\sigma b$ it must be 3, impossible since
$3\nmid K$. For $A=-\sigma b$ it would have $3n=4A$, giving
$18A^2=16A^2$. Thus $|KC|$ is nonsquare, proving independence.

Since $D$ is nonsquare there is just one nonidentity rational
two-torsion point. At 3 the curve has good reduction with four
points, since $\alpha^8=1\bmod3$. Torsion injects there. The
nontrivial class of $T$ precludes a rational half, so $T$ is
the only nonidentity rational torsion point. Independence now
gives rank at least two, odd index in rank two, and
$R'\in P+2H$ for every $R'\in H$ of class $-1$.

At $p\mid B$ one has $A^2=-b^2\ne0$ in the residue field.
Thus $K,D$ are units and reduction is good. The point $P$ reduces
to the identity and $Q$ to a two-torsion point by (2). In fact
$x,x+\sigma y$ are units since $x^2+y^2=n$ and $p$ is odd.
Hence $P+2H$ reduces to the identity. But $R$ has finite reduction.
If the rank is two, multiplying $R$ by the odd index puts it
in $P+2H$. Its nonidentity reduction therefore has order dividing
the index, proving (3).

## 5. Certificates and scope

From the repository root run

~~~sh
nice -n 10 python3 research/hadamard/common_parts.py
nice -n 10 gp -fq -s 384M research/hadamard/aligned.gp
~~~

Use PARI/GP 2.19.1 or later. The calculation here used 2.19.1
with one worker. The [GP certificate](aligned.gp) uses
$\sigma=-1$ and the following blocks.

~~~
4001   4657   5569   5689   6089   9377   9697   3737   6697
~~~

For each it verifies the classes, good reductions, and an upper
bound two from [ellrank][gp] with the two marked points supplied.
For each odd prime $l$ dividing the reduction order at the first
prime factor of $B$, it checks independence modulo $l$ by the
[auxiliary prime argument](../four-prime-endpoints/README.md#6-finite-verification).
At a good auxiliary prime $q$ with $l\mid m=\#E_\sigma(\mathbb F_q)$,
multiplication by $m/l$ kills the reduction of any point divisible
by $l$. The script requires elimination of all $l+1$ projective
combinations. The largest auxiliary prime needed was 50417. This
contradicts (3) and excludes each block, with no restrictions on
the sizes of the three other blocks.

The finite list presupposes the earlier nineteen-block reduction.
The divisibility and rank statements do not depend on its numerical
checks. The axial argument leaves open the case of two nonsquare
axis products. Neither the local tests nor the elliptic obstruction
bounds arbitrary block products.

[progressions]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/eight-progressions.md#the-squareclass-of-a-triple
[gp]: https://pari.math.u-bordeaux.fr/dochtml/ref/Elliptic_curves.html#ellrank
