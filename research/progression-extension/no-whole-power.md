# Both primes of a large corner survive division by all line gcds

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Take a primitive magic square of nine distinct positive integer squares.
Use the [coefficient order](README.md), in which $a<b<c<d$ are the
roots of the four entries halfway along the sides of the original
magic square. Let $x=c$ or $d$ and let $z_1,z_2$ be the neighboring
coefficient corner roots, $z_3$ the opposite one. Write
$$
     G_i=\gcd(x,z_i),\qquad G=G_1G_2G_3 .
$$

**Theorem.** If $x=p^k q^\ell$ with distinct primes, then
$$
                      \boxed{1<G,\qquad pq\mid x/G.}
$$
In particular, a prime occurring just once in $x$ divides none
of the three other corner roots. The theorem imposes no upper
bound on the primes, exponents or entries.

The three gcds are pairwise coprime and their product divides $x$
by the [corner equations](README.md#2-a-signed-norm-at-a-corner).
The [two-prime theorem](two-primes.md) gives a strictly partial
power in one gcd. Rename that power $p^g$, $0<g<k$. If the other
prime is unshared or shared only partly we are done. Otherwise
$q^\ell$ is shared in full and occurs on just one line. The
following list covers all possible positions, allowing exchange
of the two neighbors.

| Position of $p^g$ | Position of $q^\ell$ | Obstruction |
| --- | --- | --- |
| Side | Same side | [Signed trace divided by one primitive factor](../full-double-support/README.md#2-a-side) |
| Diagonal | Same diagonal | [Product of the two further midpoints](../full-double-support/README.md#3-a-diagonal-and-two-choices-of-sign) |
| Side | Other side | [Two fourth powers and one coordinate divisibility](../full-side-pair/) |
| Diagonal | Side | [Coordinate divisibility retaining a factor of four](../full-mixed/README.md#2-exclusion-when-the-side-is-full) |
| Side | Diagonal | [A fourth power from both other midpoints](../side-diagonal/full-diagonal.md) |

Each row is impossible. The three rows with a full side use
only the seven roots on the three progressions through $x$ for
that exclusion. The two rows with a full diagonal also use
the midpoints between $z_3$ and $z_1,z_2$. This proves the theorem.

## Two consequences for multiplicities

If $\ell=1$, then the only nontrivial gcd is $p^g$. For a
[side](../single-side/) we have $6g<k$, and for a
[diagonal](../diagonal-series/) we have $15g<k$. Thus
$$
          \ell=1\quad\Longrightarrow\quad k\ge7 ,
$$
and $k\ge16$ in the diagonal case. More generally, we have
$$
                    \boxed{k+\ell\ge8.}
$$

Indeed, let $p^g$ be a shared power. If $q$ is unshared, the
same argument gives $k\ge7$ and $\ell\ge1$. Otherwise write
$q^h$ for the second shared power. Then $k,\ell\ge2$ and the
location gives the following bounds.

| Shared powers | Proven restriction | Lower bound for $k+\ell$ |
|---|---|---:|
| One [side](../partial-double-support/side-fifths.md) or one [diagonal](../partial-double-support/diagonal-fifths.md) | $\min(g/k,h/\ell)<1/5$ | 8 |
| [Different sides](twentieth.md) | $\min(g/k,h/\ell)<1/20$ | 23 |
| [A side and a diagonal](../mixed-lines/) | $\min(g/k,h/\ell)<1/20$ and $\max(g/k,h/\ell)<1/12$ | 34 |

For example, the first row gives one exponent at least six and
the other at least two. Equality in the bound eight can only
occur with $(k,\ell)=(7,1)$ on one side or $(k,\ell)=(6,2)$
on the same line, up to exchange. Every shared exponent would
then be one. These are necessary conditions only.

## When the opposite corner is coprime

The [six-pattern theorem](two-prime-height.md) gives an upper
bound with no requirement on $G_3$. In this section just the
three cases with $G_3=1$ give a sharper estimate.

**Corollary.** If $x=c$ or $d$ has exactly two distinct primes
and $G_3=1$, then, with natural logarithms,
$$
                          \log\log x<600.
$$
This is an effective finiteness result for the primitive grids
in this case. All roots are below $2x$ by the corner equations.
The bound is much too large for enumeration.

Indeed, the theorem leaves only strictly partial powers in
the two neighboring gcds, at least one of which is nontrivial.
The following three cases exhaust the possibilities.

| Primes shared with neighbors | Upper bound for $\log\log x$ |
| --- | ---: |
| Only one prime | [150](../single-height/) |
| Both in the same gcd | [600](../double-series/height.md) |
| Both in different gcds | [68](../asymmetric-sides/weighted-height.md) |

The last two estimates require just the seven roots on the
three progressions through $x$, once the gcd pattern is given.
