# A full row forces all four sign pairs and two large intermediate entries

**Proposed computer-assisted proof, 2026-12-27. AI-generated and unrefereed.**

**Theorem.** Suppose a primitive magic square of nine distinct positive
squares has three groups of Gaussian index rows. Two have a nonzero
intermediate entry, and the third is full. Invert individual columns to
make the full row positive throughout. **The two wide rows must exhibit
all four pairs of signs.** Moreover the intermediate magnitudes in
the wide rows must each be **at least three quarters of the row width**.
There is no bound on either width or the number of primes in any group.

Here a group consists of primes with the same primitive row up to sign.
A full row has all four entries of the same absolute value. A wide row
has three entries of magnitude $k$ and one of magnitude $m$, with
$0<m<k$. The widths of the normalized rows are thus $(k,l,1)$ for some
$k,l>1$. We do not need the coprimality of the width and the intermediate
magnitude. The result is a necessary condition, and does not by itself
exclude this width list.

After row switches, interchange of the two wide rows and relabeling
columns, the remaining possibilities are as follows. In these displays
$3k/4\le m<k$ and $3l/4\le n<l$.

| Positions of the exceptions in the sign square | First wide row | Second wide row |
|---|---|---|
| Opposite | $(-k,-k,m,k)$ | $(-l,n,-l,l)$ |
| Adjacent | $(-k,-k,m,k)$ | $(-l,n,l,-l)$ |
| Same | $(-k,-k,m,k)$ | $(-l,l,-n,l)$ |

For the nonzero intermediate entries considered here the proof
weakens the strictness hypothesis of the
[common ordering](../paired-wide/README.md) to one row. It also uses
Christopher D. Long's
[elimination of a full phase][projection]. The finite calculation uses
three formal ratios, even though the full phase has been removed and
only two independent Gaussian generators remain. This allows the same
certificate to apply on an entire range of both intermediate entries.
The [three-quarters bound](ranges.md) uses additional certificates and
the [variable-width theorem](../variable-width/) on the boundaries
where an intermediate magnitude is half or two thirds of its width.
The sign-pair restriction below is independent of that input.

## 1. Four columns

Use the [Gaussian normalization](../one-wide-row/README.md#1-normalization).
Write $e^2$ for the center and $P,Q,R$ for the bases of the two wide
groups and the full group, respectively. They are pairwise coprime
integers above one supported on primes $1\bmod4$. There are phases
$X,Y,Z$ of modulus one in $\mathbf Q(i)$, one per group. For example
$X=(\alpha/\bar\alpha)^2$ for a Gaussian integer $\alpha$ of norm $P$
coprime to its conjugate. For $p^d\parallel P$, at one Gaussian prime
over $p$ the valuation of $X$ is $-2d$ and at the other it is $2d$.
Both other generators are units at these primes.

After orienting by the full row the phases and relations are
$$
 W_j=X^{x_j}Y^{y_j}Z,\qquad
 \sum_{j=0}^3 v_j\operatorname{Im}W_j=0.
$$
The vectors $v_j$ are a permutation of the columns
$$
 (1,1),\quad(1,-1),\quad(-1,0),\quad(0,-1)
$$
with independent signs. Indeed the opposite offsets divided by $e^2$
are $a,b,a+b,a-b$ in physical order, up to the signs used to orient the
phases. These two equations give the displayed columns. The first two
physical positions are corners and the other two edges. Put
$d_{ij}=\det(v_i,v_j)$. Of the six minors above the diagonal, the
corner pair has magnitude two and all others have magnitude one.

At an exceptional edge all primes in that group are $1\bmod8$. For
each such prime $p$, the exceptional integer offset vanishes modulo $p$
and the other three are units, by their Gaussian valuations. Two of
the remaining values are in ratio $\pm2$ modulo $p$. As each offset
comes from a square by subtracting $e^2$, and $-1$ is a square modulo
$p$, this makes $2$ a square as well.

Every product of integer powers of the phases has odd denominator,
real part $1\bmod32$ and imaginary part $0\bmod8$. For an individual
generator this follows by expanding $(u+iv)^4/(u^2+v^2)^2$ with $u,v$
of opposite parity. At 3 each generator is a square in the norm-one
group of order four, hence reduces to $\pm1$.

Two equal pairs $(x_j,y_j)$ would give equal absolute offsets. Three
pairs in the same open quadrant would give a coherent triple. Indeed,
the signed additive relation on these three offsets has coefficients
of magnitudes $1,1,1$ or $2,1,1$. The corresponding sum of phases
is real and nonzero. A vanishing sum in the first case would give a
primitive cube root of unity in $\mathbf Q(i)$, and in the second would
force equal absolute offsets by equality in the triangle inequality.
At each center prime we can choose a place where all three terms have
strictly positive valuation. This nonzero rational integer would be
divisible by the square of a prime at least five and have magnitude
at most four.

## 2. A single strict row suffices for the ordering obstruction

The following argument also works with any number of rows. Suppose
all the oriented index rows are nondecreasing in the same column order,
allowing row switches. Assume **one** row satisfies
$$
 j_0<j_1<j_2=j_3,\qquad j_0+j_2\ne 2j_1.                 \tag{1}
$$
This already gives a contradiction. In particular (1) holds for a
wide row of this strictness pattern, since its intermediate entry is
nonzero.

Write $V=\sum_j v_j W_j$. Since $V$ is real, $\det(V,\bar V)=0$.
Consequently
$$
 J=\sum_{i<j} d_{ij}W_j/W_i
$$
is real. At a pole for each oriented row the conjugate of $J$ is
integral by the ordering, so $J$ is a rational integer. Its absolute
value is at most seven. Set
$$
 (f,l,h,c,r,g)=(d_{01},d_{02},d_{03},d_{12},d_{13},d_{23}),
 \quad A=W_1/W_0,\quad B=W_2/W_1,\quad T=W_3/W_2 .
$$
Here $l$ denotes a minor just in this section. The congruence of the
real parts modulo 32 and the bound give
$$
 J=fA+lAB+cB+T(hAB+rB+g)=f+l+c+h+r+g=:C .
$$
At a prime of (1), $1/A$ and $1/B$ vanish modulo the square of the
chosen Gaussian prime, and $T$ is a unit. Reducing $J/(AB)$ and
$\bar J$ gives $l+hT\equiv0$ and $C\equiv g/T$. Thus $lC+gh$ is
divisible by $p^2$. Its magnitude is at most 16, so $lC+gh=0$.
Since $C$ is odd and there is only one doubled minor, this implies
$|l|=|g|=|h|=1$.

Now take norms in $T(hAB+rB+g)=C-fA-lAB-cB$. The difference of the
two squared lengths is
$$
 |hAB+rB+g|^2-|fA+lAB+cB-C|^2=fc(2-A/B-B/A).
$$
Indeed the coefficients of $AB,A,B$ are respectively $hg+lC$,
$hr-lc+fC$, $rg-fl+cC$. They vanish by $lC=-hg$, the minor identity
$fg-lr+hc=0$ and the three equal squared magnitudes. The coefficient
of $A/B$ is $-fc$, and the constant follows by putting $A=B=1$.
Hence $A=B$, contradicting (1) on taking valuations.

## 3. Six more patterns

Mark the ordinary entries by $\pm2$ and the exceptional entries by
$\pm1$, retaining their signs. The [checker](verify.py) places the
exception in each of four slots and takes all signs up to row reversal
for each row. Reject repetitions and triples in one quadrant by Section 1.
For each remaining pattern take the least sorted list of coordinate
pairs over both row switches and interchange. Of 15 lists, six are
ordered as in Section 2 after some row switches and possibly interchange.
Three have all four sign pairs, as in the initial table. The other
six require certificates.

For each of those six lists take all six choices of the two corner
positions. Within each placement take the corners and edges in index
order and use the unsigned relation columns in Section 1. The checker
verifies that all permutations with these corner positions give the
same minors up to a common sign and factors $s_i s_j$, $s_i=\pm1$.
The common sign is immaterial. Absorb the independent column signs
into the phases by using $s_j W_j$. This leaves valuations unchanged.
It allows either sign for a real part modulo 32.

Let $U_j=s_j W_j/(s_0 W_0)$ for $j=1,2,3$ and put $U_0=1$.
For the prototype minors, the determinant equation is
$$
 H=\sum_{i<j} d_{ij}(U_i/U_j-U_j/U_i)=0.                 \tag{2}
$$
Denote inversion of all three formal variables by a star. Each line
of [repeated.jsonl](repeated.jsonl) is
`[pattern, corners, parity, F, G]`, with terms $[a,b,c,q]$ meaning
$qU_1^aU_2^bU_3^c$. For parity $\epsilon=\pm1$ the checker verifies
$$
 F-G\in(H),\qquad F-\epsilon F^*\in(H)
$$
by Laurent division over the rationals. A putative quotient has each
coordinate between the differences of the two minima and of the two
maxima, since extreme degrees add in a product. The common value is
therefore real for $\epsilon=1$ and purely imaginary for $\epsilon=-1$.

### Regularity and residues

For the first wide row use the variables $m$ and $k-m$. Each marked
entry corresponds to its two coefficients, so $2$ means $(1,1)$ and
$1$ means $(1,0)$, with negatives for negative markers. For an exponent
$t=(a,b,c)$, take the sum of those coefficient pairs weighted by
$(-a-b-c,a,b,c)$. Denote the result by $D(t)$. At a pole of $X$ over
$p^d\parallel P$, the valuation of $U^t$ is
$-2d\,D(t)\cdot(m,k-m)$. The checker requires both components of $D(t)$
nonpositive for every term in $F$. It uses the second wide row and
$G$ in the same way. Since $Z$ is absent from the ratios, there are
no further possible denominators. Thus the common value is $j$ or
$ij$ for a rational integer $j$.

The maximum of both components for (2) is attained at exactly two
terms $h_aU^a,h_bU^b$ in each of the two calculations. All other
terms are lower by at least one in actual degree. Dividing by $U^b$
at the first pole gives
$$
 U^{a-b}\equiv-h_b/h_a\pmod{\pi^{2d}}.
$$
The strictly negative terms of $F$ vanish to that precision. Every
term of degree zero has exponent an integer multiple of $a-b$, as
checked directly. This gives a dyadic rational residue $r_X$. The
corresponding calculation for $G$ gives $r_Y$.

### Finishing with integer arithmetic

Take $B$ to be the smaller sum of absolute coefficients of $F,G$.
For a real value, its residue modulo 32 is among the evaluations of
$F$ at the eight sign triples. The same holds modulo 3, with the
signs allowed to change. Either polynomial gives the same evaluations
since $H$ vanishes at every sign triple. For an imaginary value, $24$
divides $j$ by Section 1. For each surviving $-B\le j\le B$, at every
$p\mid P$ we need $p^2$ to divide the numerator of
$$
 r_X-j\quad(\epsilon=1),\qquad r_X^2+j^2\quad(\epsilon=-1).
$$
The latter follows by taking the norm of the congruence. Use $r_Y$
for the primes of $Q$. Zero numerators allow any prime. Otherwise
trial division suffices. The two groups require distinct primes,
each $1\bmod4$, and $1\bmod8$ for an edge exception. No integer in
any of the 36 records satisfies these conditions.

### How the witnesses were found

One can search directly for Laurent multipliers. Seek $F,G$ supported
on the nonpositive first and second degree cones respectively. The
other two representatives are $\epsilon F^*,\epsilon G^*$. Put
$F-G=HA$, $G-\epsilon F^*=HB$. In the cyclic list of four differences
the multipliers are $A,B,-\epsilon A^*,-\epsilon B^*$. Require their
sum to vanish, and require each product with $H$ to have no support
where both representatives must vanish. These are linear equations
in the coefficients of $A,B$. In the search it sufficed to use triples
$(a,b,c)$ with $\max(|a|,|b|,|c|,|a+b+c|)\le3$. The checker uses only
the resulting representatives and does not need the search.

## 4. Restricting the two intermediate magnitudes

The [range calculation](ranges.md) excludes each of the three patterns
in the initial table whenever $m/k<3/4$ or $n/l<3/4$. It uses the same
projection (2). In part of the calculation the residues of two
integers are tested together at primes from both wide groups and at
auxiliary primes. No comparison of the heights of the groups is needed.

## Reproduction

From the repository root with Python 3.11 or newer and the standard
library, run

~~~sh
python3 -B research/two-wide-full/verify.py
python3 -B research/two-wide-full/ranges.py
~~~

These are the two finite calculations in this directory. For the
separate width-two and width-three boundaries see the
[verification of the variable-width theorem](../variable-width/README.md#verification).

[projection]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
