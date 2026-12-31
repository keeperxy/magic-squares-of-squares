# Using one additional edge of a Newton polygon

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
This completes the [bounded-exponent argument](toric.md).
Use its [size hypotheses](toric.md#1-size-hypotheses-and-signs),
the [rational approximations](toric.md#4-a-rational-approximation-at-each-prime)
and [the polynomial and character in (9)–(11)](toric.md#5-a-small-monomial-in-three-units).
In particular $L_0=\log_2(AB)\ge10^{1000}$. We show that
the point $\chi$ cannot exist outside the exceptional pattern
of the [section lemma](sections.md).

## 1. The factor containing the point

Choose an irreducible Laurent factor $H$ of $P$ over
$K=\mathbf Q(\sqrt2)$ in the lattice $\Lambda$, vanishing
at $\chi$. Translate its Newton polygon $Q$ by a lattice
vector so one vertex is zero. Every coordinate of its
support has absolute value at most $2\cdot10^{10}$ because
widths add under multiplication. We may take its coefficients
in $\mathbf Z[\sqrt2]$ with
$$
     |\text{coefficient of }H|\le2^{10^{130}}                    \tag{1}
$$
at both real embeddings.

Here are details of this height estimate. By Gauss's lemma
over the norm Euclidean ring $\mathbf Z[\sqrt2]$, normalize
$H$ to divide the integral multiple of $P$ in §5 of the
bounded-exponent argument. View both factors and the product
as polynomials in the two ordinary variables after shifting
each minimum exponent to zero. These shifts in $\mathbf Z^2$
respect the product. Substitute $s=T,t=T^D$ with
$D=2\cdot10^{10}+1$, preserving every coefficient of the
factors and the product, with degrees less than $10^{21}$.
The leading coefficient of $H$ has absolute norm bounded by
$2^{2\cdot10^{105}}$ by divisibility. Balance the two real
absolute values with a power of the unit $1+\sqrt2$, making
each less than $2^{10^{106}}$. At either embedding the
leading coefficient of the product has absolute value at
least $2^{-10^{105}}$ by its nonzero integral norm. Hence
the roots of the product have absolute value at most
$1+2^{2\cdot10^{105}}$. Expanding the linear factors of
the univariate divisor gives (1).

All four coordinate directions must occur as inward edge
normals of $Q$. For example a unique minimum of the first
coordinate would give a unique term of least order at the
chosen place over $p$ in $H(\chi)$. Indeed a unit change
of that coordinate costs
$$
      \frac{2\log_2 A}{U-u}>L_0/10^{14},                         \tag{2}
$$
whereas (11) of the bounded-exponent argument gives an error
below $10^{162}$ per term, and the order of any nonzero
coefficient times $\log_2 p$ is at most $2\cdot10^{130}$
by (1) and the norm. For the maximum use the conjugate
place, since conjugation inverts every $\chi(z)$. The same
argument applies to $q$ with $2\log_2 B/(v-w)$ in (2).
Consequently $Q$ has positive area and all four axis edges.
It has at most six edges since it is a Minkowski summand of
the hexagon of $P$. By the [section lemma](sections.md),
$Q$ has at least one further edge.

## 2. A polynomial with positive order in four directions

Let $m$ be the number of vertices of $Q$ and put
$$
      Q_0=m Q-\sum_{\text{vertices }z} z .
$$
The origin is strictly inside $Q_0$. For each edge of $Q$ let
$n:\Lambda\to\mathbf Z$ be its primitive inward normal,
$\ell_n$ its lattice length in $Q$, and
$h_n=-\min_{Q_0} n>0$. Write $\mathcal A$ for the area of
$Q$ normalized so a fundamental parallelogram of $\Lambda$
has area one. Decomposing $Q_0$ into triangles with apex
zero gives
$$
               \sum_n h_n\ell_n=2m\mathcal A .                  \tag{3}
$$
Write $S$ for the four coordinate normals, primitive because
$\Lambda$ projects onto each axis. The sum in (3) over $S$
alone is at most $2m\mathcal A-1$ by the extra edge.

Take $t=10^{24}$ and use the vector space of Laurent
polynomials $F$ over $K$ supported in $tQ_0\cap\Lambda$.
The dimension modulo the subspace divisible by $H$ equals
$$
         (2tm-1)\mathcal A+\tfrac12\sum_n\ell_n .               \tag{4}
$$
Indeed any multiple of $H$ in this space has multiplier
supported in $(tm-1)Q-t\sum_z z$, by adding Newton polygons
and comparing support functions. Conversely all such
multipliers work. Hence (4) follows by subtracting lattice
point counts for consecutive dilates of $Q$ using Pick's
formula, with the sum over vertices in the translation.

For each $n\in S$ impose the existence of a Laurent
polynomial $B_n$ such that
$$
             F-H B_n\quad\text{is supported in }n\ge1 .         \tag{5}
$$
There are at most $(t h_n+1)\ell_n$ linear conditions on
$F$ for each $n$. To see this, reduce the terms in direction
$n$ one integer level at a time, starting at $-t h_n$ and
ending at zero. At level $j$ the relevant slice of $H$ is
its initial polynomial at $n$, of length $\ell_n$ in the
primitive direction parallel to the edge. After factoring
out a monomial this is a univariate polynomial of degree
$\ell_n$ with nonzero constant coefficient. A slice in the
level $j$ is a Laurent polynomial in that same direction.
Vanishing of its remainder modulo the initial polynomial
costs at most $\ell_n$ conditions. If it vanishes, subtract
the corresponding monomial translate of the quotient times
$H$. This eliminates that level without changing lower ones.
The division is linear on each successive subspace.

By (3), the total cost in (5) is at most
$t(2m\mathcal A-1)+\sum_{n\in S}\ell_n$. This is strictly
less than (4) since
$\mathcal A\le4\cdot10^{20}$ and
$\sum_n\ell_n\le 12\cdot10^{10}$ by the coordinate widths.
Thus (5) holds for some $F$ not divisible by $H$.

## 3. Heights in the linear system

The support of $F$ has coordinates of absolute value below
$10^{36}$, since $m\le6$ and the widths of $Q$ are at most
$2\cdot10^{10}$. We may take all $B_n$ supported in the box
of coordinate absolute values at most $10^{50}$. In fact the
exact quotient at a level has its two extreme tangential
coordinates given by subtracting the corresponding extremes
of the initial polynomial from those of the current slice.
Thus the absolute tangential bound grows by at most
$4\cdot10^{10}$ in a reduction step, including multiplication
back by $H$. There are at most $10^{36}+1$ steps and the
normal coordinate of each quotient is the current level
minus $\min_Q n$. These bounds suffice.

Now treat the coefficients of $F$ and the four $B_n$ in
these boxes as unknowns in (5), retaining the smaller support
$tQ_0$ for $F$. The homogeneous system equates to zero the
coefficients at levels $n\le0$. It has fewer than $10^{104}$
rows and columns each, with algebraic integer entries bounded
by (1) or one. Choose independent rows and pivot columns.
Adjoining each free column in turn and taking maximal minors
gives a basis of the kernel over $K$. At least one basis vector
gives an $F$ not divisible by $H$, since this property holds
for some vector in the kernel. For that choice all coefficients
are algebraic integers of absolute value at most $2^{10^{240}}$
at both real embeddings, by the determinant expansion.

## 4. Evaluation and elimination

At $\chi$ the value of $F$ can be read from any of the four
differences in (5). Their coefficients are integral and their
exponents have coordinate absolute values at most $10^{51}$.
Thus by (2) and (11) of the bounded-exponent argument the
order of $F(\chi)$ at each place over $p,q$, multiplied by
the logarithm to base two of its prime, exceeds
$L_0/10^{15}$ if the value is nonzero. Indeed the error per
term is below $10^{202}$. Off $p,q$ the value is integral.
At each real embedding its absolute value is below $2^{10^{242}}$
by the coefficient bounds and the same (11). This contradicts
the norm of a nonzero value. Hence $F(\chi)=0$.

Use a basis $(1,c),(0,I)$ of $\Lambda$ with $0\le c<I$ as
in the section lemma, and write the corresponding variables
as $s,t$. Clear negative powers in $H,F$ by shifting each
minimum exponent to zero. These polynomials over $K$ have no
common factor, by irreducibility of $H$ in the Laurent ring
and the choice of $F$, and neither is divisible by a coordinate.
In this basis the exponents of $X^{(i,j)}$ are
$i,(j-ci)/I$, so the degrees of both polynomials are below
$10^{40}$. Eliminate $t$ by the resultant, obtaining a nonzero
polynomial in $s$ which vanishes at $s_0=\chi(1,c)$.
The coefficients are algebraic integers of absolute value
below $2^{10^{300}}$ at both embeddings, by expanding a
determinant of size below $2\cdot10^{40}$ with polynomial
entries of degree below $10^{40}$ and coefficients bounded
by $2^{10^{240}}$.

After removing any power of $s$, the nonzero constant
coefficient must have order at least $v_p(s_0)$ at the
chosen place over $p$. But by (2) and (11) of the bounded
exponent argument,
$$
                 v_p(s_0)\log_2 p>L_0/10^{15},
$$
since $c<I\le2\cdot10^{10}$. This contradicts the norm
bound $2^{2\cdot10^{300}}$ on that coefficient and
completes the proof.
