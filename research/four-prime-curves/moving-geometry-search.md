# Eliminating two whole groups in the six-prime search

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [power saving for singletons](moving-geometry.md) for
proper primitive grids of Gaussian rank three with six distinct
primes in the center root $e$.

**Corollary.** For some effective absolute $\epsilon>0$ the
search for $e\le X$ needs only
$$
                       \exp\big(O((\log X)^{1-\epsilon})\big)
$$
candidates, with the same bound on the number of bit operations
if desired. This includes at most six primes using the
[earlier effective bound](README.md) for up to five. No claim
of a practical cutoff is intended.

## 1. Two groups to keep

Use the [two moving families](six.md#2-statement-for-moving-weights),
$H=\log e$, and the exponent $\eta$ of the power saving, reduced
if necessary so $0<\eta<1$. Every nonfull singleton has exponent
$\gg H^\eta$. With two such singletons keep both. If one singleton
is full keep the nonfull one and a repeated group of width
$\gg H^{\eta/2}$. Here is why the latter exists.

The two actual repeated omitted entries differ by $O(H^{-\eta})$.
If different, their reduced denominators have product
$\gg H^\eta$. If equal, in the paired model subtraction of the
two row equations gives $c_3=c_4$ since the omitted entry is
greater than $-1$. In the three-weight model it gives $c_4=0$.
In either case the full singleton now gives exact model weights,
already effectively bounded by [the six-prime result](six.md).
The same exclusions rule out two full singletons.

Thus each prime in the two kept groups satisfies
$\log p\ll H^{1-\eta/2}$. In the absence of a full singleton
the stronger exponent $1-\eta$ suffices for both kept groups.
A possibly very large prime of a full singleton never needs
to be enumerated.

## 2. Two character equations

Enumerate the two kept groups by their Gaussian factors and
signed indices as in [the width search](arithmetic-widths.md#6-consequences-for-widths-and-enumeration).
Use the bound from §1 with $\log X$ in place of $H$, and allow
the four Gaussian units. This gives constants $C_j$ equal to the
contributions of the kept groups and units to $Z_j$. Enumerate
just the two primitive integer rows of the remaining groups,
whose entries are at most $\log_2 X$ in absolute value. They
are independent since they are projectively different. By
factorization we would have
$$
                        Z_j=C_j U^{r_j}V^{s_j}
$$
for those two rows $r,s$ and unknown Gaussian circle points
$U,V$. Choose two independent integral vectors $h,h'$ annihilating
the rows. They can be taken with entries $O((\log X)^2)$ by
two-by-two minors. We must have
$$
                        Z^h=C^h,\qquad Z^{h'}=C^{h'} .        \tag{1}
$$
At least one right side must be a nonunit, since otherwise
both independent vectors annihilate the actual rows, contrary
to rank three. Discard enumeration choices with both constants
units before the next step.

There is no positive-dimensional component of (1) meeting
the proper open set of the signed surface. In fact if such
a curve existed, divide the nonunit character's integral
exponents by their gcd. On the curve this primitive character
would have a constant value, Gaussian rational of modulus one
and a nonunit if the curve contains a grid. For the assertion
even without a grid one may use the following observation.
The constant is a root of a Gaussian nonunit of modulus one,
so it has negative valuation at a place over an odd prime.
The [positive-vertex continuation](local.md#2-a-positive-vertex-and-its-ordinary-ratios)
uses only this valuation property over algebraically closed
constants. All vertices of the cube section perpendicular to
the first character therefore occur as geometric rays.
They span that three-dimensional hyperplane, since the cube
contains a neighborhood of the origin. They cannot also
annihilate the second character. This proves the assertion.

In fact one can work directly with the two unknowns $U,V$.
Substitute the monomials in the two linear equations for
the offsets using $2iD_j=Z_j^2-Z_j^{-2}$ and clear Laurent
denominators. The monomial map has finite fibers by a nonzero
two-by-two minor of the rows. Hence every common curve of the
two resulting polynomials lies outside the proper torus locus,
by (1). Remove their gcd. If either polynomial was identically
zero there can be no proper isolated solution. Otherwise use
the two univariate resultants projecting to $U$ and $V$ and
check the Gaussian rational roots in pairs. If both polynomials
after removal depend on only the same single variable there
is no common zero. All degrees and coefficient bit sizes are
polynomial in $1+\log X$, so polynomial gcds, resultants and
univariate factorization over $\mathbf Q(i)$ cost polynomial
bit complexity per enumeration choice.

To check the recovered prime supports use the following
procedure. For the two repeated
groups the local signs of the ordinary corner ratio are
opposite. Compute the gcd of their group denominator with
the norms of the cleared differences of this ratio from each
of its two prescribed leading signs, using a reduced Gaussian
fraction. Each prime of that group divides exactly one such
norm, by the ordinary comparison and conjugation, and divides
it to order at least one. Taking powers of the norms up to
$O(\log X)$ before the gcd recovers the full prime powers.
A singleton group denominator is already a prime power.
Take exact integer roots and use deterministic primality
testing, then check the distinct supports, exponents, signs
and rank directly. Here the denominator of $U$ or $V$ is
the least positive integer clearing its Gaussian coordinates.
For genuine solutions the primitive row makes its exponents
the row multiplicities in Gaussian factorization. Reject
inconsistent trials. Thus no general integer factorization
algorithm is needed.

There are only polynomially many row and index choices,
and enumerating a bounded number of Gaussian integers with
log norms $O((\log X)^{1-\eta/2})$ has the asserted cost.
The fixed bounded range is handled separately, proving the
corollary with $\epsilon=\eta/2$.
