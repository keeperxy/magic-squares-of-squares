# Two pairs of phase coefficients with larger weight three or six

**Proposed computer-assisted theorem, 2026-12-27.** This proof and its
arithmetic certificate are AI-generated and have not been peer reviewed.

Let $A,B,C,D$ be squares in the group of rational points on the unit
circle. Suppose their imaginary parts are respectively $a,b,a+b,a-b$,
all nonzero and pairwise distinct in absolute value.

**Theorem.** A relation
$$
 A^{k_1}B^{k_2}C^{k_3}D^{k_4}=1
$$
cannot have any of the following sorted lists of absolute coefficients.
$$
 (1,1,3,3),\quad (2,2,3,3),\quad (1,1,6,6),\quad (5,5,6,6).
$$
All placements and signs are included.

For a magic square of nine distinct positive squares, take the
[normalized phases](../laurent-certificates/proof.md#1-from-offsets-to-phases)
of its four signed offsets, with the corners first. For opposite
entries $u^2,v^2=e^2\pm D$ the phase
$((u+v+i(u-v))/(2e))^2$ has imaginary part $D/e^2$. If necessary,
take its negative conjugate to retain that imaginary part and make
the phase $1\bmod8$. This is possible by the parity calculation in
Section 1. Its Gaussian valuations are twice the local indices up to
column signs. A relation on the signed index columns therefore gives
a Gaussian unit, necessarily 1 by the congruence. Scaling rows and
grouping proportional rows leave the relation unchanged. In
particular the theorem excludes the four indicated primitive relations
in rank three, including widths $(3,3,1,1)$ with two full rows and
exceptions in **both** heavier columns. Each group can contain any
number of primes. The theorem requires no rank, support or height
hypothesis and leaves other relations and the general problem open.

## Verification and dependencies

Run the [arithmetic certificate](verify.gp) from the repository root
with PARI/GP 2.19.0 or later.

~~~sh
gp -fq -s 256M research/paired-six/verify.gp
~~~

Require the final line “All paired-six calculations verified.” The script
constructs the determinant polynomials and checks the finite inputs to
the proofs below. The mathematical arguments, including the reduction
from a square and the cited elliptic obstruction in row 10, must also
be read.

We use Christopher D. Long’s [determinant tests for equal pairs][long]
from §1. His §4 already handles row 10. The common
choice of a local square-root sign in his §7 and the subsequent
[paired interval estimates][intervals] require all exceptions in one
column. We make **no** such choice. We use the local methods of the
[paired-weight-four proof](../paired-characters/),
[unequal weights](../unequal-character/) and
[phase-square proof](../phase-square/). Two further steps are useful
here. Tangents to three conics distinguish global square classes that
survive one division. On the last Jacobian a trace in a ramified cubic
extension gives the precision to divide once more.

## 1. Sixteen determinant conditions

Let $0<m<n$ be the two weights. In each pair multiply one phase by the
other raised to the relative sign of the coefficients. Take the lighter
pair first. Inverting products as needed gives $P^m=Q^n$. Since
$\gcd(m,n)=1$, writing $nr+ms=1$ gives a rational circle square
$q=P^rQ^s$ with $P=q^n,\ Q=q^m$. Set $z=\Re q$. Neither pair product
is real, since that would identify two absolute offsets. Thus
$z\ne\pm1$. Also
$$
 (1+z)/2,\quad (1-z)/2,\quad 1-z^2
$$
are nonzero rational squares. In a primitive Pythagorean triple the
hypotenuse is odd, one leg is odd and the other is divisible by 4.
Squaring the corresponding rational circle point gives $z\equiv\pm1\bmod32$ and
$v_2(1-z^2)\ge6$. In particular $z\ne0$.

For a pair of offsets $u,v$ let $x$ be the real part of its product
times the relative sign. Expansion gives
$u^2+2xuv+v^2=1-x^2$. The right side is a nonzero square. In the
**aligned** placement the two pairs are the corners and the edges.
Use $x,y$ for their respective signed cosines. In the **mixed**
placement a corner exchange negates the difference, and negating the
second corner exchanges the edges. Allowing phase inversions, we may
therefore take $a,a+b$ as the lighter pair and $b,a-b$ as the heavier
pair. Use $x,y$ in this order.

In either placement subtract the two quadratic forms on $(a,b)$
after dividing each by its right side. The difference is isotropic.
Its negative determinant times $(1-x^2)(1-y^2)$ is therefore square.
Expansion as in [Long, §1][long] gives
$$
 4x^2+y^2-1\quad\text{(aligned)},\qquad
 (1+x-y)^2+4(1+x)(1-y)\quad\text{(mixed)}.
$$
Write $u=T_n(z)$ and $v=T_m(z)$ for the Chebyshev polynomials of the
first kind. For aligned cases use suffix C or E according as the
lighter pair is the corners or the edges. This gives
$F(z)=4u^2+v^2-1$ or $F(z)=u^2+4v^2-1$. In mixed cases use suffix
$\sigma\in\{+,-\}$ and substitute
$$
 (x,y)=(u,\sigma v)\quad(n=3),\qquad
 (x,y)=(\sigma u,v)\quad(n=6)
$$
in the second determinant to get $F(z)$. Replacing $q$ by $-q$
absorbs the other sign. Indeed $n$ is odd for $n=3$ and $m$ is odd
for $n=6$, and $-1$ is itself a circle square.

Remove the indicated factor from $F$. Call the result $h(r)$ with
$r=z^2$ for aligned placements and $r=z$ for mixed ones. In every
row except 10 the certificate verifies irreducibility over $\mathbb Q$.
The table specifies the complete division of cases.

| Row | Weights and placement | Removed | $\deg h$ | Proof |
|---:|:---:|:---:|---:|---|
| 1 | 13C | 1 | 3 | Elliptic |
| 2 | 13E | 1 | 3 | Elliptic |
| 3 | $13-$ | 1 | 6 | Elliptic |
| 4 | $13+$ | 1 | 6 | Elliptic |
| 5 | 16C | 1 | 6 | Elliptic |
| 6 | 16E | $z^2$ | 5 | Elliptic |
| 7 | $16-$ | 1 | 12 | Elliptic |
| 8 | $16+$ | $z^2$ | 10 | Elliptic and conics |
| 9 | 23C | $z^2$ | 2 | Elliptic |
| 10 | 23E | 1 | 3 | Long |
| 11 | $23-$ | $z^2$ | 4 | Elliptic with an extra half |
| 12 | $23+$ | 1 | 6 | Jacobian |
| 13 | 56C | 1 | 6 | Jacobian |
| 14 | 56E | $z^2$ | 5 | Elliptic |
| 15 | $56-$ | 1 | 12 | Elliptic and conics |
| 16 | $56+$ | $z^2$ | 10 | Jacobian with an extra half |

In row 10, $h(r)=(4r-3)(4r^2+r-1)$ and the second factor at $3/4$
equals 2. Thus $4z^2-3$ has even valuation at every odd prime. It
is $1\bmod8$, so it is a positive square. This and $z^2$ give a
point with nonzero ordinate at $X=4(1-z^2)$ on
$Y^2=X(X-1)(X-4)$. See [Long, §4][long] and the
[rank-zero proof](../paired-characters/README.md#3-the-elliptic-curves).

## 2. Common inputs for the other rows

For a root $b_0$ of $h$ put $K=\mathbb Q(b_0)$ and $d=\deg h$.
In mixed rows let $\epsilon$ be the sign with
$z\equiv\epsilon\bmod32$. Both signs are checked independently.
In aligned rows set $\epsilon=1$. Define
$$
\begin{array}{c|cc}
 & X & t\\ \hline
 \text{aligned} & z^2/(1-z^2) & b_0/(b_0-1)\\
 \text{mixed} & (1+\epsilon z)/(1-\epsilon z) &
 (b_0+\epsilon)/(b_0-\epsilon)
\end{array}
$$
Then $X$ and $X+1$ are nonzero rational squares and
$$
 1/X=4^j u,\qquad u\equiv1\bmod8,\qquad
 j\ge3\ \text{(aligned)},\quad j\ge2\ \text{(mixed)}.
$$
The mixed lower bound uses $v_2(1+\epsilon z)=1$. Taking a product
over the roots gives
$$
 N_{K/\mathbb Q}(X+t)=(X+1)^d\,h(r)/h(\epsilon)
                  \in\mathbb Q^{\times2}.
$$
Indeed $h(\epsilon)$ is a nonzero square and $h(r)$ is required to
be square. Its nonvanishing follows from irreducibility.

* The [elliptic proof](elliptic.md) converts the norm to a point on
  a split cubic over $K$. Its [additional conic argument](conics.md)
  treats rows 8 and 15.
* The [Jacobian proof](jacobians.md) uses the norm polynomial itself
  in rows 12, 13 and 16.

### Square classes in the certificate

For a finite set $S$ of primes of $K$, let $V_S$ consist of square
classes with even orders outside $S$. We write square classes additively
in matrices over $\mathbb F_2$. The subgroup of $S$-units modulo squares
has dimension $r_1+r_2+|S|$, where $(r_1,r_2)$ is the signature.
The quotient of $V_S$ by this subgroup is the 2-torsion of the
$S$-class group, by taking a square root of the ideal away from $S$.

The [PARI number field routines][pari] provide an integral basis,
units and class group with `nfcertify` and the full `bnfcertify` check.
The proof uses no GRH assumption. The function `basisS` includes a
generator of the roots of unity, fundamental units and the additional
$S$-units from `bnfsunit`. Only the initial set $S$ in row 15 has
nontrivial $S$-class group, of type $(2,2)$. There the script verifies
generators of the principal squares of two ideal class generators and
adds them to the basis.

At a prime $P$ of ramification index $e$ the local coordinates record
order parity and the unit part modulo squares in
$(\mathcal O_K/P^{2e+1})^\times$, sufficient by Hensel's lemma.
The same local multiplier of order $-1$ in `nfeltval` is used
throughout at a given prime. The verifier checks the unit dimension
in `idealstar` and uses `ideallog` modulo two. For real signs, numerical
approximations only propose isolating intervals. Exact endpoint signs,
Sturm counts and rational bisection justify every sign used.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
[intervals]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-intervals.md
[pari]: https://pari.math.u-bordeaux.fr/dochtml/ref/General_number_fields.html
