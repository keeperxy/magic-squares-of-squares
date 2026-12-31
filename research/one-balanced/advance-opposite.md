# A larger exponent at a balanced edge with opposite corner signs

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Use the [one-balanced indices](bounds.md#1-indexing-the-comparisons)
with the edge $d$ omitted, $m=3$, and opposite ordinary corner
signs $r_a r_b=-1$. Each full direction may have any number of
prime divisors. No hypothesis on either axis product is needed.

**Theorem.** With $P=p^k$ the balanced prime power,
$$
 e>\max\{2^{-81/5}P^{51/10},\ 2^{-343/18}P^{46/9},
           2^{-143/2}P^{26/5},\ 2^{-683/4}P^{21/4}\}.
$$
Each bound also holds for all other omitted edges in the
one-balanced setting. Indeed if $m=3$ and the ordinary corner
signs agree we already have $e>P^{21/4}/4$ from the
[product bounds](bounds.md). For $m=1$ the
[earlier edge calculation](advance-edge.md) gives
$e>2^{-16}P^8$. Both estimates imply all four bounds above.

For **odd** $k$ the [completed sieve](sieve.md#5-completed-calculation)
gives $P>10^9$. The first inequality then implies $e>10^{41}$
since $10^{49}>2^{162}$. For arbitrary $k$ the last inequality
matches the exponent for equal ordinary corner signs.

## The smaller matrix

Use case 'three' of [the fifth power proof](advance-edge.md),
including its variables $Y,D,w,t$ with $D^2=B$. Its two equations
give the following Laurent polynomials vanishing on a grid.
$$
\begin{aligned}
 E_1&=2(Y+Y^{-1})(1+t^2w)-4D^2-t^2wD^{-2},\\
 E_2&=2(Y-Y^{-1})(1-t^2w)-4D^2t/w-tw^2D^{-2}.
\end{aligned}
$$
The trace columns of that proof use
$$
 F_{njlh}=2^{\max(j,0)}(M+\bar M),\qquad M=Y^n D^j w^l t^h .
$$
Use its full exponent restriction $2|n|+|j|\le N$,
$|4l+2j|\le N$, $l+h\equiv0\bmod3$, depth $|h|\le H_0$
and lexicographically nonnegative representatives.

There are many relations among the columns even before any local
vanishing is imposed. To keep the matrix smaller, order them by
$(n,j,|h|,l)$, retaining the original order at ties. For each
index with $2|n|+|j|\le N-2$ and $h+2\le H_0$ try the traces of
$M E_1,M E_2$. Discard each attempted relation if any term lies
outside the index set up to simultaneous negation. For a term
with resulting exponent $j'$ on $D$, multiply its coefficient by
$2^{-\max(j',0)}$ before identifying a tuple with its negative.
This accounts for the scaling of the trace columns since
$\bar D=1/(2D)$ gives $F_{-n,-j,-l,-h}=F_{njlh}$.

Eliminate these sparse rows modulo 11 using the last nonzero
column as pivot. Omit the pivot columns from the jet calculation.
This is only a way to choose a subset. The proof needs neither a
rank computation over the rationals nor a proof that the omitted
columns are redundant.

## Verification

Run the [certificate](advance_opposite.py) beside the shared
scripts with assertions enabled and python-flint 0.9.0. The final
case uses more memory and can take several minutes.

~~~sh
python3 -B advance_opposite.py
python3 -B -c 'from advance_opposite import check_full; check_full(20, 26, 41, 324)'
python3 -B -c 'from advance_opposite import check; check(24, 42, 51, 4098)'
~~~

The two calls in the main program and the two further calculations
use these parameters, in order.

| Method | $N$ | $H_0$ | $L$ | $I$ | Columns before selection | Columns kept |
|---|---:|---:|---:|---:|---:|---:|
| full | 18 | 30 | 37 | 343 | 33,032 | 2,525 |
| three | 20 | 34 | 42 | 1430 | 50,957 | 3,202 |
| full | 20 | 26 | 41 | 324 | 39,142 | 2,607 |
| three | 24 | 42 | 51 | 4098 | 106,605 | 4,796 |

The method 'full' uses all nonpivot columns of the reduced jet
matrix in the lattice step. This allows shorter integer combinations.
The method 'three' uses the original selection based on the residues
at 11. The output follows the
[original convention](advance-edge.md#6-reproduction-and-conclusion).

~~~
full 2814 2525 17 96 0 343
three 3610 3202 5 96 0 1430
full 2881 2607 23 96 0 324
three 5395 4796 3 96 0 4098
~~~

The verifier checks every retained linear combination on
the entire integer jet matrix, requires its absolute value bound
to be below $2^I$ and verifies nonvanishing on all 96 allowed
residue tuples at 11, using any successful combination at a
given tuple. The same denominator clearing and local valuation
argument gives
$$
      P^{2L}<2^I(e/P)^N,\qquad e>2^{-I/N}P^{1+2L/N}.
$$
The four choices of $(L,I,N)$ give the stated estimates.
