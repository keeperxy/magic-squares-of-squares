# Three parallel progressions never come from one elliptic point

**2026-12-31. Proposed proof, AI-generated and unrefereed.** It applies
at every height and uses no search, no cutoff and no assumption on the
primes of the center. The arithmetic input is a published primitive
divisor theorem for elliptic divisibility sequences on congruent number
curves. The existence problem remains open.

Arrange the entries in coefficient order,
$$
 x_{ij}^2=E+iA+jB,\qquad i,j\in\{-1,0,1\},
$$
and call the grid proper if the nine values are nonzero, pairwise
distinct rational squares. Its four corners are the side midpoints of
the magic square. Of the six equal-mean triples formed by these four
corners, two have step $A$. Their midpoints are $E-B$ and $E+B$, and
the midpoint of those is the center. Passing to
$$
 \mathcal E_A:\ y^2=x^3-A^2x,\qquad
 P_j=\big(E+jB,\ x_{-1,j}x_{0,j}x_{1,j}\big),\quad j=-1,0,1,
$$
turns the two corner triples and the central one into three rational
points with abscissas in arithmetic progression. This is the Robertson
description recalled in [the descent overview](../global-descent/README.md#elliptic-constructions).

## Results

**Theorem.** In a proper grid the three points $P_{-1},P_0,P_1$
generate a subgroup of $\mathcal E_A(\mathbf Q)$ of rank at least two.
The same holds on $\mathcal E_B$ for the points with abscissas $E+iA$.

Equivalently, no rational point $G$ and integers $l_j$ satisfy
$P_j=[l_j]G$ up to torsion for all three $j$. The configuration
"three terms of one elliptic sequence" is the impossible simpler
configuration.

**Corollary 1.** Both congruent number curves have Mordell–Weil rank
at least two:
$$
 \operatorname{rank}\mathcal E_A(\mathbf Q)\ge2,\qquad
 \operatorname{rank}\mathcal E_B(\mathbf Q)\ge2 .
$$
These ranks depend only on the squarefree parts of $|A|$ and $|B|$.

In particular neither step can have squarefree part $p$ or $2p$
for an odd prime $p\not\equiv1\bmod8$. We include the short
two-isogeny argument in §3.

**Corollary 2.** The [directional theorem](../slope-obstruction/directional.md)
bounds the center by $E<M(\log E)^6$ if the three points generate rank
at most two. Its rank-one alternative is now empty. A dependent triple
has rank exactly two and satisfies exactly one primitive relation
$\sum m_jP_j=O$ up to torsion.

**Lemma (terms of one sequence).** Let $T>0$ be a squarefree integer,
$E_T:y^2=x^3-T^2x$ and $G\in E_T(\mathbf Q)$ of infinite order. Let
$0<l_1<\dots<l_k$ be integers with $k\ge2$, and let
$c_0,\dots,c_k$ be integers with $c_k$ nonzero and squarefree. Then
$$
 \sum_{r=1}^k c_r\,x([2l_r]G)\ne c_0 .
$$

## 1. Reduction to multiples of one point

Multiply the grid by a rational square to make $E,A,B$ integers.
Replacing $A$ by $-A$ changes neither the curve nor the set of three
points, so take $A>0$ and write $A=Tf^2$ with $T>0$ squarefree and
$f\ge1$. The map $(x,y)\mapsto(x/f^2,y/f^3)$ is an isomorphism
$\mathcal E_A\to E_T$ over $\mathbf Q$. The images of the three points
have abscissas
$$
 x_j=\frac{E+jB}{f^2},\qquad x_{-1}+x_1=2x_0 ,                 \tag{1}
$$
pairwise distinct since $B\ne0$.

* The torsion subgroup of $E_T(\mathbf Q)$ is the group of points of
  order dividing two, with abscissas $0,\pm T$. Since $E+jB$ and
  $E+jB\pm A$ are nonzero, each $P_j$ has infinite order.
* A rational point of $y^2=x(x-T)(x+T)$ is twice a rational point if
  and only if $x$, $x-T$ and $x+T$ are rational squares. Here they
  are the entries $E+jB$ and $E+jB\mp A$ divided by $f^2$. Hence
  $P_j=[2]Q_j$ with $Q_j\in E_T(\mathbf Q)$.

Suppose the three points generate a subgroup $H$ of rank one. Let
$\Lambda$ be the set of rational points some positive multiple of which
is in $H$. It contains the torsion, and $\Lambda$ modulo torsion is a
finitely generated torsion-free group of rank one. Choose $G\in\Lambda$
generating that quotient. Each $Q_j$ is in $\Lambda$, so
$Q_j=[l_j]G+\tau_j$ with $\tau_j$ of order dividing two, and
$$
 P_j=[2l_j]G,\qquad l_j\in\mathbf Z\setminus\{0\}.              \tag{2}
$$
The abscissa depends only on $|l_j|$, so the three absolute values
are distinct. By (1) and (2), the Lemma with $k=3$, coefficients
$1,1,-2$ in the appropriate order and $c_0=0$ is contradicted. The
coefficient at the largest index is $1$ or $-2$, hence squarefree.
This proves the Theorem. For the other direction exchange the roles
of $A$ and $B$.

Corollary 1 follows since a subgroup has rank at most that of the
whole group, and $\mathcal E_A\simeq E_T$.

## 2. Proof of the Lemma

For $n\ge1$ write $x([n]G)=A_n/B_n$ in lowest terms with $B_n\ge1$.
On this integral model $B_n$ is a perfect square. A primitive divisor
of $B_n$ is a prime dividing $B_n$ and no $B_m$ with $0<m<n$.

**Input.** For even $n>2$ the term $B_n$ has a primitive divisor.
This is the case $a=-T^2$ of [Voutier and Yabuta, Theorem 1.3][VY],
which needs $a$ fourth-power-free, that is $T$ squarefree. It is also the even
case of Ingram's theorem as stated in [VY, Theorem 1.2][VY]: a term
on a congruent number curve without a primitive divisor has index
two or odd index.

Put $n=2l_k\ge4$ and let $\ell$ be a primitive divisor of $B_n$.
Then $v_\ell(x([n]G))\le-2$, and $v_\ell(c_k)\le1$ since $c_k$ is
squarefree, so the top term has negative valuation. For $r<k$ the
index $2l_r$ is smaller than $n$, so $\ell\nmid B_{2l_r}$ and those
terms are $\ell$-integral, as is $c_0$. The sum cannot equal $c_0$.

## 3. Small squarefree parts of a step

Use the standard two-isogeny descent with kernel generated by
$(0,0)$ on $y^2=x^3-n^2x$. Denote the images under the abscissa
maps on this curve and its isogenous curve $y^2=x^3+4n^2x$ by
$H,H'$ respectively. Thus $2^{\mathrm{rank}}=|H||H'|/4$.
For $y^2=x^3+bx$ the identity maps to 1, $(0,0)$ maps to $b$
modulo squares, and a nonzero abscissa $d u^2/v^2$ in lowest
square class requires
$$
       w^2=d u^4+(b/d)v^4,\qquad \gcd(u,v)=1 .
$$
Here $d$ is a signed squarefree divisor of $b$. On the second
curve $d$ is positive. Hence $H'\subseteq\{1,2,p,2p\}$, and
$H$ contains $-1,n$ from the rational two-torsion.

* For $n=p$ we have $|H|=4$. If $p\equiv3,7\bmod8$, the
  class $p$ on the second curve would require
  $w^2=p(u^4+4v^4)$, impossible since $-1$ is a nonsquare
  modulo $p$. For $p\equiv5\bmod8$, the class 2 would require
  $w^2=2u^4+2p^2v^4$. Reduction modulo $p$, dividing by $p^2$
  first if $p\mid u$, makes 2 a square. Thus $|H'|\le2$.
* For $n=2p$ the class 2 on the second curve would require
  $w^2=2u^4+8p^2v^4$, impossible modulo 16. If
  $p\equiv3,7\bmod8$ the class $p$ is also impossible since
  $u^4+16v^4\equiv0\bmod p$ would again make $-1$ a square.
  Then $|H'|=1$ and $|H|\le8$. For $p\equiv5\bmod8$, the
  class 2 on the first curve would give
  $w^2=2u^4-2p^2v^4$, making either 2 or $-2$ a square
  modulo $p$. Hence $|H|=4$ and $|H'|\le2$.

In all cases the rank is at most one.

## 4. A second route with a finite check

The Theorem also follows from the earlier and weaker bound of
[Everest, Mclaren and Ward][EMW], Theorem 2.2 in the arXiv version,
which gives a primitive divisor for all even $n>10$. Then the largest
of the three $|l_j|$ is at most five.

Put $G'=[2]G$ and $s=x(G')/T$. Scaling to $y^2=x^3-x$ over
$\mathbf Q(\sqrt T)$ shows $x([l]G')/T=R_l(s)$, where $R_l$ is the
rational function giving the abscissa of $[l]P$ from that of $P$ on
$y^2=x^3-x$. Equation (1) becomes
$$
 R_a(s)+R_c(s)=2R_b(s),\qquad \{a,b,c\}\subset\{1,\dots,5\}.    \tag{3}
$$
There are ten index sets and three choices of the middle index $b$.
The script [check.gp](check.gp) builds $R_1,\dots,R_5$ from division
polynomials and compares them with PARI's group law at 60 rational
points. Both sides have degree at most 25, so this proves the five
identities. It then lists the rational roots of all 30 numerators,
of degrees 12 to 48. The only rational roots are $s=0,\pm1$, for the
index set $\{1,3,5\}$. Those are the abscissas of the points of order
two, whereas $G'$ has infinite order. Run `gp -q check.gp`; it ends
with `PASS`.

## 5. Remaining cases

1. **Rank two.** Write $d_j(\ell)$ for the exponent of a prime $\ell$
   in the denominator of $x_j$. The only consequence of (1) used above
   is the following pattern. For odd $\ell$ the maximum of
   $d_{-1},d_0,d_1$ is attained at least twice, and for $\ell=2$ one
   has $d_{-1}=d_1\ge d_0$. In rank two the points are
   $[a_j]G_1+[b_j]G_2$ up to torsion, with index vectors spanning
   rank two. Excluding this case in the same way needs a prime
   violating the pattern, for instance one dividing the denominator
   of exactly one of three terms of an elliptic net. No such
   statement is proved here, and we know of none in the literature.
   The directional bound $E<M(\log E)^6$ remains the available
   all-height restriction in rank two.
2. **A dependent pair.** If only two of the points are commensurable,
   say $P_a=[2l]G$ and $P_b=[2m]G$ with $0<l<m$, the third abscissa
   is not a term of the same sequence and the Lemma does not apply.
   The method gives only this: each odd primitive divisor $\ell$ of
   $B_{2m}$ divides $f$, the full power $\ell^{2v_\ell(f)}$ divides
   the entry $E+aB$, and $\ell$ divides the denominator of the third
   abscissa. This contradicts nothing.
3. **Existence.** Rank at least two on both curves is a necessary
   condition. Independent triples on both curves are not excluded.

[VY]: https://arxiv.org/abs/1009.0872
[EMW]: https://arxiv.org/abs/math/0409540
