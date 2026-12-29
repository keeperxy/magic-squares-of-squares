# A compulsory residue after Vieta replacement

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [one-balanced indices](bounds.md#1-indexing-the-comparisons)
and suppose $m=1$. The argument below concerns $z$ a corner.
There is no sign condition or bound on block multiplicities.

* For an omitted edge, $e>P^{19/4}/7$. This bound also holds when
  $z$ is an edge.
* For an omitted corner and $z$ the other corner, $e>P^9/20$.
  If $z$ is an edge the general height recurrence alone gives
  $e>P^8/100$.

The point is that the first two new Vieta vertices cannot have the
minimum height $\log P$ allowed by the order bound. After removing
their $P$ parts both have a prescribed residue at $p$ and neither
can equal that residue.

## 1. Orientation

Use the [physical phases](advance.md) with $z=a$. Choose a second
ordinary index $j$, the ordinary edge $c$ for an omitted edge $d$,
or either edge for an omitted corner $b$. In the second case we
may assume $j=d$ by negating $b$. Take $l$ the third ordinary slot.
Order the slots as
$$
       (z,o,l,j)=(a,d,b,c)\quad\text{or}\quad(a,b,c,d).
$$
Orient the full direction indexed by $l$ to have signs $s$
agreeing with the balanced row $r$ at $j$, disagreeing at $z,l$.
This follows directly from the indices since $r$ restricts the
direction indexed by $z$. Use $w_i=s_i W_i^{s_i}$, numbered
$0,1,2,3$ in the new order. Their imaginary parts are unchanged,
and they are rational Gaussian circle squares.

Use the [Vieta projection](../near-full/vieta.md#1-centering-the-four-phases)
$$
 \tau^2=\frac{w_0w_3}{w_1w_2},\qquad
 U=\tau w_1/w_0,\qquad V=\tau w_2/w_0 .
$$
At the place $\pi$ above $p$ where $W_i^{r_i}$ have poles
on the ordinary slots, the orders of the $w_i$ are $2k,0,2k,-2k$.
Thus $\tau,U,V$ have poles of orders $k,3k,k$ respectively.
In the row basis multiplied by $s$ the exponent signs for
$\tau^2,U^2,V^2$ are $+--+,-+-+,--++$, respectively.
They correspond to the missing direction and those indexed by
$z,j$, up to orientation. In particular with $h$ the log norm
of the reduced Gaussian denominator and $g=\log P$, we have
$$
       h(\tau)=g,\qquad h(U)=3g+4\log Q_z,\qquad
       h(V)=g+4\log Q_j.                                         \tag{1}
$$

## 2. Two replacements

With $t=\tau$, let $F(U,V)$ be the projected equation multiplied
by $UVt$. Explicitly take $p_i=1,U/t,V/t,UV$ in that order and
$F=UVt\sum_{i\ne j}d_{ij}p_i/p_j$ with the minors of the columns
$(1,1),(1,-1),(-1,0),(0,-1)$ reordered as above. Then $F=0$ on
the grid. For the edge and corner omissions respectively this is
$$
\begin{aligned}
 F_E={}&U^2(-V^2t+Vt^2+V+t)+U(V^2t^2+2V^2-2t^2-1)
            -V^2t-Vt^2-V+t,\\
 F_C={}&U^2(V^2t-Vt^2+2V-t)+U(V^2t^2-V^2+t^2-1)
            +V^2t-2Vt^2+V-t .
\end{aligned}
$$
Replace $V$ first by the other root $V'$ and then $U$ by $U'$
with $V'$ fixed. The [nonvanishing and height proof](../near-full/vieta.md#2-the-second-root-always-exists)
applies since $t$ has a pole. Both replacements stay on the
rational Gaussian circle.

Put $v=tV'$, $u=tU'$, and put $\sigma=1$ for $F_E$, $-1$ for
$F_C$. At $\pi$,
$$
                     v\equiv -1,\qquad u\equiv\sigma
                          \pmod{\pi^{2k}} .                       \tag{2}
$$
Indeed in the quadratic in $V$ the leading and constant
coefficients have order $-7k$ from $\mp U^2t$, $\pm U^2t$.
Thus $V'$ has order $k$ by the product of the roots. In
$F(U,v/t)/(U^2t)$ reduction to this precision gives $\pm(v+1)$.
For the quadratic in $U$ the linear coefficient now has order
$-2k$ and the constant order $-k$, since $v\equiv-1$.
As $U$ has order $-3k$, $U'$ must have order $k$ by the reciprocal
sum of the roots. In $F(u/t,v/t)/t$ the leading expressions are
$-2u-v+1$ and $u-2v-1$, giving (2).

Neither congruence is equality. For $F_E$ direct factorization gives
$$
 F_E(U,-1/t)=-2(U+t^3)(Ut-1)/t^2,\qquad
 F_E(1/t,V)=(V-t^3)(Vt+1)/t^2 .
$$
For $F_C$ we get
$$
 F_C(U,-1/t)=(t^3-U)(Ut+1)/t^2,\qquad
 F_C(-1/t,V)=2(V-t^3)(Vt+1)/t^2 .
$$
Thus $v=-1$ would force $U=\pm t^3$ by its order, contradicting
(1) since $Q_z>1$. And $u=\sigma$ would force $v=-1$ by the order
of $V'$.

## 3. Recovering a power of the missing vertex

For a rational Gaussian circle point $x\ne\pm1$ congruent to
$\pm1\bmod\pi^{2k}$, one has $h(x)\ge4g-\log2$.
Indeed write $x=\alpha/\bar\alpha$ with coprime integer
coordinates of $\alpha$. One is divisible by $P^2$ and both are
nonzero. At most one factor of norm two cancels. In (2) the
opposite unit is also impossible by reduction. The denominator
norms of $u,v$ are supported away from $p$, so
$$
     h(V')=g+h(v)\ge5g-\log2,\qquad
     h(U')=g+h(u)\ge5g-\log2 .
$$
The [upper recurrence](../near-full/vieta.md#3-bounded-second-differences)
with $S=g+\log5$ gives
$$
 h(V')\le2h(U)-h(V)+2S,\quad h(U')\le3h(U)-2h(V)+6S .
$$
Substituting (1) yields both inequalities
$$
 \boxed{\quad Q_z^8\ge\frac{Q_j^4}{50P^2},\qquad
              Q_z^{12}\ge\frac{Q_j^8}{2\cdot5^6 P^8}.\quad}       \tag{3}
$$

## 4. Consequences

For an omitted edge take the negative relative corner sign, since
the [positive case](bounds.md) already gives $e>P^{21/4}/4$.
When $z$ is a corner, $Q_j>P^2/\sqrt2$ by the corner comparison.
Thus (3) gives $Q_z>P^{3/4}/200^{1/8}$. Now
$e>P^4 Q_z/3$ by [the edge bound](advance.md#3-an-edge-and-a-gaussian-integer-quotient).
For $z=c$ instead, (6) there gives
$e>P^5/(1+\sqrt2)^2$. This proves the claimed edge bound.

For an omitted corner with $z=a$, if the two balanced edge signs
agree then $G>P^8/2$ by [the product congruence](advance.md#2-a-corner-and-a-sixth-order-cancellation)
since $B_a=1$. Otherwise $G>P^6/(2\sqrt2)$ and one $Q_j>P^4/2$
by [the two comparisons at $a$](bounds.md#1-indexing-the-comparisons).
The second bound of (3) gives $Q_z>P^2/(2^9 5^6)^{1/12}$
and the result follows.

For an omitted corner with $z$ an edge take the larger of the other
two blocks as $Q_j$, so $Q_j\ge\sqrt G$. With $U,V$ the vertices
indexed by $z,j$ one still has (1) and the upper recurrence.
Here simply use $h(U')\ge g$ by the
[order bound for all iterates](../three-near-full/README.md#3-keeping-the-gap-contribution-throughout-vieta-iteration).
This gives
$$
         Q_z\ge Q_j^{2/3}/(P\sqrt5)\ge G^{1/3}/(P\sqrt5).
$$
Thus $e=PGQ_z\ge G^{4/3}/\sqrt5>P^8/100$ by $G>P^6/14$.
