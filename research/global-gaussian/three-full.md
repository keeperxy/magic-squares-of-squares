# Three full directions split by parity, one balanced row

**AI-generated working argument, 2026-12-27.** The proofs use
finite exact arithmetic and have not been independently reviewed.
There is no height cutoff. As in [the two-direction argument](two-full.md),
suppose the Gaussian rank is four and all center primes are full
or balanced. Here take just one balanced prime, of arbitrary
multiplicity, and exactly three projective full directions. Each
full direction may contain any number of primes.

**Theorem.** If the balanced prime omits a corner, the three full
directions all have the same parity. For an omitted edge the
calculation below reduces the split case to four patterns. The
[half-angle proof](../split-edge/) excludes all four.

The [separate effective bounds](../four-prime-endpoints/effective.md)
concern sizes and enumeration of possible blocks. Here the sections
exclude specified patterns at every size.

## 1. Reduction

Use column switches to normalize a full row, and choose the
lexicographically least representative when any of the three full
rows can be used, exactly as in the two-direction argument. Consider
only full directions of both parities. The [driver](three_full.py)
has 20 canonical matrices before the
[product inequalities](one-full.md#2-products-of-strict-inequalities).
Eight of the matrices disappear. For each of the twelve others
all eight physical switches remain.

Two of these twelve, `----/---0/--+-/-+-+` and
`----/---0/-+--/-++-`, have an incident midpoint. Completing this
midpoint both ways adds only the direction `---+` to the three
full directions. This gives two directions of each parity,
contrary to [Long's matching theorem][matching]. Five of the
other matrices omit a corner and five omit an edge.

## 2. Dyadic restrictions

Use the canonical row signs $r_{ij}$ and switches
$s=(1,s_b,s_c,s_d)$ in slot order $a,b,c=a+b,d=a-b$. Write
$a=8U$, $b=8V$. For a corner omission in the five matrices below
the omitted slot is $b$. Then $V$ is even. When $U$ is odd, the
three physical signs at that midpoint are equal.

For a direct proof, apply [the additive congruence](mixed.md#additional-dyadic-information)
modulo two. All full rows contribute the same bit in each slot
and the exceptional row contributes only in slots $a,c,d$.
Thus $U+V\equiv U\pmod2$. Odd $U$ then means the exceptional
prime $p$ is $5\bmod8$ with odd exponent. Compare $a$ with $c$
or $d$ at $p$. All differences of the exponents on the full rows
are even. But differing physical signs would require a square
to reduce to $\pm\mathrm i$ modulo $p$, impossible. This is
also the special case with no edge block in the proof cited above.

For an edge omission $U,V$ are both even by the
[corner lift calculation](two-edges.md#1-the-lift-and-a-congruence).
In `----/---+/--+0/-+--` columns $a,c$ agree at all three full
rows and are opposite at the exceptional row. By the
[fourth-power calculation](hard-edges.md#1-a-congruence-when-the-same-slot-is-omitted)
at the omitted edge, $\beta_p=\pi_p/\bar\pi_p$ is $1\bmod16$.
Consequently $z_a/z_c^{s_c}$, equal to a power of $\beta_p^2$,
is $1\bmod32$. Squaring and taking imaginary parts gives
$$
                 s_c(U+V)\equiv U\pmod8 . \tag{1}
$$

## 3. Multiplicities on both axes

Use the [signed-root sections](two-full.md#computing-the-functions)
and the [dyadic residue classes](mixed.md#smaller-residue-classes).
One extension useful in this calculation is higher-order division
on both axes. It is the ordinary-root part of the
[diagonal multiplicity test](two-edges.md#4-dyadic-certificate-and-repeated-diagonals).
On $b=0$ set $a=t$, $b=4(1-t^2)(1-4t^2)u$. Expand the roots
around $u=0$ to order four, reducing equal pairs of radicals.
Include a factor $b^j$ for the consecutive orders $0,\ldots,j-1$
which vanish identically, with $j\le5$. For the other axis exchange
$a,b$ and simultaneously exchange the two roots in slot $d$.
The product of all verified powers divides the series over the
2-adic integers by [monic division](two-full.md#an-extra-local-uniqueness-check).
When a chart is translated off the origin along $b=0$ the same
multiplicity in $b$ still applies, using the exact constant of the
section along the axis. Division is only used when the normalized
integer must vanish. For example, on `----/---+/-0+-/-+++`
some sections in a singular branch admit simultaneous division
by $a^4 b^4$.

## 4. Completed calculations

All five corner matrices are excluded. The degree is 16. The
basis sizes are after imposing both full and exceptional conditions.
Use every row. Here $r$ specifies the subdivision into residue
classes modulo $2^r$ of $U,V$. For $r=1$ the restrictions of §2
leave 40 classes from the eight switches and four markings.
The last column counts depth within the class.

| Matrix | Basis | Shift | Depth limit | $r$ | Empty | Isolated | Maximum depth |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| `----/---+/--+-/-0++` | 23 | 16 | 36 | 0 | 2 | 30 | 16 |
| `----/---+/-0+-/-+--` | 27 | 16 | 36 | 0 | 10 | 22 | 25 |
| `----/---+/-0+-/-+-+` | 27 | 32 | 28 | 1 | 18 | 22 | 19 |
| `----/---+/-0+-/-+++` | 23 | 32 | 28 | 1 | 17 | 23 | 19 |
| `----/--++/-0-+/-+--` | 27 | 16 | 36 | 0 | 17 | 15 | 11 |

For the edge matrix in (1), degree 18 gives five sections. In
lexicographic order of the eight switches, with $-1$ before $+1$,
use both markings of the first three switches with $r=3$,
shift 28 and depth limit 30. There are four classes per marking by
(1). The calculation gives 18 empty classes and six isolated
origins, maximum depth 13. For the other five switches take $r=1$,
shift 16 and depth limit 24. There are seven empty classes and three
isolated origins, maximum depth 23. Thus this edge matrix is excluded
as well. Counts refer to the specific certificates, with some
higher multiplicity checks added only on unresolved branches.
The driver allows these checks throughout.

The four remaining matrices omit edges. They are listed in
[the degree obstruction](low-degree.md). This calculation does
not exclude them.

Use the [same arithmetic environment](two-edges.md#5-completed-exclusions)
and run `python3 three_full.py`.

[matching]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/balanced-directions.md
