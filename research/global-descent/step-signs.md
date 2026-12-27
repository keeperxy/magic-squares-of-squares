# An effective height bound when a sign pattern is missing

**2026-12-27. Proposed theorem, unrefereed.** This uses interpolation
on the [multiquadratic slope curve](slope-rank.md). It requires no
qualitative finiteness input, no rank assumption, no height cutoff
and no exceptional algebraic locus. It does require a restriction
on the signs at the primes of the **common step** for the resulting
fixed-slope height bound. These signs are different from Gaussian
orientations at center primes.

## Statement

Take positive primitive roots, center $E=e^2$, steps $A=hu$ and
$B=hv$, with $h>0$ and $\gcd(u,v)=1$. Put $M=\max(|u|,|v|)$.
Write the eight noncentral entries as $x_i^2=E+h\lambda_i$,
where the distinct nonzero labels $\lambda_i$ are
$\pm u,\pm v,\pm(u+v),\pm(u-v)$. We have
$$
 \gcd(e,h)=1,\qquad 8\mid h,\qquad 0<t=h/E<1/M .
$$
For each $p\mid h$ take the sign vector
$\tau(p)\in\{\pm1\}^8$ defined by $x_i/e\equiv\tau_i(p)$
modulo $p$ for odd $p$, or modulo four for $p=2$.
Include also $\tau(\infty)=(1,\ldots,1)$.

**Theorem.** If the list of vectors misses even one pattern then
$$
 \boxed{\quad E\le(16M)^{310000}.\quad} \tag{1}
$$
This applies, for example, if $\omega(h)\le254$, where $\omega$
counts distinct prime divisors. There is also the much smaller
bound $E\le(8M)^{18}$ if $\omega(h)\le8$, proved in §5.
The exponents in these statements have not been optimized.

More generally, select any $n$ of the eight coordinates,
$2\le n\le8$, restricting all the vectors to those coordinates.
For each of the $q=2^n$ patterns $\sigma$ set
$$
 h_\sigma=\prod_{\substack{p\mid h\\\tau(p)=\sigma}}p^{v_p(h)},
 \qquad W_\sigma=\log h_\sigma+
         \mathbf1_{\sigma=\tau(\infty)}\log(E/h),\qquad H=\log E.
$$
The weights sum to $H$. For every integer $c\ge1$ put
$$
 g=1+(n-3)q/4,\qquad m=qc/2+2g,\qquad
 N=qc/2+g-1,\qquad
 B_0=N!\,128^N(16M)^{Nm-N(N+1)/2}.
$$
Then
$$
 \boxed{\quad \frac c2 H\le
      m W_\sigma + \log\!\left(2^{21}B_0(128M)^m\right).\quad} \tag{2}
$$

In particular
$$
 W_\sigma=\frac Hq + O_n\!\left(\sqrt{H\log(16M)}\right). \tag{3}
$$
To see this take $c=\lceil\sqrt{H/\log(16M)}\rceil$. For the
lower bound in (3), the errors after dividing by $m$ are
$O_n(H/c+c\log(16M))$. For the upper bound sum the other $q-1$
lower bounds. When $\log(16M)>H$ use the trivial bound instead.
If the slope height is negligible compared with $\log E$, all
256 weighted sign patterns therefore approach equal proportions.

For (1) use $n=8,c=4$, giving $g=321,m=1154,N=832$ and
$Nm-N(N+1)/2=613600$. A missing pattern has $W_\sigma=0$.
In base $16M$ the logarithms of $N!$, $128^N$, $2^{21}$ and
$(128M)^m$ are bounded by $2080,1456,6,2308$, respectively.
Their sum with 613600 is less than 620000.

## 1. Sections separating a proposed square from the sign points

For just the selected $n$ labels consider the smooth projective
curve with function field generated over $\mathbb Q(T)$ by
$$
 Z_i^2=1+\lambda_i T .
$$
Independence of the square classes follows from the simple distinct
zeros. There are $q$ sheets and $n+1$ branch values including
infinity, all of inertia two, giving genus $g$. Let $D$ be the
reduced fiber at infinity of degree $q/2$. Over $T=0$ are the
$q$ rational sign points $P_\tau$. The proposed square gives
a rational point $P$ with $T=t$ and $Z_i=x_i/e$, distinct from
these fibers.

Put $d=2m-c$. The divisor
$$
 dD-m\sum_{\tau\ne\sigma}P_\tau
$$
has degree $dq/2-m(q-1)=2g$. Its linear system has no base point
by Riemann–Roch, also when $g=0$. In particular some section is
nonzero at $P$.

Every function with poles bounded by $dD$ has a unique expression
$$
 f=\sum_I Z_I A_I(T),\qquad
 Z_I=\prod_{i\in I}Z_i,\qquad
 A_I\in\mathbb Q[T],\qquad 2\deg A_I+|I|\le d , \tag{4}
$$
summing over all subsets including the empty set. Indeed the
displayed affine equations give a smooth model off infinity by
the distinct labels, and reduction of the squares gives its free
module basis. The character projections preserve the pole bound,
so it applies separately to every summand. Each $Z_i$ has a simple
pole and $T$ a double pole at each point of $D$.

## 2. Bounded integral interpolation

Use the Taylor branches with constant term one and write
$$
 C_I(T)=\prod_{i\in I}(1+\lambda_i T)^{-1/2},\qquad
 b(T)=\sum_{j=0}^{m-1}b_j(T/4)^j,\qquad
 \sigma_I=\prod_{i\in I}\sigma_i .
$$
The conditions of vanishing to order $m$ at all $P_\tau$ other
than $P_\sigma$ are equivalent to
$$
 A_I(T)=\sigma_I [b(T) C_I(T)]_{<m} . \tag{5}
$$
Here the bracket truncates before degree $m$. In fact $T$ is
a local parameter at each sign point. Inverting the character
table of the signs modulo $T^m$ gives (5) with $b$ equal to the
remaining sign value divided by $q$, modulo $T^m$. Conversely
the untruncated sum reduces at other signs to
$b(T)\prod_i(1+\sigma_i\tau_i)=0$. Every $A_I$ already has
degree below $m$ by (4).

Impose the remaining degree restrictions from (4) as homogeneous
linear equations on the $m$ unknowns $b_j$. Their number is
$$
 \sum_I\left\lfloor(c+|I|-1)/2\right\rfloor
 = qc/2+(n-3)q/4=N .
$$
The coefficients of $T^l$ of $C_I$ have denominator dividing
$4^l$ by the binomial series and absolute value at most
$128(4M)^l$. For the latter, each factor has coefficients bounded
by $(2M)^l$, and for $r=|I|\ge1$ there are
$\binom{l+r-1}{r-1}\le2^{l+7}$ terms. Multiply each equation
for coefficient $k$ by $4^k$. Its entry in column $j\le k$
is integral and bounded by $128(16M)^{k-j}$, and it is zero
for $j>k$.

The rational kernel is spanned by integer vectors with entries
of absolute value at most $B_0$. Indeed use a maximal nonsingular
minor, solving for those columns by Cramer's rule with one free
column at a time and clearing the common determinant. In a minor
of size $r$ the rows have $k\le m-1$ and the distinct column
indices sum to at least $r(r-1)/2$. The bound for its absolute
value is thus
$r!128^r(16M)^{rm-r(r+1)/2}\le B_0$ since $r\le N<m$.
The same conclusion holds for rank zero by coordinate vectors.
By §1 at least one of these bounded vectors gives $f(P)\ne0$.

## 3. Evaluation at the finite primes

Take $f$ so chosen. The number
$$
 J_0=4^m e^d f(P)
$$
is a nonzero integer. At degree $k<m$ the denominators in (5)
divide $4^k$. Each term in (4) has its $e$-denominator cleared
by $e^d$ because $Z_i=x_i/e$ and $t=h/e^2$.

At any prime $p\mid h$ with $\tau(p)\ne\sigma$, the untruncated
series (5) converge at $t$ and give a zero sum. In fact
$Z_i(1+\lambda_i t)^{-1/2}$ at this point equals exactly
$\tau_i(p)$. The binomial series has constant one and is
congruent to one modulo $p$ for odd $p$. At 2 it is congruent
to one modulo four since $v_2(h)\ge3$, the linear term has
denominator two and higher terms have denominators dividing $4^k$.

For odd $p$ all omitted terms of degree $k\ge m$ have valuation at
least $k v_p(h)$. At 2 the omitted terms after multiplication
by $4^m$ have valuation at least
$$
 2m+k(v_2(h)-2)\ge m v_2(h).
$$
All $Z_i$ are units at the primes in question. Thus
$$
 (h/h_\sigma)^m\mid J_0 . \tag{6}
$$

## 4. Evaluation at the real place

The coefficients of $b C_I$ in degree $k$ have magnitude at most
$256 B_0(4M)^k$ by the geometric series bound. Also
$|Z_I|\le 16$ since $x_i^2<2E$. As $Mt<1$, summing the first
$m$ terms gives $|f(P)|\le 2^{21}B_0\,4^m$.

If $\sigma\ne\tau(\infty)$ and $t<1/(8M)$, evaluate the
untruncated expressions on the positive real branches. The sum
is exactly zero, and bounding the discarded tails instead gives
$|f(P)|\le2^{21}B_0 (4Mt)^m$. For larger $t$ the original upper
bound suffices since $4^m\le(32Mt)^m$ there. In all cases
$$
 |J_0|\le 2^{21}B_0(128M)^m E^{m-c/2}
          t^{m\mathbf1_{\sigma\ne\tau(\infty)}}.
$$
Compare with (6), insert $t=h/E$, and take logarithms to get (2).

## 5. The small-support bound

Use the full eight coordinates and prepend a constant $+1$ for
the center, writing $s_\sigma$ for these nine-component sign
vectors. For any two different cells $i,j$ include the label
$\lambda_0=0$ at the center. Separate the primes of $h$ into
$h_+,h_-$ according as their two signs agree or disagree, with
full prime powers. Then
$$
 h_+\le2|x_i-x_j|,\qquad h_-\le2(x_i+x_j).
$$
Indeed use $(x_i-x_j)(x_i+x_j)=h(\lambda_i-\lambda_j)$.
The other factor is a unit at each odd prime under consideration
and has valuation one at 2.

The weight of disagreement is $\log h_-\le H/2+\log(8M)$.
The weight of agreement satisfies the same upper bound. If
$x_i+x_j\ge e$, then
$$
 h_+ E/h\le 2E|\lambda_i-\lambda_j|/(x_i+x_j)\le8Me .
$$
Otherwise one root is below $e/2$, so $h>3E/(8M)$ by the
bound $|\lambda_i|\le2M$ and again $h_+ E/h\le8Me$.

Form the real matrix $G=\sum_\sigma W_\sigma s_\sigma
s_\sigma^{\mathsf T}$. Its diagonal entries are $H$ and its
off-diagonal entries have magnitude at most $2\log(8M)$.
Distinct sign vectors have nonzero inner product since the
length is odd. If $r$ weights are positive, then
$$
 H^2+80H^2/r
 \le H^2+80\sum_\sigma W_\sigma^2
 \le\operatorname{tr}(G^2)
 \le9H^2+288\log^2(8M).
$$
For $r\le9$ this gives $H\le18\log(8M)$. Since
$r\le\omega(h)+1$ this proves the second bound.

## Consequences and limits

A fixed slope now has an explicit finite height range for any
proper square failing to realize all the patterns. This applies at
arbitrary Gaussian phase rank. Even when all 256 occur, (2) bounds
the center in terms of any one nonreal pattern's prime product
and the slope. The sizes are far too large to suggest a direct
enumeration in general.

In the [height-specialization theorem](height-specialization.md),
(1) places every primitive rational square missing a pattern in
the regime $h([A:B])\ge\eta h([E:A:B])$ above an absolute cutoff
for any fixed $\eta<1/310000$. Thus the bound of 727 there
applies outside its exceptional set and above its cutoff to
all those squares. The same implication holds whenever
$E\mid AB(A-B)(A+B)$, independently of (1). Indeed $E$ is
coprime to $h$, so $E\le|uv(u-v)(u+v)|\le4M^4$ in that case.

The method leaves open the simultaneous occurrence of all 256
patterns with nearly equal logarithmic weights. It supplies no
contradiction for a single square in that regime.
