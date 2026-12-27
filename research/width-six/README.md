# Three normalized rows of widths (3,2,1) and (2,2,2)

**Proposed exclusion at every height, 2026-12-27.** This is an AI-generated,
computer-assisted argument. It has not been peer reviewed.

## Result

Let $e^2$ be the center of a primitive magic square of nine pairwise
distinct positive integer squares. At each $p\mid e$, divide its Gaussian
index row by the gcd of the four indices. The width is the largest absolute
entry after division.

**Claim.** If $e$ has exactly three distinct prime divisors, the three
widths cannot be $(3,2,1)$ or $(2,2,2)$ in any order. The exponents in
$e$ are unrestricted subject to these normalized widths. More generally
the same exclusion works when the primes can be partitioned into three
nonempty groups, with equal normalized rows up to sign within each group
and the indicated widths for the three groups.

This is a statement about the rows. For example, a center root $p^3q^2r$
whose $p$-row has gcd three is outside the first claim. Other normalized
widths and the general existence problem are outside this calculation.

| Stage | $(3,2,1)$ | $(2,2,2)$ |
|---|---:|---:|
| Matrices after switching, physical symmetries and column distinctness | 1,176 | 158 |
| Matrices eliminated by unsigned triple bounds | 840 | 109 |
| Matrices requiring eight signs each | 336 | 49 |
| Signed systems entering the local calculation | 2,688 | 392 |
| Excluded by a constant local contradiction | 96 | 44 |
| Excluded by a linear local contradiction | 0 | 12 |
| Excluded by products of signed inequalities | 763 | 93 |
| Matrices still represented | 249 | 38 |
| Signed systems in the certificate file | 1,829 | 243 |
| Excluded by uniqueness on a 2-adic branch | 65 | 8 |
| Excluded by one integral imaginary part and a determinant | 1,764 | 235 |
| **Signed systems left** | **0** | **0** |

### Reproduction

From the repository root, with Python 3.11 or newer and no third-party
packages, run

```sh
python3 -B research/width-six/verify.py
```

[The census](census.py) regenerates the signed systems. Its integer
elimination supplies a product of the original strict inequalities for
each height contradiction. [The verifier](verify.py) matches the resulting
systems one for one with [the data](certificates.jsonl), including every
entry and sign, then reconstructs the algebra below. It rejects missing,
duplicate or extra systems. The final result uses no numerical cutoff on
the primes.

Each JSON line records a `matrix` of three rows, `signs` in the order
$a,b,c,d$, and a `proof`. The signed monomial equations are (1) below.
A `tangent` value is the gap in (9). Otherwise each term `[x,y,z,t]` has
exponent vector $(x,y,z)$ and coefficient $t$ in (6). The `primes` list
specifies the finite sieves to check. The largest coefficient one-norm is
3,400 for the first shape and 1,614 for the second.

[The optional discovery script](discover.py) needs PARI/GP and the
Python package `fpylll`. To generate another candidate stream and check it
independently of any choice made by lattice reduction, run

```sh
python3 -B research/width-six/discover.py > candidates.jsonl
python3 -B research/width-six/verify.py candidates.jsonl
```

### Provenance

[The project's block-balance argument](../prime-support/block-balance.md)
and [weighted reduction](../prime-support/three-block-p2qr.md) supply the
Gaussian model, the use of physical switches and the idea of multiplying
height inequalities. Christopher D. Long [lists the two shapes as open][agenda]
and [defines the normalized widths][widths]. His [weighted audit][audit],
[width-three note][p3qr] and [two width-two rows][p2q2r] motivate the
triple, inverse and local power arguments. His [Laurent method][laurent]
and [full-row projection][projected] use disjoint support, integrality and
small auxiliary primes.

The calculations here concern the two next width lists. Our argument
keeps the first variation in a local relation with zero exponent vector,
uses a lattice reduction on each three-term leading face, and finishes
the integral imaginary-part certificates by a 2-adic linearization. We
also handle a zero corner along the tangent by uniqueness. The enumeration,
search, witnesses and checker were derived here. No priority claim is
intended. We use neither a lower bound on valuation rank nor an exclusion
at an earlier width. The elementary ingredients needed for the computation
are proved below.

## 1. Four signed phases

Primitivity means gcd one for the nine positive square roots. Sum the
four lines through the center. This counts all cells once and the center
three additional times, so the common line sum is $3e^2$. Opposite cells
sum to $2e^2$, and the grid of differences from $e^2$ has the form

```math
\begin{pmatrix}
a&-a-b&b\\
-a+b&0&a-b\\
-b&a+b&-a
\end{pmatrix}.
```

Thus the signed offsets $D=(a,b,c,d)=(a,b,a+b,a-b)$ are nonzero and
their absolute values are distinct. Opposite roots $r,t$ have the same
parity and give $z=(r+t)/2+i(r-t)/2\in\mathbb Z[i]$, of norm $e^2$
with $\operatorname{Im}(z^2)=D_j$. A prime $p\equiv3\bmod4$ in $e$
would divide both coordinates of every $z$. The same follows for 2 by
reducing the norm modulo 4. Both contradict primitivity.

For a split prime $p=\pi\bar\pi$ of exponent $k$ in $e$, write the
exponents of $\pi,\bar\pi$ in $z$ as $k+n,k-n$. If $n\ne0$, one of
$z^2,\bar z^2$ has strictly smaller $\pi$-valuation than the other, so
$v_p(D_j)=2(k-|n|)$. For $n=0$ we have only $v_p(D_j)\ge 2k$.
At least one offset is a $p$-unit, since otherwise all offsets, hence
all cells, are divisible by $p^2$. Any two of the four coefficient vectors
of the signed offsets have determinant $\pm1$ or $\pm2$. Thus two
nonunits would force all four to be nonunits at this odd prime. There
are at least three extremes $|n|=k$ in each row.

Let $g_p$ be the gcd of the four entries in this row. In group $l$ choose
$\pi_p$ or its conjugate so the normalized row is $m_l$ for all members.
Write $k_l=\max_j|m_{lj}|$, so $v_p(e)=g_p k_l$ there. Put

```math
\gamma_l=\prod_{p\ \mathrm{in}\ l}\pi_p^{g_p},\quad
P_l=N(\gamma_l),\quad e=\prod_l P_l^{k_l},\quad
X_l=(\gamma_l/\bar\gamma_l)^2.
```

With $m^j$ denoting a column, $W_j=X^{m^j}=\prod_l X_l^{m_{lj}}$,
and $[W]=W-W^{-1}$, the unit of $z$ contributes a sign $s_j$ to its
square. Therefore $D_j/e^2=s_j\operatorname{Im}W_j$ and

```math
F=s_a[W_a]+s_b[W_b]-s_c[W_c]=0,\qquad
G=s_a[W_a]-s_b[W_b]-s_d[W_d]=0. \tag{1}
```

The $X_l$ have modulus one and pairwise disjoint nonempty prime supports.
No monomial with nonzero exponent vector is a root of unity, by inspecting
a valuation in any participating group. In particular two columns equal
up to sign are impossible.

**Enumeration.** A primitive row of width 3 has one entry of magnitude 1
or 2, one of width 2 has one entry of magnitude 1, and one of width 1 is
full or has one zero. The other entries are extreme. Inverting one phase
base reverses a row. Inverting one column and reversing its sign factor
preserves the offset. Use column switches to make the nonvanishing first
row negative, then orient each other row with its first nonzero entry
negative. All switches preserving this convention act trivially on the
matrix. Swap corners or edges independently, with the necessary sign
changes on $d$ or $b$ respectively, and permute equal-width rows.
Reapply the convention and take the lexicographically least matrix.
For equal widths it suffices to try each pivot and sort the other two
rows. All eight choices $s_a=1$, $s_b,s_c,s_d=\pm1$ are considered
when necessary. Simultaneous negation loses no solution. We never
identify two signed equations merely because the unsigned matrix has a
symmetry.

### A hand count of the matrix orbits

Mark each exceptional position. Only columns with no marks can coincide.
Once the first row is negative, each unmarked column has four sign pairs.
Before orienting the other two rows these pairs are independent. Orienting
those rows divides all counts by four and preserves distinctness. For
three, two or one unmarked columns, respectively, the fractions passing
distinctness are $3/8,3/4,1$.

For $(3,2,1)$ the first mark has eight choices including its magnitude.
With a full last row, the first two marks agree in eight assignments and
differ in 24, each with $8\cdot8$ oriented sign patterns. With a last-row
zero, the three marks occupy one, two or three columns in $8,72,48$
assignments, each with $8\cdot4$ sign patterns. This gives

```math
64(8\cdot3/8+24\cdot3/4)+32(8\cdot3/8+72\cdot3/4+48)=4704.
```

The corner and edge swaps act freely. A double swap moves the first
mark. For a single swap each row has a fixed nonzero entry, so any
fixed matrix would have identical swapped columns. Thus $4704/4=1176$.

For $(2,2,2)$ the corresponding ordered count is
$64(4\cdot3/8+36\cdot3/4+24)=3360$. Apply Burnside's lemma to row
permutations and physical swaps. A row three-cycle cannot fix a matrix
even in combination with a swap. Squaring would give a pure three-cycle,
forcing all marks into one column. Orient each row negative there.
Then each unmarked sign triple would be fixed by cyclic rotation up to
overall negation, forcing the same relative signs in all three columns.

For each row transposition, use the fixed row as the negative pivot.
Its mark rules out a double swap.

* With no column swap the other rows must coincide after orientation.
  Their common mark must differ from the pivot mark, leaving two
  unmarked columns on which their signs must differ. This gives
  $4\cdot3\cdot4=48$ fixed matrices.
* With one column swap there are two choices for the pivot mark. Orient
  the two exchanged rows at a fixed column. One row then determines the
  other by the swap. If its mark moves there are two mark choices and
  eight sign patterns. If its mark is fixed, there are two choices and
  four patterns, since its signs on the swapped columns must differ.
  Any third unmarked column has equal signs in the exchanged rows and
  is automatically distinct. This gives $2(2\cdot8+2\cdot4)=48$.

Pure column swaps still have no fixed matrices. Hence the number of
orbits is $(3360+3\cdot3\cdot48)/24=158$.

## 2. Height of an oriented triple

For omission $o$ the relation $r\cdot D=0$ has respective rows

```math
(0,2,-1,1),\quad(2,0,-1,-1),\quad
(1,-1,0,-1),\quad(1,1,-1,0).
```

Let $\alpha=2$ for a corner omission and 1 otherwise. For any independent
orientations $\eta_j=\pm1$ on the retained columns define

```math
Y_j=e^2 s_j\eta_j W_j^{\eta_j},\qquad
T=\alpha^{-1}\sum_{j\ne o} r_jY_j .
```

Each $Y_j$ is a Gaussian integer of absolute value $e^2$ and imaginary
part $D_j$. Thus $T$ is rational and integral, including for $\alpha=2$
since the two singly weighted real parts are odd. We have
$0<|T|<K e^2$, with $K=2$ for a corner and $3$ for an edge. A vanishing
sum of three equal lengths would give a primitive cube root of unity in
$\mathbb Q(i)$. Vanishing for lengths $2,1,1$ or equality at the upper
bound would force two $Y_j$ equal up to sign, contradicting distinctness.

In row $l$ let $J=(\eta_jm_{lj})_{j\ne o}$ and start with
$A_l=2\max(\min J,-\max J)$. The two common valuations above $p$ in
this group are $2g_p(k_l+\min J)$ and $2g_p(k_l-\max J)$.
Rationality forces at least the larger at both primes.

If $o$ is a corner and $J$ is constant, **add** $4h$ to $A_l$, with
$h=k_l-|m_{lo}|$. Here is the inverse argument for $h>0$. Conjugate
all terms together if necessary to have positive aligned indices.
Up to signs, $2T=2B-C-D'$ where the imaginary parts of $B,C,D'$ are
in arithmetic progression with middle term $\operatorname{Im} B$
and step $\pm D_o$. The three terms are $\bar\pi_p$-units.
Using their common norm $e^4$ and equating $2T$ to its conjugate gives

$$
B(CD'+e^4)T=e^4(C-B)(D'-B).
$$

Also $(C-B)(1+e^4/(BC))=2i\operatorname{Im}(C-B)=\pm2iD_o$,
and likewise for $D'-B$. Both parenthesized factors are units at
$\bar\pi_p$. Consequently

$$
v_p(T)=4g_pk_l+2v_p(D_o)\ge4g_p(k_l+h).
$$

The inequality allows extra divisibility when $m_{lo}=0$.

Consequently $L=T/(e^2\prod_l P_l^{A_l})$ is a nonzero integer. Without
the signs use $B_0=1$. With the signs put
$u=\sum_{j\ne o} r_j s_j\eta_j/\alpha$ and take $B_0=|u|$ if $u\ne0$,
or $16$ otherwise. To see $|L|\ge B_0$, every phase has real part
$1\bmod32$ and imaginary part $0\bmod8$ with odd denominators. Indeed
for $\gamma=x+iy$ the differences from $1+0i$ in
$\gamma^4/N(\gamma)^2$ have numerators $-8x^2y^2$ and
$4xy(x^2-y^2)$. One coordinate is even. These congruences persist under
products and inversion. Hence $L\prod_l P_l^{A_l}\equiv u\bmod16$.
All the exponents are even, giving $L\equiv u\bmod8$ when $u\ne0$,
and $16\mid L$ when $u=0$. Since $|u|\le3$ we obtain

```math
\prod_l P_l^{A_l}<K/B_0. \tag{2}
```

The census uses the four relative orientations for each omission.
Reversing all orientations replaces $T$ by $-\bar T$.

## 3. Local powers and the first variation

Fix a row $i$ with exceptional column $o$ and gap $h=k_i-|m_{io}|$.
Let $b_0$ be the first retained column in physical order. Write
$D_j=A_jD_{b_0}+B_jD_o$ on the retained triple. The vectors in
`FORMS` give these integers by a two-by-two determinant, since the
reference pair has determinant $\pm1$. Each $A_j$ is in $\{\pm1,\pm2\}$.
Write $U=D_o/D_{b_0}$ and $\epsilon_j=\operatorname{sgn}m_{ij}$ for
$j\ne o$. For each prime $p$ in this group use the valuation at
$\bar\pi_p$ and abbreviate $g=g_p$. We have

```math
v(U)\ge2gh,\qquad v(U)=2gh\quad\text{if }m_{io}\ne0.
```

In $2iD_j=e^2 s_j\epsilon_j(W_j^{\epsilon_j}-W_j^{-\epsilon_j})$
the two summands including the factor $e^2$ have valuations $0$ and
$4gk_i$. Hence

$$
\frac{e^2s_j\epsilon_j W_j^{\epsilon_j}}{2iD_{b_0}}
\equiv A_j+B_jU\pmod{\bar\pi_p^{4gk_i}}.
$$

Both sides are units, so we may raise the three congruences to signed
integer powers $t_j$ summing to zero. The common factors cancel. Define

```math
d_l=\sum_{j\ne o} t_j\epsilon_j m_{lj},\qquad
C=\prod_{j\ne o}(s_j\epsilon_j A_j)^{t_j},\qquad
\lambda=\sum_{j\ne o}t_j B_j/A_j .
```

Then $d_i=0$. Expanding each $(1+B_jU/A_j)^{t_j}$ to first order,
which also works for negative powers since the bases are units, gives

```math
X^d\equiv C(1+\lambda U)\pmod{\bar\pi_p^{4gh}}. \tag{3}
```

All denominators in $C,\lambda$ are powers of two. We apply (3) for
primitive triples with $\max |t_j|\le6$, up to simultaneous negation.
It suffices to use this finite subset of necessary conditions.

* If $d=0$ and $C\ne1$, then $P_i^{2h}$ divides the numerator of $C-1$.
* If $d=0$, $C=1$ and $m_{io}\ne0$, then $P_i^{2h}$ divides the numerator
  of $\lambda$ by the **exact** valuation of $U$. This is the linear
  test. Neither a zero numerator nor a balanced exception gives this
  contradiction.
* For these two tests it suffices to exclude a nonzero numerator with no
  square divisor $q^2$ for an integer $q\ge5$ congruent to 1 modulo 4.
  The checker includes composite $q$ of this form as well.
* For $d\ne0$ take only $C=\pm1$. Form $M$ by multiplying
  $\gamma_l^{d_l}$ for $d_l>0$ and $\bar\gamma_l^{-d_l}$ for $d_l<0$.
  Thus $X^d=(M/\bar M)^2$ and $N(M)=\prod_l P_l^{|d_l|}$. In (3) reduce
  just modulo $\bar\pi_p^{2gh}$. The rational coordinate
  $\operatorname{Im}(M^2)$ for $C=1$, or $\operatorname{Re}(M^2)$ for
  $C=-1$, is divisible by $P_i^{2h}$ after collecting all $p$ in group $i$.
  Neither coordinate
  vanishes by disjoint support, so each has magnitude strictly below $N(M)$.
  The imaginary coordinate is also divisible by 4, since $N(M)$ is odd.
  This proves

```math
P_i^{2h}\cdot\begin{cases}4&C=1,\\1&C=-1\end{cases}
<\prod_l P_l^{|d_l|}.
\tag{4}
```

In particular no step puts a composite divisor into a single factor of
a product on the strength of coprimality.

**Example of the linear test.** Take rows $(-2,-2,-2,-1)$,
$(-2,-1,2,2)$, $(-2,2,-2,-1)$ and signs $(1,\pm1,-1,1)$.
For the middle row use $a,c,d$ with $t=(1,3,-4)$.
After orientation the three exponent columns are $(2,2,2)$,
$(-2,2,-2)$ and $(-1,2,-1)$. Their weighted sum is zero.
The three constant multipliers are $-1,-1,1$, hence $C=1$.
The offset factors after dividing by $a$ are $1,1+U,1-U$, so
$\lambda=7$. The exceptional entry is $-1$, and $P_2^2\mid 7$ is
impossible.

### Verifying a product of inequalities

First use (2) with $B_0=1$ to eliminate entire matrices. Then for each
remaining sign choice apply (3) with $d=0$, followed by (2) with signs
and (4). The search eliminates the three logarithms by combining opposite
exponents using positive integer multipliers. Before accepting a height
exclusion, `verify_product` multiplies the actual strict inequalities
afresh with the recorded positive powers. If the result is
$\prod_l P_l^{v_l}<n/d$ it requires

```math
v_l\ge0\quad\text{for all }l,\qquad d\,5^{\sum_l v_l}\ge n. \tag{5}
```

This is impossible because $P_l\ge5$. The elimination strategy and
pruning need not find every contradictory product. All systems without
such a proof or a scalar contradiction must have a separate certificate.

## 4. One more exact equation

Given a signed system, seek integers $t_n$ on finitely many nonzero
$n\in\mathbb Z^3$ for which

```math
N=\sum_n t_n\operatorname{Im} X^n,\qquad
S=2iN=\sum_n t_n(X^n-X^{-n}) \tag{6}
```

has an integral value $N$. The criterion below gives a check involving
only Laurent arithmetic with denominators that are powers of two.

### Cancelling poles

Fix $i$ for which $S$ involves $X_i$. To check the valuation at the
primes over which $X_i$ has a pole, it suffices to change $S$ by Laurent
multiples of (1) until there are no positive $X_i$-exponents. At these
odd primes the powers of two and the other phases are units. Inversion
of every phase negates $S,F,G$, so this proves the required integrality
also at the conjugate primes. If $S$ omits a variable, no reduction for
that variable is needed. Outside the supports $S$ is integral already.
Thus the rational $N$ has no odd denominator. It has no denominator
at 2 either, by its original expression in (6).

Here is the concrete check in `cancel`. In the union of the supports
of $F,G$ take the three monomials at maximal $i$-exponent $k_i$,
with exponent vectors $e_0,e_1,e_2$. The verifier requires precisely
three whenever a reduction is needed. Set $u=e_0-e_2$, $v=e_1-e_2$.
These vectors have $i$-coordinate zero, and their projections to the
other two coordinates must be independent. Take an integer combination
of $F,G$ eliminating $e_1$ and a second eliminating $e_0$. Each leading
pair has coefficients in $\{\pm1,\pm2\}$, checked explicitly.

For a positive layer and any monomial $X^n$ on it, write the transverse
projection of $n$ in the basis $u,v$. Subtract the floors of its two
coordinates in that basis by moving the exponent in steps $\pm u,\pm v$.
A step replaces one term using a translated multiple of one of the two
combinations. For example, to move from $n$ to $n-u$ use the first
combination times $X^{n-e_0}$ and choose its scalar to cancel the term
at $n$. The only other term on the layer is at $n-u$, and every other
contribution has strictly smaller $i$-exponent. A negative step uses
the opposite member of the pair. Thus only powers of two can enter
denominators.

Within a layer the paths terminate after the prescribed number of steps.
The verifier requires the coefficients at every resulting representative
to sum to zero. It carries the corrections at smaller positive degrees
to those layers and repeats downwards. Nonpositive degrees can be
discarded, since the process only needs to remove poles.

### Forcing the value to vanish

Each $\operatorname{Im}X^n$ is divisible by 8 at 2. At 3 each $X_l$
reduces to a square in the norm-one group of order four, hence to
$\pm1$. Since $N$ is an integer, $24\mid N$. No $X^n$ in (6) is purely
imaginary, by disjoint support and $n\ne0$. Thus $|N|<\sum_n|t_n|$.

For each listed $\ell\equiv3\bmod4$, the verifier checks primality,
enumerates all $x+iy$ with $x^2+y^2=1$ over $\mathbb F_\ell$, and
squares them. It checks a generator against this entire set, then takes
its three independent powers to enumerate all triples of squared phases.
Only triples satisfying both equations (1) contribute possible residues
of $N$. All true phases reduce here because $\ell$ is inert. Inversion
preserves the solution set and negates $N$, so the verifier need only
exclude positive multiples of 24 below the strict bound. The supplied
lists suffice to exclude every such value, giving $N=0$.

For discovery, the coefficients at the lattice representatives are linear
functions of $t_n$. The script expands monomials recursively using the
first retained column as its reference, computes an integer kernel and
uses lattice reduction to seek short vectors. The verifier takes the last
retained column as reference, reduces the whole polynomial and checks the
value directly. It does not import the discovery code.

## 5. The 2-adic finish

Write $X_l=r_l+i y_l$ with $r_l\equiv1\bmod32$ and $y_l\equiv0\bmod8$.
We work in $\mathbb Z_2[i]$ with $r_l^2+y_l^2=1$. For any two triples
$X,X'$ of this kind and $b=\min_l v_2(y_l-y'_l)$ finite,

```math
\operatorname{Im}(X^n)-\operatorname{Im}((X')^n)
\equiv n\cdot(y-y')\pmod{2^{b+5}}. \tag{7}
```

Indeed $(r_l-r'_l)(r_l+r'_l)=-(y_l-y'_l)(y_l+y'_l)$ gives
$v_2(r_l-r'_l)\ge b+2$, since $v_2(r_l+r'_l)=1$. Expand the monomial
as a product, using conjugates for negative powers. In terms with one
imaginary factor the real product differs from 1 by a multiple of 32.
Its change has valuation at least $b+2$ and is multiplied by an imaginary
factor divisible by 8. Terms with at least three imaginary factors
change by multiples of $2^{b+6}$. This proves (7). Equal imaginary
coordinates determine equal real coordinates in this neighborhood.

Let $u,v$ be the two integer rows formed from the coefficients of the
imaginary parts in (1), replacing each $\operatorname{Im} W_j$ by its
exponent column transposed. For example $u=s_a m^a+s_bm^b-s_cm^c$
in vector notation. For any full-rank square matrix $H$, let $b_H$
be the minimum 2-adic valuation of its cofactors. If
$H z\equiv0\bmod32$ for a vector $z\in\mathbb Z_2^n$ with an odd
coordinate, multiplication by the adjugate implies
$v_2(\det H)\ge 5+b_H$.

### Integral imaginary-part cases

Use $X'=(1,1,1)$, $w=\sum_n t_n n$ and the three equations (1), (6)
with $N=0$. Some imaginary part $y_l$ is nonzero by disjoint support.
By (7), the matrix $H$ with rows $u,v,w$ kills $(y-y')/2^b$ modulo
32. The certificate check requires

```math
\det H\ne0,\qquad v_2(\det H)<5+b_H, \tag{8}
```

a contradiction. This argument needs just one vanishing imaginary
part in addition to the two grid equations.

### Tangent cases

Set $q=u\times v\ne0$ and let $q_0=q/\gcd(q_1,q_2,q_3)$. In each
tangent case the check requires a corner column orthogonal to $q$ and

```math
\min_j v_2(q_j)-\min_j\{v_2(u_j),v_2(v_j)\}<5, \qquad v_2(0)=+\infty .
\tag{9}
```

For every unit-circle phase $T$ near 1 the triple
$X'_l=T^{(q_0)_l}$ satisfies (1) exactly. Indeed the four signed
exponents $s_j m^j\cdot q_0$ have the form $(A,B,A+B,A-B)$ since
$q_0$ is in the kernel. One corner exponent vanishes. The others are
equal up to sign, so their imaginary parts obey the same relations.

Choose $t$ with $(q_0)_t$ odd. Take $T^{(q_0)_t}=X_t$ inside this
2-adic neighborhood. For instance, take the limit of $X_t^{d_k}$
where $d_k$ is inverse to $(q_0)_t$ modulo $2^k$. Successive squarings
of $X_t\equiv1\bmod8$ increase the precision by at least one bit
each, so the powers form a Cauchy sequence with the claimed identity.
Their limit preserves the norm and both coordinate congruences.

Now $X_t=X'_t$. If $X\ne X'$, apply (7) to the two original equations
and divide by $2^b$. Deleting column $t$ in the two-row matrix gives
a square matrix $H$ killing a primitive vector modulo 32. Its determinant
is $\pm q_t$ with the minimum valuation among the $q_j$, and its
cofactors have valuation at least the minimum over the original entries.
Thus (9) contradicts the adjugate bound. Therefore $X=X'$, forcing a zero
corner offset, which is forbidden.

### A short certificate by hand

[Line 75](certificates.jsonl#L75) has signs $(1,1,-1,1)$ and monomials

```math
A=X^{-3}Y^{-2},\quad B=X^{-1}Y^{-2}Z^{-1},\quad
C=X^{-3}YZ,\quad D=X^{-3}Y^2 Z^{-1}.
```

Here $F=[A]+[B]+[C]$ and $G=[A]-[B]-[D]$. Up to overall negation
the certificate is $S=[Y]+[X^2 Z]+[X^2Y/Z]$. At a pole of $X$,
divide $F,G$ by $X^3$ and reduce modulo $X^{-2}$. The results give
$Y^3Z=-1$ and $Z=Y^4$ in that quotient, hence $Z^2=-Y$. This cancels
the coefficient $Z+Y/Z$ of $X^2$ in $S$. At a pole of $Y$, divide
$F$ by $Y^2$ and reduce modulo $Y^{-1}$ to get $Z=-X^2$, cancelling
$1+X^2/Z$. At a pole of $Z$, divide $F$ by $Z$ and reduce modulo
$Z^{-1}$ to get $X^4Y=1$, cancelling $X^2-X^{-2}/Y$.
Inversion handles the other three directions. Now $|N|<3$ and $24\mid N$
imply $N=0$. The three rows in (8) are

```math
(-7,-3,0),\qquad (1,-2,2),\qquad (4,2,0).
```

Their determinant is 4 and a cofactor is odd, proving the contradiction.

[agenda]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/RESEARCH.md#rank-three
[widths]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-five-factors.md
[audit]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/audits/schwarz-p2qr.md
[p3qr]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/p3qr.md
[p2q2r]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/p2q2r.md
[laurent]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md
[projected]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
