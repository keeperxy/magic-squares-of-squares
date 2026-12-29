# Two intermediate Gaussian rows and a full row

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** The general magic square problem remains open.

**Theorems.** Suppose a primitive magic square of nine distinct positive
integer squares has three nonempty groups of Gaussian index rows. Within
a group the rows agree up to sign after division by their individual
gcds. Suppose one group is full and the other two each have a strictly
intermediate magnitude.

* There are **effectively finitely many** such primitive squares,
  even if both intermediate-to-extreme ratios approach 1.
  The [uniform proof](uniform.md) applies the
  [fixed-jet interpolation lemma](../hadamard-intermediate/interpolation.md)
  to the projected curve. The [explicit estimate](gap-bound.md)
  gives $\log_2(P^n Q^r)<2^{3391}$ for the gap powers, and a bound
  of $2^{31}$ when $\min(k/n,\ell/r)\ge2^{30}$. A unit
  equation then bounds the widths. The [center bound](../three-prime-bound/)
  uses the same quartics directly. No exhaustive search is claimed.
* In **each** intermediate row the intermediate magnitude is
  **strictly greater than nine tenths** of its width.
  The proof below first excludes equality at three quarters.
  The [joint interval calculation](intervals.md) then treats the
  remaining slopes up to 10. Neither step uses the interpolation
  lemma.

In particular both normalized widths are at least eleven. This excludes
every $(k,j,1)$ with $j\le10$ and a full last row, including composite
group bases and arbitrary multiplicities. A width-one row with a zero
is outside these theorems. Whether the finite set with both ratios
strictly above $9/10$ is empty remains open.

Two additional proposed bounds apply with **both widths unrestricted**.

* [The height proof](height.md) gives
  $\log_2 e < (512\ell)^{39}$ for either normalized width $\ell$,
  where $e^2$ is the center.
* [The slope proof](slopes.md) makes the set of primitive squares
  effectively finite if **either** intermediate-to-extreme ratio is
  at most $1-\epsilon$, for any prescribed $\epsilon>0$. With gaps $n,r$
  and $s=\min(k/n,\ell/r)$ it gives $\log_2 e < 2^{3420}s^2$
  and $\log_2(P^n Q^r)=O(s)$. Up to $e\le T$ this leaves at most
  $2^{O(\sqrt{\log_2 T})}$ candidates.

These explicit bounds are too large for direct enumeration.
Both proofs use the first two terms of the same expansions at the ends of the projection.
Their only new finite check is [corners.py](corners.py), which
also checks the discriminants used in the uniform proof.

A separate [Wronskian argument](gap.md) compares the gap powers.
For $g_P=n\log_2 P$ and $g_Q=r\log_2 Q$, it gives
$g_Q\le 2g_P+O(\sqrt{g_P+g_Q})$ for an aligned pairing.
The mixed approximants give $g_Q\le3g_P+O(1)$. The group chosen
as $Q$ determines the pairing.

The [four-sign-pair theorem](../two-wide-full/) already gives the
nonstrict bound. For the width-four result we treat equality on
one side, simultaneously for all ratios in $[3/4,1)$ on the other.
The argument uses the two branches of a quadratic obtained from the
full-phase projection. We choose a real Laurent expression for the root. At one prime group it
has a power series with a known leading term. At the other it differs
from a short Laurent polynomial by a term of strictly positive
valuation, which we keep exactly. This allows different reductions at the
two groups, with just three circle variables for the final interpolation.

## 1. The projected equation

Use the [normalization and sign-pair reduction](../two-wide-full/README.md).
The three bases $P,Q,R$ are pairwise coprime integers greater than
one, supported on primes $1\bmod 4$. Each has a phase on the rational
Gaussian circle, respectively $X,Y,Z$. For instance
$X=(\gamma/\bar\gamma)^2$, where $\gamma$ has norm $P$ and is
coprime to its conjugate. For $p^u\parallel P$, choose the Gaussian
prime above $p$ where $X$ has valuation $-2u$. Its conjugate gives
$2u$. The other two phases are units above $p$. The same facts hold
with the groups interchanged.

Put the row at equality second. Its normalized width is four and its
exceptional magnitude is three. The first row has width $k$ and
exceptional magnitude $k-n$, with $n>0$ and $2k\ge 8n$. The center
root is $P^k Q^4 R$. Orient the phases by inversion to make the full
row positive. A marker of magnitude 2 denotes an extreme entry, one
of magnitude 1 the exceptional entry. Define
$$
 p=(-2,-2,1,2),\quad q=(-2,1,-2,2),\quad r=(-2,1,2,-2),
 \quad s=(-2,2,-1,2).
$$
The ordered pairs of marker rows are
$$
                (p,q),\quad(p,r),\quad(r,p),\quad(p,s).
$$
These are the opposite, both adjacent, and same placements in the
[sign-pair table](../two-wide-full/README.md). For opposite positions
row interchange amounts to swapping slots 1 and 2, starting with
slot 0. For the same position also reverse both row signs and swap
slots 0 and 3. All corner positions will be included.

Set
$$
 A=X^{2k},\qquad B=X^n .
$$
For each marker pair $(x,y)$ take the monomial
$$
 L=A^{[x>0]} B^{[x=-1]-[x=1]}
          Y^{8[y>0]+[y=-1]-[y=1]} .
$$
The four oriented phases are $X^{-k}Y^{-4}Z L_j$. For the two corners
in index order and then the two edges in index order use columns
$(1,1),(1,-1),(-1,0),(0,-1)$ respectively. Multiply these columns by
independent signs with the sign at slot 0 fixed positive, and write
$d_{ij}$ for their signed minors. These choices cover both possible
orders within the corner and edge pairs up to an overall sign of the
minors, by the [placement check](../two-wide-full/README.md#3-six-more-patterns).
Indeed the offset equations on $a,b,a+b,a-b$ say that the vector sum
of the signed columns times their phases is real. Take the determinant
with the conjugate vector. The common phase cancels, yielding
[Long's projection][projection]
$$
 H=\sum_{i\ne j}d_{ij}L_i/L_j=A f+g-A^{-1}f^*=0.             \tag{1}
$$
Here a star inverts the circle variables. The four terms of $f$ have
$B$ exponents $0,-1$, two each, and $g^*=-g$. Write
$f=f_0(Y)+B^{-1} f_1(Y)$. The two exponents in $f_0$ differ by
$d=7$ or 8. The sum of the absolute coefficients of $f$ is at most
five, since only the corner minor has magnitude two.

## 2. A real root and two different reductions

Use the **specific** rational number
$$
 W=A f+A^{-1}f^*= -g+2A^{-1}f^* = g+2Af,\qquad |W|\le10.
$$
It is real by conjugation. Equation (1) gives
$$
                    W^2=g^2+4ff^*.                         \tag{2}
$$
For each signed case we give several expressions
$$
                  J=a(B,Y)W+b(B,Y),
                  \qquad a=a^*,\quad b=b^*                  \tag{3}
$$
with integral Laurent coefficients. Thus $J$ is rational and its
only possible denominator primes divide $P Q$. We prove integrality
at one place above each such prime, which suffices by rationality.

### At a pole of Y

Use the valuation in units of $2u$ above a prime whose exponent in
$Q$ is $u$. The order of $Y$ is $-1$ and $A,B$ are units. The top
$Y$ term of $g$ is a single monomial of degree 8 with coefficient of
magnitude one or two. Exactly one of $f,f^*$ reaches degree 8.
If $f$ does, use $W=-g+2A^{-1} f^*$ to get the leading term of
$W$ from $-g$. Otherwise use $W=g+2Af$ and take it from $g$.
These support checks are made for every case.

Starting from that term, compute $w$ in descending powers of $Y$
through degree $1-S$, where $S$ bounds the absolute $Y$ exponents
in $a$. To obtain degree $j$, take degree $8+j$ of the right side
of (2) minus the square so far, and divide by twice the leading
term of $w$, including its $Y^8$. This uses only dyadic coefficients
and Laurent powers of $B$. Inductively the squared error after
including degree $j$ has degree at most $7+j$. Since $W+w$ still
has order $-8$ at the chosen pole, the final $W-w$ has order at
least $S$. We check that $aw+b$ has no positive $Y$ degree.
Hence $J$ is integral here.

### At a pole of X

Use units of $2u$ above $p^u\parallel P$. Give $A^e B^i Y^j$ the
auxiliary weight $8e+i$. The actual order is $-2ke-ni$.
Substitute $W=-g+2A^{-1} f^*$ in (3). All $e$ are nonpositive,
so **negative** auxiliary weight implies order at least $n$.
Discard these terms, retaining weight zero even at the boundary
$2k=8n$.

The weight-zero part of $H/A$ is $f_0$. Write its two exponents as
$lo$ and $hi=lo+d$, with coefficients $c_0,c_1$. All other terms
of $H/A$ have strictly negative weight. Reduce each remaining
monomial with $j\ge d$ by solving $H/A=0$ for the term at $hi$ in
$f_0$ and translating to this monomial. Use the term at $lo$ if
$j<0$. The equal-weight replacement moves $j$ by $-d$ or $d$
toward $[0,d)$. All other replacements strictly lower the weight,
and $e$ never increases. This terminates and uses only dyadic
coefficients. The verifier requires the entire remainder to have
$e=i=0$. Thus $J$ is integral at $p$ and, for the chosen prime
$\pi$ above it,
$$
      J\equiv T(Y),\qquad Y^d\equiv-c_0/c_1
                      \pmod{\pi^{2u}}.                      \tag{4}
$$
Here $T$ is the computed remainder of degree below $d$. The second
congruence follows from $H/A$ itself, since $Y$ is a unit.
The proof of (4) uses only $2k\ge8n$ and $n\ge1$.

## 3. Vanishing by interpolation at 2

We adapt the [two-variable grid argument](../variable-width/interpolation.md)
to the single projected equation, including the case where the
derivative has a common factor of two. This avoids separate congruence
checks on a growing list of possible values of $J$.

For a phase $U$ among $A,B,Y$ write
$$
 U=\phi(t)=\frac{1+4it}{1-4it},\qquad
 t=\frac{\Im U}{4(1+\Re U)} .
$$
Here $i$ denotes the imaginary unit. Each $t$ is integral at 2 since
the generators have real part $1\bmod 32$ and imaginary part $0\bmod8$
by [Gaussian normalization](../two-wide-full/README.md#1-four-columns).
The product formula preserves these congruences. If an exception is
an edge, all primes of its base are $1\bmod 8$, as shown there. The
even coordinate of a Gaussian integer of such norm is divisible by
four, so its fourth power has imaginary part divisible by 16. Thus
the phase for that group has imaginary part divisible by 16, and
so does each power of it.

Let $u$ equal 2 for a first-row edge exception and 1 otherwise.
Define $v$ analogously for the second row. The three $t$ values are
multiples of $(2u,u,v)$ respectively, using also that $A$ is an even
power. Use these as scales $s_i$, or weaken all three to 1 if
specified below. Substitute $\phi(s_i t_i)$ in $A,B,Y$.

From each pair of opposite terms of $H$, take the term $c L$
with lexicographically positive exponent vector $m$. Put
$$
 F=\sum c\,\Im L / 8,\qquad
 D_i=s_i\sum c m_i .
$$
The linear part of $F$ is $D\cdot t$ and (1) gives $F=0$.
If all $D_i$ are divisible by four we repeat with all scales 1.
The check requires that the common power of two of the resulting row
be $b_0=1$ or 2. Choose a pivot coordinate with $D_i/b_0$ odd.

### The interpolation degree

Each factor has expansion
$$
 \phi(s_i t_i)^{\pm1}=1+2\sum_{j\ge1}(\pm4i s_i t_i)^j.
$$
Thus the degree-$j$ coefficients of any monomial for $j>0$ are
divisible by $2^{2j+1}$. The terms of $F/b_0$ above degree one
have odd degrees $j\ge3$ and coefficients divisible by
$2^{2j-3}$, hence of valuation at least $3(j-1)/2$.

For each pair of free coordinates in $\mathbf Z_2$, solve for the
pivot by moving the other terms to the right and dividing by its
odd linear coefficient. This map is a strict contraction. The same
iteration starting at zero gives a formal odd series with no constant
term and degree-$d$ coefficients of valuation at least $3(d-1)/2$.
Indeed in a product of $j$ positive-degree pieces of total degree
$d$ their contribution is at least $3(d-j)/2$, to which the
coefficient adds at least $3(j-1)/2$. Each degree stabilizes because
the nonlinear part starts in degree three. The resulting series
converges on all integral inputs and gives the unique pivot.

The real part of (3) is a sum of real parts of monomials with
integer coefficients, using $W=Af+A^{-1}f^*$. After substitution
of the pivot it has only even degrees. At degree $d>0$ the valuation
of each coefficient is at least
$$
             2j+1+3(d-j)/2\ \ge\ 3d/2+2,
$$
where $j\ge2$ is the original even degree. For precision $h$ let $D$
be the largest integer $0\le d<h$ for which
$$
 3\lceil d/2\rceil+2+\min_{0\le j\le d}
       \big(\nu_2(j!)+\nu_2((d-j)!)\big)<h.               \tag{5}
$$
In the verifier $\nu_2(j!)$ is $j$ minus the number of set bits of
$j$, by summing $\lfloor j/2^i\rfloor$ for $i\ge1$.

It is enough to check the free-coordinate grid $(x,y)$ of nonnegative
integers with $x+y\le D$. In fact degrees $d\ge h$ vanish modulo
$2^h$ even coefficientwise. For the remaining polynomial expand in
$\binom{x}{a}\binom{y}{b}$. The coefficient of this basis element
from any ordinary monomial is divisible by $a!b!$ by the expansion
of powers in falling factorials. When $a+b>D$, a contributing even
degree $d$ has $d\ge 2\lceil(a+b)/2\rceil$. Formula (5) at $a+b$
therefore makes the coefficient zero modulo $2^h$. For $a+b\le D$
the coefficient is an iterated forward difference at the origin and
uses only the given grid. Since binomial polynomials take integral
values throughout $\mathbf Z_2$, vanishing on the grid proves the
required congruence everywhere.

At each point the verifier computes the pivot modulo $2^h$ by
contraction, evaluating the undivided sine sum modulo $8 b_0 2^h$.
It checks that $J$ vanishes modulo $2^h$ there and that
$$
                  10\|a\|_1+\|b\|_1<2^h ,
$$
where the norms are sums of absolute coefficients. The bound for $W$
and integrality now give $J=0$.

## 4. Incompatible residues at P

Put $z=-c_0/c_1$ from (4). For each $J$ take the matrix with rows
the coefficients of $Y^j T(Y)$ reduced by $Y^d=z$, $0\le j<d$.
Clear the dyadic denominators in each row. Since $J=0$, (4) makes
this matrix kill $(1,Y,\ldots,Y^{d-1})^{\mathsf T}$ modulo
$\pi^{2u}$. By the adjugate identity its integer determinant is
divisible by $p^{2u}$. This works even if $p$ divides $d$.
The verifier takes the gcd of these determinants in each signed
case. The gcd is nonzero and, after removing powers of two, has
no divisor $p^2$ with $p\equiv1\pmod4$. This contradicts $P>1$
and completes the exclusion.

## 5. Certificates and reproduction

Run the following commands at the repository root with Python 3.11
or newer. Both use only the standard library. The first checks
388 integer-valued expressions for the width-four result. The
second checks the coefficients for both explicit bounds and the
uniform argument.

~~~sh
python3 -B research/two-intermediate-full/verify.py
python3 -B research/two-intermediate-full/corners.py
~~~

The [verifier](verify.py) reconstructs the Laurent polynomials from
[four.jsonl](four.jsonl). Each line is
`[pattern,corners,signs,r,S,h,vectors]` with zero-based indices.
The patterns are in Section 1 order, the corner pairs are in
lexicographic order, and the final three signs are enumerated with
$+1$ before $-1$. There are $4\cdot6\cdot8=192$ cases.

To specify the compression precisely, let $\epsilon$ be the first
of $1,-1$ with $\epsilon i+j=0\bmod d$ for all $(i,j)$ in $g$.
Use blocks $m=0,\ldots,\lfloor d/2\rfloor$. Within block $m$ keep
indices with $\epsilon i+j\equiv\pm m\pmod d$.

* For $0\le j\le S$ take $-r\le i\le r$, restricting to $i\ge0$
  when $j=0$, in increasing order of $j$ and then $i$. Use $a$
  with coefficient 1 at $(i,j)$ and its negative, counting the
  origin once. For $b$ take the positive $Y$ degrees of $-aw$
  and their reflection under the star.
* Append columns with $a=0$, $b=B^i+B^{-i}$ for $1\le i\le r+S+8$
  in increasing order, with the same block restriction at $j=0$.

For each column compute the Section 2 remainder at $P$ and remove
the pure $Y$ terms. Within each block, retain a basis of independent
remainder columns by processing them in order. Each dependent column
yields a combination with zero reduced column, with coefficient one
on this column and the other coefficients on earlier basis columns.
The stored vectors give the multipliers of these combinations in
order across all blocks. The verifier checks the resulting $a,b$
from scratch for integrality, symmetry, both reductions, interpolation,
height and determinants. No spanning assertion about these blocks is
needed.

For discovery, take the lattice of integral coefficients in each
rational space of pairs, and impose the linear congruences on their
grid values modulo $2^h$. Lattice reduction on these coefficient
vectors, weighting the $a$ entries by five, gave short expressions.
Only the supplied coefficients and exact checks enter the proof.
For the prior reduction to the four patterns and the nonstrict
inequality, see the [sign-pair](../two-wide-full/) and
[range](../two-wide-full/ranges.md) verifications.

[projection]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
