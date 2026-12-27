# A uniform exponent gap for two-prime hourglasses

Let $r_1,r_2,r_3$ be three nonzero rational numbers of distinct absolute
values. Suppose $1\pm r_i$ are rational squares and that a signed sum
of the $r_i$ vanishes. These are the $111$ conditions. Write $h_i^2$
for the reduced denominator of $r_i$, and $e=\operatorname{lcm}(h_i)$
for the primitive center root.

**Theorem.** Suppose $e=p^k q^\ell$ for distinct primes and all three
hypotenuses contain $q^\ell$. Then, up to permutation,
\[
  (h_1,h_2,h_3)=(p^kq^\ell,p^kq^\ell,p^s q^\ell),
  \qquad \boxed{\quad 15k/16<s<k.\quad} \tag{1}
\]
For $d=k-s$ we also have the height-dependent restriction
\[
  \boxed{\quad d^2\log p<4k\log 2+d\log224.\quad} \tag{2}
\]
In particular **no $111$ hourglass has primitive center $p^k q$
with $1\le k\le16$**, for arbitrary distinct primes $p,q$.
Indeed a prime of exponent one must occur in every hypotenuse by
[the two-prime consequence of Section 8](angular-relations.md).

The estimate (2) uses only rational and Gaussian arithmetic once
the support is known. The numerical constant in (1) uses a finite
calculation with [hourglass_gap.py](hourglass_gap.py).
Neither statement imposes an upper bound on the center. The case
where each prime has a deficient exponent in some hypotenuse is
outside this theorem. The [two-block exclusion for the full
square](../prime-support/two-block-exponent-one.md) uses the fourth
offset. Here only the three offsets are required.

## 1. Four rational square tests

By the [denominator lemma and Gaussian parametrization](../prime-support/hourglass-sunit.md),
the maximum exponent at each prime occurs at least twice, and both
primes are $1\bmod4$. There are only two absolute offsets with full
hypotenuse $p^kq^\ell$, since only the relative sign of the two
Gaussian valuations matters. Thus $s<k$ as above, and $s>0$ by
[Section 8 of the angular note](angular-relations.md).

Choose Gaussian primes $\pi,\rho$ above $p,q$. Define
\[
  \xi=(\pi/\bar\pi)^2=e^{i\gamma},\qquad
  (\rho/\bar\rho)^{2\ell}=e^{i\psi}.
\]
After conjugations and sign choices, the three signed offsets are
sines of $k\gamma+\psi,k\gamma-\psi,\pm s\gamma+\psi$.
The additive signs can still be arbitrary. Adding the first two
sines gives $2\sin(k\gamma)\cos\psi$, and subtracting gives
$2\cos(k\gamma)\sin\psi$. In either case we must have
\[
  Z^2=1+4F_k^2+4\delta F_k F_s,\qquad
  F_j=\sin(j\gamma)\ \text{or}\ \cos(j\gamma),\quad
  \delta=\pm1,\quad Z\in\mathbb Q. \tag{3}
\]
Indeed in the sum case
$(2\sin(k\gamma)+\delta\sin(s\gamma))\cos\psi
 =\pm\cos(s\gamma)\sin\psi$.
The sum of the squares of the two coefficients is
$\cos^2(s\gamma)/\cos^2\psi$. The difference case exchanges sine
and cosine. The denominators here are nonzero since the phases have
infinite order.

Write $H=2F_k+\delta F_s$ and $G_s$ for the other coordinate at
$s\gamma$. Thus $Z^2=H^2+G_s^2$, $0<|Z|<3$, and the only possible
denominator prime of $Z$ is $p$. Both coordinates of $\xi^j$
have valuation $-2j$ for positive $j$ by the conjugate valuation
formula. The valuations of $Z\pm H$ are $-2k$ and $2k-4s$
in some order. This follows by multiplication and subtraction,
since $p$ is odd. If $k>2s$, one factor would be a nonzero integer
of magnitude at least $p^2$, yet each is smaller than 6. Hence
$k\ge2d$.

## 2. A finite bound at every fixed ratio gap

Put
\[
 t=\lceil k/d\rceil,\qquad B=2^{t+v_2(t!)},\qquad
 b_j={1/2\choose j}\delta^j,\qquad
 u=\begin{cases}1&\text{for cosine},\\-i&\text{for sine}.\end{cases}
\]
Then $2F_j=u\xi^j+\bar u\xi^{-j}$. The coefficients $b_j$ are dyadic.
For $j\ge1$ their absolute values are the Catalan numbers
$\binom{2j-2}{j-1}/j$ divided by $2^{2j-1}$. Also
$v_2(b_j)=-j-v_2(j!)$ by the product formula. Thus $B$ clears
the coefficients through $j=t$ and $Bb_t$ is odd.

Use the rational approximation and the scaled difference
\[
 R=\sum_{j=0}^{t-1} b_j
      (u\xi^{k-jd}+\bar u\xi^{-(k-jd)}),\qquad N=B(Z-R). \tag{4}
\]
Take the sign of $Z$ such that at $\bar\pi$, where $\xi$ has a pole of
order two, $Z/(u\xi^k)$ reduces to 1. Put $z=\xi^{-1}$. Dividing
(3) by $u^2\xi^{2k}$ gives
\[
 (Z/(u\xi^k))^2=1+\delta z^d+O(z^{k+s}).
\]
Here $O(z^a)$ means valuation at $\bar\pi$ at least $2a$.
The remaining exponents before taking the square root are
$k+s,2k,3k-s,3k+s,4k$. Squaring the truncated binomial series and using
that the sum of the two unit square roots on the selected branch
is a unit yields
\[
 Z=u\sum_{j=0}^{t} b_j\xi^{k-jd}
           +O(z^{\min(s,(t+1)d-k)}). \tag{5}
\]
Consequently $N$ is integral at $\bar\pi$, hence at $p$ since
it is rational. No other denominators remain. Moreover
\[
  |N|<7B,
\]
because $|R|<4$ by
$\sum_{j=1}^h |b_j|=1-4^{-h}\binom{2h}h$.

### Integer ratio $k/d=t$

By (4) and (5), $N\equiv Bu b_t\bmod\bar\pi^{2d}$.
The difference cannot vanish. Indeed $N$ is even since $Z$ has
odd denominator and $B$ clears each earlier coefficient with an
extra factor of 2, and $Bb_t$ is odd. Taking complex
absolute values gives
\[
 \boxed{p^d\le 8B.} \tag{6}
\]

### Nonintegral ratio

Here $t\ge3$. Write
\[
 r=k-(t-1)d,\quad f=\min(r,d-r),\quad g=\max(r,d-r),\quad h=g-f .
\]
Then $0<r<d$ and $d=2f+h$. From (4) and (5),
\[
 N=B u b_t z^{d-r}-B\bar u b_{t-1}z^r+O(z^{d+f})
   =C z^f+C' z^g+O(z^{d+f}), \tag{7}
\]
where $C,C'$ are nonzero Gaussian integers of different absolute
values, each at most $B$. Indeed $s=(t-2)d+r\ge d+r$, and the
next conjugate term has exponent $r+d$. We claim
\[
 \boxed{p^{2f}\le7B,\qquad p^h\le8B.} \tag{8}
\]
If $N\ne0$, its rational integrality and (7) give $p^{2f}\mid N$.
If $N=0$, divide (7) by $z^f$ and clear $\pi^{2h}$. This gives
$\bar\pi^{2d}\mid C\pi^{2h}+C'\bar\pi^{2h}$. The right hand side is
nonzero by the different magnitudes, so $p^d\le2B p^h$. This also
gives the first bound.

For the second bound we may assume $h>0$. By (7),
$\bar\pi^{2g}\mid N\pi^{2f}-C\bar\pi^{2f}$. The latter cannot vanish
since $C$ is real or purely imaginary and $z^f$ is neither.
Hence $p^g\le8B p^f$, proving (8).

Combining the two cases gives $p^d\le56B^2$. Since
$B\le 2^{2t-1}<2^{2k/d+1}$, taking logarithms proves (2).
It also follows that for each fixed $\epsilon>0$ the condition
$s\le(1-\epsilon)k$ leaves a finite, effectively enumerable set
of $(p,k,s)$.

At $p$, the coefficient equations in Section 1 imply
that either $\cos\psi$ or $\sin\psi$ has valuation $2d$.
Indeed the two coefficients have valuations $-2k,-2s$, and at most
one coordinate of $e^{i\psi}$ can vanish modulo $p$. Hence
$p^d<q^\ell$. For the other direction, invert phases to align them
at $q$, adjusting signs in the additive relation. Their signed sum
is real and rational, has denominator dividing $p^{2k}$, and has
valuation at least $2\ell$ at one prime over $q$. It cannot vanish
since a zero sum of three complex unit vectors would require a
primitive cube root of unity in $\mathbb Q(i)$. Its absolute value
is less than 3 by distinctness. We obtain
\[
  p^d<q^\ell<\sqrt3\,p^k .
\]
Thus the same fixed $\epsilon$ leaves an effective finite list of
**centers**, including the other prime and its exponent.

## 3. Exclusion through $t=16$

The calculation eliminates (3) for $2\le t\le16$ and all $k,d$
giving that $t$. It uses the two smaller bounds (6) and (8) directly.
In both cases we may replace a power of a Gaussian prime by an
arbitrary primitive Gaussian integer $x+iy$ in the relevant norm
bound. Multiplication by $i$ leaves the squared quotient by its
conjugate unchanged, and conjugation negates both sines, leaving
(3) unchanged. Thus it suffices to take $x>y>0$ coprime of opposite
parity.

* When $k=td$, use $x+iy$ in place of $\pi^d$ and test the indices
  $t,t-1$ with $x^2+y^2\le8B$.
* Otherwise use $x+iy$ in place of $\pi$. Loop over $f\ge1,h\ge0$
  with $5^{2f}\le7B,\ 5^h\le8B$. The norm $P=x^2+y^2$ must satisfy
  $P^{2f}\le7B$ and $P^h\le8B$. Take $d=2f+h$ and
  $k=(t-1)d+r$ for $r=f,f+h$, the only possible remainders.
  No nonintegral ratio is needed at $t=2$ by Section 1.

For either pair of test indices, denoted again by $k,s$, the exact
integer to check is
\[
 P^{4k}+4U_k\big(U_k+\delta P^{2(k-s)}U_s\big),
 \qquad U_j=\operatorname{Re}\big((x+iy)^{4j}\big)
 \quad\text{or}\quad U_j=\operatorname{Im}\big((x+iy)^{4j}\big).
\]
It is (3) multiplied by $P^{4k}$ because the phase is
$(x+iy)^4/P^2$. The computation uses both signs and coordinates.

For larger norm bounds the program uses bit sets to skip residue
classes modulo small primes. In a row at fixed $y$, bit $x$ is
allowed at a sieve prime $l\nmid y$ precisely when the displayed
polynomial at $(x/y,1)$ is a square or zero modulo $l$. This is
necessary by homogeneity of degree $8k$. When $l\mid y$ the sieve
allows the entire row. Multiplication by
$(2^{cl}-1)/(2^l-1)$ repeats an $l$-bit pattern $c$ times without
overlap. The intersections are restricted to the disk and the
required parity. All remaining primitive pairs are checked by a
square-residue table followed by integer square root.

Run with Python 3.10 or later from the repository root.

```sh
python3 research/three-offsets/hourglass_gap.py
```

The calculation found **no square** for all 15 integer ratios and
1,054 disks for the other ratios. The largest integer-ratio disk
had norm bound $17\,179\,869\,184$ at $t=16$. This excludes
$\lceil k/d\rceil\le16$, so $k/d>16$. Equivalently $s>15k/16$,
as claimed.

The signed phase formulation is from the
[hourglass note](../prime-support/hourglass-sunit.md).
The expansion at a denominator prime uses the principle of taking
a common local sign of a square root, also used in
[Long's gap argument](https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-gap.md).
Here the discriminant comes from just three offsets and the sign
is chosen at a single Gaussian prime. The analysis of both first
omitted powers in (7) is what bounds the entire exponent difference
even when one of the remainders is small.
