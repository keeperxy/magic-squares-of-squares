# Three intermediate rows force the Hadamard signs

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** The existence problem is open.

Suppose that the prime divisors of the primitive center root $e$ can
be partitioned into three nonempty groups. Within a group the primitive
Gaussian index rows agree up to reversal. Assume every group is
**strictly intermediate**. Its four index magnitudes are
$k,k,k,m$ in some order, with $0<m<k$.

**Claim.** Replacing the indices by their signs gives four distinct
columns up to negation. Equivalently, the three sign rows are pairwise
orthogonal. They extend to a Hadamard matrix of order four. There is
no bound on the widths, group sizes or exponents.

In fact, switch columns so the first row is positive. Distinct columns
mean that all four sign pairs occur in the other two rows. Conversely,
orthogonality forces each pair to occur once. Three four-sign rows are
pairwise orthogonal exactly when their sign products agree and no two
rows agree up to sign. This is the hypothesis on signs in the
[Hadamard calculation](../hadamard-intermediate/).

The proof uses the [two local parameters of the intermediate-root
argument](../intermediate-roots/) with the four products of opposite
roots. Each auxiliary polynomial must vanish by divisibility and a
real bound. Its local expansion at one of the groups then contradicts
vanishing. The local calculation works for all primes of a group at
once, including branches on which several monomials have the same
valuation.

## 1. Signs and inequalities

Use the [Gaussian model](../width-six/README.md#1-four-signed-phases).
Write the signed offsets **divided by $e^2$** as
$D=(a,b,a+b,a-b)$. Choose phases $W_j$ on the rational unit circle
with imaginary parts $D_j$. A sign multiplying the phase can always be
absorbed in $W_j$. We may also replace $W_j$ by $-1/W_j$, preserving
the imaginary part and reversing that column of indices.

Use $P=\prod p^{g_p}$ as the group base, where $g_p$ is the gcd
of the original four indices at $p$. At one place over $p\mid P$,
the pole orders of the four phases are $2g_p$ times the signed row,
with a negative pole order meaning a zero. The choice of place can
reverse the row. The three bases are pairwise coprime. Every prime
in them is $1\bmod4$, and a prime whose exceptional slot is an edge
is $1\bmod8$ by the [edge observation](../two-wide-full/README.md#1-four-columns).

Write $n=k-m$. Mark the magnitudes $k,m$ by $2,1$. In a marker row
$r$ put $f=\operatorname{sign}(r)$ and $b'=r-f$, so the signed index
row is $mf+nb'$. The unique exceptional position $o$ is the zero in
$b'$. Equal marker columns up to sign still force equal absolute
offsets. The [coherent-triple exclusion](../laurent-certificates/proof.md#2-counting-the-necessary-patterns)
depends only on signs here. The census in [cases.py](cases.py) treats
the three rows as interchangeable, permuting their unknown parameters
along with them. It allows independent row and column switches and
independent swaps in the corner and edge pairs as in the Gaussian model.

The [ordering obstruction](../two-wide-full/README.md#2-a-single-strict-row-suffices-for-the-ordering-obstruction)
applies if some ordering and switches make every row weakly increasing
and one row takes three different values. In that row one extreme is
repeated. Reverse the order and negate all rows if needed to repeat
the larger extreme. The middle index is nonzero, as required. For this obstruction
restore the sign factors of the phases to the signed coefficient
vectors before using the congruence of real parts modulo 32.

For height comparisons use the six formal bases $P^m,P^n$, one pair
per group with rows $f,b'$. All six are at least five.

* The [oriented triple inequalities](../width-six/README.md#2-height-of-an-oriented-triple)
  split exactly as in the [variable-width argument](../variable-width/README.md#1-normalization-and-inequalities),
  applied separately in each group. The extra inverse bound contributes
  $4n$ at an omitted exceptional corner when the other indices align.
* For [edge comparisons](../prime-support/edge-norm.md) the exceptional
  gap is $n$. On the right of an inequality we can replace an exponent
  $|mu+nv|$ by $m|u|+n|v|$.
* For an exceptional corner compare **any two** ordinary positions.
  For an exceptional edge compare the two corners. The corresponding
  integer offsets are equal up to a fixed sign modulo $P^{2n}$.
  Orient the two phases by their row signs to have poles at the same
  places, and put $d_l=f_j r^{\ast}_{lj}-f_t r^{\ast}_{lt}$ for the
  compared slots $j,t$, using actual primitive rows $r^{\ast}_l$.
  The difference is zero in the chosen group $i$. We have
  $$
           P_i^{2n_i}<\prod_{l\ne i}P_l^{|d_l|}.
  $$
  Indeed, reducing $e^2(W-W^{-1})$ at each chosen place drops the
  inverse term after orientation. Thus the ratio of oriented phases
  is congruent to a common sign to order $2g_p n_i$. Up to a fixed
  sign it is $(\beta/\bar\beta)^2$ for $\beta=x+iy$ of norm the
  displayed right side, by [the same disjoint-support calculation](../prime-support/edge-norm.md#1-the-two-comparisons).
  Consequently $P_i^{2n_i}$ divides $xy$ or $x^2-y^2$ with the
  same choice for every prime. Neither can vanish, since an oriented
  phase ratio of $\pm1$ would give equal absolute offsets. Each has
  absolute value strictly below $x^2+y^2$. Apply the same triangle
  inequality to the exponents on the right.

The census gives 130 marker matrices. Discarding the 20 Hadamard
matrices, 30 ordered matrices and 24 further height contradictions
leaves **56**. These exclusions use the strict inequalities above
and [checked integer products](../width-six/census.py), independently
of the polynomial step.

## 2. A small rational number

Set $R_j=-i\operatorname{Re}W_j$, so $R_j^2=D_j^2-1$.
Fix a degree $d$ and a parity $\epsilon\in\{0,1\}$. Our polynomials are
$$
 F=\sum c_{Juv}a^u b^v\prod_{j=0}^3 R_j^{J_j},\qquad
 J\in\{0,1\}^4,\quad u,v\ge0,\quad |J|\equiv\epsilon\pmod2,
 \quad h=|J|+u+v\le d,\quad h\equiv d\pmod2 .
$$
Here $|J|$ is the sum of the bits. All coefficients are integers. The
number $i^\epsilon F$ is rational and integral away from $e$. All
integer offsets are divisible by 24, since every root is odd and prime
to three by the opposite sums. Thus $i^\epsilon F$ is also divisible
by 24 away from $e$ when $d-\epsilon$ is odd.

Positivity gives $|a|+|b|<1$ by considering both edge pairs. Hence
$|R_j|\le1$ and
$$
 |F|\le\sum |c_{Juv}| \frac{u^u v^v}{(u+v)^{u+v}},
 \qquad 0^0=1 .
$$
This uses the maximum of $x^uy^v$ on $x+y\le1$ in the first quadrant.
The checker rounds each summand up separately. For zero or one
exceptional edge, $P_1P_2P_3\ge 5\cdot13\cdot17$. For two or three,
use $5\cdot17\cdot41$ or $17\cdot41\cdot73$ respectively, by the
congruences in §1. The checked bound is strictly smaller than the square
of this lower bound, multiplied by 24 when $d-\epsilon$ is odd.

We will show at each prime $p\mid e$ that $F$ has valuation at least
$2g_p$. The rational number $i^\epsilon F$ must then be an integer
divisible by $(P_1P_2P_3)^2$ and by the indicated extra factor.
It follows that **every certified polynomial vanishes**.

## 3. Two local parameters

In the chosen group let $L$ be the first ordinary corner offset.
Write $D_j=A_jL+B_jD_o$ by the two linear forms. Their determinant is
$\pm1$, and $|A_j|=1$ or $2$ for $j\ne o$. Put
$$
 Z=\frac{1}{2D_o},\qquad V=\frac{D_o}{2L},\qquad
 T_j=A_j+2B_j V,\qquad D_j=\frac{T_j}{4ZV}.
$$
At the chosen place the valuations of $Z,V$ are $2g_pm,2g_p n$.
The ratio $R_j/D_j=(W_j+W_j^{-1})/(W_j-W_j^{-1})$ reduces to $f_j$.
Consequently
$$
 4ZV R_j=f_j G_j,\quad
 G_o=2V\sqrt{1-4Z^2},\qquad
 G_j=T_j\sqrt{1-16Z^2V^2/T_j^2}\quad(j\ne o).
$$
All square roots have constant term one. These power series converge
at the parameters above, with coefficients integral away from two.
The formula uses the signs of the indices alone, regardless of the
signs absorbed into the phases.

Each monomial of $4^dF$ therefore contributes its coefficient times
$$
 4^{d-h}Z^{-h}V^{-h} T_0^u T_1^v\prod_j(f_jG_j)^{J_j}.
$$
In the resulting Laurent expansion $Z^sV^t$ has $s,t\ge-d$,
$s\equiv d\bmod2$, and weight $ms+nt$. The valuation of the
monomial is $2g_p$ times its weight.

Split the positive quadrant of $(m,n)$ at $m=n$. When needed, split
the open region $m>n$ again at $m=2n$. [cases.py](cases.py) names the
two open regions `L,H`, the first ray `E`, and the subdivisions of `H`
in increasing order of $m/n$ by `B,F,D`. An open region has adjacent
rays $(a_0,b_0),(a_1,b_1)$ with $b_0a_1-a_0b_1=1$. Each interior
integer pair is a positive integer combination of those rays. A single
ray uses positive multiples. This permits another application of the
height check, one formal base per generating ray.

For every group, [local.py](local.py) requires all surviving monomials
to have nonnegative weights on the generating rays and positive weight
on at least one. This proves the claimed divisibility throughout the
region, since the actual weights are positive integers.

## 4. Finiteness of the series checks

Before multiplying by $\sqrt{1-4Z^2}$, terms have $s\le t$. Indeed,
each correction $Z^{2l}V^{2l}/T_j^{2l}$ from an ordinary radical has
this property, as do the other factors. The verifier expands the ordinary
radicals by equating their squares coefficient by coefficient and keeps
the omitted square root separate.

Here is why finite truncation suffices, including both unbounded ends
of the slope range.

1. When the lower endpoint is zero, all $t<0$ must disappear. Require
   them to vanish separately with and without the omitted root, before
   multiplying by that root. Only $-d\le s\le t<0$ occur there.
2. When the upper endpoint is infinite, all $s<0$ must disappear. At
   a fixed such $s$, the coefficient of $Z^s$ is rational in $V$.
   The sum $K$ of the ordinary radical indices $l$ satisfies
   $2K\le h+s\le d$. There are at most two nonconstant ordinary
   linear factors $T_j$, since $T_j=1$ at the reference corner.
   Multiply by $V^d$ and the $d$-th power of each of those nonconstant
   factors. The result is a polynomial of degree at most $4d$.
   In fact the explicit power of $V$ is $d-h+J_o+2K$, and the
   other factors contribute at most $h-J_o+2d$. The linear factors
   used to clear denominators are units at zero. Thus vanishing through
   $t=3d$ starting at $-d$ proves the rational function is zero.
3. At the positive finite endpoints $1,2$ all weights at most one
   occur with $s,t\le 2d+1$, since each exponent is at least $-d$.
   The same cutoffs cover the minimal pairs in §5. A term with $s>2$
   and $t>0$ cannot be required. Before the omitted root, $s\le t$,
   so $s>2$ can be discarded then. Multiplication by the omitted
   root only increases $s$, with $t$ fixed.

The code uses the looser limits $3d+2$ on the shifted exponents and
$4d+2$ on the unshifted $V$ degree. The omitted series is computed
through $Z^{4d+4}$, sufficient even starting at $s=-d$.

## 5. Contradicting simultaneous vanishing

At the target group, fix any prime of its base. Divide a vanishing
polynomial $4^dF$ by $p^{2g_p w}$ for the positive minimal weight
$w$ specified below. After reduction, only terms of this weight can
survive. Each Laurent monomial on this face gives a nonzero residue
after division, since the two normalized parameters are units.

On a single ray take weight one for its primitive generator, scaled by
the actual multiplier. The verifier takes the entire coefficient list
with this weight. It requires an integer combination of the polynomials
that isolates one monomial with coefficient a signed power product
of 2 and 3. This contradicts vanishing since $p\ge5$.

For an open region let $(x,y)$ be the two endpoint weights. They are
nonnegative, not both zero. The change of coordinates is unimodular,
with inverse
$$
 s=b_0 y-b_1 x,\qquad t=a_1 x-a_0 y.
$$
Retain $s\equiv d\bmod2$. Every componentwise minimal weight pair
satisfying this parity is in $\{0,1,2\}^2$, since a coordinate above
two can be decreased by two. [local.py](local.py) takes **all** these
minimal pairs, even if a given polynomial has zero coefficient there.
The actual weight is a strictly positive linear combination of $x,y$,
so its minimum $w$ occurs among those pairs. Require isolation of
**each** minimal pair by an integer combination, with the same unit
condition. Choose any minimizer for the actual parameters. Its isolating
combination gives a contradiction even in a tie.

To check isolation, use the Euclidean algorithm on rows of the local
coefficient matrix. Eliminate all columns other than the desired one,
discarding the pivot row after each elimination. All remaining rows are
integer combinations of the old rows. A nonzero gcd supported on 2 and
3 in the desired column is therefore sufficient by Bézout's identity.

## Reproduction

Run from the repository root with Python 3.11 or newer. Only the
standard library and repository sources are needed.

```sh
python3 -B research/repeated-directions/verify.py
```

Each line of [certificates.jsonl](certificates.jsonl) is
`[matrix, sectors, d, parity, target, vectors]`. Matrix numbers index
the sorted list of 56 survivors starting at zero. The three letters are
in row order, as is the zero-based target. Each vector follows
[the basis order](local.py), lexicographic in the four bits, then
in $u+v$, then in $u$.

For discovery we imposed the vanishing conditions of §3 as linear
equations and used lattice reduction in the saturated integer kernel
to find short vectors. [verify.py](verify.py) reconstructs the
necessary coefficients from the quadratic equations. It checks every
supplied vector and regenerates the region cover, including the rays,
rejecting missing, duplicate and extra records. Lattice reduction
and the search for polynomials are outside the verification.

| Step | Count |
|---|---:|
| Initial regions including rays, $56\cdot3^3$ | 1,512 |
| Excluded by height | 841 |
| Excluded by polynomial certificates | 643 |
| Refined at slope two | 28 |
| Regions after refinement of those cases | 210 |
| Excluded by polynomial certificates on the refinement | 210 |
| Total polynomials across 853 certificates | 2,066 |

No earlier exclusion of a particular width list is used.
