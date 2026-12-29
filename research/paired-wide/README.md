# A common ordering for paired Gaussian rows

**Proposed proof, 2026-12-27. AI-generated and unrefereed.**

**Theorem.** In a primitive magic square of nine distinct positive squares
with a Gaussian valuation relation of coprime absolute weights
$M,M,N,N$, $0<M<N$, both full directions must occur, as must both
nonfull directions. Thus the list of normalized widths of the distinct
directions has to be
$$
 (k,k,1,1),\qquad k=N/\gcd(2,N)>1.
$$
In particular **no such relation is possible with just three distinct
primes in the center root**, whatever their multiplicities.

The new step is the exclusion of $(k,k,1)$ for these weights, with
no bound on $k$ or on the number of primes in any group. It has a
short independent proof in §§1–2. The reduction of the other cases
in §3 uses the [one-wide-row result][wide] and its cited inputs.
These are also proposed proofs. The general existence question remains open.

### Effective finiteness with both full directions

**Update, 2026-12-29.** For the remaining list $(k,k,1,1)$ the
proposed proofs give an **effective finite search if there are
at most seven distinct primes in the center root**, uniformly
over $0<M<N$. No search up to the resulting bound is claimed.
In fact it suffices that at most five primes be nonfull. The two
full directions may contain arbitrarily many primes.

More generally, put $L$ equal to the [norm of the nonfull part](factors.md).
Each of its primes, counted with its multiplicity in $L$, selects
one of the [conjugacy classes of sixteen leading roots](heavy.md#3-leading-roots-and-their-conjugacy-classes).
For a union of classes write $\rho$ for its fraction of the
sixteen roots and $\omega$ for its fraction of $\log L$. For
any fixed rational $\epsilon>0$, there are effectively only
finitely many primitive solutions with $|\omega-\rho|\ge\epsilon$.

* On the [upper half of the interval](near-equal.md) the sixteen
  marked branches vary on one connected cover. Averaging over it
  and projecting away initial Taylor coefficients gives the bound.
* On the [lower half](near-zero.md) the two heavy exceptions give
  separate lists. Riemann–Roch on a degree-sixteen curve controls
  them together. Take the complement of the union if necessary.
  A total deficit of at least $\epsilon$ implies a deficit of at
  least $\epsilon/16$ in some individual class.

One missing class gives a deficit of at least $1/16$. The
[placement table](balance.md) gives at least six classes in all
cases and eight, ten or twelve in three placements. This proves
the prime-count assertion, using the two mandatory full directions.
The argument leaves open both the emptiness of the finite sets
and the case where every class is used in nearly its prescribed
proportion.

### Earlier bounds and exclusions

The [balance theorem](balance.md) gives the quantitative input
away from the two ends of the interval. With $D=\min(M,N-M)$
and $K=\max(M,N-M)$, an unused class gives
$D^2\log_2 L\le 2^{106}K$. The [eight-branch proof](interior.md)
gives $2^{76}$ in place of $2^{106}$ for exactly two nonfull
primes, even with arbitrarily many full primes.

For exactly two nonfull primes there are also excluded ranges.
With even corner weight $m$ and odd edge weight $n$, the
[aligned proof](aligned.md) gives $4n/9<m<6n$. In the
[mixed placement](mixed.md) with the common factor at $z=0$,
$N\ge1000M$ forces $L<365^2$ and is impossible for odd $N$.
The [separate square argument](factors.md) gives additional
restrictions at individual primes in both placements.

## 1. An integer from an ordering

Use the [Gaussian normalization][normal]. Write $e^2$ for the center.
The four signed offsets in units of $e^2$ are $a,b,a+b,a-b$ in some
order, with the two corners first in this display. They are the
imaginary parts of points on the rational unit circle. Indeed for
opposite roots $u,v$ take
$$
 W=\left(\frac{u+v+i(u-v)}{2e}\right)^2.
$$
The two roots have the same parity. Primitivity forces all primes
of $e$ to split in $\mathbf Z[i]$, since a divisor 2 or an inert prime
would divide both roots of every pair by $u^2+v^2=2e^2$.
The valuations of $W$ above $p\mid e$ are opposite even integers
$\pm2j$, where $j$ is the Gaussian index. All other finite valuations
are zero. Inverting any $W$ negates the corresponding column of
indices and the imaginary part.

**Ordering lemma.** Allow column permutations and inversions, and
allow an independent sign for each row. Suppose every row of indices
is weakly decreasing in the resulting column order. Then the following
two strictness patterns cannot both occur, even at different widths.
$$
 j_0>j_1>j_2=j_3,\qquad
 j_0=j_1>j_2>j_3.                                      \tag{1}
$$
This statement does not require paired weights or a rank assumption.

To prove it, let $W_0,\ldots,W_3$ be the phases in the chosen order
after inversion. Form the vectors $v_j$ by permuting
$$
 (1,1),\ (1,-1),\ (-1,0),\ (0,-1)
$$
in the same way, negating vectors at inverted columns. The two
magic equations say that $V=\sum_j v_j W_j$ is a real vector.
Put $d_{ij}=\det(v_i,v_j)$. By $\det(V,\bar V)=0$ the sum
$$
 J=\sum_{i<j} d_{ij} W_i/W_j
$$
is real, hence rational. This is the determinant in
[Long's elimination of a full phase][projection], retaining one
orientation of every unordered pair.

For each prime of $e$ use the Gaussian place with
$\operatorname{ord}(W_i)=-2j_i$, where $j_i$ is the index
after row orientation. Then $\bar J=\sum_{i<j} d_{ij}W_j/W_i$
is integral there by the ordering. Since $J=\bar J$ is rational,
it is integral at the rational prime. There are no other possible
denominators. Exactly one absolute minor is 2 and the other five
are 1. Consequently
$$
                       J\in\mathbf Z,\qquad |J|\le7.        \tag{2}
$$

## 2. Two inconsistent values

Set $A=W_0/W_1$, $C=W_1/W_2$, $B=W_2/W_3$ and write
$$
 J=hACB+lAC+rCB+fA+gB+cC,
 \quad (h,l,r,f,g,c)=(d_{03},d_{02},d_{13},d_{01},d_{23},d_{12}).
$$
At a place $\pi$ of the first pattern in (1), $A^{-1},C^{-1}$
are zero modulo $\pi^2$ and $B$ is a unit. Reducing $J/(AC)$ and
$\bar J$ respectively gives
$$
              0\equiv hB+l,\qquad J\equiv g/B\pmod{\pi^2}.
$$
Thus the rational integer $lJ+gh$ is divisible by $p^2$, where
$p\ge5$ is the prime below $\pi$. Its absolute value is at most
$2\cdot7+4<25$, so it vanishes. At a place of the second pattern,
$B^{-1},C^{-1}$ vanish modulo the square of the prime and $A$ is a
unit. The same calculation with $J/(CB)$ and $\bar J$ gives
$rJ+fh=0$. Since $h\ne0$, we need
$$
                          gr=fl.                             \tag{3}
$$

Reversing individual vector signs multiplies both products by the
same sign. If columns 0 and 3 are of different types (corner and
edge), exactly one product uses the unique minor of magnitude two.
If they are of the same type, the products have opposite signs.
Indeed swapping 1 and 2 preserves each product, and swapping 0 and
3 interchanges them. For the two representative orders the unsigned
input vectors above give

| Order of offsets | $gr$ | $fl$ |
| --- | ---: | ---: |
| $a,a+b,a-b,b$ | $1$ | $-1$ |
| $a+b,a,b,a-b$ | $1$ | $-1$ |

Thus (3) is impossible. This proves the lemma.

## 3. Application to the paired relation

By the [paired-weight reduction][wide], after inverting columns to
make the coefficients positive, both nonfull directions and at least
one full direction occur. In the order light, light, heavy, heavy
the two nonfull rows, up to sign and positive scaling, are
$$
 (1,1,t,-1),\quad(1,1,-1,t),\qquad t=1-2M/N\in(-1,1).
$$
The reduction excludes $t=0$ by the endpoint theorem. A full row
must cancel separately within each pair. With only one full direction,
order each pair so this row reads $(1,-1,1,-1)$. Now invert both
negative columns and reorder by the old indices $0,3,2,1$.
The full row becomes constant, and the nonfull rows become
$$
                   (1,1,t,-1),\qquad (1,-t,-1,-1).
$$
They give exactly (1). This proves the theorem.

The lemma itself even allows an independent $t\in(-1,1)$ at each
prime of either type in the last display. In particular neither
equality of widths nor the number of primes in each type entered
the contradiction. With both full directions present the second
becomes $(1,-1,-1,1)$ up to sign, so the common ordering used
above is lost.

## Reproduction

The ordering proof can be checked by hand. The first calculation
below verifies the minor products for all orders and signs as well
as the two reductions of the six ratios. The others verify the
finite calculations of the linked notes, including the 48 signed
quartics, the growth estimates and the interval checks. Only the
quartic calculation needs SymPy.

~~~sh
python3 -B research/paired-wide/order.py
python3 -B research/paired-wide/quartic.py
python3 -B research/paired-wide/interior.py
python3 -B research/paired-wide/aligned.py
python3 -B research/paired-wide/mixed.py
~~~

[normal]: ../one-wide-row/README.md#1-normalization
[wide]: ../one-wide-row/more-rows.md#3-paired-weights
[projection]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
