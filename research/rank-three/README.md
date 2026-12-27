# Rank three requires at least nine prime factors with multiplicity

**Proposed computer-assisted theorem, 2026-12-27.** The arguments in
this directory are AI-generated and have not been peer reviewed.
The general existence problem for a $3\times3$ magic square of nine
distinct positive squares remains open.

## Statement

Let $e^2$ be the center after dividing the nine integer roots by their
common gcd. At each prime $p\mid e$ form the row $n_p$ of four signed
Gaussian indices. Write
$$
 g_p=\gcd_j |n_{pj}|,\qquad d_p=v_p(e)/g_p,\qquad
 L(e)=\sum_{p\mid e}d_p .
$$
Each $d_p$ is a positive integer because at least three indices have
absolute value $v_p(e)$. The **rank** is the rational rank of the
matrix of indices. It is unchanged by dividing the rows by $g_p$.

**Theorem.** In rank three, $L(e)\ge9$. Consequently
$\Omega(e)=\sum_{p\mid e}v_p(e)\ge9$ in rank three. The bound is
independent of the sizes of the primes.

Together with the [lower rank exclusion](../prime-support/edge-norm.md)
this has two immediate consequences.

* If $L(e)\le8$, the four columns must be independent. In particular
  $e$ needs at least four distinct prime divisors.
* No primitive center root supported on at most three primes can have
  $\Omega(e)\le8$. For distinct primes this includes $p^6qr$,
  $p^5q^2r$, $p^4q^3r$, $p^4q^2r^2$ and $p^3q^3r^2$, even if a row has a
  nontrivial gcd.

For example, $e=p^6q^5r^7$ is covered when the $p$-row has an exceptional
index of magnitude two or four and the other rows have only zeros or
extremes. The widths are then $(3,1,1)$ although $\Omega(e)=18$.
A four-prime squarefree center of rank four is outside this argument.

### Relation to existing work

[Christopher D. Long][six] proposed the bound $L(e)\ge6$ and listed
five configurations still to exclude at equality. All five are covered
below. His [integral Laurent expressions][laurent] and
[elimination of a full phase][projected] are starting points for the
finite methods here. Our calculation uses its own witnesses and combines
several different arguments. For [Long's endpoint theorem][endpoints]
we give a [proof in this repository](../endpoints/) including a
[correction to the doubled-corner argument](../endpoints/README.md#6-the-two-pairs).
The external research notes are also unrefereed. This result is
independent of the
[finiteness preprint](https://hexagonmath.org/pdf/2612.08411v1).

## Proof by width list

The [normalization](../laurent-certificates/proof.md#1-from-offsets-to-phases)
associates to each prime a row with at most one nonextreme entry.
If all $d_p=1$, every original entry is zero or an extreme, and
[the endpoint argument](../endpoints/) rules out rank three. Otherwise group
the primes by identical primitive rows up to a global row sign. The sum
of the group widths is at most $L(e)$ and at least one width exceeds
one. There must be at least three groups in rank three.

Assume $L(e)\le8$. These are all partitions of the resulting sum into
at least three positive parts with a part above one.

| Number of distinct rows up to sign | Widths | Exclusion |
|---|---|---|
| 3 | $(2,1,1)$ | [All 134 matrices](../laurent-certificates/) |
| 3 | $(3,1,1),(2,2,1),(4,1,1)$ | [Additional certificates](proof.md) |
| 3 | $(3,2,1),(2,2,2)$ | [Two width-six lists](../width-six/) |
| 3 | $(5,1,1),(4,2,1),(3,3,1),(3,2,2)$ | [Additional certificates](proof.md) |
| 3 | $(6,1,1),(5,2,1),(4,3,1),(4,2,2),(3,3,2)$ | [Additional certificates](proof.md) |
| 4 | $(2,1,1,1),(3,1,1,1)$ | [Additional certificates](proof.md) |
| 4 | $(2,2,1,1),(3,2,1,1),(2,2,2,1)$ | [Certificates and multiplicative relations](proof.md#6-multiplicative-relations-used-in-the-census) |
| 4 | $(4,2,1,1),(3,2,2,1)$ | [Additional certificates](proof.md) |
| 4 | $(3,3,1,1),(2,2,2,2)$ | [Certificates and multiplicative relations](proof.md#6-multiplicative-relations-used-in-the-census) |
| 4 | $(4,1,1,1),(5,1,1,1)$ | [Height and local inequalities](proof.md#1-census-and-bases) |
| 5 | $(2,1,1,1,1),(3,1,1,1,1),(4,1,1,1,1)$ | [Height and local inequalities](proof.md#1-census-and-bases) |
| 5 | $(3,2,1,1,1)$ | [Additional certificates](proof.md) |
| 5 | $(2,2,1,1,1),(2,2,2,1,1)$ | [Certificates and multiplicative relations](proof.md#6-multiplicative-relations-used-in-the-census) |
| 6 | $(2,1,1,1,1,1),(3,1,1,1,1,1),(2,2,1,1,1,1)$ | [Height and local inequalities](proof.md#1-census-and-bases) |
| 7 | $(2,1,1,1,1,1,1)$ | [No rank-three matrices](proof.md#1-census-and-bases) |

Most arguments allow arbitrary nonempty groups of primes. In 190
signed systems, the verifier uses [local square roots](proof.md#4-local-square-roots)
and checks 1,238 choices, counting all alternatives. Each choice
of signs must apply throughout the relevant group. The verifier
accounts for every possible set of groups containing more than one
prime under the budget $L(e)\le8$. For example, in $(2,2,1,1)$
one more prime of width two or two of width one still fit. For total
width eight all groups are singletons. The multiplicities of the
primes are unrestricted subject to the normalized widths. Consequently
these certificates alone do not give the same bound for the sum over
distinct groups.

This exhausts the possibilities and gives the proposed bound.

## How to verify

The new [proof](proof.md) specifies how to check the witnesses. The
[rank-three verifier](verify.py) reconstructs the matrices and the
preliminary exclusions, then reads 19,856 signed certificates. The
749 systems addressed by the separate multiplicative arguments are
identified by their actual primitive kernel vectors. The program
reports these as named inputs. Their mathematical proofs must be read
separately.

| Group widths | Matrices | Signed systems after inequalities | In the data | Separate inputs |
|---|---:|---:|---:|---:|
| $(3,1,1)$ | 268 | 595 | 595 | 0 |
| $(2,2,1)$ | 242 | 482 | 482 | 0 |
| $(4,1,1)$ | 268 | 613 | 613 | 0 |
| $(2,1,1,1)$ | 36 | 48 | 48 | 0 |
| $(3,1,1,1)$ | 78 | 84 | 84 | 0 |
| $(2,2,1,1)$ | 110 | 360 | 127 | 233 |
| $(2,1,1,1,1)$ | 18 | 0 | 0 | 0 |
| $(5,1,1)$ | 536 | 939 | 939 | 0 |
| $(4,2,1)$ | 900 | 1,603 | 1,603 | 0 |
| $(3,3,1)$ | 934 | 1,665 | 1,665 | 0 |
| $(3,2,2)$ | 720 | 1,260 | 1,260 | 0 |
| $(4,1,1,1)$ | 60 | 0 | 0 | 0 |
| $(3,2,1,1)$ | 262 | 332 | 332 | 0 |
| $(2,2,2,1)$ | 64 | 120 | 32 | 88 |
| $(3,1,1,1,1)$ | 36 | 0 | 0 | 0 |
| $(2,2,1,1,1)$ | 40 | 44 | 32 | 12 |
| $(2,1,1,1,1,1)$ | 4 | 0 | 0 | 0 |
| $(6,1,1)$ | 268 | 456 | 456 | 0 |
| $(5,2,1)$ | 1,800 | 3,132 | 3,132 | 0 |
| $(4,3,1)$ | 1,800 | 3,103 | 3,103 | 0 |
| $(4,2,2)$ | 720 | 1,230 | 1,230 | 0 |
| $(3,3,2)$ | 1,428 | 2,694 | 2,694 | 0 |
| $(5,1,1,1)$ | 120 | 0 | 0 | 0 |
| $(4,2,1,1)$ | 214 | 234 | 234 | 0 |
| $(3,3,1,1)$ | 328 | 846 | 590 | 256 |
| $(3,2,2,1)$ | 270 | 337 | 337 | 0 |
| $(2,2,2,2)$ | 46 | 228 | 164 | 64 |
| $(4,1,1,1,1)$ | 36 | 0 | 0 | 0 |
| $(3,2,1,1,1)$ | 168 | 72 | 72 | 0 |
| $(2,2,2,1,1)$ | 52 | 128 | 32 | 96 |
| $(3,1,1,1,1,1)$ | 8 | 0 | 0 | 0 |
| $(2,2,1,1,1,1)$ | 12 | 0 | 0 | 0 |
| $(2,1,1,1,1,1,1)$ | 0 | 0 | 0 | 0 |
| **Total** | **11,846** | **20,605** | **19,856** | **749** |

From the repository root, the three Python calculations use Python
3.11 or newer and only the standard library. The other commands
use PARI/GP 2.19.0 or later. Version 2.19.1 passed all three
number field calculations. The first two Python scripts cover the three earlier lists
of widths. The third script checks the thirty-three lists in the table.

```sh
python3 -B research/laurent-certificates/verify.py
python3 -B research/width-six/verify.py
python3 -B research/rank-three/verify.py
gp -q -f -s 128M research/paired-characters/verify.gp
UNEQUAL_FAMILY=rank gp -q -f -s 64M research/unequal-character/verify.gp
gp -q -f -s 256M research/paired-six/verify.gp
```

A single new list can be checked with, for example,
`python3 -B research/rank-three/verify.py --widths 2 2 1 1`.
None of these commands enumerates prime sizes or potential centers.
A successful run checks the finite calculations. The deductions from
them, including the endpoint theorem, are mathematical inputs.

[six]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-five-factors.md
[laurent]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md
[projected]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/projected-phases.md
[endpoints]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rational-points.md
