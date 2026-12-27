# Three center primes with all exceptions at corners

**Proposed computer-assisted proof, 2026-12-27. AI-generated and
unrefereed.** There is no height cutoff. This leaves the general
three-prime problem open.

**Theorem.** Suppose the primitive center root $e$ has exactly three
distinct prime divisors. At each prime suppose one corner pair has
both roots divisible by the prime. Then the exceptional Gaussian index
at **each** of the three primes must be nonzero.

The [one-wide-row theorem](../one-wide-row/) already rules out two
or more zero indices, using the [rank bound](../prime-support/edge-norm.md)
and [endpoint theorem](../endpoints/) when necessary. We rule out
one zero and two strictly intermediate magnitudes. In particular
$e=p^k q^\ell r$ is impossible under the corner hypothesis, with
no restriction on $k$ or $\ell$. A prime occurring only once in $e$
cannot have a strictly intermediate magnitude.

The key is a way to use the [signed-root polynomials](../global-gaussian/one-full.md)
at **any** strictly intermediate magnitude. The same polynomial works
over an entire interval. This differs from a comparison of the orders
of individual terms at the endpoints, since different cancellations
can occur at the two ends.

## 1. The nineteen patterns

Use the [Gaussian normalization](../variable-width/README.md#1-normalization-and-inequalities).
The four slots are the opposite pairs with offsets in center-one units
$$
          D=(a,b,a+b,a-b),\qquad x_j^2=1+D_j,\quad y_j^2=1-D_j .
$$
Each center prime splits in the Gaussian integers. At $p^k\parallel e$
write the absolute indices as $k$ except at one slot $o$, with magnitude
$m<k$. The roots in this slot before dividing by $e$ are both divisible
by $p$ and the ordinary slots have unit roots there. At $0<m<k$ the
normalized exceptional roots have valuation $-m$ and $D_o$ has valuation
$-2m$. At $m=0$ the two normalized roots are integral there.

The first two rows have $0<m<k$ with their own choices of $m,k$.
Represent the two magnitudes by markers 1 and 2, respectively.
In the last row use markers 0 and 1. A column inversion makes the
first row positive. Signs in the other two rows are arbitrary up
to row reversal. All three exceptional positions lie in the first two
columns. Equal columns force equal absolute offsets. Remove
[coherent triples](../laurent-certificates/proof.md#2-counting-the-necessary-patterns)
since the first row is strictly positive. These tests use just the
markers and signs. The checker uses the largest representative over
either choice of the first row and independent swaps of the corners
and edges. There are 19 patterns.

For each of the first two primes use two formal bases $p^m,p^{k-m}$
with rows $f,b'$ respectively. Here $f$ is the sign vector of the
actual row, and $b'$ is $f$ with a zero in slot $o$. Use the full
prime power and the given row for the third prime. Let $A$ be this
five-row matrix and $P_i$ its bases.

* Apply the [oriented triple inequalities](../width-six/README.md#2-height-of-an-oriented-triple).
  The decomposition is exact separately at each prime, as shown
  in [the one-variable calculation](../variable-width/README.md#1-normalization-and-inequalities).
* At a row $i$ with one zero choose any two ordinary slots $j,t$,
  and set $\sigma=A_{ij}A_{it}$. We have
  $$
           P_i^2 < \prod_u P_u^{|A_{uj}-\sigma A_{ut}|}.
  $$
  In fact the two offset multipliers at a corner have equal absolute
  value, and the ratio of the two oriented phases is $\pm1$ modulo
  the chosen Gaussian prime to order at least twice the gap $k-m$.
  This follows by the [linear comparison](../global-gaussian/midpoint.md#a-linear-factor-with-an-integer-quotient)
  since $D_o$ has valuation at least $-2m$ and an ordinary offset
  has valuation $-2k$. Write the phase ratio as
  $(\gamma/\bar\gamma)^2$ with $\gamma=x+\mathrm i y$ primitive
  and supported away from the chosen prime. Its norm $N$ exceeds
  one since the absolute offsets are distinct. As $P_i$ is a prime
  power, $P_i^2$ divides one of $x,y,x-y,x+y$, all nonzero.
  Consequently $P_i^2\le\sqrt{2N}<N$ since $N\ge5$. Splitting
  exponents of the other primes and applying the triangle inequality
  can only increase the product on the right.

The [integer product checker](../width-six/census.py) verifies the
contradiction for 12 patterns. The remaining seven are treated without
further size restrictions.

## 2. Two local parameters

Use the [signed coordinates and switches](../global-gaussian/one-full.md#1-normalization).
At a fixed prime of an intermediate row write $X_j,Y_j$ for the
two normalized roots with the column switches applied. With the
chosen embedding of $\mathrm i$ and sign row $f$, the ratio
$Y_j/X_j$ reduces to $-\mathrm i f_j$ at every slot, including $o$.
Indeed $X_jY_j+\mathrm iD_j$ and $X_jY_j-\mathrm iD_j$ are reciprocal,
and $D_j/X_j^2$ reduces to one. The sign of the nonzero index
selects the factor of positive valuation.

**Lemma.** Take an integer polynomial in the signed roots and the two
offsets. Impose both of the following conditions as in the
[boundary expansion](../global-gaussian/one-full.md#3-integral-functions-from-specified-signed-roots).

1. All negative powers vanish at the full row $f$ for generic ratio
   of the offsets, for all leading signs.
2. All negative powers vanish at the balanced row $b'$ for the
   specified relative leading signs of the three ordinary slots,
   with the omitted root pair left symbolic.

Then its value at the intermediate prime with those ordinary signs
is integral for every $0<m<k$.

**Proof.** Write $D_o=S^{-2}$ and the other corner offset as $T^{-2}$,
taking a finite local extension if needed. Set $B=T/S$. The valuations
of $S$ and $B$ are $m$ and $k-m$, both positive. Choose the sign of
$S$ so that
$$
 X_o=S^{-1}\sqrt{1+S^2},\qquad
 Y_o=-\mathrm i f_o S^{-1}\sqrt{1-S^2}.
$$
At an ordinary slot write $D_j=L_j/T^2+N_j/S^2$, with $L_j=\pm1$,
$N_j\in\{0,\pm1\}$ given by the offset forms. The expansions are
$$
\begin{aligned}
 X_j&=\frac{b_j\sqrt{L_j}}{BS}
  \sqrt{1+(N_j B^2+B^2S^2)/L_j},\\
 Y_j&=-\mathrm i f_j\frac{b_j\sqrt{L_j}}{BS}
  \sqrt{1+(N_j B^2-B^2S^2)/L_j}.
\end{aligned}
$$
Use constant-one square roots of the units and $\sqrt{-1}=\mathrm i$.
The relative signs $b_j$ agree with those of the balanced expansion
since $B$ has positive valuation.

Substitution gives a power series in $B,S$ with integral local
coefficients after multiplication by a fixed monomial clearing
negative powers. The binomial coefficients are integral at odd primes.
With $S$ held formal, expansion in $B$ is the balanced expansion
after $T=BS$, with the omitted offset and roots specialized as above.
Condition 2 kills every negative power of $B$. With $B$ held formal,
expansion in $S$ is the full expansion at $b/a=B^2$ or $B^{-2}$
according to which corner is omitted. Its original local parameter
$a^{-1/2}$ is $S$ or $BS$. The identities at a generic ratio remain
identities of Laurent series in $B$, including the chosen leading
radicals. Condition 1 therefore kills every negative power of $S$.
The two expansions describe the same series since the unit roots
with constant one are unique. All terms now have nonnegative powers
of both parameters, giving convergence and integrality. $\square$

## 3. Finite calculation

For the seven patterns take all five formal rows simultaneously.
The two full rows require generic cancellation. Each of the three
balanced rows has four choices of relative signs on the ordinary
roots, including the row for the actually balanced prime. The lemma
makes the first two pairs of conditions sufficient at their actual
primes. At the third use the balanced expansion directly. The root
coordinates have no other denominator primes.

Use [the split basis](../global-gaussian/split_sections.py) with
even total degrees through eight and [the exact sign changes](../global-gaussian/sections.py).
The signed values obtained this way are integers. Check all eight
column switches modulo simultaneous reversal and every relative
sign branch. The simultaneous switches of both roots in each slot
allow reuse of the same basis as in the [two-direction proof](../global-gaussian/two-full.md).
The [dyadic calculation](../global-gaussian/mixed.md) uses $a=8U$,
$b=8V$ with physical roots $1\bmod4$, shift 18 and depth at most
18. It bounds every normalized integer by the real triangle inequality
and checks possible levels by [simultaneous lifting](../global-gaussian/one-full.md#4-small-integer-values-and-two-variable-lifting).
The lattice reductions only select integer combinations. Boundary
identities, divisibility, real bounds and lift exclusions are exact.

Run [the verifier](verify.py) from the repository root with Python,
NumPy and python-flint in the [same environment](../global-gaussian/).

~~~sh
python3 -B research/intermediate-roots/verify.py
~~~

The seven surviving patterns give $7\cdot8\cdot4^3=3584$ signed
branches. In the recorded calculation 644 have no residue satisfying
the conditions for a proper grid and 2940 have only the isolated
origin. The maximum lifting depth is nine. The origin has repeated
entries, so these two outcomes exhaust the exclusion.
