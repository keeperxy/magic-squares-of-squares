# A side and a diagonal at a two-prime corner

**Proposed computer-assisted proofs, AI-generated and unrefereed.**

Take either of the two largest coefficient corners of a primitive
magic grid of nine distinct positive squares. Suppose its root
is $x=p^kq^j$ with distinct primes. Assume that an incident side
has root gcd $A=p^g>1$ and the incident diagonal has root gcd
$B=q^h>1$. The exponents in these gcds may initially be as large
as the exponents in $x$.

The [one-twentieth theorem](mixed_double_change.md) gives
$$
                \min(g/k,h/j)<1/20 .
$$
The [individual side bound](mixed_extension.md) and
[individual diagonal bound](mixed_high_diagonal.md) also give
$$
                   g/k<1/12,\qquad h/j<1/12
$$
for every sign pattern. In particular, both powers are partial,
$k>12$, $j>12$ and either $k>20$ or $j>20$. The table
distinguishes the three
possible relative sign patterns defined in
[the initial reduction](mixed_twelfth.md#1-signs-and-traces).

| Pattern | Additional conclusion | Argument |
|---|---|---|
| Agreement on the pair primitive at $p$ | $g/k<1/20$ | [One agreement](mixed_single_change.md) |
| Agreement on the pair primitive at $q$ | $h/j<1/20$ | [One agreement](mixed_single_change.md) |
| Two changes | $g/k<1/12$ | [First side bound](mixed_side.md) and [extension](mixed_extension.md) |

The [one-twelfth bound](mixed_twelfth.md) supplies the initial
rectangles, both series expansions and the finite trace tests.
The [second set of rectangles](mixed_double_change.md) uses odd
powers of the two primitive ratios to choose the pole orders
independently. These arguments use the two additional midpoint
roots of the full grid.

## Reproduction

Run all eight checks from the repository root with standard Python
3.9 or later and assertions enabled. Each note gives the expected
output. All coefficient files are included.

~~~sh
python3 -B research/mixed-lines/mixed_changes.py
python3 -B research/mixed-lines/mixed_agreement.py
python3 -B research/mixed-lines/mixed_single_change.py
python3 -B research/mixed-lines/mixed_double_change.py
python3 -B research/mixed-lines/mixed_side.py
python3 -B research/mixed-lines/mixed_extension.py
python3 -B research/mixed-lines/mixed_diagonal.py
python3 -B research/mixed-lines/mixed_high_diagonal.py
~~~
