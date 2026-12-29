# A hundred-million bound for two nonsquare axes

**2026-12-29. Proposed computer-assisted proof, AI-generated and unrefereed.**

In a primitive magic square of nine distinct positive squares, assume
all center primes are full and the four directions of one parity occur
with no others. If both products of opposite outer root gcds are
nonsquares, **every whole block exceeds $10^8$**. A block can contain
several primes, of arbitrary multiplicities. There is no upper bound
on the other blocks.

If the center root $e$ has exactly four prime divisors, all full with
one parity, the [endpoint theorem](../endpoints/) forces all four
directions. The [axial integer obstruction](https://github.com/uwe-schwarz/magic-squares-of-squares/blob/248c6841c40b3d9beb5884a60bae8d9cbd101562/research/axial-integers/README.md#1-statement)
forces both axis products to be nonsquares. Thus
$$
       p^k\parallel e\quad\Longrightarrow\quad p^k>10^8,
       \qquad e>10^{32}.
$$
For squarefree $e$ this applies to every prime divisor itself.
For higher powers it leaves open smaller base primes. The general
four-prime problem remains open.

## 1. Enumeration

The [certificate](hundred_million.py) extends the
[ten-million argument](ten-million.md) with exactly the same
necessary conditions. For each primitive parameter
$\alpha=x+\mathrm i y$ of a whole block of norm below $10^8$,
the [first stage](million.md#1-the-input-list) checks the elementary
restrictions and enumerates assignments of the prime divisors of
$K=\Re\alpha^{16}$ to the four signed squarefree line classes
or to none of them. The choice of row is part of the assignment.
The bound cannot be attained since the norms are odd.

| Stage | Parameters | Assignments |
|---|---:|---:|
| Elementary conditions | 1793702 | |
| Auxiliary primes through 601 | 10119 | 40374 |
| Primes assigned to the four line classes | 323 | 1214 |
| Further outer characters | 315 | 1186 |
| First rational half | 0 | 0 |

For all 1214 assignments the quotient $|K|/|g_1g_2g_3g_4|$
is a square. The $g_i$ are the signed squarefree representatives,
so $|K|/L$ is a square for the actual product $L$ of the gcds.
In particular the [mixed-class calculation](mixed-class.md) gives
a rational half of $R+P_B$ on the two-mark curve. This test remains
valid when some factors of $K$ repeat.

Eight parameters already fail the [outer character test](outer-classes.md)
at the following additional primes, including the branch where
the prime divides the center.

| Prime | Block norms | Assignments removed |
|---|---|---:|
| 613 | 72828737, 99034097 | 6 |
| 617 | 4884673 | 2 |
| 641 | 33047753, 92192609 | 8 |
| 661 | 42485609 | 4 |
| 673 | 43793209, 47006257 | 8 |

## 2. A simultaneous test on the half

For each remaining assignment, take the
[Gaussian square classes](ten-million.md#2-a-finite-list-for-the-half)
of a possible half. The initial lists after the descent tests have
these sizes.

| Classes per assignment | Assignments |
|---:|---:|
| 8 | 210 |
| 16 | 498 |
| 32 | 356 |
| 64 | 98 |
| 128 | 22 |
| 256 | 2 |

This gives 30640 assignment–class pairs. Every pair fails at least
one of the [local tests](ten-million.md#3-testing-the-half-simultaneously)
at a split prime at most 1381. A prime is skipped whenever the
corresponding row, vertex and characters admit the center branch.

For the first 36 norms use the [previous table](ten_million.py).
Each row of the [additional table](hundred-witnesses.txt) gives
the norm, the further outer test prime or zero, then a list of
primes to try for the half. The table only selects tests. The
script recomputes all candidates from the disk, matches the
surviving norms against the table and requires every assignment
to be eliminated.

## Reproduction

Use Python 3 and PARI/GP from the repository root.

~~~sh
python3 -B research/hadamard/hundred_million.py --jobs 8
~~~

The default is one worker. Each GP process uses one thread.
The [million](million.md) and [ten-million](ten-million.md) checks
remain available as shorter runs.
