# Three Gaussian rows with one width unrestricted

**Proposed computer-assisted proof, 2026-12-27.** This is AI-generated
research and has not been peer reviewed. The general existence problem for
a magic square of nine distinct positive squares remains open.

**Theorem.** Suppose the primes of the primitive center root $e$ can
be partitioned into three nonempty groups. Within a group the Gaussian
index rows, divided by their individual gcds, agree up to sign. Their
widths cannot be $(k,2,1)$, $(k,2,2)$ or $(k,3,1)$ for **any**
integer $k>1$. The width is the maximum absolute value in a divided
row. The three groups can have arbitrary sizes and prime multiplicities.

**Corollary.** For three distinct primes $p,q,r$ the center root cannot
be $p^a q^b r^c$ when $a,b,c\ge1$ and $b+c\le4$. Equivalently, if it
has just three distinct prime divisors, the two smallest exponents
must sum to **at least five**. The largest exponent is unrestricted.

Indeed the normalized widths divide $a,b,c$ respectively. The
[rank bound](../prime-support/edge-norm.md) forces three independent
rows. If no width exceeds one apply the [endpoint theorem](../endpoints/).
If only one does apply the [one-wide-row theorem](../one-wide-row/).
Otherwise the width lists above cover all possibilities after
permutation, including $(2,2,1)$ when the first row has width one.

At the [rank-three lower bound](../rank-three/) of nine prime
factors counted with multiplicity, the only exponent lists still
allowed by these two bounds are $(4,4,1)$, $(4,3,2)$ and $(3,3,3)$.
Indeed, order $a\ge b\ge c$. Then $a=9-(b+c)\le4$, and each
width must equal its exponent since their sum is at least nine.
The [next calculations](../independent-2026-audit/lavault-and-prime-support.md#two-next-calculations)
describe what would improve the bound.

The starting points are [Christopher D. Long's Laurent method][laurent],
[elimination of a full phase][projected], and the [fixed-width
arguments](../width-six/) in this repository. We keep two powers of
one generator as separate variables. This makes it possible to certify
a whole open interval of ratios at a time. At the end we use the
residue of a bounded integer, even when it may be nonzero.

## Verification

Run these commands from the repository root with Python 3.11 or newer.
All finite witness checks use the standard library.

```sh
python3 -B research/variable-width/verify.py
python3 -B research/width-six/verify.py
python3 -B research/rank-three/verify.py --widths 2 2 1
python3 -B research/rank-three/verify.py --widths 3 3 1
```

The first command checks the open intervals in the table below. Use
`--widths 3 1` on that command, for example, to check just $(k,3,1)$.
The others cover [width six](../width-six/) and
[two fixed-width lists](../rank-three/proof.md) at the omitted
endpoints. None of those fixed lists uses a singleton-group assumption.
There is one further input for $(k,2,2)$, the
[hand check for the weights $1,3,4$](../unequal-character/k3.md).

[The verifier](verify.py) reconstructs the following census and
checks the records in order.

| Stage | [$(k,2,1)$](data/k-2-1.jsonl) | [$(k,2,2)$](data/k-2-2.jsonl) | [$(k,3,1)$](data/k-3-1.jsonl) |
|---|---:|---:|---:|
| Patterns before choosing eight signs each | 450 | 360 | 900 |
| Signed cases excluded by unsigned inequalities | 1,992 | 1,584 | 4,016 |
| Excluded by a constant local contradiction | 0 | 36 | 0 |
| Further exclusions by signed inequalities | 439 | 257 | 771 |
| Excluded by the weights $1,3,4$ | 0 | 9 | 0 |
| Remaining with a zero in the last row | 801 | 0 | 1,679 |
| Remaining with a full last row | 368 | 0 | 734 |
| Remaining with a wide last row | 0 | 994 | 0 |
| Cases using a single open interval | 870 | 453 | 1,659 |
| Cases using two intervals | 299 | 541 | 633 |
| Cases using three intervals | 0 | 0 | 121 |
| Intervals checked | 1,468 | 1,535 | 3,288 |
| Laurent expressions checked | 2,081 | 2,213 | 5,116 |
| Of these, using at least one inert prime in the sieve | 903 | 1,086 | 2,635 |
| Of these, using [interpolation at 2](interpolation.md) | 0 | 2 | 66 |

## 1. Normalization and inequalities

Use the [Gaussian representation](../width-six/README.md#1-four-signed-phases).
Write $g_p$ for the gcd of the four indices at $p$. Each group has
a base $P_i=\prod_{p\in i}p^{g_p}$, a Gaussian integer
$\gamma_i=\prod_{p\in i}\pi_p^{g_p}$ of that norm and a phase
$(\gamma_i/\bar\gamma_i)^2$, choosing one prime above each $p$ to
orient the row. Call the three bases $P,Q,R$ and the phases $X,Y,Z$.
For widths $(k,h,l)$ only primes $1\bmod4$ occur in $e=P^k Q^h R^l$. Write
$D=(a,b,a+b,a-b)$ for the signed offsets from $e^2$. The first two
positions are corners and the last two are edges.

In each row at least three indices have extreme magnitude. Invert
individual columns, changing the sign of their imaginary parts,
to make the first row positive. It has three entries $k$ and one
$m$ in position $o$, with $0<m<k$ and $\gcd(k,m)=1$. Set
$$
 n=k-m,\qquad \lambda=n/k,\qquad T=X^k,\qquad B=X^n .
$$
For the other rows $f,b'$ the equations are
$$
 W_j=T B^{-[j=o]}Y^{f_j}Z^{b'_j},\qquad D_j/e^2=s_j\Im W_j,
 \qquad s_j\in\{1,-1\}.
$$
Equivalently both $F=(1,1,-1,0)$ and $G=(1,-1,0,-1)$ annihilate
$(s_j\Im W_j)_j$. Each row of width $d>1$ has three entries of magnitude $d$ and
one of magnitude $0<j<d$ with $\gcd(j,d)=1$. A row of width one
has three signs and a zero, or four signs.

[The census](families.py) uses 2 and 1 as **markers** for $k$ and $m$
in the first row. It orients the two other rows up to negation, takes
the largest representative under independent corner and edge swaps
and uses all signs with $s_0=1$, since simultaneous negation is harmless.
The swaps preserve the offsets after suitable changes of sign.
For $h=l$ we also exchange the two fixed rows and discard identical
ones by the rank bound.
Equal columns and [coherent triples](../laurent-certificates/proof.md#2-counting-the-necessary-patterns)
are impossible. These decisions depend only on the markers.

The preliminary inequalities use four formal bases $P^m,P^n,Q,R$,
each at least five. Their respective rows are the all-ones row, the
row of ones with a zero at $o$, and $f,b'$. Only the *inequalities*
are expanded this way. The two powers of $P$ have the same prime support.

* For [triple bounds](../width-six/README.md#2-height-of-an-oriented-triple),
  the contribution $2\max(\min J,-\max J)$ of the oriented first row
  is exactly the sum of those of the two formal rows weighted by $m,n$.
  Indeed the entries have magnitudes $m$ or $k$ with at most one $m$.
  For mixed signs the smaller of the two extreme absolute values is $m$
  precisely when the exceptional entry stands alone on its side.
  For equal signs take the minimum magnitude. The extra inverse bound
  for a corner contributes $4n$ exactly when the three ordinary
  entries align and the exceptional corner is omitted.
* In the [local bounds](../width-six/README.md#3-local-powers-and-the-first-variation)
  at $P$ the ordinary exponents coincide, so a zero-sum product cancels
  the first row. The gap is $n$. Treating the exception as zero in the
  second formal row discards the first variation there. For bounds at
  $Q,R$, a formal exponent difference $(u,v,w,z)$ gives the actual
  difference $(mu+nv,w,z)$. Replacing $|mu+nv|$ by $m|u|+n|v|$
  can only weaken the upper bound. When $uv<0$ and $w=z=0$, skip
  this test in case the actual difference vanishes. A formally zero
  vector is always zero after substitution.
* The [edge inequalities](../prime-support/edge-norm.md) use the
  same gap and triangle inequality. Here the actual ratio cannot be
  constant because the offsets have distinct absolute values.

Each height exclusion checks an integer product of strict inequalities.
The search limits can only increase the number of remaining cases.
The separate constant local exclusions check numerator divisibility
directly. For $(k,2,2)$ the nonzero absolute numerators are
$1,2,3,7,9,15,17$, each smaller than the least possible prime square.

At $P$ consider the three columns away from $o$. Their two
differences in the $Y,Z$ coordinates can be dependent. In all nine
remaining instances the checker finds a nonzero relation of absolute
weights $0,1,3,4$ on the four columns, verified on **all four formal
rows** in $T,B,Y,Z$. It therefore holds after specialization as well.
The [unequal-weight argument](../unequal-character/) excludes this
relation for every placement of the weights and arbitrary support.

It suffices to cover $0<\lambda<1$. Every interval is open. The
permitted breakpoint $1/2$ implies $(k,m)=(2,1)$ in lowest terms,
giving the three fixed lists $(2,2,1)$, $(2,2,2)$ or $(3,2,1)$.
Only $(k,3,1)$ also uses $1/3$, giving $(3,3,1)$ with $(k,m)=(3,2)$.
This accounts for all omitted ratios by the fixed computations above.

## 2. Certifying integrality on an open interval

For $v=(t,b,y,z)$ put $U^v=T^t B^b Y^y Z^z$. Each witness is a
rational number of one of two types, with integer coefficients.
$$
 J_-=\sum_v c_v\Im U^v,\qquad J_+=\sum_v c_v(\Re U^v-1).
$$
[The pole calculation](pole_orders.py) works with the Laurent
polynomial $L=2iJ_-$ or $2J_+$. At each prime $p$ in a group, work
at $\bar\pi_p$ in the above orientation. The valuation of $U^v$ is
$-2g_p$ times the **weight**, respectively
$$
 kt+nb,\qquad y,\qquad z .
$$
No other rational prime divides a denominator. The conjugate prime
gives the same valuation of $L$, since conjugation preserves $L$
up to sign. It suffices to show that $L$ is integral at the chosen prime
and to compute its residue modulo $\bar\pi_p^{2g_p}$.

### Triangular reductions

At a row with an exceptional entry, call the exceptional column $h$.
Orient each of the four $W_j$ by raising it to the sign $\epsilon_j$
of the row entry, taking $+1$ for zero. Let $v_j$ be the resulting
exponent vector. At this prime the three ordinary $U^{v_j}$ have the
same positive weight, strictly larger than the weights of both
exceptional terms and the ordinary inverses. Take the first ordinary
column $r$ in physical order. For each of the two others $j$ write
$D_j=a_jD_r+b_jD_h$ by using the coefficient pairs of $a,b,a+b,a-b$.
Here $a_j\in\{\pm1,\pm2\}$. With $[v]=U^v-U^{-v}$,
$$
 s_j\epsilon_j[v_j]-a_js_r\epsilon_r[v_r]
                 -b_js_h\epsilon_h[v_h]=0 .             \tag{1}
$$
This gives an exact substitution between the two leading terms
$U^{v_j}$ and $U^{v_r}$, in either direction, plus lower terms.
Only powers of two can occur as denominators.

Write $u,v$ for the two leading differences $v_j-v_r$. Choose
two coordinates where the determinant of their restrictions is
nonzero. Project a monomial exponent onto these coordinates, express
the projection in the basis $u,v$ there, and take both floors.
If one is positive, translate (1) to replace the term using the
corresponding $U^{v_j}$, decreasing that floor by one in the
equal-weight contribution. If negative, use the inverse substitution
to increase it. The other floor stays fixed in that contribution.
A term with both floors zero is kept as a representative.

At $P$, for an interval $(a_0/b_0,a_1/b_1)$ the two endpoint
weights are $b_i t+a_i b$. Elsewhere use two copies of the ordinary
weight. Discard a term whenever both weights are nonpositive and
at least one is negative. Its *actual* weight is then a negative
integer throughout the interval, so it vanishes modulo
$\bar\pi_p^{2g_p}$. All lower terms in (1) weakly decrease both
endpoint weights. For a strictly positive endpoint they decrease
the corresponding weight strictly, including at $\lambda=1$.
For a zero left endpoint the preparatory step below ensures that
the left weight at $P$ starts nonpositive. Thus any branch with
infinitely many strictly lower steps would eventually be discarded.
Between these steps the sum of absolute floors decreases. This
justifies the finite recursion.

The checker sums exact coefficients, requiring every remaining
exponent to have **both** weights zero. This proves integrality and
computes the residue. When the third row is full the witness uses
no $Z$, so it is already integral at every prime in that group.

### A zero left endpoint

If $t>0$ appears at this stage, the checker requires a full last row. Put
$\delta_j=b'_j=\pm1$ and let
$$
 A=\sum_j F_j s_j\delta_j W_j^{\delta_j}/Z,\qquad
 C=\sum_j G_j s_j\delta_j W_j^{\delta_j}/Z .
$$
Both $ZA$ and $ZC$ are real. Hence
$H=A C^*-C A^*=0$, where $*$ inverts all variables.
In expanding $H$ the coefficient for the ordered pair $i,j$ is
$(F_iG_j-F_jG_i)s_i\delta_i s_j\delta_j$.
Its $T$-exponents belong to $\{-2,0,2\}$ and $Z$ is absent.
The checker requires that the positive $T$-powers of $L$ are
only $T^2$ and divides their coefficient by that of $T^2$ in $H$
by exact Laurent subtraction. It accepts only a zero remainder
using dyadic coefficients. Subtracting these multiples of the
**whole** $H$ leaves $t\le0$ and preserves the value. This rewrite
is needed only at $P$.


## 3. Restricting the integer and ruling out a prime

The [integer calculation](integer_values.py) now has $J_\pm\in\mathbb Z$.
It uses
$$
 |J_-|<\sum |c_v|,\qquad
 |J_+|<\sum |c_v|+\left|\sum c_v\right|.
$$
Indeed every monomial has real part $1\bmod32$ and imaginary part
$0\bmod8$ and $0\bmod3$, by the [phase congruences](../laurent-certificates/proof.md#1-from-offsets-to-phases).
This excludes imaginary part $\pm1$ and real part $-1$. Equality
in the real bound would require every real part to be one, which
gives zero. The same congruences give $24\mid J_-$ and $32\mid J_+$.

The following sieves may reduce these finite lists.

1. For the four formal variables use their imaginary parts divided
   by 8, reduced modulo 32, as a vector $w$. This is additive under
   multiplication because all real parts are $1\bmod32$. At an
   exceptional edge, the leading ratio in (1) for the other edge
   relative to a corner is $\pm2$ modulo the chosen prime. It is
   a square of a unit, so $2$ is a square modulo $p$ and $p\equiv1\bmod8$.
   The even coordinate of $\gamma_i$ must then be divisible by 4, so
   the corresponding components of $w$ are even, including both
   $T,B$ if this is the first row. Enumerate the vectors satisfying
   these requirements and both linear offset equations modulo 32,
   lifting one bit at a time. The value of $J_-/8$ is
   $\sum c_v(v\cdot w)$ modulo 32. For $r=(\Re U^v-1)/32$ and
   $u=\Im U^v/8$, the unit norm gives $r+16r^2+u^2=0$. Hence
   $r\equiv-u^2-16u^4\equiv-17(v\cdot w)^2\bmod32$.
   This computes $J_+/32$ modulo 32.
2. At each listed prime $\ell\equiv3\bmod4$, enumerate squares in
   the finite norm-one circle over $\mathbb F_\ell$. The checker
   verifies the cyclic enumeration. Choose $T,Y,Z$ and enforce the
   relation on the three ordinary offsets first. One of $F,G$ then
   determines the required exceptional sine, with coefficient $\pm1$.
   Try all angles having that sine and recover $B$. Evaluate $J_\pm$
   on these points and retain only attainable residues. Treating $T,B$
   independently enlarges the search space in both sieves.

A second way to force $J=0$ uses [2-adic interpolation](interpolation.md).
The checker first proves divisibility by a power of two by testing a
finite grid in the two free variables. Its height check then gives
vanishing. These certificates use precisions from 34 to 44 bits.

For each interval choose **one group**. For each witness construct
an integer divisible by $p^2$ for every prime $p$ in that group.

* If the only possible $J$ is zero and the residue in Section 2 consists of
  a single monomial, use the numerator of its coefficient. The
  monomial is a unit at the prime.
* Otherwise the group is $P$. The differences $u,v$ in Section 2 involve
  only $Y,Z$. The leading terms give $U^u=c_1,\ U^v=c_2$ modulo
  $\bar\pi_p^{2g_p}$, with $c_1,c_2$ signed powers of two. Use the
  quotient of the Laurent algebra in $Y,Z$ by these two binomials
  over $\mathbb Z[1/2]$. It has a basis indexed by the cosets of
  $\mathbb Zu+\mathbb Zv$ in $\mathbb Z^2$. Indeed reducing to a
  representative multiplies by a unique $c_1^a c_2^b$ since $u,v$
  are independent. There are $d=|\det(u,v)|$ representatives, all
  reached in $\{0,\ldots,d-1\}^2$ since $d\mathbb Z^2$ lies in the lattice.

  Write the products of the basis elements by the residue of $L$
  as the rows of a matrix $A$. Evaluating the basis gives a vector of
  units modulo $\bar\pi_p^{2g_p}$. If $J=j$, this vector is killed by
  $A-2jI$ for a cosine witness or by $A^2+4j^2I$ for a sine witness.
  Applying the adjugate shows that $p^{2g_p}$ divides the numerator of
  the determinant. This argument works even if $p\mid d$. Use the lcm
  of the numerators over the allowed $j$, with a zero determinant giving no restriction.

Take the gcd over the witnesses. The checker verifies that it is
nonzero and has no prime square factor with $p\equiv1\bmod4$, or
$p\equiv1\bmod8$ for an exceptional edge. This contradicts nonempty
support and completes the interval argument.

## Certificate format and discovery

Each line is `[matrix, signs, patches]`. Each patch consists of
`[[a0,b0,a1,b1], group, witnesses]` with rational endpoints as in Section 2
and group numbered from zero in order $P,Q,R$. A witness consists of
`[parity, terms, test]` with parity $-1$ for sine, $+1$ for centered
cosine. Each term `[t,b,y,z,c]` gives an exponent and its coefficient. The field
`test` is the list of inert primes, possibly empty, or a single
integer giving the interpolation precision.

For discovery, take short exponent vectors in boxes, reduce as in Section 2
and impose linear equations cancelling every nonzero weight. Short
vectors in the integer kernel give candidates for Section 3. For a full
third row one can impose divisibility by the leading coefficient of
$H$ as further linear conditions. The checker needs neither the choice
of boxes nor any assumption that the search found all such vectors.
It verifies the displayed witnesses directly.

[laurent]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md
[projected]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
