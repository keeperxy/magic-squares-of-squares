# Two partial sides with smaller slope between 68 and 81

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the seven-root assumptions, signs and notation of the
[bounded-slope argument](two-changes-range.md). Order the slopes
as $\rho\le\sigma$, exchanging the two sides if necessary.

**Claim.** If $68\le\rho\le81$ then $AB<2^{28}$, contradicting
the [product test](two-change-product.md). More generally if
$68\le\rho\le82$ then $AB<2^{31}$. Neither statement assumes
an upper bound on $\sigma$.

Run `python3 -B eighty_strip.py` in this directory. The
[checker](eighty_strip.py) reads a [square and a strip](eighty_strip.json)
in the formats of §§2–3 of the bounded-slope argument.
For each family the residue test guarantees a nonzero row $F$.
The norm estimate applies with any common lower bound for the
two normalized orders.

* For $\sigma\le173$ use the square $[68,173]^2$. The three rows
  have $d=116$, normalized orders at least 23, and real bound
  $|F|<2^{570}$. Thus $(AB)^{23}<2^{570}<2^{26\cdot23}$.
* For $\sigma\ge167$ use the four strip rows with $d=129$,
  $n=3$ and $e=38$. The test over $q$ applies since $d+e=167$.
  The two endpoint tests over $p$ give order at least 38 from
  68 through 80. For each monomial $X^iu^jW^m$ the real bound
  $(5.83)^{|i|}8^{|j|}9^m$ follows from the same estimates
  on $X,u,W$. Summing with absolute coefficients gives
  $|F|<2^{953}$ in every row, and $953<26\cdot38$.

To extend the strip beyond 80, recall that $X^du^nF$ is a
regular series in $X,u$ at $p$. Every term of $F$ has exponent
of $u$ at least $-3$. Hence increasing the weight of $u$ from
80 to $\rho$ loses at most $3(\rho-80)$ orders. Up to 81 the
common order is at least 35, and up to 82 it is at least 32.
The claim follows from $953<28\cdot35$ and $953<31\cdot32$.
The two tests overlap for $167\le\sigma\le173$.
