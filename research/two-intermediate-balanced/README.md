# Two intermediate primes and one balanced prime

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.**

**Theorem.** Suppose the center of a primitive magic square of nine
distinct positive squares is $e^2$ and $e$ has exactly three distinct
prime divisors. Two strictly intermediate rows and one balanced row
are impossible at any widths. This covers the balanced cases of $(4,4,1)$ and
$(k,4,1)$ for every $k>1$, without a height bound.

Consequently **no prime can be balanced** for a three-prime center
root. Indeed its [rank is three](../prime-support/edge-norm.md).
The [endpoint result](../endpoints/) requires an intermediate row.
If there is just one, the [first reduction for one wide row](../one-wide-row/README.md#a-reduction-at-every-height)
already forces both other rows to be full. The question
with two intermediate rows and a full row is outside this calculation.

## Reduction to 52 patterns

Use the [signed-root normalization](../global-gaussian/one-full.md#1-normalization).
The slots are $D=(a,b,a+b,a-b)$ in center-one units, with
$x_j^2=1+D_j$, $y_j^2=1-D_j$ and the physical roots chosen to be
$1\bmod 4$. At each of the first two primes $p^k\parallel e$ the
absolute indices are $k$ except for one $0<m<k$. The third prime has
three extreme entries and a zero. The width is the largest absolute
entry after dividing the row by the gcd of its entries.

Use the [three-row census](../laurent-certificates/proof.md#2-counting-the-necessary-patterns)
with markers $2,1$ for $k,m$ in each intermediate row and $1,0$
in the last. Equal columns still force equal absolute offsets, and
the coherent-triple test uses only signs and zeros. Exchanging the
first two rows exchanges their unspecified magnitudes too. Of the 162
patterns, 19 have only corner exceptions, covered by the
[corner theorem](../intermediate-roots/).

For each intermediate row take the full sign vector $f$ with base
$p^m$ and the same vector with the exceptional slot zeroed with
base $p^{k-m}$. Keep the balanced row with base $p^k$. Apply the
[oriented triple bounds](../width-six/README.md#2-height-of-an-oriented-triple)
and [edge bounds](../prime-support/edge-norm.md) to these five rows.
The [splitting argument](../variable-width/README.md#1-normalization-and-inequalities)
works separately at each prime. The triple exponents add exactly.
In a comparison at one prime the other primes' contributions to the
upper bound can only increase by the triangle inequality.

At a row $i$ with one zero and base $P_i$, also compare any two
ordinary slots $j,l$ with equal absolute
[multipliers](../global-gaussian/midpoint.md#a-linear-factor-with-an-integer-quotient).
For the five-row matrix $A$ put $\sigma=A_{ij}A_{il}$. Then
$$
 P_i^4 < 2\prod_v P_v^{|A_{vj}-\sigma A_{vl}|}.
$$
Indeed the exceptional offset divided by an ordinary one vanishes
modulo $P_i^2$, even at an intermediate prime. As in the linked
comparison, the oriented phase ratio is $(\gamma/\bar\gamma)^2$
and is $\pm1$ modulo the chosen Gaussian prime power of norm $P_i^2$.
Writing $\gamma=x+\mathrm i y$ primitive, the single prime power
$P_i^2$ divides one of $x,y,x+y,x-y$. All are nonzero by distinctness
of absolute offsets, and each square is strictly below $2N(\gamma)$.
The displayed product bounds $N(\gamma)$ from above.

The [integer product check](../width-six/census.py) leaves 17, 22
and 13 patterns with respectively one, two and three edge exceptions.

## The two parameters at an edge

For an integer polynomial in the signed roots and offsets require
cancellation of all negative powers at the generic full row $f$ for every leading
sign and at the associated balanced row for the actual relative
leading signs. Leave the omitted roots symbolic at the balanced row.

Use the [two-parameter lemma](../intermediate-roots/README.md#2-two-local-parameters)
at either intermediate prime. Here is the extension to an exceptional
edge $o$. Take $D_o=S^{-2}$, $a=T^{-2}$ and $B=T/S$. The valuations
of $S,B$ are $m,k-m>0$. Write $D=L/T^2+N/S^2$ with
$$
 (L,N)=
 \begin{cases}
 ((1,-1,0,2),(0,1,1,-1)) & o=a+b,\\
 ((1,1,2,0),(0,-1,-1,1)) & o=a-b.
 \end{cases}
$$
Write $X_j=x_j$, $Y_j=s_j y_j$ for the column switches $s_j$.
As in the lemma $Y_j/X_j$ reduces to $-\mathrm i f_j$ at all four
slots since every index is nonzero. The ordinary roots have expansions
$$
 (X_j,Y_j)=\frac{b_j\sqrt{L_j}}{BS}
 \left(\sqrt{1+(N_j+S^2)B^2/L_j},
 -\mathrm i f_j\sqrt{1+(N_j-S^2)B^2/L_j}\right)
$$
with $b_j=\pm1$. The omitted pair is
$S^{-1}(\sqrt{1+S^2},-\mathrm i f_o\sqrt{1-S^2})$ after choosing the
sign of $S$. The unit square roots have constant one. All denominators
in the series are units at the odd prime.

For fixed formal $S$, the marked balanced expansion kills negative
powers of $B$. For fixed formal $B$, the generic full expansion
kills negative powers of $S$ by substituting $b/a=B^2-1$ or $1-B^2$,
respectively. Both expansions come from the same series with finite
lower bounds on each exponent. Thus its value is integral throughout
$0<m<k$. The sign of $\sqrt2$ is handled by separating coefficients
over $\mathbb Q(\mathrm i)$, leaving two relative sign choices on
the corners. A corner exception has four choices.

## Exact calculation

Use the [split kernel](../global-gaussian/two-full.md#computing-the-functions)
on all five rows, with even total degrees through the indicated bound.
Check all eight physical switches and all relative sign choices at
the three zeros. Each selected polynomial has integer
value by the preceding argument and the usual balanced expansion.
Only primes of $e$ could have occurred in its denominator.

Write $a=8\cdot2^h U$, $b=8\cdot2^l V$. If no corner is exceptional,
take $h=l=1$. If just one corner is ever exceptional, use exponent
one there and zero on the other. Otherwise take both zero. Indeed
an edge exception forces $p\equiv1\bmod8$ by the multiplier 2,
so for $\pi=u+\mathrm i v$ above $p$ with $u$ odd we have $4\mid v$
and its Gaussian phase $(\pi/\bar\pi)^2$ is $1\bmod16$.
At all other primes the ordinary indices agree up to sign, and
inversion preserves a phase modulo 16 by the
[phase congruences](../laurent-certificates/proof.md#1-from-offsets-to-phases).
Consequently the two edges and every never-exceptional corner have
equal offsets modulo 16, even after switches. The offset equations
give the claimed divisibilities.

Use the [dyadic bounds and lift](../global-gaussian/mixed.md#integral-functions)
after scaling each jet coefficient by $2^{hi+lj}$ in bidegree $(i,j)$.
At singular branches check up to three factors per repeated-entry
line. Use the [transverse expansion](../global-gaussian/two-edges.md#4-dyadic-certificate-and-repeated-diagonals)
without a half-angle variable. Substitute
$$
 a=t,\qquad b=dt+4(1-t^2)(1-4t^2)w,\qquad d=0,\pm1.
$$
The multiplier of $w$ is a unit over $\mathbb Q[[t]]$, so the order
in $w$ gives the multiplicity at $b=da$. For $a=0$ exchange $a,b$
and interchange the two roots at $a-b$. Check successive coefficients
of the centered polynomial exactly by radical mask and degree in $t$.
In $U,V$ the axes stay fixed and the diagonals have directions
$(2^l,\pm2^h)$ reduced to primitive pairs. Divide by the corresponding
monic linear forms, exchanging variables if needed. The factors
are pairwise nonassociate primes in the formal series ring. At a
proper grid none vanishes.

The [lift](../global-gaussian/one-full.md#4-small-integer-values-and-two-variable-lifting)
bounds each integer $(F-F(0,0))/2^S$ after checking coefficientwise
divisibility. If forced to zero, its quotient by the certified factors
must vanish too. A branch succeeds only if no residue survives or the
linear minor test isolates the origin, which has repeated entries.

Run [the verifier](verify.py) at the repository root with Python
3.14.4, NumPy 2.3.5 and python-flint 0.9.0.

~~~sh
python3 -B research/two-intermediate-balanced/verify.py
~~~

The entries of `GROUPS` give degree, maximum number of initial basis
rows, shift and depth limit. Lattice reduction chooses combinations.
The integer identities, bounds, divisibilities and residue exclusions
are exact.

The completed run checked $17\cdot256+22\cdot128+13\cdot64=8000$
signed branches. In 917 no residue survived. The remaining 7083
isolated the origin. The maximum lifting depth was 19. This finishes
the exclusion for every pair of intermediate magnitudes.
