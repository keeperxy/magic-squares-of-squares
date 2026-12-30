# At most one small denominator among all eight vertices

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Assume the [reference-class classification](variable-denominators.md)
with $N=10^8$. In every primitive proper grid, at most **one**
of the eight vertex denominators is at most $N$. The argument
uses no a priori rank-four assumption on the phase matrix.

## 1. An invariant of the whole grid

Write $\operatorname{sf}(v)$ for the signed squarefree part of a
nonzero integer, retaining its sign. For $x>0$ odd, $y>0$ even,
$\gcd(x,y)=1$, put
$$
 n=x^2+y^2,\qquad A=x^2-y^2,\quad B=2xy,\qquad
 w=(A+\mathrm i B)/n .
$$
Assign the key
$$
   \left(\operatorname{sf}(n),
         \{\operatorname{sf}(A+B),\operatorname{sf}(A-B)\}\right),
$$
using an unordered pair with multiplicities.

For every small vertex the classification supplies such a base
with $n\le N$. The vertex is $w^{\pm1}$ or $w^{\pm3}$, and the
corresponding denominator is $n$ or $n^3$. Its first key component
is therefore the product of the four squarefree central gcd classes,
independent of the vertex. Its second component consists of the
four signed outer gcd classes with two copies of $1$ removed.
This too is independent of the vertex. Indeed the classification
allows the necessary exchanges of axes and reversals of offsets,
which only permute these four classes. The signs match since
$A\pm B\equiv1\pmod4$. Conjugating $w$ exchanges the two entries.

No vertex has denominator one. Otherwise every Gaussian row
would be orthogonal to that sign vector. Three entries of magnitude
$k$ cannot be canceled by a deficient fourth entry, so every row
would be full. This contradicts the [endpoint rank theorem](../endpoints/).

## 2. Injectivity over the finite range

The [key check](variable_keys.cpp) considers all $15,915,492$
primitive pairs above with $1<n\le10^8$. No two keys coincide.
It suffices to tabulate odd integers below $150,000,000$ since
$|A\pm B|\le\sqrt2\,n$. For each positive odd $r$ in increasing
order, overwrite the entry at every odd multiple of $r^2$ by $r$.
The resulting entry is the square root of the largest square
divisor, so signed squarefree parts are obtained by exact division.
The code sorts the triples, ordering the two entries of each pair
numerically. Equal triples would occur consecutively.

Run with assertions enabled in the directory containing the source.

```sh
g++ -std=c++20 -O3 variable_keys.cpp -o variable_keys
./variable_keys
```

The expected output is `pairs 15915492, repeated keys 0`.

## 3. Two vertices cannot use the same base

Suppose two distinct directions had small denominators.
By injectivity they would have the same base $w$ up to conjugation.
Equal exponents in absolute value are excluded by
[distinctness of the vertex phases](../direction-index/README.md#6-counting-distinct-rank-jumps).
In the remaining case orient the two signs so $U_t=U_s^3$.
If $m$ is any Gaussian row, this gives $m\cdot(t-3s)=0$.
With $D=\{j:t_j\ne s_j\}$ and $r_j=s_jm_j$, it says
$$
        \sum_{j\notin D}r_j+2\sum_{j\in D}r_j=0.
$$
Since the directions are distinct, $1\le |D|\le3$.

* If $|D|=2$, a deficient entry cannot have coefficient one, since
  the other three terms sum to an odd multiple of $k$.
  If the deficient entry has coefficient two, the other terms
  sum to a multiple of $2k$, so the deficient entry is zero.
  Thus all rows are endpoint rows. The [endpoint rank theorem](../endpoints/)
  gives rank four, contradicting $m\cdot(t-3s)=0$ for every row.
* If $|D|$ is odd, no full row satisfies the displayed relation,
  by parity after division by $k$. Thus $m\cdot s\ne0$ at every
  center prime, since the three full entries cannot be canceled
  by a deficient one. Every center prime therefore divides $n$.
  But $n^3\le10^8$ gives $n\le464$, whereas the
  [low-rank exclusion](../prime-support/edge-norm.md#4-low-rank)
  requires at least three distinct center primes. All are
  $1\bmod4$, and $5\cdot13\cdot17=1105$.

This proves the assertion for both parities together.
