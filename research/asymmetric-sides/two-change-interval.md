# Both partial sides in the two-change case

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [seven-root hypotheses](README.md) with $x=p^kq^\ell$
and two strictly partial side gcds $A=p^g>B=q^h$.
By the [one-change exclusion](one-change.md), the two sides
agree with each other and disagree with the diagonal.

**Theorem.** With $\rho=2k/g-1$ and $\sigma=2\ell/h-1$ we have
$$
          \boxed{AB>2^{30},\qquad 68<\min(\rho,\sigma)<32768.}
$$
This leaves the interior of the indicated interval open. In
particular, the upper bound applies to the **smaller** slope.

## 1. Order of the arguments

First the [original product test](two-change-product.md)
excludes $AB<2^{28}$ without any extra slope assumption.
Next [the square and strip certificates](two-changes-range.md)
give $AB<2^{28}$ if the smaller slope is at most 68. Thus both
slopes exceed 68. We now extend the product test using this
conclusion. Finally the [sharper four-target argument](reversed-threshold.md)
gives $AB<2^{30}$ if both slopes are at least 32768, contradicting
the extended product test.

## 2. Two more intervals

Write $D=AB$. For $2^{28}<D<2^{30}$ keep the four ratios per
pair of powers, the local relation (1), the linear congruence (4)
and the distance test (5) of the original product proof.
We can dispense with the short-exponent loop. Indeed $A>2^{14}$
and
$$
          p^{31g-1}\ge A^{30}>2^{420},\qquad
                   2k=(1+\rho)g>69g.
$$
With $m$ the least integer such that $p^m\ge2^{232}$ or
$p^m\ge2^{288}$, this gives $m+1\le31g<2k$ in either case.
The bound $10^{30}$ on both exponents in (4) applies unchanged,
since it follows from the [height bound](weighted-height.md)
independently of $D$.

The [same verifier](two_change_product.cpp) accepts an upper
bit limit $b$ as an argument and then handles
$2^{b-1}\le D<2^b$. It starts at the lower precision and
repeats every inconclusive test at the higher precision.
If either precision excludes the relation, the trace is
impossible. No equality at a power of two is possible since
$D$ is odd.

For $b\le31$ the sieve cutoff is less than $2^{31}/7$.
Products of two candidate powers before the cutoff test are
therefore below $2^{62}$. The preliminary generator norm check
uses coordinates below three times the sieve cutoff and also
fits in a signed 64-bit long. The ratio adjustments have absolute
coordinates below $2^{12}D$ as before. The norm of the resulting
ratio is checked using GMP.

## 3. Reproduction

Compile as in [the original proof](two-change-product.md#4-reproduction).
The invocation without arguments still covers the full range
below $2^{28}$. Run the two further intervals separately.

~~~sh
OMP_NUM_THREADS=8 ./two_change_product 29
OMP_NUM_THREADS=8 ./two_change_product 30
~~~

The outputs in order are

~~~text
prime-power pairs 7214034 traces 28856136 higher precision checks 98
prime-power pairs 14194799 traces 56779196 higher precision checks 155
~~~

Every higher precision test succeeds. Together with the original
interval these runs cover 28,865,847 pairs and 115,463,388 traces.
