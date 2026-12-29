# Three-to-one split of four full Gaussian directions

**Proposed results, 2026-12-27.** AI-generated mathematics, unrefereed.
The explicit bound uses a finite local calculation and known results
on three small diagonal quartics. The asymptotic results do not depend
on that calculation or those three quartics.

Suppose a primitive magic square of nine distinct positive integer
squares has center $e^2$. Suppose all the Gaussian rows are full,
with three distinct directions of one parity and one of the other.
Write $P$ for the minority block product and $Q_i$ for the other
three products. The results allow **arbitrary prime multiplicities**.
For a squarefree center root with four prime divisors the four
products are just the primes.

**Outer gcd obstruction.** With four prime divisors, one specified
pair of outer progressions must have a **nonsquare product of root
gcds**. In the notation of §1 choose the axes so the minority row has
equal edge signs for a distinguished corner slot, or opposite edge
signs for a distinguished edge slot. Use the two outer progressions
of step $b$ with midpoints $e^2\pm a$. Some prime $\pm1\bmod16$
outside $e$ must occur to odd total order in their root gcds.
See [the two-class lemma and corner case](axial.md) and
[the edge case](edge.md), including the exact polynomial certificate
for one level. Both proofs allow multiple primes in the minority block
and in the majority block indexed by the other slot of the same kind
as the distinguished slot.

**Update of 2026-12-29.** With four prime divisors **both**
pairs must have nonsquare products, for every distinguished slot.
In fact the [two mixed certificates](../axial-mixed/remaining/)
exclude a square product whenever even one matching majority
block has a common axial sign. Among three majority directions
there is always at least one matching direction, and a single
prime in that block suffices. The arguments above can still
apply if that sign varies.

The following results allow any number of primes in each block.

* At every height,
  $$
                       \boxed{e>1000 P^4.} \tag{1}
  $$
  In particular the largest majority block exceeds $10P$.
  See [the certificate](levels.md).
* For any fixed $K>0$, only finitely many such grids have
  $e\le K P^4$. Equivalently $P=o(e^{1/4})$ along any sequence
  with $e\to\infty$. This statement is ineffective.
* The number of such grids with $e\le H$ is at most
  $$
               H^{2/9}\exp\!\left(O\!\left(\frac{\log H}{\log\log H}\right)\right).
  $$
  This uses the addition equations. The earlier
  [determinant count](../four-prime-endpoints/count.md) covers a larger
  candidate set and has exponent $1/4$.
* Independently, [the unit relations](quotients.md) give
  $e\equiv1\bmod3$ for **every** ordinary center, including
  configurations with more directions.

The first two results also constrain the two smaller majority blocks.
Write $Q_{(1)}<Q_{(2)}<Q_{(3)}$. Then
$$
 Q_{(1)}Q_{(2)}>24P^2,\qquad
 \frac{Q_{(1)}Q_{(2)}}{P^2}\longrightarrow\infty
 \quad(e\longrightarrow\infty).
$$
Indeed $P Q_{(3)}<\sqrt3 Q_{(1)}Q_{(2)}$ follows from the
[composite-block bound](../prime-support/composite-blocks.md#composite-block-lemma)
on omitting the slot for $Q_{(3)}$ as below. Now use
$e<\sqrt3(Q_{(1)}Q_{(2)})^2$ and $24^2\sqrt3<1000$.

## 1. Three simultaneous quotients

Use the [four-block model](../four-prime-endpoints/count.md#1-candidates-and-result)
with the [integral offset convention](quotients.md#1-statement).
In slot order $a,b,c=a+b,d=a-b$, orient the minority sign row $s$
by $s_a=1$. Each majority row can be oriented to differ from $s$
at just one slot. These slots are distinct. Index its product $Q_i$
by that slot $i$ and call the remaining slot $t$. Swapping the corners
negates $d$ and negating $b$ swaps the edges. These operations only
permute and switch columns, so we can take $t=a$ or $t=c$.

With $R_j$ the products of the paired signed roots, use the four
relations omitting one slot, in order of omission
$$
 \lambda_a=(0,-2,1,-1),\qquad \lambda_b=(-2,0,1,1),\qquad
 \lambda_c=(1,-1,0,-1),\qquad \lambda_d=(1,1,-1,0).
$$
For each $i\ne t$ put
$$
  c_{ij}=\lambda_{ij}s_j,\qquad
  F_i=\sum_j c_{ij} R_j,\qquad
  m_i=\frac{F_i}{(P Q_i)^4}. \tag{2}
$$
Precisely the blocks $P,Q_i$ agree with $s$ up to sign on this triple.
Indeed any other majority row changes a single retained sign.
Thus (2) is an integer by the
[common Gaussian divisor](../prime-support/composite-blocks.md#proof)
or [the two expressions for the sum](quotients.md#2-cube-roots-at-the-remaining-primes).
It is nonzero. A zero sum of three equal-length Gaussian terms with
unit coefficients would require a primitive cube root of unity in
$\mathbb Q(\mathrm i)$. With absolute coefficients $2,1,1$ equality in
the triangle inequality would repeat an absolute offset.

The three rows are dependent. In the retained index order $i\ne t$
we obtain
$$
 \boxed{\sum_{i\ne t} h_i m_i Q_i^4=0},\qquad
 h=\begin{cases}(1,1,1)&t=a,\\(1,1,2)&t=c.\end{cases} \tag{3}
$$
Indeed the corresponding combination of the $\lambda_i$ is zero and
the signs $s_j$ are the same in all three sums.

Write $u_i=F_i/e^2$. Direct multiplication gives
$$
     0<\left|\prod_i m_i\right|
       =\left(\frac e{P^4}\right)^2\left|\prod_i u_i\right|
       <\left(\frac e{P^4}\right)^2
            \begin{cases}16&t=a,\\27&t=c.\end{cases} \tag{4}
$$
For the last inequality note $|u_a|,|u_b|<4$ and $|u_c|,|u_d|<3$.
If $t=a$, let $x=|R_a|/e^2$, $y=|R_b|/e^2$. The two unit forms
contain the sum and the difference of the signed corner coordinates,
so
$$
 |u_c u_d|<(1+x+y)(1+|x-y|)=(1+\max(x,y))^2-\min(x,y)^2<4 .
$$
If $t=c$ then $u_a+u_b=-2u_d$. For $u_a,u_b$ of the same sign,
$|u_a u_b|\le |u_d|^2$. Otherwise, with $x\ge y$ their magnitudes
in decreasing order, $|u_a u_b u_d|=xy(x-y)/2\le x^3/8<8$.

## 2. Bounded ratios and finiteness

Under $e\le K P^4$, (4) leaves finitely many triples of nonzero
integer coefficients in (3). Each diagonal quartic is a smooth
plane curve of genus three. By [Faltings's theorem][faltings] it has
only finitely many projective rational points. The $Q_i$ are positive
and pairwise coprime, so each projective point gives at most one
triple of products. Now $P$ is bounded, for instance by
[the one-block inequality](../four-prime-endpoints/effective.md#1-four-full-rows-split-three-to-one).
Each $e$ allows only finitely many grids since all entries are
positive and less than $2e^2$. This proves finiteness with the
stated ineffectivity.

## 3. Uniform count

Use $S(H)=\exp(O(\log H/\log\log H))$, allowing a different absolute
constant at each occurrence. For $P\le H^{2/9}$ the
[fixed-block count](../four-prime-endpoints/count.md#4-propagation)
gives at most $H^{2/9}S(H)$ grids. A candidate fixes the phases,
hence the offsets, up to bounded choices.

For $P>H^{2/9}$, (4) bounds $|\prod m_i|$ by $27H^{2/9}$.
The number of possible ordered signed triples with this product
bound is $O(H^{2/9}(1+\log H)^2)$ by two harmonic sums.

For each resulting quartic $A x^4+B y^4+C z^4=0$ use
$$
 r=x/z,\qquad v=C(y/z)^2,\qquad v^2=-ACr^4-BC.
$$
This gives a rational point
$$
 X=-AC r^2,\qquad Y=-AC r v,\qquad
          Y^2=X(X^2+ABC^2).
$$
All three coefficients are nonzero and of size $H^{O(1)}$.
This elliptic curve has rational two-torsion, and the reduced
numerator and denominator of $X$ are also $H^{O(1)}$. Thus
[Dujella, Corollary 1.3][dujella], as in the
[paired count](../four-prime-endpoints/count.md#3-two-ways-to-determine-the-next-block),
gives at most $S(H)$ such points uniformly. The positive ratios
determine the coprime triple. Fixing even one $Q_i$ then costs at
most $S(H)$ completions by the
[generalized Pell argument](../four-prime-endpoints/effective.md#4-an-elementary-count-for-one-fixed-majority-block).
This proves the claimed total.

## 4. Scope

For the fixed constant 1000 the finite calculation in
[the local proof](levels.md) replaces the ineffective step of §2.
Neither method excludes $e/P^4$ growing without bound.
The outer gcd obstruction is independent of that ratio. The case
with a nonsquare product and unbounded ratio remains open, including
for four distinct primes to exponent one.

[faltings]: https://doi.org/10.1007/BF01388432
[dujella]: https://arxiv.org/pdf/2312.03655#page=3
