# One full direction and three balanced exceptions

**AI-generated working argument, 2026-12-27.** The proof is computer
assisted and unrefereed. The arithmetic is exact. The finite calculation
uses no bound on the center or on the exponents.

**Theorem.** In a primitive magic square of nine distinct positive squares
with center $e^2$ and Gaussian rank four, suppose three distinct prime
divisors of $e$ have balanced exceptions. That is, for each such
$p^k\parallel e$, both roots of one opposite pair are divisible by
$p^k$. If all the remaining primes have full rows, their rows must
occupy **at least two directions**, up to negation.

The claim concerns exactly three exceptional primes and at least one
full prime. In fact if there are no other primes, rank four is
impossible. The full primes may have arbitrary exponents and
multiplicities in their common direction. In particular, combined with
the [four balanced exceptions theorem](midpoint.md), a rank-four
center root with four prime divisors and only full or balanced rows
must have at least two full directions. This includes squarefree center
roots with four prime factors. Intermediate rows are outside this result.

The starting points are [Long's inequalities at individual primes][height],
the [signed-root surface and its boundary][boundary], and the use of
[different Laurent representatives at different primes][laurent].
Here the phase rank is maximal. The extra data are the *relative signs
of individual cell roots* on specific components over the exceptional
valuations. They give regular functions of small degree. Their values
are bounded integers after a common dyadic normalization. We determine
which integers can occur by simultaneous lifting in just two variables.

## 1. Normalization

Use the notation of [the four-prime argument, §1](midpoint.md). In this
note divide the offsets by $e^2$ and the signed cell roots by $e$, so
$$
 D=(a,b,a+b,a-b),\qquad x_j^2=1+D_j,\qquad y_j^2=1-D_j .
$$
Choose all signed roots to be $1\bmod 4$ in $\mathbf Z_2$. This
is possible since $e$ and the eight numerators are odd. Put
$W_j=x_j y_j+\mathrm iD_j$. In the Gaussian factorization, use
$B_i=p_i^{k_i}$ for the three exceptional primes, and use **one**
$B_i$ equal to the product of all remaining prime powers. Choose the
Gaussian factors of these latter primes consistently with their common
row, and multiply them into $\alpha_i$ of norm $B_i$. With
$\beta_i=\alpha_i/\bar\alpha_i$ this gives
$$
 W_j=\prod_i \beta_i^{2r_{ij}s_j}.
$$
Indeed $W_j$ is the square of
$(x_j+y_j+\mathrm i(x_j-y_j))/2$. Its real part is $1\bmod4$,
as is the real part of each $\beta_i^2$ for the odd-real-part
choices of $\alpha_i$. This fixes the unit in the factorization.

The four rows of the matrix $M=(r_{ij})$ are independent. Switch
columns by $s_j=\pm1$ to make the full row all minus, orient each
other row up to negation and sort them. Enumerate $s$ again when
needed. Simultaneous negation can be dropped, since negating all
offsets just exchanges $x_j$ and $y_j$ throughout. We can also exchange
the two corners and the two edges independently, with signs on the
offsets. For example, interchanging $a,b$ negates $a-b$, and negating
$b$ interchanges $a+b,a-b$. Thus no permutation between the two kinds
of slot is used. There are 142 matrices before enumerating $s$.

## 2. Products of strict inequalities

[The integer product calculation](direction_bounds.py) uses the following
necessary inequalities $B^u<c$. The bases are at least 5, and at least
17 for an edge exception, as in [the midpoint proof](midpoint.md).

* Omit a slot $o$ and independently orient the other columns by
  $t_j=\pm1$. Put $h_{ij}=t_j r_{ij}$. Use
  $u_i=2\max(\min_{j\ne o} h_{ij},-\max_{j\ne o} h_{ij})$.
  If $o$ is an exceptional corner at $i$ and $u_i=2$, increase it by
  four. The bound is $c=2$ for an omitted corner and $3$ for an
  omitted edge.
* At an exception $i$, take two of its ordinary slots $j,l$. Put
  $\sigma=r_{ij}r_{il}$,
  $\delta_v=r_{vj}-\sigma r_{vl}$,
  $N=\prod_v B_v^{|\delta_v|}$ and use the offset multipliers $m$
  in [the midpoint table](midpoint.md#1-signs-and-prime-powers).
  If $|m_j|\ne|m_l|$ use $B_i<3N$.
* Otherwise put $\lambda=s_js_l\sigma m_jm_l$.
  Use $B_i^4<2N$ for either sign, and hence $B_i^2<N$.
  For $\lambda=+1$ use $B_i^4<N$, and also $B_i^8<4N$ if
  all $\delta_v$ are even. For any group of such equal-magnitude
  comparisons sharing $(j,l,\sigma,\lambda)$ use
  $\prod_i B_i^2<N/2$ for $\lambda=+1$ and
  $\prod_i B_i^2<N$ for $\lambda=-1$.

For the first inequality choose signs on the three integral phases
$e^2W_j^{t_js_j}$ so their imaginary parts satisfy the triple
relation with coefficients of absolute values $2,1,1$ or $1,1,1$.
The resulting combination is real integral, even in the first case,
and nonzero. Cancellation with coefficients $2,1,1$ would force
parallelism by equality in the triangle inequality. Cancellation with
$1,1,1$ would require a primitive cube root of unity in
$\mathbf Q(\mathrm i)$. The real part of each term has magnitude
strictly below $e^2$. The two conjugate valuations of each phase are
$2k_i(1\pm h_{ij})$, applied prime by prime. Taking the stronger
lower bound on the combination and dividing its size by $e^2$ gives
the stated inequality. The improvement at a corner follows from the
second difference in [the corner bound](midpoint.md#a-corner-bound).

For the others use $\gamma=x+\mathrm i y$ of norm $N$ as in
[the linear factor argument](midpoint.md#a-linear-factor-with-an-integer-quotient).
Accounting for $s$ can conjugate $\gamma$, which does not affect the
size bounds. In the unequal case the ratio gives
$(\gamma/\bar\gamma)^2$ congruent to $\pm2$ or its inverse at
the chosen Gaussian prime to order $2k_i$. Thus $B_i^2$ divides the
positive norm of one of $\gamma^2\pm2\bar\gamma^2$ or its conjugate,
strictly below $9N^2$. For equal magnitudes, $B_i^2$ divides one
coordinate for positive sign and $x+y$ or $x-y$ otherwise. If
$\gamma=w^2$ and the sign is positive, it divides a factor of the
coordinate, of magnitude strictly below $\sqrt2|w|$. This uses that
$B_i$ is a prime power. For a common group, its product of squares
divides $xy$ or $x^2-y^2$ respectively. All strict inequalities follow
from $xy(x^2-y^2)\ne0$.

The program seeks products using up to four distinct inequalities with
positive integer powers. Signed minors suggest exponents. Each
successful product is checked directly by multiplying the powers and
using the base lower bounds. Completeness of this search is unnecessary.
The unsigned products leave 22 matrices. With column signs, 76 cases on
14 matrices remain.

## 3. Integral functions from specified signed roots

[The construction](sections.py) uses the nonconstant monomials
$$
 a^r b^s\prod_j x_j^{u_j}y_j^{v_j},\qquad u_j,v_j\in\{0,1\},
 \qquad 2(r+s)+\sum_j(u_j+v_j)\in\{2,4,\ldots,d\}.
$$
Use $d=6$ (415 monomials) except for the matrix
`----/--0+/-+-0/-++0`, where $d=8$ (799 monomials).
Initially replace $y_j$ by $s_j y_j$ to use the rows of $M$ directly.
At a prime $p^k\parallel e$ fix the embedding of $\mathrm i$ into
$\mathbf Q_p$ given by the chosen Gaussian prime. At each ordinary
slot the ratio of the modified $y_j$ to $x_j$ is
$-\mathrm i r_{ij}$ modulo $p$. This follows by using the vanishing
one of $x_j y_j+\mathrm iD_j$ and its inverse before the switch.

Write $D_j=L_j/T^2+E_j$ with $v_p(T)=k$, allowing a finite extension.
At a full prime take $T^{-2}=a$, $h=b/a$,
$L=(1,h,1+h,1-h)$, $E=0$. At an exceptional prime in slot $o$
take $h=D_o$, $L$ the row of offset multipliers, $T^{-2}=b$ for
$o=1$ and $a$ otherwise. In slot order $1,2,3,4$ the respective
choices for $E/h$ are
$$
 (1,0,1,1),\quad(0,1,1,-1),\quad(0,1,1,-1),\quad(0,-1,-1,1).
$$
Here $h$ is integral, and $L_j$ is a unit for each ordinary slot. Use
the expansions for the modified roots
$$
 \begin{aligned}
 x_j&=b_j\sqrt{L_j}\,T^{-1}
       (1+(E_j+1)T^2/L_j)^{1/2},\\
 y_j&=-\mathrm i r_{ij} b_j\sqrt{L_j}\,T^{-1}
       (1+(E_j-1)T^2/L_j)^{1/2}.
 \end{aligned}
$$
They converge with integral binomial coefficients at odd $p$. The same
sign $b_j$ works in the two formulas by the ratio just proved. At a
full prime the choice of each square root is arbitrary. At an exception
take $\sqrt{-1}=\mathrm i$, and consider the sign of $\sqrt2$
separately. The exceptional $x_o,y_o$ themselves are integral.

For each row, demand that all negative powers of $T$ vanish identically.
At a full prime separate the squarefree masks of $\sqrt{L_j}$.
At an exception separate the four masks in $x_o,y_o$ and the parity of
$\sqrt2$. Always separate the two components over $\mathbf Q$ of a
Gaussian coefficient. At an exception the remaining signs $b_j$ for
$|L_j|=1$ matter only up to simultaneous negation, absorbed in $T$.
There are four possibilities at a corner and two at an edge. They need
only describe the *one actual prime* in that row. This is the reason
the construction avoids the obstruction for generic boundary orders
in [the Runge calculation](runge.md).

All conditions on negative powers are linear over $\mathbf Q$.
For a full row, clearing $\prod_j L_j^{d/2-1}$ suffices, since the total
binomial order used is at most $d/2-1$. The resulting polynomials in $h$
have degree at most $2d-3$, from $3(d/2-1)$ for the denominator and
at most $d/2$ for the paired radicals and offset powers. The samples
$h=2,\ldots,2d+5$ suffice. At an exception the coefficients are
polynomials of degree at most $d$ and the $d+1$ samples
$h=0,\ldots,d$ suffice.
Thus an integer vector satisfying the sampled constraints represents
a rational integer value at any compatible grid, by integrality at
every center prime and the absence of other denominators.

To reuse the calculation, simultaneously switch both roots in a slot
by $z_j=\pm1$. This acts on the exceptional signs by multiplication
by $z_j$ and renormalization at the first unit-magnitude slot.
The program groups the branches under these switches, and multiplies
each resulting monomial coefficient by
$\prod_j z_j^{u_j+v_j}s_j^{v_j}$ to return to the physical roots.
The full-prime masks and the exceptional masks are unaffected by
such changes except for overall signs. A modular pivot search, integer
kernel construction and lattice reduction select the functions.
Every basis is checked by exact multiplication by the original matrix
of constraints.

## 4. Small integer values and two-variable lifting

[The bounds and lifting calculation](dyadic_sections.py) uses
$a=8U$, $b=8V$ with $U,V\in\mathbf Z_2$, since all nine squares
are odd. Take the series $\sqrt{1+8L}$ with constant term one, for
the eight linear forms $L=\pm U,\pm V,\pm(U+V),\pm(U-V)$.
The coefficient of $L^d$ for $d\ge1$ is
$$
 (-1)^{d-1}2^{d+1}\frac1d\binom{2d-2}{d-1}.
$$
These series give exactly the chosen $1\bmod4$ roots. Each degree
$d\ge1$ in a section is divisible by $2^{d+1}$. Search for integer
combinations $F$ of sections for which every nonconstant coefficient
is divisible by $2^{16}$. This is a linear computation modulo
successive powers of two. Another integer lattice reduction chooses
small combinations. The final coefficients are checked independently
for the divisibility. Writing $c=F(0,0)$ in the chosen series gives
$$
 G=(F-c)/2^{16}\in\mathbf Z_2\langle U,V\rangle,\qquad
 G(U,V)\in\mathbf Z
$$
at a compatible grid. Indeed the only possible denominator of its
rational value divides $2^{16}$. Terms above degree 40 vanish modulo
$2^{24}$ after normalization.

For each monomial in §3 with $t$ slots carrying just one root use
the weight
$$
 w=\left\lceil 100\,2^{t/2}
 \frac{r^r s^s}{(r+s)^{r+s}}\right\rceil,\qquad 0^0=1 .
$$
Each root has real magnitude at most $\sqrt2$, and a paired product
has magnitude at most one. Maximizing $|a|^r|b|^s$ on
$|a|+|b|\le1$ gives the last factor. For integer coefficients $F_m$
the integer value satisfies
$$
 |G(U,V)|\le R=
 \left\lfloor\frac{100|c|+\sum_m w_m|F_m|}{100\cdot2^{16}}\right\rfloor.
$$
Only integer square roots and integer arithmetic enter the bounds.

Starting at modulus one, lift surviving pairs $(U,V)$ to all four
possibilities at the next power $2^h$. Retain only residues for
which every $G$ is congruent to an integer of magnitude at most its
bound $R$. Unsigned 64-bit arithmetic projects exactly to all the
moduli used.

There are two ways to finish a branch.

1. If only $(0,0)$ remains, $2^h$ exceeds every bound and a
   two-by-two minor of the linear coefficients has valuation
   $d<h$, then all the actual values are zero and the only lift is
   $(0,0)$. For a nonzero lift of minimum coordinate valuation
   $t\ge h$, the linear parts would vanish modulo $2^{2t}$.
   Multiplication by the adjugate would give $t+d\ge2t$, impossible.
2. Some systems vanish on a repeated-entry line
   $L=U,V,U-V$ or $U+V$. To certify this for a particular $G$,
   substitute the line into $F-c$. The roots become formal radicals
   $\sqrt{1+qt}$ with $q=0,\pm1,\pm2$. Replace each equal pair by
   its square, and verify exact cancellation of every remaining
   squarefree mask. This gives $G=LQ$ with $Q$ integral and
   convergent by monic linear division in each homogeneous degree.
   The same truncation gives $Q$ modulo $2^{24}$. Whenever
   $G\equiv0\bmod 2^h$ and $2^h>R$, one has $G=0$ exactly.
   Distinctness forces $L\ne0$, so discard the pair if
   $Q\not\equiv0\bmod 2^h$. With this extra rule a branch can finish
   with no surviving residue at all.

An incomplete lift, including exhaustion of a resource cap, counts as
unresolved. No upper bound on the height is inferred from the depth.

## 5. Completed finite calculation

[The driver](one_full.py) checks all 76 remaining signed matrices
including all 1,312 marked branches. In 84 branches no residue remains.
In 1,228 branches only the isolated origin remains. The maximum depth
used is 22. Either result contradicts the distinctness of the entries.
This proves the theorem.

For reproduction the arithmetic environment used Python 3.14.4,
`python-flint` 0.9.0 and NumPy 2.3.5. Run the following in this
directory with those packages available.

```sh
python3 direction_bounds.py
python3 one_full.py
```

The integer lattice reduction may select different combinations on
different versions. A run certifies the claim only when every branch
is covered. The program reports unresolved branches and fails if
any remain.

[height]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-p2qrs.md
[boundary]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/gaussian-section.md
[laurent]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md
