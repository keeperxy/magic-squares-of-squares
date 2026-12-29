# Elliptic reductions at a full Gaussian row

**Proposed theorem and computer-assisted exclusions, 2026-12-27.**
AI-generated research, unrefereed. The general existence question and
the four-prime case remain open.

All results refer to a primitive magic square of nine distinct
positive integer squares with center $e^2$. The four Gaussian
indices at each prime of $e$ form a row. A full row has four
extreme indices. A balanced exception, also called a midpoint,
has one zero and three extreme indices. A direction identifies
a sign vector with its negative. Its parity is the product of
its four signs. We assume the index matrix has rank four.

**Hadamard case.** If the center root $e$ has four distinct prime
divisors and the four rows are full of one parity, the only possible
**prime powers $p^k\parallel e$ below 10000** left by these
calculations are

~~~
1217 1249 2113 2593 3089 4001 4657 4993 5569 5689 6089 7529 9377 9697
~~~

The [oriented quartic matching rule](quartic.md) shows that a
prime $5\bmod8$ must have exponent divisible by four in this
case. For $e=pqrs$ squarefree, all four primes must therefore
be $1\bmod8$. With arbitrarily many primes per direction,
[five composite products](quartic.md#6-several-primes-per-direction)
join the displayed list. In particular every Hadamard block is at
least 1217 by these calculations. The
[common divisor argument](../hadamard/), the
[Gaussian descent at 1217](../hadamard/block-1217.md) and
[seven more signed curves](../hadamard/signed-blocks.md)
leave only 7529 from the fourteen prime powers. The
[composite block tests](../hadamard/composite-blocks.md)
finish the composite list. Finally [four successive halvings](../hadamard/halving-7529.md)
and an [explicit upper bound](../hadamard/axial-bound.md)
exclude 7529 when its aligned partner is a prime power. Thus in
the four-prime Hadamard case **every whole prime power is at least
10000**. A [larger character sieve](../hadamard/ten-million.md)
puts **every block above ten million** on two nonsquare axes,
even with multiple primes per direction. The independent
[axial integer obstruction](https://github.com/uwe-schwarz/magic-squares-of-squares/blob/248c6841c40b3d9beb5884a60bae8d9cbd101562/research/axial-integers/README.md#1-statement)
gives the nonsquare hypotheses with four prime divisors.

There are two elliptic calculations. The first, proved below,
attaches one curve with two independent marked points to a full
direction. The [signed-coordinate theorem](signed.md) adds four
curves with three independent marked points each when all rows are
full. On each curve the rank must exceed the number of marked
points or the subgroup index must have a specified prime divisor.

**Three-to-one split.** The [effective block bound](effective.md)
shows that the opposite-parity block product $P$ satisfies
$P^4<6Q^4$ for each of the other three products $Q$. Combined with
[Long's computational projection bound][projection] this requires
each $Q\ge225997$. Fixing one of the three $Q$ gives an effective
finite search and [a count by generalized Pell equations](effective.md#4-an-elementary-count-for-one-fixed-majority-block)
without relying on Long's computation. The same note gives
effective bounds with one midpoint. The
[outer gcd calculation](../full-parity-split/) adds a nonsquare
condition for four primes and a stronger size bound on the
opposite-parity product.

The [companion counting theorem](count.md) uses three pairings of
the four slots. For four full directions, fixing any one whole block
leaves only finitely many completions even for the relaxed determinant
tests. This means fixing just one prime power when $e$ has four
distinct prime divisors. For $e\le H$ there are at most
$H^{1/4+o(1)}$ candidates without fixing a block. Both statements
include parity splits of three to one and four to zero. A two-to-two
split in the relaxed count requires the tests for both parities.

## What this rules out

Suppose first that the four rows are full and have the same parity.
They form a Hadamard matrix up to switches and permutations. Then **none
of these 45 primes can occur to exponent one in $e$**, with no bound on
the other three prime powers.

~~~
 113   593   601  1033  1049  1289  1433  1481  1601  1753  2129
2441  2473  2657  2833  3121  3673  3833  4049  4177  4273  4289
4817  5081  5113  5233  5393  5737  5881  6449  6521  6761  6793
7121  7393  7577  7817  8369  8761  8969  9001  9209  9281  9473
9649
~~~

The same exclusion holds for **exponent two** at
$29,37,157,197,229,241,277$. For a block with just this prime the
quartic rule also gives all these exclusions except $241^2$.
The elliptic calculation is needed there.
Each statement also allows additional primes in the other three
directions. The [second calculation](signed.md#1-statement) gives
another 76 exclusions for exponent one.

Here are examples of the elliptic obstruction for other patterns.
Let $113$ occur to exponent one in a full direction $s$.
Take two more full directions of its
parity. The fourth row, at a prime $q$ of exponent one, cannot be any
of the following.

| Fourth row | Excluded $q$ |
|---|---|
| Full, of the opposite parity | $601,1193,1601,1913$ |
| Balanced exception whose three signs disagree with $s$ up to overall sign | $41,197,229,313$ |
| Balanced exception whose three signs agree with $s$ up to overall sign | $157$ |

Agreement in the table compares just the three nonzero positions. The
other two full directions can carry arbitrary nonempty products of
prime powers. In all three rows the two possible relative Gaussian
orientations of $113$ and $q$ have been checked. The opposite-parity
examples are also covered by the stronger effective bound above.

The reason a **single** prime can obstruct a Hadamard configuration
is that one signed product of four half phases then depends on that
prime alone. We attach an elliptic curve over $\mathbb Q$ to this
product. Two rational points on the curve are always independent.
A proper grid would supply a point outside the subgroup they generate
with the rational two-torsion. More precisely, for each full direction
and each prime $p$ in it, at least one of the following must hold.

* The elliptic curve has rank at least three.
* It has rank two and the index of the indicated subgroup has a
  common **odd prime** factor with the number of points modulo $p$.

This alternative holds at arbitrary height and with unrestricted other
rows. In particular it applies four times to a Hadamard configuration.
The finite part of the proof checks the ranks and **all** the relevant
index primes. For $p=113$ the curve has 128 points modulo $p$, so
just the rank bound suffices.

## 1. Isolating one direction

Take the offsets from the center, divided by $e^2$, in the order
$(a,b,c,d)=(a,b,a+b,a-b)$. They are nonzero and distinct in absolute
value. For each offset $j$ choose signed rational roots
$x_j^2=1+j$, $y_j^2=1-j$, and put

$$
 Z_j=\frac{x_j+y_j+\mathrm i(x_j-y_j)}2,\qquad
 W_j=Z_j^2=x_jy_j+\mathrm i j .
$$

Thus $Z_j$ and $W_j$ have norm one in $\mathbb Q(\mathrm i)$.
Primitivity excludes a factor 2 or an inert prime in $e$ by the
opposite-pair norm equation. For each $p^k\parallel e$, write
$p=\pi_p\bar\pi_p$ and $\rho_p=\pi_p/\bar\pi_p$. Write
$m_{pj}=\operatorname{ord}_{\pi_p} Z_j$. Then

$$
 Z_j=\eta_j\prod_{p\mid e}\rho_p^{m_{pj}},\qquad \eta_j\in\mu_4 .
$$

Indeed $eZ_j$ is a Gaussian integer of norm $e^2$. The roots before
division by $e$ have the same parity. The two exponents in $eZ_j$ are
$k\pm m_{pj}$. The offset before division by $e^2$ is a $p$-unit
exactly when $|m_{pj}|=k$. Two nonunits would make all four offsets
nonunits by the determinants of their linear forms, contrary to
primitivity. See the [block calculation](../prime-support/block-balance.md)
and the [width-six normalization](../width-six/).

Fix a full projective direction $s$ occurring at $p$ and take a
representative $s_j=\pm1$. Define

$$
 U=\prod_j Z_j^{s_j},\qquad V=Z_a^{s_a} Z_c^{s_c} Z_b^{-s_b} Z_d^{-s_d}.
 \tag{1}
$$

Up to a Gaussian unit, $U=\prod_{r\mid e}\rho_r^{m_r\cdot s}$.
At $p$, $U$ has opposite orders of magnitude $4k$, and $V$ is a
unit at both primes above $p$. Neither product is a root of unity
by rank four. Write

$$
 U=(A+\mathrm i B)/N,\qquad \gcd(A,B)=1,\quad A^2+B^2=N^2,\quad N>0 .
$$

Then $N$ is odd, $p\mid N$ and neither $A$ nor $B$ vanishes modulo $p$.
Both coordinates of $V$ are integral at $p$. The only data needed to
form the elliptic curve are $N$ and $(A^2-B^2)^2$. Conjugation of
$U$ or multiplication by a unit preserves them.

Different full directions of the same parity are orthogonal. A
direction of the other parity has dot product $\pm2$ with $s$.
A balanced exception has dot product of magnitude three or one
according as its ordinary signs agree or disagree with $s$ up to
overall negation. This proves the claimed support reductions. In
particular a singleton Hadamard block at $p^k$ gives
$U=\rho_p^{4k}$ up to conjugation and a unit.

## 2. A square from the two mixed pairs

We use [Long's two determinant tests, §1][pairs] in the mixed
placement, with no relation assumed between the pair products. Put

$$
 \epsilon=s_a s_c,\quad \delta=s_b s_d,\qquad
 x=\epsilon\Re(UV),\qquad y=\delta\Re(U/V).
$$

The rational squares $1-x^2,1-y^2$ are nonzero. A real pair product
would identify the two absolute offsets. Expanding the sine of a sum
gives $a^2+2xac+c^2=1-x^2$ and $b^2+2ybd+d^2=1-y^2$. Thus the
difference of the symmetric matrices

$$
 \frac1{1-x^2}\begin{pmatrix}2+2x&1+x\\1+x&1\end{pmatrix},\qquad
 \frac1{1-y^2}\begin{pmatrix}1&y-1\\y-1&2-2y\end{pmatrix}
$$

has a nonzero rational isotropic vector $(a,b)$. Its negative
determinant is a rational square, as follows by completing the square.
Multiplication by $(1-x^2)(1-y^2)$ gives the necessary square

$$
 (1+x-y)^2+4(1+x)(1-y).
$$

Write this as a symmetric polynomial in one coordinate of each
of the two half-phase products. Take

$$
 (u,v)=
 \begin{cases}
 (\epsilon\Im U,\Im V)&\epsilon=\delta,\\
 (-\epsilon\Re U,\Re V)&\epsilon=-\delta .
 \end{cases}
$$

In both cases $x-y=-2uv$ and $xy=1-u^2-v^2$. Therefore

$$
 w^2=F(u,v)=(1-2uv)^2+4(u-v)^2,\qquad w\in\mathbb Q. \tag{2}
$$

In particular $u=t/N$ for $t\in\{\pm A,\pm B\}$, $v$ is
$p$-integral and $1-v^2$ is a nonzero rational square. All of these
conditions will matter.

## 3. One elliptic curve for both choices of coordinate

Set

$$
 K=A^2-B^2,\qquad M=9N^4+16K^2,\qquad C_t=5N^2+8t^2-12Nt.
$$

For each of the four $t$ one has $C_t C_{-t}=M$. Use the curve

$$
 E_U:\quad Y^2=X(X^2-6N^2 X+M).
 \tag{3}
$$

It is nonsingular because $M>0$ and $K\ne0$. Let
$r=(1+v)/(1-v)$, a nonzero rational square by the conditions on
$v$. Direct substitution gives

$$
 N^2(1+r)^2 F(t/N,v)=C_t r^2-6N^2r+C_{-t}.
$$

Thus (2) gives a rational point $R$ with

$$
 X(R)=C_t r,\qquad Y(R)=C_t N(1+r)\sqrt r\, w . \tag{4}
$$

Taking $v=t/N$ in (2) always gives a square. Let $P_t$ be either
point from this substitution. For instance we can use

$$
 X(P_A)=C_A\frac{N+A}{N-A},\qquad Y(P_A)=2KX(P_A)/B,
$$

and interchange $A,B$ in the abscissa and the denominator of the
ordinate for $P_B$, keeping $K$ fixed. With $T=(0,0)$, the subgroup

$$
 H=\langle P_A,P_B,T\rangle\subset E_U(\mathbb Q)
$$

contains all $P_t$. Indeed $X(P_{-t})=M/X(P_t)$, which is the
abscissa after adding $T$. Thus $H$ is unchanged by the unit or
conjugation choices in §1.

## 4. Independence for every rational circle parameter

For $Y^2=X(X^2+LX+D)$ we use the homomorphism to
$\mathbb Q^\times/\mathbb Q^{\times2}$ taking a point to its
abscissa class, $T$ to $D$ and the identity to 1. See
[Yu, §2, equations (2.1)–(2.4)][yu]. Here it takes
$P_A,P_B,T$ to $C_A,C_B,M$ respectively.

**Lemma.** These three classes are independent whenever $A,B$ are
nonzero coprime integers with $A^2+B^2=N^2$.

First, no $C_t$ is a square. If it were, the positive rational square
$z=(N+t)/(N-t)$ would satisfy

$$
 z^2-6z+25=(1+z)^2 C_t/N^2 .
$$

This gives a point of abscissa $z$ on $Y^2=X(X^2-6X+25)$.
Its only positive rational abscissa is 5, which is not a square.

Next, put $s_0=2AB/N^2$, $c_0=K/N^2$. If $M$ were a square, then
$25-16s_0^2=M/N^4$ would be a square, giving a point

$$
 (16s_0^2,\ 16s_0c_0\sqrt{M}/N^2)
 \quad\text{on}\quad Y^2=X(X-16)(X-25).
$$

The only abscissa strictly between 0 and 16 is 10, again not a square.
Finally, for the odd one of $A,B$ the class $C_t$ is represented by
$1\bmod8$, for the even one by $5\bmod8$, and $M\equiv1\bmod8$.
Thus no product involving the even one's class and just the other two
can be a square. The product of $M$ with the odd one's class equals
the class of $C_{-t}$, already excluded. This proves independence.

### The two small descents

Here are details of the rational abscissas used in the lemma. For
coefficients $(L,D)$ use the dual $(-2L,L^2-4D)$ and the two
square-class images $I,I'$ above. The standard [two-isogeny
formula][yu] gives $2^{\mathrm{rank}+2}=|I||I'|$. For either image
a representative $b$ is a signed squarefree divisor of the constant
$D$ of the corresponding quadratic, and
$b f^4+L f^2g^2+(D/b)g^4$ must be a square for some coprime integers
$f,g$.

| $(L,D)$ | Bound on $I$ | Dual | Bound on $I'$ |
|---|---|---|---|
| $(-6,25)$ | $1,5$ | $(12,-64)$ | $1,-1$ |
| $(-41,400)$ | $1,10$ | $(82,81)$ | $1,-1$ |

The original abscissas are nonnegative. For $(-41,400)$ the choices
$2,5$ give only 2 modulo 3 on primitive pairs. For $(12,-64)$ and
$b=\pm2$, odd $f$ gives 2 or 6 modulo 8, and even $f$ gives 32 or
48 modulo 64. For $(82,81)$ and $b=\pm3$, opposite parities give
3 or 5 modulo 8. Two odd inputs give 48 modulo 64 for $+3$ and
20 modulo 32 for $-3$. This proves the table, hence rank zero.

On the first curve the identity, $(0,0)$ and $(5,\pm10)$ exhaust
the group by good reduction with four points at both 3 and 7. On
the second, the identity, the three points with zero ordinate and
the four points $(10,\pm30),(40,\pm120)$ exhaust the group by good
reduction with eight points at both 7 and 11. The counts follow
by substituting each residue for $X$.

## 5. The reduction and index obstruction

The curve (3) has just one nonidentity rational two-torsion point,
since the other two roots have discriminant $-64K^2$. In fact $T$
is its only nonidentity rational torsion point. At 3 one has
$K^2\equiv1\bmod3$ by the primitive norm equation, and the good
reduction $Y^2=X^3+X$ has four points. Rational torsion injects into
good reduction at an odd prime over $\mathbb Q$ since the kernel is
torsion-free by the formal logarithm, as in
[Silverman, Chapters IV and VII][silverman]. Also $T$ cannot be a double,
by its nonsquare class $M$.

The lemma gives rank at least two. If the rank equals two,
$P_A,P_B,T$ form a basis modulo $2E_U(\mathbb Q)$, so
$D=[E_U(\mathbb Q):H]$ is finite and odd. A stronger observation
works without knowing the rank. Every point in $H$ with square
class $C_t$ belongs to $P_t+2H$, by the same independence.

Reduce at the full prime $p$ of §1. We have $A^2\equiv-B^2\ne0$ and
$M\equiv64A^4\bmod p$. This is good reduction, and for all four $t$

$$
 C_t\equiv8t^2,\qquad X(P_t)\equiv-C_t,\qquad X(P_t)^2\equiv M\pmod p.
$$

Consequently $2\bar P_t=\bar T$. Indeed the numerator in the
duplication formula for $X(2P_t)$ is $(X(P_t)^2-M)^2$ and the
ordinate is a unit. Thus $P_t+2H$ reduces to $\{\bar P_t,-\bar P_t\}$.

The point (4) has the same square class as $P_t$, but **cannot have
either reduction**. In projective abscissas its value is
$[C_t(1+v):1-v]$. At an odd prime where $C_t$ is a unit and $v$
is integral, equality with $[-C_t:1]$ would give $2C_t=0\bmod p$.
This includes $v\equiv1$ where the abscissa reduces to infinity.
In particular $R\notin H$.

If the rank equals two, $D R\in H$ has the same square class as
$P_t$ because $D$ is odd. Hence $D\bar R=\pm\bar P_t$. If $D$
were coprime to $\#E_U(\mathbb F_p)$, inversion of multiplication
by $D$ would give $\bar R=\pm\bar P_t$ since $\bar P_t$ has order
four. This proves the stated alternative. It also shows that the
reduction of $\bar R$ has a nonzero odd-order part in rank two.

## 6. Finite verification

Run [the proof script](verify.gp) from the repository root with
PARI/GP. The run here used version 2.17.3.

~~~sh
gp -fq -s 384M research/four-prime-endpoints/verify.gp
~~~

For a prime power contribution $\rho_p^j$ use the numerator
$\pi_p^{2j}$ with denominator $p^j$. The two-direction examples use
both choices of conjugation on the second Gaussian prime. The first
can be fixed by simultaneous conjugation. This produces 45, 7 and
$2\cdot9$ curves, respectively. Nine additional
[two-prime blocks](quartic.md#6-several-primes-per-direction) have
their orientation fixed by quartic matching. All 79 curves have rank
upper bound two from [PARI's ellrank][gp], using its [two-descent and
Cassels pairing bound][gp-talk]. The proof uses the returned upper
bound. It does not infer a rank bound from success or failure in
finding more points.

For each odd prime $\ell\mid\#E_U(\mathbb F_p)$ the script checks
independence of $P_A,P_B$ modulo $\ell E_U(\mathbb Q)$. If dependent,
some projective combination $(1:j)$ or $(0:1)$ would be divisible by
$\ell$. For every auxiliary good prime $r$ with
$\ell\mid h=\#E_U(\mathbb F_r)$, reduction followed by multiplication
by $h/\ell$ kills such a combination. The script discards a candidate
as soon as this multiple is nonzero. It requires the complete list to
be empty, and skips primes dividing the denominators of the two known
points. The largest auxiliary prime needed in this run was 17707.
Since there is no odd rational torsion, independence proves
$\ell\nmid D$. This excludes all the listed cases.

## Comparison and scope

The Gaussian normalization builds on the [prime-support
work](../prime-support/) and the [Laurent proof](../laurent-certificates/proof.md).
For the underlying progression parameterization see also
[Pierrat, Thiriet and Zimmermann, Theorem 1][ptz].
At commit `01c62e5f24f399e4736a58a921f142bb3e7bd4d3` Long's
[parity argument][parity] excludes the two-plus-two full split.
His [block congruences][blocks] and [quartic matching][moving]
impose further restrictions even for four full directions of one
parity. For example $113\equiv1\bmod16$ has 2 a fourth power and
admits $t,1+t,1-t$ all nonzero fourth powers, so these individual
prime conditions allow it. The [norm projections][norms] and
[two-variable search][two] supply different tests.

The starting determinant is exactly the one in [Long, §1][pairs],
also used in the project's [paired-character work](../paired-characters/).
Here the pair products need no common exponent relation. Separating
their half sum and half difference leads to a curve depending only on
one signed product, with the other product integral at the selected
prime. This permits the reduction in §5 even when the four phases are
multiplicatively independent. This is a comparison with the cited
sources and makes no priority claim. No upper bound on the center
or on the remaining prime factors follows from the rank test alone.

[ptz]: https://members.loria.fr/PZimmermann/papers/squares.pdf
[yu]: https://www.math.kent.edu/~yu/research/comp.pdf#page=3
[silverman]: https://link.springer.com/book/10.1007/978-0-387-09494-6
[gp]: https://pari.math.u-bordeaux.fr/dochtml/ref/Elliptic_curves.html#ellrank
[gp-talk]: https://pari.math.u-bordeaux.fr/Events/PARI2022/talks/ellrank.pdf#page=2
[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md#1-two-determinant-tests
[parity]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/balanced-directions.md
[blocks]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/block-factors.md
[moving]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/moving-primes.md
[norms]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/simultaneous-norms.md
[two]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/two-factor-search.md
[projection]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/coprime-projection.md#2-eliminate-two-directions
