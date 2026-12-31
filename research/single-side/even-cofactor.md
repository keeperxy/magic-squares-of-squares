# Excluding comparison classes when the other prime has even exponent

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the [single diagonal notation](matching.md) with even $g$ and
$x=p^kq^\ell$. If $k$ is odd and $\ell$ even, the three classes
$$
               (m,n)=(0,0),\quad (g,2a+1),\quad(g,2a-1)
$$
are impossible modulo an effectively computable integer depending
only on $t$. This holds for **all** signs $\delta,\eta$. In
particular it covers $g\equiv2\pmod4$ and even $\ell$ without
a separate assumption on $k$. Indeed $m=g/2-k$ by the orders in
[the two-ratio reduction](../diagonal-series/#1-two-ratios-supported-at-one-prime),
and all three indicated values of $m$ are even. We use an even
modulus.

For an auxiliary prime $r\equiv1\pmod8$ as in
[the comparison argument](matching.md#1-the-character-test),
$A=t^2+W^2-1$ is a unit and hence $r\ne q$. Apply the
[endpoint rule](diagonal.md#2-two-ways-to-read-a-line) to the
line $x,e,z_b$. It requires
$$
                 D_r((z_b/x)^2)=\chi_r(x/G)=\chi_r(p).         \tag{1}
$$
At $W=1$ both comparison solutions have $x_0=G$ and diagonal
gcd one. Hence both give $D_r=1$. This also treats the first
solution at either $W_h=t^2\lambda^{2h}$, $h=\pm1$.

For [the second solution at $W_h$](matching.md#3-the-other-solution-at-each-w_h)
use $F,\Delta$ defined there. If $F$ is nonsquare, this solution
requires $\chi_r(|F|)=1$, with $|F|$ an odd nonsquare.
Otherwise take $F=K^2$, $K>0$. The norm-minus-one element
$$
                w'_b=\lambda^{-h}t^{-1}\bar\Delta/K
$$
gives an integral comparison progression with $x'=GK$ by
clearing denominators. Let $d$ be its gcd. As $p\nmid F$,
$\bar\Delta/K$ is a unit at both places above $p$, and $w'_b$
has a pole of order $g$ at one. Thus $p\nmid d$ since
$p^g\parallel x'$. The value of $D_r$ on this solution is
$\chi_r(GK/d)=\chi_r(K/d)$. The endpoint rule applies even
without any square condition on the remaining midpoints.

Choose one prime per target by the
[simultaneous nonresidue argument](matching.md#1-the-character-test),
avoiding all comparison denominators, the primes dividing
$2pF$ when $F$ occurs, and any primes at which $A$ fails to be a
unit. The first solution requires $\chi_r(p)=1$. The second
requires the same for $W=1$, and otherwise requires $|F|$ or
$pK/d$ to be a residue by (1). In the square case $pK/d$ is an
odd integer with $p$-valuation one. Thus we can violate both
requirements at the same prime. Taking the least common multiple
of the three values $r-1$ proves the assertion.
