# More than two narrow directions in rank three

This is a consequence of the [one-wide-row theorem](README.md) with
additional inputs identified below. Divide each Gaussian row by
its gcd and identify rows equal up to sign. A direction is **wide**
if its maximum absolute coordinate is greater than one.

**Corollary.** In rank three at least two distinct directions must
be wide. Their underlying prime sets may have arbitrary multiplicities.
In particular no list $(k,1,\ldots,1)$ with $k>1$ is possible in
rank three, however many width-one groups are present.

If there is no wide direction, apply the
[endpoint theorem](../endpoints/README.md). Suppose there is just one,
of width $k$ with exceptional index of magnitude $m$ in slot $o$,
$0<m<k$, $\gcd(k,m)=1$. All other directions belong to the set
$\mathcal S$ of 24 sign rows with at most one zero, modulo negation.
At least two directions from $\mathcal S$ are needed for rank three.
With precisely two, the main theorem applies. Assume at least three.

## 1. The narrow rows span a plane

The starting census of 2,024 triples is also used in
[Long's endpoint classification, Section 1][census]. Here we need
the dependent triples as well as the independent ones.

The only planes spanned by members of $\mathcal S$ that contain
three or more of them consist, within $\mathcal S$, of three rows
equal up to sign on three fixed nonzero entries. When all four maximal
minors of a triple vanish, use its first two vectors as a basis and list
every member of $\mathcal S$ in that plane by the same minors test.
There are 16 planes. Each has the asserted property, as verified by
[more_rows.py](more_rows.py).

Partition the center primes into the wide group and all remaining
primes. In each group three fixed columns are extreme and aligned
up to a row sign. The wide group has a genuine exception. This is
exactly the hypothesis of Christopher D. Long's
[two-group obstruction, Section 1][two], which gives a contradiction.
That argument uses only the common triple in each group and permits
the other entries to vary.

## 2. The narrow rows span three dimensions

The primitive kernel vector is determined by any three independent
narrow rows. Divide the four signed maximal minors by their gcd.
Their sorted absolute values are among

$$
 0001,\ 0011,\ 0111,\ 0112,\ 1111,\ 1112,\ 1122,\ 1123,\ 1223,\ 1234.
$$

These lists and the possible extra rows below are checked by
[more_rows.py](more_rows.py). The enumeration is related to the
[endpoint classification](../endpoints/README.md#2-why-eight-types-suffice).
Here the wide row is still to be imposed. The first two lists force
a zero column or repeated absolute offsets.

If the coefficient at the wide exception is zero, the only other
possibilities are $0111,0112$. Make the wide row nonnegative by
column signs. Then the three ordinary coefficients sum to zero.
This excludes $0111$. For $0112$ the ordinary unsigned phases satisfy
$W_i W_j=W_l^2$. At any pole above $p^d\parallel P$ this implies
$D_iD_j\equiv\pm D_l^2\bmod p^{4kd}$ for the unnormalized offsets
as in the [dependent-pair argument](two-zeros.md#1-the-dependent-pair).

For an edge exception the three ordinary multipliers have magnitudes
$1,1,2$ and already the congruence modulo $p\ge17$ is impossible.
For a corner exception arrange the exceptional offset at $a$ and
negate one ordinary form to get $b-a,b,b+a$. These are all congruent
to the unit $b$ modulo $p$, so the sign in the congruence after
these choices is positive. If the middle term is squared, the
difference is $-a^2$ of valuation $4nd<4kd$ where $n=k-m$.
If an end term is squared, the difference is $\pm3ab-a^2$, of
valuation $2nd$ since $p\ge5$. Both contradict the congruence.

Finally let the absolute coefficient $h_o$ be nonzero. The wide row
gives $k\mid m h_o$ and hence $k\mid h_o$. The table lists every
possibility by allowing every choice of $o$, every divisor
$k\ge2$ of $h_o$, every coprime $m$ in the required range, and all
row signs. For each nonnegative representative $h$ count the members
of $\mathcal S$ orthogonal to $h$. Column negations and permutations
preserve this count.

| Absolute coefficients | $(k,m)$ | Available narrow directions |
| --- | --- | ---: |
| 1112 | $(2,1)$ | 3 |
| 1123 | $(2,1),(3,2)$ | 3 |
| 1223 | $(3,1)$ | 3 |
| 1234 | $(2,1),(3,1)$ | 3 |

The [rank-three certificates](../rank-three/proof.md) in this
repository exclude $(2,1,1,1)$ and $(3,1,1,1)$. For these two lists
they apply to arbitrary groups. As specified in the
[coverage statement](../rank-three/README.md#proof-by-width-list),
the local-root steps requiring a single underlying prime are absent
for these lists. In detail the
[48 records at width two](../rank-three/data/2-1-1-1.jsonl) use
10 direct and 38 projection arguments. The
[84 records at width three](../rank-three/data/3-1-1-1.jsonl) use
22 direct, 40 projection and 22 triangle arguments. This completes
the corollary.

## 3. Paired weights

Suppose the valuation matrix has a relation with absolute weights
$M,M,N,N$, $0<M<N$, $\gcd(M,N)=1$. This assumption alone implies
rank at most three. Then **each of the two weight-$N$ columns must
contain a genuinely intermediate entry**. More precisely, writing
$g=\gcd(N,2)$, the only possible lists of normalized widths are

$$
 (k,k,1),\quad (k,k,1,1),\qquad
 k=N/g,\quad m=|N-2M|/g,\quad 0<m<k .
$$

This extends the condition on both weight-four columns in Long's
[paired-weight note][pairs] to all ratios and both placements. It
excludes every configuration covered by the single-column hypothesis
of his [paired interval][interval] and [Wronskian][wronskian] bounds.

To prove this, make the coefficients positive by column switches.
Temporarily divide each row by its largest absolute entry. A full
row must cancel separately in each pair of columns, giving just two
possible directions. A single exceptional coordinate cannot be at
weight $M$, since the other three terms already have absolute sum
after signs at least $M$. With an exception at weight $N$, the two
light signs must be equal and the ordinary heavy sign opposite.
Consequently the only possible nonfull rows, up to negation, are

$$
 (1,1,1-2M/N,-1),\qquad (1,1,-1,1-2M/N).
$$

If $N=2M$, all rows are endpoints, contradicting the endpoint theorem.
Otherwise each of these rows, when present, gives the stated $k,m$.
At least one must occur since the light columns would otherwise be
negatives of each other. At least one full row must occur since the
light columns would otherwise be equal. With only one nonfull
direction, either the two-group obstruction applies or the
one-wide-row theorem does. Thus both nonfull directions occur.
They are independent and any full row is outside their span by its
light signs. This also establishes rank exactly three.

For instance if $N$ is odd, at least two distinct primes dividing
the center root must have multiplicities divisible by $N$. With
$N$ even the corresponding divisor is $N/2$. In particular, $k=2$
would give only $N=4$ and $M=1$ or $3$,
already excluded for both placements by the repository's
[paired-character proof](../paired-characters/README.md).
The two remaining width lists are open here in general.

## Reproduction

The new linear algebra calculation runs from the repository root with

~~~sh
python3 -B research/one-wide-row/more_rows.py
~~~

[two]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-one-direction.md#1-two-groups-with-aligned-triples
[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
[interval]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-intervals.md
[wronskian]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-wronskian.md
[census]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-primes.md#1-what-an-endpoint-row-means
