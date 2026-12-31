# A third sign at some of the cube rows

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

Use the [four-class theorem and notation](README.md). For sufficiently
large $N$ one can refine some rows into eight classes. In each refined
row every product $P$ of the new classes satisfies
$$
             \log P=\frac{\log N}{48}+O(\sqrt{\log N}).
$$
In particular the following counts of distinct rational primes are
necessary for sufficiently large $N$.

| Hypothesis | Refined rows | Primes in $N$ |
|---|---|---:|
| Edge $A$ | All | $\ge48$ |
| Corner $A$, all four outer root gcds square | All | $\ge48$ |
| Corner $A$, $s_C=s_D$ | 0 and 1 | $\ge32$ |

The conditions in the second and third lines can overlap. The
second one is equivalent to the product of the outer root gcds being
square by [pairwise coprimality](../free-support/full-labels.md#2-a-product-identity).
No numerical threshold for these refinements is claimed.
The [individual outer lines](outer-branches.md) later give stronger
counts for an edge and for a corner with at least one square gcd
among the two at $B$.

## 1. Transferring identities between rows

Fix the profile, signs and hypotheses in a row of the table. If the
denominators are bounded the assertion already holds. Otherwise use
an unbounded sequence with $N\to\infty$. Every row product tends to
infinity by [balance](../hadamard/cube-balance.md).

The six maps on the Laurent polynomial algebra in $V_B,V_C,V_D$ over
$\mathbf Q(\mathrm i)$, given by substituting the six local expansions
in $\mathbf Q(\mathrm i)((t))$, have the **same kernel**. Indeed a
Laurent polynomial vanishing formally at one row vanishes at every
actual grid in the sequence. Evaluate the convergent series at one
of the supporting places, clearing constant denominators first.
If the expansion at another row were nonzero, take its fixed leading
coefficient, after this clearing. Removing the leading power of $t$
shows that the coefficient has order at least $2g$ at each chosen
place of this other row. Its fixed nonzero Gaussian numerator would
then have norm divisible by the square of the row product, impossible.

Write $K$ for the fraction field of the common image, in the sense
of the Laurent algebra modulo this kernel. We may test whether a
member of $K$ is a square in **any** of the six Laurent fields.
An odd order or a nonsquare leading coefficient at one row rules
out a square in $K$. This avoids an irreducibility assumption on
eliminants of the cube equations.

## 2. The extra root

Let $Q_1=H_{q_1}^2$ and $Q_2=H_{q_2}^2$ be the two radicands in
[the label table](README.md#2-labels-at-a-single-target). We give
$Q_3$ below. Each of the following forms is a square of a rational
number when both outer root gcds of the indicated corner are squares,
by the [outer product identity](../free-support/full-labels.md#2-a-product-identity).
Exactly the required corners have that property under the stated
hypotheses.

* For an edge $A$ put $F_j(\delta)=R_j+\delta(R_A-R_B)/2$ for
  $j=C,D$.
* For a corner $A$ put $F_j(\delta)=R_j+\delta(R_C-R_D)/2$ for
  $j=A,B$.

In both formulas $\delta=\pm1$. For targets 2 and 4 put
$\alpha=-1$ and $+1$ respectively. Then $M_B$ starts with
$\alpha t^{-2}$ and $M_D$ with $\alpha t^{-2}$ for an edge $A$
or $2\alpha t^{-2}$ for a corner $A$.

| $A$ | Target | Condition | $Q_3$ |
|---|---|---|---|
| Edge | 0 | All | $s_D V_D^{-1}F_D(-s_D)$ |
| Edge | 2, 4 | $s_B=-\alpha$ | $\alpha s_D F_D(\alpha s_D)$ |
| Edge | 2, 4 | $s_B=\alpha$ | $s_C V_C F_C(-s_C)$ |
| Corner | 0 | $s_C=s_D$ | $F_A(s_C)$ |
| Corner | 0 | $s_C=-s_D$, all outer gcds square | $s_B V_B F_B(-s_Bs_C)$ |
| Corner | 2, 4 | All outer gcds square | $\alpha s_B F_B(-s_Bs_D)$ |

Write the entry as $\epsilon V^a F_j(\delta)$. As in the four-class
proof, take $H_3=\rho\prod_l Z_l^{s_l a_l}\sqrt{F_j(\delta)}$ with
$\rho^2=\epsilon\prod s_j^{a_j}$. Then
$H_3^2=Q_3$ and $\overline H_3=\epsilon V^{-a}H_3$.
The first entry has order zero with leading coefficient one at
its target. The others start with $t^{-2}$. Two cancellations
need the next coefficient. For an edge and target 2 or 4 with
$s_B=\alpha$, $R_A-R_B=-t^{-1}+O(1)$ since
$t^2(V_B-V_B^{-1})=2t^2(V_C-V_C^{-1})-(t^4-1)$ and
$V_C=t^{-1}+O(1)$. For a corner at target 0,
$M_C+M_D=2t^{-1}+O(1)$ by adding the two real-part expansions,
using $V_B=-t^{-1}+O(1)$. These give the asserted normalizations.
Thus $H_3$ determines a third sign as in (1) of the four-class proof.

## 3. Independence of the square classes

We check that $Q_1,Q_2,Q_3$ are independent modulo squares in $K$.
The following parity rule shortens the checks. The product
$F_j(+)F_j(-)$ equals $\Re(Z_l Z_m^{\pm1})^2$ for the two physical
edges $l,m$, with the exponent determined by the corner. This is the
algebraic product identity in §2 of [the axial argument](../free-support/full-labels.md#2-a-product-identity),
or follows directly by expansion. Its Laurent expression is
$(2+W_l W_m^{\pm1}+(W_l W_m^{\pm1})^{-1})/4$.
When exactly one of the edges has odd order in $W$, the product
has odd order. When both orders are even and the signed sum is
nonzero, its order is even. If the signed sum is zero, the two
partners still have product of even order. Indeed a unit $z$ gives
$(2+z+z^{-1})/4=(1+z)^2/(4z)$.

### Edge $A$, targets 2 and 4

The first two classes have the orders of $V_B,V_D$, which are
independent in parity by rows 0 and 3. On rows 0 and 1 the two
first classes have the same parity patterns on both rows. The
chosen $F_C$ or $F_D$ has order $-2$ on one of them and an odd
order on the other. Indeed its two summands have leading coefficients
of magnitude $1/4$, agreeing up to sign, and the sign of the first
one changes between the rows. When they cancel, the opposite form
has order $-2$ and their product has odd order because $B$ is
deficient. A factor $V_C$ does not affect parity on these two rows.
This proves independence.

### Edge $A$, target 0

Here $Q_1=-V_C V_D$, $Q_2=s_C V_C F_C(s_C)$.
At rows 2 and 4 the first has odd order and $Q_3$ has even order.
For the latter, one of the forms at $D$ has order $-2$ since
$R_D$ does, and the product has even order. But $Q_2$ has different
parities between these two rows. In the row with $s_B=-\alpha$
the term $(R_A-R_B)/2$ dominates $R_C$, giving even order for
$F_C(s_C)$. With $s_B=\alpha$, the calculation in §2 gives
order $-1$ for $F_C(-s_C)$, hence also odd order for $F_C(s_C)$.
The factor $V_C$ has odd order at both rows. Finally $Q_3$ has
odd order at row 1 by the cancellation rule above. Thus no nonempty
product of the three has square class one.

### Corner $A$, target 0

The first two radicands are $V_C,-V_D$, independent by rows 2 and 3.
For $s_C=s_D$, the first two have the same order parities at rows
2 and 4, whereas $F_A(s_C)$ has different parities there. Its
summands have equal leading magnitude, with cancellation at row 4
only. The product of the two forms has odd order there.

For $s_C=-s_D$, $4Q_3=V_B(2M_B-M_C-M_D)$. At row 2 the two
order $-2$ terms inside the parentheses cancel, and the opposite
form has order $-2$. The product rule makes the order of $Q_3$
odd. At row 3 it has even order and leading coefficient one.
Thus the only possible matching class among products of the first
two is $V_C$, which has leading coefficient $-2$ at row 3. Their
ratio cannot be a square over $\mathbf Q(\mathrm i)$ there.

### Corner $A$, targets 2 and 4

The first class has the orders of $V_B$. The second has different
order parities on rows 2 and 4 by the cancellation rule, since
$F_A$ is chosen to avoid cancellation at the target and its partner
avoids cancellation at the other row. The third has order $-2$
at both of those rows by
$$
              4Q_3=\alpha(2M_B-s_Cs_D M_C+M_D).
$$
A dependence would therefore omit the second class. For
$s_C=-s_D$ the third has odd order at row 3, where $V_B$ has
even order. Indeed its leading terms cancel and the opposite form
has order $-2$. For $s_C=s_D$ the third has order $-2$ and leading
coefficient $-\alpha/2$ at row 0, where $V_B$ has odd order.
Neither $1/2$ nor $-1/2$ is a square in $\mathbf Q(\mathrm i)$.
This finishes the checks.

## 4. Interpolation with eight labels

By independence the field $K(\sqrt{Q_1},\sqrt{Q_2},\sqrt{Q_3})$
has degree eight over $K$. Indeed in a multiquadratic extension a
square root of an element of $K$ is a simultaneous eigenvector of
the sign changes, hence a scalar times a product of the generators.
At the target all three radicands have square leading coefficients
and even orders. All eight choices of signs thus give embeddings
of this field into the target Laurent series field. A nonzero
element has a nonzero expansion on **every** one of these branches.

Repeat the [signed interpolation](README.md#6-asymptotic-balance-of-the-signed-products)
with all eight products of the three roots, including the empty
product. Each product $H$ has $\overline H=\epsilon V^{-a} H$
with $\sum|a_j|\le4$ and at most two axial roots. Its absolute
value is at most two and its order at any supporting place is at
least $-6$ in units of the order of $t$. Use layers 17 through
$d$, so every inverse term has order at least $k-8-8>-k$.
For a large multiple $L$ of 48 set
$$
       d=47L/48+24,\qquad h=L-d.
$$
There are $48(d-16)=47L+384$ variables. Off the target impose
order $h+6$ on every bracket sum. At the target impose order $h$
on the seven nonexceptional signed sums, which start at $-d-6$
or later. These are $47(L+6)=47L+282$ equations in total.
Exactly the same counting argument gives a nonzero integer
combination of height $2^{O(L^2)}$. The leading matrices and
inversion of the eight-sign matrix give a pole on the exceptional
branch. Thus the combination represents a nonzero field element.

First fix one such $L$ and combination for each exceptional label.
All eight leading coefficients are nonzero, with fixed integer
numerators after clearing powers of two. If the value were zero at
a grid, the product of those numerators would be divisible by the
square of the entire target row product. This is impossible for
large $N$. The argument of (2) in the four-class proof now gives
$P\gg N^{h/(L+6)}$ for each of the eight label products, even
without initially assuming that any specific label occurs.

Finally let $L$ grow as a small positive constant times
$\sqrt{\log N}$. The exceptional leading numerator has size
$2^{O(L^2)}$. The preceding power lower bound again prevents
vanishing, and the same height comparison gives
$\log P\ge (\log N)/48-O(\sqrt{\log N})$. The other seven lower
bounds and the six-row balance theorem give the matching upper
bound. All the choices range over finitely many profiles and signs,
so the assertion is uniform.
