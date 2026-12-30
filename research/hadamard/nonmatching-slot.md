# The omitted slot of a nonmatching block

**Proposed proof, 2026-12-30. AI-generated and unrefereed.**

Use [axial recovery](axial-recovery.md#1-statement) on the seven
roots at $0,\pm a,\pm c,\pm d$ in a proper primitive grid, with
$c=a+b$ and $d=a-b$. Assume its hypotheses, including full indices
at $a,c,d$, a square product of the root gcds at midpoints
$1\pm a$, and agreement of the signs within each matching block.
There is no sign condition to check if each matching block contains
at most one prime. The two remaining roots at $\pm b$ exist but
need not be coprime to the center.

**Lemma.** Let $p^k\parallel e$ belong to a nonmatching block
$X_i$, and let $j$ be the absolute Gaussian index of $Z_b$ at
$p$, so $0\le j\le k$. Then
$$
           p^{4(k-j)}\le2Y_1Y_2<16X_i^2 .
$$
In particular, if $X_i=p^k$ then $2j\ge k$. More generally a
balanced omission $j=0$ requires $X_i/p^k>p^k/4$.

## Proof

Use the [seven-root factorization](axial-recovery.md#2-two-square-roots-on-the-unit-circle)
with phases $\beta_1,\beta_2,\beta_3,\beta_4$ of the blocks
$X_1,X_2,Y_1,Y_2$. Put
$$
 F=\beta_1/\beta_2,\qquad
 \rho=\beta_4/\beta_3=\gamma/\bar\gamma,\qquad
 \gamma=\alpha_4\bar\alpha_3=r+\mathrm i s .
$$
The Gaussian parameter $\gamma$ is primitive, of odd norm
$Y_1Y_2$, since the two matching blocks are coprime. We have
$Z_c=F/\rho$ and $Z_d=F\rho$. Subtracting the imaginary
parts of their squares yields
$$
             b=-\Re(F^2)\Im(\rho^2).
$$
At a place over $p$, the two terms $F^2,F^{-2}$ have opposite
orders of magnitude $2k$, so $v_p(\Re F^2)=-2k$. On the other
hand $b=\Im(Z_b^2)$ has valuation at least $-2j$. As $p$ does
not divide $Y_1Y_2$, it follows that
$$
      p^{2(k-j)}\mid\Im(\gamma^4)=4rs(r-s)(r+s).
$$
None of the four factors after the 4 is zero, since otherwise
$b=0$. They are pairwise coprime at odd primes. Thus one is
divisible by $p^{2(k-j)}$ and each has absolute value at most
$\sqrt{2Y_1Y_2}$. The upper bound $Y_1Y_2<8X_i^2$ is precisely
[the axial estimate](axial-recovery.md#1-statement). If
$X_i=p^k$ we get $p^{k-2j}<4$, giving $2j\ge k$ since $p\ge5$.

## The second axis at a balanced corner

Suppose now that $e$ has four distinct prime factors of width
one with one balanced row omitting $b$. The other three rows
occupy three distinct full directions of one parity by the
[endpoint restrictions](../split-edge/). Then **both products of
opposite outer root gcds are nonsquares**, at arbitrary exponents.

* The [deficient midpoint result](split-y-last.md) handles
  $1\pm b$.
* For $1\pm a$, the [index-one argument](other-axis.md) covers
  $m=1$. At $m=3$ with opposite edge signs in the missing
  direction use the [matching argument](matching-three.md).
* At $m=3$ with equal edge signs, the restriction of the missing
  direction to $a,c,d$ is nonmatching. The balanced row agrees
  with this restriction up to global reversal, since the dot
  product has magnitude three. Projection is injective on the
  full rows of a fixed parity. Thus the two matching blocks
  each contain one full prime, and the balanced power forms an
  entire nonmatching block by itself. All seven retained roots
  meet the coprimality hypotheses. A square product would give
  $2j\ge k$ by the lemma, whereas $j=0$ and $k>0$.

This removes the remaining square-product possibility in the
[height table](matching-three.md). It gives no upper bound on
the center when both axial products are nonsquares.
