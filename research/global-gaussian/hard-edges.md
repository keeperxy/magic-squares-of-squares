# Two further edge configurations

**AI-generated working calculation, 2026-12-27.** The assumptions,
notation and sign normalization are those of [the first half-angle
calculation](two-edges.md). All arguments are exact and unrefereed.
Write $c$ for the slot $a+b$ and $d$ for the slot $a-b$. The two
configurations studied here are

* `----/--0+/-+-+/-+0-`, with the same omitted slot $c$,
* `----/--0+/-+-0/-++-`, with different omitted slots $c,d$.

## 1. A congruence when the same slot is omitted

In the first case $a,b\in32\mathbf Z_2$. Here is a derivation including
the local residue calculation, which is related to
[the earlier fourth-power comparison](../prime-support/three-block-p2qr.md)
and [Long's progression character identities][characters].

Take a prime $p$ omitting $c$. The slots $a,d$ are ordinary at
**every** center prime. If $r_a,r_d$ are their physical signs at
$p$, then $z_a^{r_a}/z_d^{r_d}$ is a square in $\mathbf Q(\mathrm i)$
and a unit at the chosen prime over $p$. Indeed, all exponents of the
Gaussian ratios in this quotient are even, and the units are fixed
by the congruence modulo four in [the lift](two-edges.md#1-the-lift-and-a-congruence).
Using $2\mathrm iD_j=z_j^2-z_j^{-2}$ and comparing the leading
terms gives
$$
     2\equiv\frac{D_d}{D_a}
       \equiv r_ar_d (z_a^{r_a}/z_d^{r_d})^2\pmod p .
$$
Since $p\equiv1\pmod8$, the sign is a fourth power. Thus
$2^{(p-1)/4}\equiv1\pmod p$.

For completeness, write $p=x^2+y^2$ with $x$ odd, $4\mid y$.
Set $I=x/y\bmod p$ and let $\chi$ be the Legendre symbol at $p$.
Since $(1+I)^2=2I$,
$$
  2^{(p-1)/4}=(-1)^{(p-1)/8}\chi(1+I)=(-1)^{y/4}\quad\text{in }\mathbf F_p .
$$
Indeed $\chi(y)=1$ by reciprocity and $p\equiv x^2\bmod |y|$.
Also $\chi(x+y)=(2/|x+y|)$ by reciprocity and
$p\equiv2y^2\bmod |x+y|$, with a Jacobi symbol on the right.
Its sign is $(-1)^{(p-1)/8+xy/4}$, proving the formula.
Consequently $8\mid y$, and the Gaussian ratio
$(x+\mathrm i y)/(x-\mathrm i y)$ is $1\bmod16$.

This applies at both exceptional primes. On both full rows columns
$a,c$ agree and columns $b,d$ agree. Up to inversion the corresponding
phases therefore agree modulo sixteen. Inversion has no effect there
because all phases are $1\bmod8$ by [the first congruence](two-edges.md#1-the-lift-and-a-congruence).
Squaring gives $D_a\equiv D_c$ and $D_b\equiv D_d$ modulo 32.
Together these prove the assertion.

## 2. A sign symmetry

Use the switch of column $b$ and the symbols $m,q,\nu,\xi$ of
[the half-angle expansion](two-edges.md#2-selecting-one-local-sign-at-each-midpoint).
For the first matrix the two midpoint rows after this switch
are $-+0+$ and $--0-$. Thus $q$ is respectively $0,-1$ and
$\nu\equiv m\pmod 2$ at each point. Negating both roots in
slot $d$ replaces $\sqrt2$ by $-\sqrt2$ at the two points. This
changes the scalar in the expansion of $P^{-1}$ by
$(-1)^{q-\nu}$. Multiplying $P$ by $(-1)^m$ at the same time
therefore preserves the first sign and reverses the second.

For the other matrix the first row is the same, and the second
omits $d$. There the two omitted roots have unrestricted signs in
the expansion. The sign of $P$ alone is relevant at that point.
Hence the same operation exchanges the two choices of the second
sign when $m=1$. At $m=0$ the two systems are computed separately.

In the cases with this symmetry, it suffices to construct the
regular sections with second sign $+1$. For the other sign, multiply
each monomial coefficient by $(-1)^{u_d+v_d+m e}$, with $u_d,v_d$
the exponents of the two slot-$d$ roots and $e$ equal to one for
terms multiplied by a phase and zero for the other terms. Both signs
are then checked independently in the dyadic calculation.

[characters]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/eight-progressions.md

## 3. Integer arithmetic and the singular origin

Use the [same regularity conditions](two-edges.md#3-integer-valued-sections).
The two midpoint orders $q$ have different parities. The calculation
allows both even and odd degrees in each of $G,H,K$, through the
degree shown below. In the larger systems the [kernel code](half_sections.py)
joins two columns when some equation involves both. It solves the
connected components separately and reinserts zeros in the other
columns. The assembled matrix is checked against every original
equation. Integer changes of basis shorten the vectors first in
the kernel coordinates and then in the full monomial coordinates.
The latter reduction uses the Gram matrix, summed over the parts.
Only the indicated initial rows are used.

In the notation of [the dyadic calculation](two-edges.md#4-dyadic-certificate-and-repeated-diagonals)
use shift $S$ in place of 16, depth 24, and jet degree and bit
precision $N=S+24$. For the common omitted slot replace $16U,16V$
by $32U,32V$, which multiplies each homogeneous component of degree
$n$ by $2^n$. The convergence and truncation estimates still hold.
The same is true of the exact multiplicity test for the two diagonals.

There is a useful extra check at a singular origin. Suppose the
exact multiplicity test provides
$$
     (F-F(0,0))/2^S=(U-V)^i(U+V)^j G,\qquad k=i+j>0.
$$
The constant $G(0,0)$ is zero if and only if the coefficient of
$U^k$ in $F(U,0)$ is zero. This last assertion is checked with
exact integer polynomials **before** modular reduction. Uniform
scaling by two preserves its vanishing. In a sufficiently small
neighborhood of the origin the value on the left must vanish by
the integer bound. Both linear factors are nonzero at a proper grid,
so $G$ also vanishes there. Accordingly, when $G(0,0)=0$ has been
verified, the linear coefficients of $G$ can be included in the
two-by-two minor test for isolation. The code only needs the
coefficients of the quotient modulo $2^{24}$ for that test.

## 4. Completed calculations

For the common omitted slot, all 128 sign choices led to an isolated
origin, with maximum depth 21. The degree is 14 and $S=28$. The
calculation uses the first 55 rows. For different omitted slots
and $m=0$ the degree is 12, $S=16$, and all ten rows are used.
Six of the 64 branches in this last case required the extra minor
test on quotients.

With different slots, $m=0$ gave 22 empty branches and 42 isolated
origins, with maximum depth 17. For $m=1$ the first 55 rows at
degree 14 and $S=28$ gave 64 isolated origins, with maximum
depth 13. This excludes both matrices in full.

Use the [arithmetic environment](two-edges.md#5-completed-exclusions)
and run [the driver](hard_edges.py) in separate processes to bound
memory use.

```sh
for name in common different
do
    for m in 0 1
    do
        for j in 0 1
        do
            python3 hard_edges.py "$name" "$m" "$j" || exit 1
        done
    done
done
```
