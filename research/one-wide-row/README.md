# Excluding one wide Gaussian row at every width

**Proposed computer-assisted proof, 2026-12-27.** This argument is
AI-generated and unrefereed. The finite calculations use exact integer
and rational arithmetic.

## Result and scope

**Theorem.** A primitive magic square of nine distinct positive squares
cannot have normalized Gaussian row widths $(k,1,1)$ for **any** $k>1$.
This holds for three disjoint nonempty groups of split primes, with
arbitrary sizes and multiplicities in each group. A normalized row
is an index row divided by the gcd of its entries. Its width is the
maximum absolute value in that normalized row. Each prime in a group
has the same normalized row up to sign. No bound on the center
or upper cutoff on the width is assumed.

**Corollary.** In rank three at least two distinct normalized row
directions have width above one. The [extension to more narrow
rows](more-rows.md) uses the endpoint and small-width results of this
repository and Long's two-group obstruction. The general existence
question and the rank-four case are outside this result.

**Paired weights.** If the valuation matrix has a relation with
absolute coefficients $M,M,N,N$, $0<M<N$, both columns of weight
$N$ must contain an intermediate entry. In fact the two wide
directions must have the same normalized width and intermediate
magnitude, with one exception in each of those two columns. See
the [paired-weight consequence](more-rows.md#3-paired-weights).

### Proof map

1. Sections 1–5 and the [two-zero calculation](two-zeros.md) reduce the
   rows to four paired patterns uniformly in both indices.
2. [Long's paired interval theorem][paired] excludes $2k<101(k-m)$.
   Section 6 explains this input and its computational verification.
3. [Mixed approximations](mixed.md) and [aligned approximations](aligned.md)
   bound the exceptional gcd $P^{k-m}$ in the remaining range. Their
   formulas work independently for every $k/(k-m)\ge50$.
4. The [small-base sieve](local.md) and [reciprocity argument](reciprocity.md)
   leave two gaps with explicit finite lists of Gaussian orientations.
5. The [exponent argument](exponents.md) confines the width to residue
   classes containing small degenerate indices. Varying the auxiliary
   moduli with the exact power of two in the difference eliminates
   every nonzero difference. The upper endpoint for this calculation
   follows from [Bérczes, Evertse and Győry, Theorem 2.2][height].

The cited research notes are unrefereed. The mathematical arguments
and the finite checks both require review.

## A reduction at every height

Suppose a primitive magic square of nine distinct positive squares has
center $e^2$ with $e=P^kQR$, where $P,Q,R$ are positive powers of three
distinct primes. In the Gaussian index matrix divide the three rows by
the exponents in $P,Q,R$ respectively. Suppose the first row has three
entries of magnitude $k$ and one of magnitude $m$, with $0<m<k$, and the
last two rows have only $0,\pm1$. Write $n=k-m$.

**Reduction.** The last two rows must be full, meaning that all eight
of their entries are nonzero. After column and row switches, corner
and edge exchanges and interchange of the last two rows, the only
possibilities are

| Exceptional slot | First row | Second row | Third row |
| --- | --- | --- | --- |
| 0 | $(m,k,k,k)$ | $--++$ | $-+-+$ |
| 0 | $(m,k,k,k)$ | $-+-+$ | $-++-$ |
| 2 | $(k,k,m,k)$ | $--++$ | $-+-+$ |
| 2 | $(k,k,m,k)$ | $-+-+$ | $-++-$ |

In particular the four pairs of signs in the last two rows must all be
different. This is a necessary condition. The proof here does not
assume that any of these four patterns occurs. It needs no coprimality
of $m,k$. For normalized widths one has $\gcd(m,k)=1$.
Indeed a row with at most one entry below its maximum magnitude
has normalized width one unless that entry has strictly intermediate
magnitude. This justifies the form of the wide row in the theorem.

**The same conclusion holds** if we allow $P,Q,R>1$ to be arbitrary
pairwise coprime products of split primes. Require each prime in a group to carry its
group row multiplied by the prime's exponent in that group, up to a row
switch. The [first-order calculation](two-zeros.md) handles the extra
patterns with zeros in both narrow rows. This includes arbitrary
multiplicities of the two full directions and the exceptional direction.

The new step here extends Christopher D. Long's
[elimination of a full phase][projected] to all widths at once. The
integer relations and their rewrites use two symbolic powers of one
phase. The order of their exponents only needs to be checked on finitely
many intervals, including endpoints with ties. Long's [small-index
argument][small] previously forced $m/k>1/3$ for the three-prime-power
case, with three possible last-row pairs below $1/2$. His earlier
[width-three and width-four exclusions][projected] used fixed widths.

## A restriction to two gaps

**Further reduction for normalized widths.** Suppose $\gcd(k,m)=1$.
For $k/(k-m)\ge50$, each of the four patterns in the preceding
reduction satisfies the following sharper restrictions. A pair is aligned if
opposite narrow signs group the two corners together, and mixed if
they group a corner with an edge.

| Exceptional slot | Pairing | $n=k-m$ | Wide base $P$ |
| --- | --- | ---: | --- |
| Corner | Aligned | 1 | $P<256$ |
| Corner | Mixed | 1 | $P<625$ |
| Corner | Mixed | 2 | $5,13,17$ |
| Edge | Aligned | 2 | $P^2<2^{23}$ |

Every divisor prime of $P$ in the edge case admits $2$ as a fourth
power and is at least 73. The mixed edge possibility is eliminated.
This reduction uses the [explicit mixed approximations](mixed.md),
[aligned approximations](aligned.md) and [inert-prime sieve](local.md).
It does not impose an upper cutoff on $k$ or on the center.

With [Long's paired interval result][paired] as an additional input,
$2k\ge101n$ is necessary. **The table then covers all normalized
widths** and in particular excludes every $k-m\ge3$. The interval
result is a separate, unrefereed computer-assisted argument. The
[exponent argument](exponents.md) eliminates all rows of the table.

## 1. Normalization

Order the opposite offsets as $D=(a,b,a+b,a-b)$, with the two corners
first. Indeed opposite entries add to twice the center and the magic
sum is $3e^2$, by counting the four lines through the center. For
opposite roots $u,v$ let $z=(u+v+i(u-v))/2$. Then $z$ is a Gaussian
integer, $z\bar z=e^2$ and $\operatorname{Im}(z^2)$ gives the signed
offset. Every center prime splits. An inert divisor of $e$ divides
every $z$, and $2\mid e$ forces both coordinates of every $z$ to be even
by reduction of the norm modulo four. Either contradicts primitivity.

At $p^l\parallel e$ write the two valuations of $z$ as $l+j,l-j$.
The offset is divisible by $p^{2(l-|j|)}$. For $j\ne0$ the valuation
is exactly $2(l-|j|)$ since the two terms in $z^2-\bar z^2$ have
different valuations at either Gaussian prime. At most one offset vanishes
modulo $p$, since every two forms in $a,b$ have determinant $\pm1$ or
$\pm2$ and primitivity precludes vanishing of all four. This gives
at most one zero in each of the last two normalized rows. At an edge
exception the other offsets include a unit and twice that unit up to
sign modulo $p$. Their signed values are squares since $p\mid e$.
Thus $2$ is a quadratic residue, $p\equiv1\bmod8$ and $p\ge17$.

Choose one Gaussian prime above each rational prime and form their
products $\alpha,\beta,\gamma$ with multiplicities in $P,Q,R$. Put

$$
 X=(\alpha/\bar\alpha)^2,\qquad
 Y=(\beta/\bar\beta)^2,\qquad Z=(\gamma/\bar\gamma)^2.
$$

These phases have modulus one and pairwise disjoint nonempty valuation
supports. By Gaussian factorization, up to a sign $(z/e)^2$ is the
monomial with the corresponding column of indices. Invert individual
monomials to make the wide row positive. With $o$ the exceptional slot,
the equations now read

$$
 D_j/e^2=s_j\operatorname{Im}W_j,\qquad
 W_j=X^{k-n[j=o]}Y^{f_j}Z^{b_j},\qquad
 s_j\in\{1,-1\}.
$$

Here $f,b$ denote the last two rows, and square brackets denote an
indicator. Negate all offsets to set $s_0=1$. The physical exchanges
preserve the two equations up to new signs. Repeated columns give
equal absolute offsets and are impossible. Choose the first nonzero
of each last row negative by changing the prime orientations. Use
$o=0,2$ and quotient by the swap in the other pair and by row
interchange. The four choices for the exceptional column reduce to two
because exchanging the edges amounts to negating the second corner.

## 2. Height inequalities for the finite reduction

Here are the exact inputs to [reduction.py](reduction.py). They use the
[local common-factor argument](../prime-support/three-block-p2qr.md),
[Long's weighted comparisons][weighted] and the corrected
[corner estimate][valuation].

### Oriented triples

Delete one slot and independently invert any of the remaining three
monomials, changing the signs on their imaginary parts accordingly.
There is an integer linear combination $L$ of the oriented monomials
whose imaginary part vanishes. Its coefficient magnitudes are $1,1,1$
for an edge deletion and $2,1,1$ for a corner deletion. It is nonzero.
A zero in the first case would give a primitive cube root of unity in
$\mathbb Q(i)$. In the second it would require equality in the triangle
inequality for two terms, repeating an absolute offset. The upper bound
by the sum of magnitudes is also strict.

For a row with retained signed entries $J$, put
$u=2\max(\min J,-\max J)$. The two Gaussian valuations of the rational
number $L$ over a prime of that group agree, giving at least $u$ times
the prime's exponent in the group. Away from the group primes $L$ is
integral. In a corner deletion $L$ is even at 2 because every monomial
has odd real part. Hence

$$
 P^{u_P}Q^{u_Q}R^{u_R}<K,\qquad
 K=3\ \text{for an edge},\quad K=2\ \text{for a corner}.
$$

For a corner deletion add $4h$ to the exponent of any row whose
retained entries are all the same signed extreme, where $h$ is the
difference between the maximum magnitude and the deleted magnitude.
To see this at a prime of group exponent $d$, put $l=v_p(e)$ and
choose the Gaussian place at which the three oriented terms scaled by
$e^2$ are units. Absorb signs to give these units $A_-,A_0,A_+$ imaginary
parts in arithmetic progression with difference divisible by $p^{2hd}$.
Their conjugates have valuation $4l$. Hence they agree modulo the
chosen prime to order $2hd$. The second difference $L'=e^2L$ is real,
so has order at least $4l$ by conjugation. Expanding the reciprocals at
$A_0$ gives

$$
 L'/e^4=\Delta(1/A)\equiv-L'/A_0^2\equiv0
 \pmod{\pi_p^{4hd}} .
$$

This proves the extra factor, also at a balanced deletion.

A triple whose two narrow rows each have constant sign after ignoring
zeros would give $P^{2m}<3$ or a stronger contradiction. Discard these
before the height calculation. This leaves 134 patterns, as in the
[weighted classification](../prime-support/three-block-p2qr.md).

### Comparisons at an exceptional group

Let $B$ be the group, $h$ its gap and $l$ its exceptional slot. At
each prime of $B$ take the same orientation of the three ordinary
columns, inverting each according to the sign of its entry in that
row so they all have poles. Modulo $B^{2h}$ the unnormalized offsets
are a common unit times the indicated multipliers.

| $l$ | $a$ | $b$ | $a+b$ | $a-b$ |
| --- | ---: | ---: | ---: | ---: |
| 0 | 0 | 1 | 1 | $-1$ |
| 1 | 1 | 0 | 1 | 1 |
| 2 | 1 | $-1$ | 0 | 2 |
| 3 | 1 | 1 | 2 | 0 |

Take a vector $t$ of three integers summing to zero, each of magnitude
at most two. Let $\delta$ be the weighted sum of the three oriented
columns. The distinguished coordinate is zero. Let $w$ be the absolute
sum of the weights at multipliers of magnitude two. Inverting the
whole product if needed, the monomial of exponent $\delta$ is congruent
to $\pm2^w$ at each pole prime to order $2h\,v_p(B)$. Indeed in
$2iD_j/e^2$ the inverse term relative to the pole has order $4v_p(e)$,
and the common factors cancel. The sign is the same at each prime,
including the signs from the inversions. If $\delta=0$ and $w>0$
this would imply $B^{2h}\mid2^w\pm1$, impossible.

For $\delta\ne0$ write the monomial as $(\eta/\bar\eta)^2$ with
$\eta$ the product of the chosen group factors or their conjugates
to the absolute powers in $\delta$. Then

$$
 M=N(\eta)=P^{|\delta_P|}Q^{|\delta_Q|}R^{|\delta_R|}.
$$

The following three bounds suffice.

* If $w=0$, then $B^{2h}<M$. Indeed $B^{2h}$ divides a nonzero
  coordinate of $\eta^2$ by the sign in the congruence, and both
  coordinates are nonzero by disjoint support.
* If $w=0$ and $B$ is a prime power, also $B^{4h}<2M$. For
  $\eta=x+iy$, the coordinate factors as $2xy$ or $(x-y)(x+y)$.
  The odd divisor prime cannot meet both factors by primitivity.
  Thus $B^{2h}$ divides one factor of absolute value below $\sqrt{2M}$.
  **Only this bound requires a single divisor prime.**
* If $w=1$, then $73 B^{2h}<9 M^2$. The norm of
  $\eta^2\pm2\bar\eta^2$ is $U^2+9V^2$ or $9U^2+V^2$, for
  $\eta^2=U+iV$. This norm is below $9M^2$ and divisible by $B^{2h}$.
  The quotient is $1\bmod8$ and is $1\bmod3$ or divisible by 9, since
  the prime 3 divides neither $B$ nor $M$. The positive possibilities
  below 73 are $1,9,25,49$. Each would make both the norm and
  $U^2+V^2=M^2$ squares, excluded by the
  [simultaneous-square descent](../prime-support/hourglass-sunit.md#a-211-relation-is-never-coherent).

### Why the calculation is uniform

Use the four real variables $P^m,P^n,Q,R$, independently relaxing
their shared-base condition. In the wide row $k=m+n$, and every
signed triple has a fixed order of entries for $m,n>0$. Thus its
exponent is linear and its two coefficients are obtained by evaluating
at $(m,n)=(1,0),(0,1)$, with the corner addition made for the actual
gap. For comparisons use the same two coordinates for $\delta_P$.
Skip an inequality if their signs oppose, so taking absolute values
commutes with this decomposition. The checker uses $w=2$ only for
the zero-vector contradiction.

Divide the four variables by their floors, 5 or 17 according to the
row. All inequalities are strict. One may increase any variables
equal to their floors slightly while preserving the finitely many
strict bounds. To eliminate a coordinate multiply a positive and a
negative inequality to powers cancelling that coordinate, and retain
bounds in which the exponent was zero. Right sides are positive
rationals and all power comparisons are exact. A nonnegative exponent
vector with right side at most one proves impossibility. Dropping
weaker inequalities with the same direction is optional.

| Bases | Patterns left | No full row | One full row | Two full rows |
| --- | ---: | ---: | ---: | ---: |
| Prime powers | 23 | 1 | 18 | 4 |
| Disjoint groups | 44 | 17 | 23 | 4 |

## 3. Uniform elimination when one narrow row is full

Put the full row first among the two narrow rows. Use
$T=X^k,\ B=X^n$. Invert column $j$ if $f_j=-1$ to extract a common
factor $Y$. Define

$$
 V_j=T^{f_j} B^{-f_j[j=o]} Z^{f_j b_j},\qquad t_j=s_j f_j,\qquad
 A=t_0V_0+t_1V_1-t_2V_2,\quad C=t_0V_0-t_1V_1-t_3V_3 .
$$

Both $YA$ and $YC$ are real. With a star inverting all variables,

$$
 H=AC^*-CA^*=0 .
$$

This is [Long's projection][projected]. Keeping **both** $T$ and $B$
as variables makes the support of $H$ independent of $k,m$.

Each record of [projected.json](projected.json) is a pattern, a sign
string and two lists of monomials. Each $[a,b,d,c]$ means $cT^a B^b Z^d$.
An empty second list uses the first for all $0<n/k<1$. Otherwise the
first covers $0<n/k\le2/3$ and the second $2/3\le n/k<1$.
The checker expands signs by $T\mapsto iT$, $B\mapsto-B$ and
$Z\mapsto-Z$. All recorded $T$ exponents are even. This is only data
compression. Every signed system is checked with its own $H$.

For a list $F$ set $J=F-F^*$. At a pole of $Z$ the checker subtracts
dyadic Laurent multiples of $H$ until every $Z$ exponent is nonpositive.
Independently it subtracts such multiples at a pole of $X$ until for
every remaining monomial

$$
 a+b\lambda\le0,\qquad \lambda=n/k .
$$

It verifies this linear inequality at both endpoints of the specified
interval. The first rewrite works since $T,B$ are units at the primes
of $Z$. The second works since $Z$ is a unit at the primes of $X$.
Inverting all variables and using $J^*=-J$ covers the opposite places.
All remaining primes see the original integral-coefficient expression.
Thus $J$ is a Gaussian integer and $j=\operatorname{Im}F=J/(2i)$ is
an integer, since the original phases have odd denominators.

Each monomial has imaginary part divisible by 8 at 2, by the fourth
power formula for a Gaussian integer of odd norm. At 3 its reduction
is a square in the norm-one group of order four, hence $\pm1$. Thus

$$
 24\mid j,\qquad |j|\le\sum |c|.
$$

The lists were found by solving linear equations for cancellation of
the positive powers and shortening the resulting integral vectors.
Discovery is separate from verification. In particular the checks use
no assertions about the ranks of those linear systems.

## 4. A leading coefficient obstruction for the whole interval

Take the resultant with respect to $Z$ of $H$ and $J-2ij$, shifting
each Laurent polynomial by a power of $Z$ to remove negative exponents.
A solution forces this resultant to vanish. It suffices to check
$j\ge0$ because the two resultant polynomials for opposite signs
have conjugate coefficients.

A resultant monomial $T^aB^b$ becomes $X^{ak+bn}$. Sort the exponents
by $a+b\lambda$. For the maximum, a pair $(a,b)$ strictly dominated
in the componentwise order can be ignored at every $0<\lambda<1$.
Cut the interval at every intersection of the undominated lines. On
open pieces the maximizing pair is constant. At a cut, combine **all**
terms of equal exponent and take the highest remaining nonzero
coefficient. This last step includes any initially dominated terms
if the leading terms cancel.

At a pole of $X$ over $p\mid P$, a nonzero leading coefficient
$u+iv$ must have order at least $2v_p(P)$ because consecutive distinct
integer exponents differ by at least one. With $g=\gcd(u,v)$ the
integer

$$
 g\left((u/g)^2+(v/g)^2\right)
$$

must then be divisible by $p^2$. Indeed the valuation of the rational
factor $g$ contributes $v_p(g)$, and the norm of the primitive factor
contains at least its valuation at the chosen Gaussian prime.
[projected.py](projected.py) rules this out for every candidate leading
coefficient and every allowed $p$ ($1\bmod4$, or $1\bmod8$ at an edge).
It also checks that no resultant becomes identically zero at a tested
slope. This completes the exclusion with no height or width cutoff.

| Patterns | Signed systems | Interval certificates | Resultants | Leading coefficients checked |
| ---: | ---: | ---: | ---: | ---: |
| 23 | 184 | 208 | 280 | 720 |

## 5. Both narrow rows have a zero

The [first-order proof](two-zeros.md) excludes all 17 such patterns
for disjoint groups. For the prime-power case there is also a short
independent argument, so the first-order calculation can be skipped.

The only such row pair is $-+0-,-+0+$ with $o=2$. This argument works
also with grouped bases. Put $V=YZ$. The corners have monomials
$X^k/V,X^k V$. The edge at slot 2 therefore equals, up to sign and
normalization, one of

$$
 2\operatorname{Im}(X^k)\operatorname{Re}V,\qquad
 2\operatorname{Re}(X^k)\operatorname{Im}V.
$$

Its denominator is supported on $P$ only, since its monomial is $X^m$.
Both coordinates of $V$ have exact denominator $(QR)^2$, by the
opposite nonzero valuations of $V$ and $1/V$ above each divisor prime.
Thus $(QR)^2$ divides one coordinate of $\alpha^{4k}$.
The triple omitting slot 2 with no inversions gives
$P^{2k}<3Q^2R^2$. The nonzero coordinate has absolute value below
$P^{2k}$, so the absolute quotient is one or two. The imaginary
coordinate is divisible by 8. The real one is odd, forcing
$|\operatorname{Re}(\alpha^{4k})|=(QR)^2$.

Write $\alpha^{2k}=x+iy$. Then $x^2+y^2=P^{2k}$ and
$|x^2-y^2|=(QR)^2$. After interchanging $x,y$ if necessary, the
three squares $(QR)^2,x^2,P^{2k}$ have nonzero square common
difference $y^2$. This contradicts
[Fermat's square-area descent](../coupled-p2qr-scan/four-angular-classes.md#fermats-descent-for-square-area).

## 6. From the four sign patterns to the exponent sieve

In the table the two narrow signs cancel on opposite sign pairs.
The pair containing the exceptional column has product $X^{k+m}$,
the other $X^{2k}$. Thus the primitive kernel coefficients have
absolute values $N,N$ on the first pair and $M,M$ on the other, where

$$
 d=\gcd(2k,k+m),\qquad N=2k/d,\quad M=(k+m)/d,\quad g=N-M=n/d .
$$

The signs in the kernel are constant within each pair and opposite
across the pairs. The two narrow rows force equal coefficients within
each pair and the first row supplies the remaining equation, so the
kernel is one-dimensional.

The hypotheses of [Long's paired interval theorem][paired] now hold.
All nonextreme indices occur in the same column. One can take
$q=X^d$ as his rational circle square, of reduced real-coordinate
denominator $P^{2d}$. In particular $N/g=2k/n$. His two bounds give
$2k\ge101n$ and $n^2<8kd$. Thus for the grouped bases as well, all
$m/k<99/101$ are excluded. For normalized $m,k$, $d=1$ or $2$.
For the integrality of the mixed coefficients in the second bound,
write $\sqrt{1-6t+t^2}=\sum f_jt^j$. Here $f_0=1$, $f_1=-3$,
$f_2=-4$. For $j>2$, $2f_j=-\sum_{r=1}^{j-1}f_rf_{j-r}$.
The two end terms combine to a multiple of four and all other terms
are multiples of four by induction, so $f_j$ is even for $j\ge2$.

The interval result uses the earlier [gap to $4/3$][gap] and
[extension to $6/5$][extension], then exact Laurent multipliers
for $6\le N/g<101$. In this application the $4/3$ boundary would
require $(k,m)=(2,1)$ after normalization, also covered by the
[existing three-group proof](../laurent-certificates/proof.md).
I ran the [interval checker][longcheck] with the
[coefficient table][longdata] at the pinned revision. It verified
537 multipliers, 6,840 leading-coefficient checks and 287,850
small-denominator square tests. These computations support the
interval argument. The preceding gap comparisons are mathematical
inputs.

The [Wronskian bound][wronskian] in the same project gave
$P^n<2^{300}$ for these patterns, since $P^n$ is the gcd of the
exceptional pair of roots by Gaussian factorization.

The two new approximation arguments apply directly when $k/n\ge50$.
They use the paired determinant and justify the common sign at
all divisor primes in each case. For [mixed pairs](mixed.md) a
change of variable gives four independent polynomials from a single
interpolation formula and yields $P^n<625$. For [aligned pairs](aligned.md)
the Fibonacci recurrence and a differential operator give three
rows whose determinant has a known first coefficient. They yield
$P^n<256$ at a corner or $P^n<2^{23}$ at an edge. Neither bound uses
the earlier Wronskian estimate. The [local calculation](local.md)
applies a fourth-power restriction at the wide primes and combines
residue classes at inert primes. This proves the two-gap reduction.

The [aligned determinant factors](reciprocity.md) give two separate
square conditions. Their Jacobi symbols already exclude every even
$k$ in the aligned corner case and most bases for $k\equiv1\bmod4$
in the aligned edge case. Finally the [width calculation](exponents.md)
uses congruences at fixed primes and Jacobi symbols at moduli depending
on the exponent. The height theorem is applied to a cubic in the
aligned cases and Long's quartic in the mixed cases. It suffices to
check the exponent of two in a nonzero difference, and all cases
are eliminated. This proves the theorem.

## Reproduction

Run the following from the repository root with Python 3.11 or newer.

~~~sh
python3 -B research/one-wide-row/reduction.py
python3 -B research/one-wide-row/projected.py
python3 -B research/one-wide-row/balanced.py
python3 -B research/one-wide-row/mixed.py
python3 -B research/one-wide-row/aligned.py
python3 -B research/one-wide-row/local.py
python3 -B research/one-wide-row/reciprocity.py
python3 -B research/one-wide-row/more_rows.py
~~~

The first prints both finite reductions and their surviving matrices.
The second reconstructs the projected identities, verifies both pole
rewrites and checks every resulting leading coefficient. The third
checks the auxiliary polynomials in the two-zero proof, including their
first-order residues. The next two verify the finite estimates in the
approximation proofs. The next two check the small-base and periodic
Jacobi exclusions. The last lists the linear algebra cases for the
rank-three corollary.

**The final exponent calculation is separate.** Follow the
[reproduction commands](exponents.md#reproduction) for the generator
and C++20 checker with GMP. All other new calculations use the
Python standard library only. None searches numerical center heights.

For the external interval input run the [pinned Python checker][longcheck]
with [its JSON table][longdata] beside it. The SHA-256 digests of the
two files used here are

~~~
12363d795d015e114d69ec9f040b6267e043fa8e08567ae919bc9e84a1919a0e  check_paired_intervals.py
0f063706831ef39de1f6d7ed1cbc2d115a695416398575baac2e5edfda552aeb  paired_intervals.json
~~~

[projected]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
[small]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/three-prime-small-intermediate.md
[weighted]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/p3qr.md
[valuation]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/valuation-rank.md
[paired]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-intervals.md
[wronskian]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-wronskian.md
[gap]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-gap.md
[extension]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-gap-extension.md
[longcheck]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/code/check_paired_intervals.py
[longdata]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/code/paired_intervals.json
[height]: https://arxiv.org/pdf/1301.7168#page=4
