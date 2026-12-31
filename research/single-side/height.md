# Effective finiteness for a single partial side

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

With the hypotheses and notation of the [single-side theorem](README.md),
the large corner root satisfies
$$
                         \log\log x<240000
$$
with natural logarithms. This is an effective finiteness result.
It leaves open whether there is any such square.

## A rational cubic for each sign

Take $t=(u+v\sqrt2)/G$ as in the main note. Put
$$
              T^2/t=A+B\sqrt2,\qquad U=C\sqrt2.
$$
Then $A,B,C\in\mathbb Z[1/p]$, $A^2-2B^2=1$. In the
[trace-zero identity](README.md#1-a-trace-zero-square-root-supported-at-one-prime)
combine $T^2(1+\epsilon/t^2)$ with its conjugate. The sum is
$4uA/G$ for $\epsilon=1$ and $8vB/G$ for $\epsilon=-1$.
Using $t^2+t^{-2}=4u^2/G^2-2$ gives
$$
 \begin{array}{ll}
 \epsilon=1:  &(GBC)^2=(A^2-1)(GuA+2G^2-u^2),\\
 \epsilon=-1: &(GAC/2)^2=(2B^2+1)(GvB+(G^2+u^2)/2).
 \end{array}
$$
Both cubics have integral coefficients since $u,G$ are odd.
The second square root is integral away from $p$ because its
square is. In the first case the linear factor could vanish
at $1$ or $-1$ only for $u=2G$ or $u=G$, respectively, among
positive $u$. Both are impossible by $u>G$ and oddness. In
the second case the quadratic has nonreal roots and the
linear factor has a single real root as $v>0$.

## A height independent of q

Write $H$ for the absolute logarithmic height and $Z=A$ or $B$
respectively. The orders of $T^2/t$ above $p$ are $\pm(4k-g)$,
so both its rational coordinates have denominator $p^{4k-g}$.
By [the transferred divisibility bound (4)](../progression-extension/partial-side.md#2-transferring-the-partial-power),
$G^2 Q<19P^2$. Since $G\ge7$, this gives $x=PQ<P^3$ and
$$
                 H(Z)\ge(4k-g)\log p>\log x .
$$
The joint logarithmic height of 1 and the cubic coefficients
is at most $\log(17G^2)$ since $0<v<u<4G$.

Apply [Bérczes, Evertse and Győry, Theorem 2.2, equation (2.6)](https://arxiv.org/pdf/1301.7168#page=4)
over $\mathbb Q$ with degree $n=3$, right-hand coefficient 1,
$S=\{\infty,p\}$, $Q_S=p$ and field discriminant one. As
$p\le G<10^6$, this gives
$$
 \begin{aligned}
 \log\log x&<\log H(Z)\\
   &\le 212\cdot3^4\cdot2\log24
        +20\cdot3^3\log p+50\cdot3^4\log(17G^2)\\
   &<240000 .
 \end{aligned}
$$
Each other corner root is below $\sqrt2 x$ by the corner identity,
and every midpoint square is the mean of its endpoint squares.
This bounds the whole grid.
