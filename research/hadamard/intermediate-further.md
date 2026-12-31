# Further intervals on the second axis

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the hypotheses and notation of
[the second intermediate axis](intermediate-other.md).

**Theorem.** The product $L_b$ is nonsquare for
$4k/5\le m<7k/8$, equivalently $9B\le C<15B$
with $B=k-m$ and $C=k+m$.

Suppose $L_b$ square. By the
[negative-sign argument](intermediate-middle.md), at the pole
of $Z_a$ over $p$ we have $h_\eta\sim Z_a$.

Use the same [thirteen entries](intermediate-plus.md) and
the same checks for the [new coefficients](intermediate_further.json).
The [verifier](intermediate_further.py) gives integrality
at the full blocks, nonvanishing modulo nine and the following
order checks $(C,B,g)$, with the strict bound $W<73^{2s}$.

| Polynomial | Degree | Checks | $s$ |
|---|---:|---|---:|
| $P_{10}$ | 19 | $(9,1,7),(10,1,7),(11,1,0)$ | 7 |
| $P_{12}$ | 20 | $(11,1,7),(12,1,7),(13,1,0)$ | 7 |
| $P_{14}$ | 21 | $(13,1,8),(14,1,8),(15,1,0)$ | 8 |

For a row $P_a$ use the interval $(a-1)B\le C<(a+1)B$.

* On $(a-1)B\le C\le aB$, interpolation gives order at least
  $sB$. If $B\ge 2$ use $p\ge73$. For $B=1$ the
  [odd-gap bound](oddgap.md) gives $p\ge108649>73^2$.
* On $aB<C<(a+1)B$, interpolation gives order at least
  $s((a+1)B-C)\ge2s$ since $a$ is even and $B,C$ have
  the same parity.

In either case we have a nonzero integer of absolute value
at most $W$ divisible by a power of $p$ at least $73^{2s}$,
a contradiction.

## Consequence for both axes

Combining the intervals gives the following precise conclusion.

| Range | Result |
|---|---|
| $-k<m\le k/2$, $m\ne0$ | [Lower interval](intermediate-other.md) and [two exceptions](intermediate-half.md) |
| $k/2<m<4k/5$ | [Thirteen entries](intermediate-plus.md) |
| $4k/5\le m<7k/8$ | This note |
| $7k/8\le m<k$ | [Upper interval](intermediate-higher.md) |

Thus the second-axis product $L_b$ is nonsquare throughout
$0<|m|<k$. For exactly four distinct center primes in this pattern,
each full block is a prime power. Interchanging $a,b$ and negating
$d$ exchanges the products and turns equal edge signs into opposite
ones, preserving $m$. Applying the
[opposite-sign result](steep-edge.md) in that orientation shows
that both outer products must be nonsquares. The case where both
are nonsquares is not excluded by this argument.

## Reproduction

Run from the repository root with python-flint 0.9.0 and assertions
enabled.

~~~sh
python3 -B research/hadamard/intermediate_further.py
~~~

Each line gives the label, degree, number of coefficients,
counts of the sixteen residues modulo nine by divisibility
by three (units first), and $\lfloor W\rfloor+1$.

~~~
P10 19 5410 [12, 4] 953979558321790758647
P12 20 6014 [11, 5] 18093153376957804125691
P14 21 6650 [11, 5] 49112152122273877472181898
~~~
