# A ten-million bound using one rational half

**2026-12-29. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $e$ be the center root of a primitive magic square of nine
distinct positive squares. Suppose all center primes are full and
exactly four directions of one parity occur. If **both products of
opposite outer root gcds are nonsquares**, then **every whole
block exceeds $10^7$**. There is no bound on the other blocks or
on the number of primes in a block.

For exactly four distinct prime divisors, all full with the same
parity, the [endpoint rank restriction](../endpoints/) forces
four occupied directions. The
[axial integer obstruction](https://github.com/uwe-schwarz/magic-squares-of-squares/blob/248c6841c40b3d9beb5884a60bae8d9cbd101562/research/axial-integers/README.md#1-statement)
gives the two nonsquare products since each direction consists of
a single prime power. Combining the arguments gives
$$
          p^k\parallel e\quad\Longrightarrow\quad p^k>10^7,
          \qquad e>10^{28}.
$$
The bound is on the full power. It leaves open smaller primes in
high powers, as well as the general four-prime problem.

## 1. Outer gcds and a rational half

Use [the parameter list construction and the two character tests](million.md#1-the-input-list)
with upper limit $10^7$. All block norms are odd, so equality
with the limit is impossible. The script considers every positive
primitive pair $(x,y)$ with $x$ odd, $8\mid y$ and $x^2+y^2$
below the limit, after the same seven small-prime exclusions.
Orient the fixed row as in [the Hadamard convention](README.md#1-orientation).
The computation counts oriented parameters and assignments of
prime bases to the four signed gcd classes.

| Stage | Parameters | Assignments including the row |
|---|---:|---:|
| Elementary conditions | 179286 | |
| Odd auxiliary primes through 601 | 979 | 3888 |
| Primes assigned to the four gcds | 36 | 132 |
| Additional character test at 617 for 4884673 | 35 | 130 |
| First rational half | 0 | 0 |

For nine or more distinct prime factors the search permutes
them to finish restrictive character tests early. It applies the
same permutation to the masks and still tries all five choices
for each factor, subject to the same necessary conditions.
For 4884673 the two surviving assignments both fail the
[ordinary auxiliary test](outer-classes.md) at 617, including
the branch where 617 divides $e$.

For the other parameters write
$$
 \alpha=x+\mathrm i y,\qquad A+\mathrm i B=\alpha^8,\qquad
 n=(x^2+y^2)^4,\qquad K=A^2-B^2 .
$$
Let $L$ be the positive product of the four outer gcds, and $g_j$
their signed squarefree representatives. The certificate checks
that $|K|/|\prod g_j|$ is an integer square in every one of the
132 assignments. The quotient is 1 in 128 cases and $257^2$
in the four assignments at 7739009. Because $L/|\prod g_j|$
is a square, $|K|/L$ is a square as well.

Use the [mixed-class identity](mixed-class.md) on
$$
 E:\quad Y^2=X((X-h)^2+c^2),\qquad h=3n^2,\quad c=4K,
 \quad M=h^2+c^2,\quad \rho=h+\mathrm i c.
$$
It gives $R+P_B=2Q$ for a rational point $Q$. The sign of $R$
is fixed by the [oriented mixed projection](halving-7529.md#1-an-oriented-point)
with the real and imaginary letters interchanged to match $A,B$
here. That derivation works for all four rows. We choose the mark
with $Y(P_B)=2KX(P_B)/A$.

## 2. A finite list for the half

Apply the [Gaussian descent](block-1217.md#3-gaussian-square-classes)
to $Q$. We need an upper bound on the possible classes of
$\delta(Q)=X(Q)-\rho$ modulo Gaussian squares. The values at
infinity and at $(0,0)$ are $1,-\rho$ respectively.

For each parameter factor $|A+B|,|A-B|$ and the four positive
integers $3n\pm2A\pm2B$. The product of the latter four is
$M$ by $A^2+B^2=n^2$. Positivity follows from
$2(|A|+|B|)\le2\sqrt2 n$. GP proves primality of the bases.
The Python calculation checks the products, $\gcd(h,c)=1$,
and the Gaussian prime factors of $\rho$ by their norms and
their images at $\mathrm i=h/c$.

Use the generators and [local tests for a half](signed-blocks.md#2-obtaining-a-half).
Keep only odd norms, as in the
[main-curve descent](halving-7529.md#2-a-chain-of-rational-halves),
since $M$ is odd. At a repeated prime $q$ of $K$ keep the
generator $q$ and omit its local test. Indeed, even if $q$ splits,
the two orders of $X(Q)-\rho$ above $q$ have the same parity.
For $X(Q)\equiv h\bmod q$, their sum is even by the cubic since
$X(Q)$ is a unit. Otherwise both orders are zero or both are
the order of a pole. Thus the rational generator suffices also
in this case. We never need the two orders to have minimum one
at a repeated prime.

## 3. Testing the half simultaneously

Use the split primes in the [witness table](ten_million.py),
all at most 881. The table only selects which necessary tests
to run. For each assignment and each selected $q$ we check good
reduction and $q\nmid n$. If the assigned signature occurs on
the [center branch](outer-classes.md), skip this prime. Otherwise
$q\nmid e$ and we use the off-center enumeration.

The [local calculation](halving_7529.py) enumerates possible
reductions of $R$ with the specified vertex, row and four line
characters. It adds the mark, and records the pairs of quadratic
characters at the two primes above $q$ for all possible halves
of the resulting points. It is enough to match doubled abscissas
since negation preserves these characters. The calculation
includes infinity and the exceptional abscissas $h\pm ic$ with
$i^2=-1\bmod q$, using the derivative at a vanishing factor
as in the [local descent](block-1217.md).

The same Gaussian class of $Q$ must pass every retained prime.
Intersecting these restrictions leaves no candidate for any of
the 130 assignments. This uses just one rational half and no
rank computation.

## Reproduction

Run from the repository root with Python 3 and PARI/GP on the path.

~~~sh
python3 -B research/hadamard/ten_million.py --jobs 8
~~~

The default is one worker. The script recomputes every parameter,
factorization and assignment. Each GP process uses one thread.
The [smaller million certificate](million.md) has different
checks for its final three cases and can be run separately.
