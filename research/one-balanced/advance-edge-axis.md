# An outer product at a balanced edge with edge index

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** Use the [one-balanced hypotheses](README.md) with
$d$ omitted, $m=1$ and $z=c$ in the [usual indices](bounds.md).
Thus the balanced row agrees up to orientation with the restriction
of the full row indexed by $c$. Write
$$
      X=Q_c,\qquad Y=Q_a Q_b,\qquad e=PXY,\qquad P=p^k .
$$
The following estimates hold without conditions on the full blocks.
$$
         \boxed{\quad P^{32}<2^{62}Y^6,\qquad
                  X^6\le 6\cdot 5^4 P^2 Y^4.\quad}                \tag{1}
$$

There is a specific choice of outer product. Choose step $b$ if the
missing full direction has equal signs at $c,d$, and step $a$
otherwise. In the latter case exchange $a,b$ and negate $d$.
Suppose each of $Q_a,Q_b$ consists of just one prime power.
Then the product of the two outer progression gcds for this step
is **nonsquare**, with only the following possible exceptions:
$$
       P\in\{73^2,89^2,113^2\},\qquad e<2^{133},
       \qquad eT=Y^2
$$
for the choice of axial signs in §3. These conditions must hold
simultaneously. The conclusion also applies with several primes
per direction under the common sign condition in §3.
There is no sign condition involving the balanced prime.

## 1. Removing $X$ from the trace sum

Use the cases 'edge' and 'positive' of the
[edge calculation](advance-edge.md). Set the exponent of $w$ to
zero. This removes $X$ completely, since $X_c=1$, the two full
phases $X_a,X_b$ have block products $Q_b,Q_a$ respectively,
and $Z$ occurs only through $w$. Use $N=6$, depth 9,
order 16 and bit bound 62. The same proof now gives a nonzero
integer divisible by $P^{32}$ of absolute value below $2^{62}Y^6$.
Run the [certificate](advance_edge_axis.py) with python-flint 0.9.0
and assertions enabled.
~~~sh
python3 -B advance_edge_axis.py
~~~
The output has the [same columns](advance-edge.md#6-reproduction-and-conclusion).
~~~
edge 325 409 20 80 0 62
positive 325 409 22 160 0 62
~~~
No exceptional residue requires division.

## 2. Three replacements

Use [the orientation](advance-vieta.md#1-orientation) with the
order $(z,o,l,j)=(c,d,b,a)$, orienting the full row indexed by
$b$ to agree with the balanced row at $a$ and disagree at $c,b$.
For the oriented phases $w_i$ numbered from zero put
$$
       t^2=w_0w_3/(w_1w_2),\qquad U=t w_1/w_0,\qquad V=t w_2/w_0 .
$$
At the original place $\pi$ of the ordinary poles, $t,U,V$
have poles of orders $k,3k,k$. Moreover
$V/t\equiv2\bmod\pi^{2k}$, since $w_2,w_0$ have zeros there
and $c/b\equiv2$ to this precision in center-one units.
By orthogonality the respective heights are
$g,3g+4\log X,g+4\log Q_a$, where $g=\log P$.

The minors of the two offset relations in this order give
[the projected equation](advance-vieta.md#2-two-replacements)
$$
 \begin{aligned}
 F={}& U^2(-2t^2V+tV^2+t-V)+U(-t^2V^2+t^2-V^2+1)\\
     &+t^2V-tV^2-t+2V=0 .
 \end{aligned}
$$
Replace $U,V,U$ in succession by the other root, with subscripts
indicating the step. We claim, modulo $\pi^{2k}$,
$$
             tU_1\equiv-1/2,\qquad tV_2\equiv3/2,\qquad
                     U_3/t\equiv1/2 .
$$
Indeed in the first quadratic the constant and linear coefficients
divided by $t^3,t^4$ reduce to $-2,-4$. Use the reciprocal sum
of the roots and $1/U$ of order $3k$. In the quadratic in $V$
the leading and constant coefficients at $U_1$ divided by $t$
reduce to $-1/2,-3/2$ respectively. At $V_2$ in the final
quadratic in $U$ they similarly reduce to $-2,1/2$.
The products of the roots give the last two assertions.

Since $U_3/t$ has absolute value one, $2U_3/t-1$ is nonzero.
Its reduced Gaussian numerator has absolute value at least $P$
and at most three times the absolute value of the denominator.
Thus $h(U_3)\ge 3g-2\log3$ since $t$ is supported over $p$
and $U_3/t$ is a unit there.

Use the [height recurrence](advance-axis.md#4-bounding-the-blocks-and-the-balanced-prime)
with additive terms $2g+2\log5$ in steps one and three and
$2g+\log2$ in step two. For this last improvement the leading
coefficient in $V$ divided by $tU$ is
$-t+U-1/U-1/t$, of absolute value at most $2\sqrt2$.
All three coefficients in $V$ vanish modulo 2 since the squares
of the circle points are 1 modulo 2. This gives the same gain
as in the cited proof. Hence
$$
  3g-2\log3\le4(g+4\log Q_a)-3(3g+4\log X)
                   +12g+8\log5+2\log2 .
$$
Exchange $a,b$ and reverse $d$ to use the same estimate with
$Q_b$. Adding proves the second inequality in (1).

## 3. Consequence for the chosen outer product

In the chosen coordinates the two full directions with opposite
edge signs are precisely the two in $Y$. Indeed the missing
direction and $c$ agree on $c,d$ after orientation. If the
outer product is square use the [axial construction](advance-outer.md#1-which-center-primes-impose-a-sign).
The [factorization for an omitted edge](edge.md#2-two-axes-and-their-outer-gcds)
again gives rational square roots since all extra factors at $P$
are even powers. The two opposite sign pairs prescribe signs on
different square roots. Under the common sign condition within
each such pair this gives $Y^2\mid eT$ with $0<T<2$. Thus
$$
             eT=hY^2,\qquad hY<2PX,\qquad h\in\mathbf Z_{>0}.
$$
By (1),
$$
   h^3 Y<8P^3 X^3/Y^2\le200\sqrt6 P^4<2^9P^4,\qquad
   h^2 X<4P^2 X^3/Y^2<2^8P^3 .
$$
Consequently $P^8 h^{18}<2^{116}$, so $P<2^{29/2}$ and
$e<2^{17}P^8<2^{133}$. This already rules out odd $k$ by the
[earlier finite sieve](sieve.md#5-completed-calculation).

For even $k$ we have $p<2^{29/4}<153$. The
[quartic matching theorem](edge.md#1-statement) gives
$p\equiv1\bmod8$ with $2$ a fourth power at $p$.
Among primes below 153 this leaves $73,89,113$ by reducing
$2^{(p-1)/4}$ modulo each of $17,41,73,89,97,113,137$.
Thus $k=2$. Finally $h\ge2$ would give $P<2^{98/8}<73^2$.
This proves all the stated restrictions.
