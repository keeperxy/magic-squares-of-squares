# An all-height exclusion of the 134 weighted classes

**2026-12-27.** The [proof](proof.md) and [finite calculation](verify.py)
exclude the normalized Gaussian row widths \((2,1,1)\). This also works
for three disjoint groups of split primes, with the primes in a group
sharing the same normalized row up to inversion. Together with the
[balanced/extreme theorem](../prime-support/three-block-squarefree.md),
it rules out a primitive center root \(e=p^2qr\). The general existence
question is open. This is AI-generated work and has not been peer reviewed.

The earlier [monomial filter](../prime-support/three-block-p2qr.md)
left 16 of 134 unsigned classes. [Christopher D. Long][long] proposed an
exclusion for all 16. His idea of removing Laurent poles one prime at a
time is the starting point here. We generate our own polynomials for
the entire classification and use the first terms of a local expansion
at 2 to certify nonzero values. The proof needs neither the old filters
nor an upper bound on the primes.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md

## Reproduction

From the repository root, using Python 3.11 or newer, run

```sh
python3 research/laurent-certificates/verify.py
```

The verifier uses the standard library. It regenerates the 134 matrices
from [the row rules](patterns.py) and checks eight sign choices per
matrix. [Integer elimination](integrality.py) proves integrality, and
[local calculations](dyadic.py) give the contradiction. A proof for a
specific sign choice never relies on a search for primes.

The [data](data/2-1-1.jsonl) have one JSON array per line. Each contains
the matrix and its eight proofs in the sign order `++++`, `+++-`,
`++-+`, `++--`, `+-++`, `+-+-`, `+--+`, `+---`. An empty array requires
one of the direct checks in Section 4. In a nonempty array the first
entry bounds the absolute values of the three coordinates of a
translating monomial. The second selects real part minus one (`1`) or
imaginary part (`-1`). All further entries `[x,y,z,c]` give the exponent
vector and integer coefficient of a term in (3).

To reconstruct the data, [discover.py](discover.py) first computes the
three quotient spaces of the projected translates over the rationals.
A linear dependency between monomials in the sum of those spaces gives
a candidate. Clearing denominators and checking each candidate over
\(\mathbb Z[1/2]\) are separate steps. The search uses `gmpy2` when
available and otherwise uses `fractions.Fraction`.

```sh
cd research/laurent-certificates
python3 discover.py | cmp - data/2-1-1.jsonl
```

## A certificate by hand

Use the all-positive signs on [line 72](data/2-1-1.jsonl#L72). This is
one of the 16 old filter survivors after row and column switches.
In terms of the three phases \(X,Y,Z\) the four monomials are

\[
 A=X^2YZ,\quad B=X^2/(YZ),\quad C=X^2Y/Z,\quad D=X.
\]

Write \([U]=U-U^{-1}\), \(f=[A]+[B]-[C]\),
\(g=[A]-[B]-[D]\). Both vanish. Take

\[
 P=2\Re(YZ)-\Re(Y/Z)-1 .
\]

There is no \(X\) denominator. The positive powers of \(Y\) in \(2P\)
are \(2YZ-Y/Z\), exactly those in \(X^{-2}(f+g)\). The positive powers
of \(Z\) are \(2YZ-Z/Y\), exactly those in \(X^2(g-f)\). Subtracting
the two relations separately proves integrality as in Section 3.
Since \(|P|<4\) and \(P\equiv0\bmod32\), this gives \(P=0\).

The two linear rows in Section 5 are \((2,-1,1)\) and \((-1,2,2)\).
Their cross product \(D_0=(-4,-5,3)\) is primitive with an odd component.
For the quadratic coefficient we obtain

\[
 Q=2(-5+3)^2-(-5-3)^2=-56,\qquad v_2(Q)=3 .
\]

Here \(k=0\), so the coefficient \(B\) of (7) has valuation at least
\(-2\) directly from its denominators. Thus the leading term determines
\(v_2(P)=2m+2<\infty\), contradicting \(P=0\).
The remaining signed systems use the same local tests or the direct
cancellations in Section 4.
