# Two exception slots in the same direction

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
This extension allows arbitrary prime support and repeated sign
directions, including full rows. Assume the four Gaussian valuation
columns have a positive relation $c$ after column switches, with
$\max c_j/\min c_j\le1.01$ and $c$ nonconstant. The rank may in
particular be three. Use the phases $w_j$ after these switches,
preserving the imaginary parts as in [§1](README.md#1-keeping-the-signed-phases).

Each row has at least three extreme slots. Orthogonality to $c$
forces two positive and two negative entries, all nonzero.
Indeed three of one sign cannot cancel, and two extreme slots
of one sign outweigh a single extreme of the other. The three
possible partitions are precisely the usual $H_i$. Orient them
so $d_i=H_i\cdot c\ge0$. If $d_i=0$ the rows of this partition
are full. Otherwise the exception must be in one of the two
positive slots $o$ and the slope is
$\alpha_{io}=c_o/d_i$. Put
$$
 s=\min_{i:d_i>0,\ o:H_{io}=1}\alpha_{io}\ge50.
$$
This minimum includes unoccupied possibilities.

For each eligible slot let $g_{io}$ be the sum of
$n_p\log p$ over its primes, where $n_p$ is the actual gap from
the extreme order $k_p=v_p(e)$ in the Gaussian row, including
the row multiplicity. Write $g_i$ for the sum in the partition
(zero for full rows), $G=\sum g_i$, and $x_i=\sum k_p\log p$
over the partition. Assume $G>0$, automatic for rank three with
$c$ nonconstant. Write $g_i^+,g_i^-$ for the larger and smaller
of the two contributions, allowing zero.

**Proposed theorem.** For any integer $K\ge1000$,
$$
  s,G\ge K^{40}
  \quad\Longrightarrow\quad
  I:=\frac{\sum_i(g_i^+-g_i^-)}{G}<\frac{16}{K}.             \tag{1}
$$
In particular along any sequence with $s\to\infty$ and
$e\to\infty$, every direction carrying a positive limiting
fraction of $G$ must split that contribution equally in the limit.
For any fixed positive lower bound on $I$ this gives effective
finiteness in the range of sufficiently large $s$. The proof
does not exclude the equal split or cover all slopes down to 50.

## 1. Aggregate heights and the bounded gap case

The [Vieta estimate](../three-near-full/README.md#3-keeping-the-gap-contribution-throughout-vieta-iteration)
still holds for $z_i=2x_i-g_i$. In its notation orthogonality of
the **signs** gives $h(T)=G$ and $h(U_i)=G+2z_i$, including
zero gaps. At a positive gap all absolute orders in the iteration
are at least the local gap by the same unique lowest term. At
zero gaps the lower bound is automatic. The second roots exist
since $T^2=m=\prod w_j$ has a nonzero valuation. This proves
$$
                     (z_i-z_j)^2\le(G+\log5)(z_i+z_j)
$$
even if a partition was initially allowed to be empty.

For $d_i>0$ put $l_i=\min_o(2\alpha_{io}-1)$ and
$S=\sum_{d_i>0}1/l_i$. Since $c$ is its mean vector plus
$\sum d_i H_i/4$, its spread is at most $3\max c_j/(2s)$.
Thus $l_i\le2\alpha_{io}-1\le(1+4/s)l_i$. Consequently
$$
 G\le\sum_{d_i>0} z_i/l_i\le(1+4/s)G,\qquad
 1/(2s)<S\le 2/s .
$$
For $Z=\max z_i$, the Vieta estimate gives
$Z/G\le(1+4/s)/S+2\sqrt{Z/G}$. Solving the quadratic yields
$Z/G\le(1+10/\sqrt s)/S$. Also $Z/G\ge1/S\ge s/2$.
All three partitions occur, since a missing one would give
$Z/G\le2$ directly from Vieta.

A bound on $G$ alone still leaves an effective finite search.
Choose any nonfull partition and take its first pair product $v$
and the product $m'$ of all four phases in the
[determinant convention](README.md#5-the-pair-determinant),
including the temporary sign there. Thus $m'=\pm m$. At primes
of any **full** partition $v$ is a unit by opposite signs in
its two slots, so both $v$ and the determinant are integral
outside the primes of the gap product and 2, the latter by its
square. For partition zero use the
[fixed quartic reduction](uniform.md#6-the-bounded-gap-case).
For a mixed partition put $x=m'(v^2+1)$, $y=(m')^2+v^2$,
$z=2vm'$. The squared ordinate is
$f=x^2+y^2-6xy+6xz-6yz+5z^2$ by the same determinant.
Its leading coefficient is $(m')^2-6m'+1$.
For verification the resultant with its derivative is given by
this exact calculation using python-flint.

~~~python
from flint import fmpz_mpoly_ctx
v, m = fmpz_mpoly_ctx.get(["v", "m"]).gens()
x, y, z = m*(v*v+1), m*m+v*v, 2*v*m
f = x*x+y*y-6*x*y+6*x*z-6*y*z+5*z*z
print(f.resultant(f.derivative(0), 0).factor())
~~~

The result is
$4096m^6(m^2+4)(4m^2+1)(m^2+1)^4(m^2-6m+1)$ with $m=m'$.
It is nonzero since $m'$ has modulus one and a nonzero finite
valuation. The same two-variable $S$-unit reduction now applies.
The finite list of $v$ bounds $x_i$ of the chosen partition
since the absolute order there is at least $2k_p$. Vieta
bounds the other two $z_j$ and hence $e$. This proves the
bounded gap assertion even with arbitrarily many full primes.

## 2. Two weighted lists at each end

Use the [uniform construction](uniform.md) with its aligned
determinant and $m=\prod w_j$ regardless of which partitions
are full. Change the parameters to
$$
 L=K^5,\quad n=4L,\quad q=\left\lfloor\frac{n-32}{2S}\right\rfloor,
 \quad D=\lfloor q/K^3\rfloor,\quad
 T=q-D+\lceil4D/K\rceil,\quad r=\lfloor D/K\rfloor .
$$
Here $D$ denotes a difference of weights. In particular
$ns/5\le q\le ns$ for the range of (1). For each $d_i>0$ the
two possible exceptional slots select opposite quadratic roots
in the [branch table](uniform.md#3-which-points-occur-at-the-center-primes).
Give the larger contribution weight $q$ and the smaller weight
$q-D$ at both ends, breaking ties arbitrarily. In each list use
the positive weights $\lceil q_o-jl_i\rceil$ for jet indices
$j\ge0$, with $q_o$ the chosen weight. No jets are required for
full partitions. The two orientations at opposite ends correspond
to disjoint marked points. At a given end **both** roots are
now present. This is the change requiring a new argument.

Use [interpolation §§1, 3–4](interpolation.md) with these lists.
We only need the scalar jet assertion for evaluation at the
actual point, $c_*(h)=\mathcal B(v,b)^{\mathsf T}h$ in the
notation of the uniform proof. This point is distinct from the
twelve marked points. Indeed at any prime of partition zero
$v$ has nonzero order, of absolute value greater than
$|\operatorname{ord}m|$. Every mixed quadratic root has absolute
order at most $|\operatorname{ord}m|$ there, by its coefficients
or their reciprocal formulas. Also $v$ is finite and nonzero.

If surjectivity fails, take the dual differential of interpolation
§3. Its part at the evaluating lift is a nonzero principal part
times $c_*$. We will project away low jets while preserving this
part. For integers $h=0,\ldots,\lfloor K^3/8\rfloor$, quotient
the constant dual space by the span of the initial
$$
                       b_i(h)=\lceil hD/l_i\rceil
$$
jets at **each of the four points** of every nonfull label.
The total removed is at most $4hDS+12<n-1$. Thus $c_*$
survives by independence of the jets together with one evaluation
at the actual point. Write $W_h$ for the constant span of the
projected differential, $w_h=\dim W_h$. Some consecutive pair
has $w_h-w_{h+1}\le w_h/K$, since
$n(1-1/K)^{\lfloor K^3/8\rfloor}<1$ and every span is nonzero.
Fix this $h$ and write $w=w_h$.

## 3. Complementary levels after projection

At level $k$ use the images of the spaces $A_{x,k}$ of (1) of
the interpolation proof in the quotient at $h$. The pole orders
in its Wronskian estimate (3) are now counted by intersections
with $W_h$. For $k>q-hD$ the images are zero. For
$q-(h+1)D<k\le q-hD$ they lie in the kernel of the next
projection. The intersection dimension at each such level is
at most $w/K$.

At the lowest $hD$ levels use the trivial bound $w$ at each
branch. At the middle levels
$$
                    hD< k\le q-(h+1)D
$$
pair each branch at zero at level $k$ with a branch at infinity
at level $k'=q-D+1-k$, using a fixed bijection of branches.
These are again middle levels. At each place the number of
remaining jet columns at label $i$ is at most
$$
                 \frac{2(q-hD-k+1)-D}{l_i}+2 .
$$
Indeed subtract $b_i(h)$ from the two original ceiling counts.
Both differences are nonnegative in this range. The two lists
at $k,k'$ together with the removed columns have total length
at most
$$
 [2(q-2hD+1)]S+12+4hDS+12
          =2(q+1)S+24<n .
$$
Their union before taking the quotient consists of initial jet
segments at distinct points. Hence the two remaining spans
are disjoint in the quotient. Their intersection dimensions with
$W_h$ sum to at most $w$.

There are $b_0=16$ branches at each end. Dividing the Wronskian
estimate by $b_0w$, these three ranges give
$$
 T\le 2hD+(q-(2h+1)D)+2D/K+r/16+3n .
$$
The last term covers the derivative and genus costs in that
estimate since $w\le n$. As $D\ge q/(2K^3)$ and $s\ge K^{40}$,
this contradicts the choice of $T$. The required scalar jet
surjectivity follows.

## 4. Arithmetic and constants

Apply the 16-component box argument and divided derivatives from
[uniform §§4–5](uniform.md#4-small-sections-and-a-nonzero-value).
At an intermediate prime use the prescribed slot's weight $q_o$
in place of $q$. The actual local $2\alpha_{io}-1$ is at least
$l_i$, so (4) there still holds with the latter. The tail starts
at $\lceil q_o/l_i\rceil\le n$. The order loss per end is at
most $L+4n\le5n$. At any full prime all radical values and
operator polynomials are integral since $m$ is a unit. The
phase basis costs at most $4Lk_p$ at a full prime of partition
zero and nothing at other full primes by the determinant square.
Therefore the left side in the product formula (6) becomes
$$
 (2q-D(1-I)-T-8k-10n)G-4Lx_0,\qquad 0\le k<r .             \tag{2}
$$

For transparency here are generous upper bounds on the right
side. In [the jet row calculation](gap-bound.md#1-clearing-a-jet-row)
replace $J_0$ by $n$ and $L$ by $n/4$. The degree before
coefficient extraction is at most $4+16n+2L$, and extraction adds
at most $n$. The weighted logarithmic sums cost at most $128n$
bits, using the same $2^{50}$ bound on $N_1,D_1$, $2^{2n}$
for the binomial denominators, and
$|\binom{-2n-L}{j}|\le2^{4n}$ for $j\le n$.
The aligned bounds are smaller. Thus the Gaussian matrix entries
have logarithmic size at most $2^{10}(q+nG)$ in bits after
the expansions on the cover. There are $N\le256nq$ coordinates
and $N/(16r)\le64nK^4\le K^{10}$. The box argument and the
complex estimate in [§3](gap-bound.md#3-product-formula) now
bound the right side of (2) by $K^{14}(q+nG)$ in natural logs.
Here powers of the phases still have modulus one, and the cost
of the $k$th divided derivative is at most $2^{10}q$ bits by
the same estimate.

Finally the estimate for $Z$ in §1 gives
$$
 4Lx_0/G\le (n/2)(Z/G+1)
              \le q+40q/n+20q/\sqrt s .
$$
Use $1/S<2(q+1)/(n-32)$ in the last step. Substitution in (2)
gives
$$
 I D \le 12D/K +1+10n+40q/n+20q/\sqrt{s}
                   +K^{14}(q/G+n).
$$
All terms after $12D/K$ sum to less than $4D/K$ by
$D\ge q/(2K^3)$, $q\ge ns/5$, $n=4K^5$ and $s,G\ge K^{40}$.
This proves (1).

In particular, writing $d_i=0$ for a full partition as above,
the fraction of $G$ carried by label $i$ is
$d_i/\sum_j d_j+O(1/\sqrt s)$. This follows from the same
Vieta bounds, $g_i=(1+O(1/s))z_i/l_i$ for nonfull labels,
and the common relative spread of the $c_j$. Thus if the
largest $d_i$ has only one occupied slot its imbalance stays
bounded away from zero as $s$ grows. The simultaneous large-slope
case with that pattern is effectively finite.
