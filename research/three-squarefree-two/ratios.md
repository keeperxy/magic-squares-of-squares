# A fixed denominator and the three-prime count

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
Let $x=c$ or $d$ be a large coefficient corner in a primitive
proper grid of nine squares. Use $w_i=(\pm z_i+\sqrt2\,y_i)/x$
as in the [orientation argument](README.md#1-the-free-power-and-the-signs).
Signs may be chosen independently. The denominator of an element of
$K=\mathbf Q(\sqrt2)$ is the smallest positive integer clearing its
two coordinates. Write
$$
          \mathcal B(M)=\exp\!\left(O\left(\frac{\log(3M)}
                                      {\log\log(3M)}\right)\right).
$$
In particular $\mathcal B(M)\ll_\epsilon M^\epsilon$ for each $\epsilon>0$.

**Theorem.** Fix $M\ge1$. The number of grids admitting any of
the following is bounded by $\mathcal B(M)$.

1. A quotient $C=w_i/w_j$ with denominator dividing $M$, $i\ne j$.
2. A nonunit $C=w_iw_j/w_k^2$ with denominator dividing $M$,
   where $i,j,k$ are distinct.
3. An individual $C=w_i$ with denominator dividing $M$. This
   denominator is $x/G_i$, where $G_i=(x,z_i)$.

There is no restriction on the number of primes in $x$ or on their
multiplicities. In particular, on any sequence of pairwise distinct
grids, **every** such quotient has denominator tending to infinity.
The bound counts grids and does not bound their heights effectively.

**Three-prime consequence.** Suppose $x$ has exactly three distinct
prime divisors, and for each prime its power in the product of the
three progression gcds is either zero or its entire power in $x$.
This includes every squarefree $x=pqr$. For fixed value $P$ of the
smallest of the three prime powers there are at most $\mathcal B(P)$ grids.
Consequently the number with $x\le Y$ is
$$
                         O_\epsilon(Y^{1/3+\epsilon}).            \tag{1}
$$
For two shared powers the [sharper count](count.md) is available.
The [larger sieve](all-three.md) gives the same exponent $1/3$
as in (1) even with arbitrary partial sharing at the three primes.

## 1. Three types of genus-three curves

Every $C$ in the theorem is positive of norm $\pm1$ with
$C,C^{-1}<100$. For any denominator dividing $M$ the orders
are zero outside $M$. At a split rational prime dividing $M$
they are opposite and of absolute value at most its multiplicity
in $M$. All other finite orders vanish. Therefore there are at most
$$
       O\!\left(\prod_{p^e\parallel M}(2e+1)\right)=\mathcal B(M)
$$
choices. For fixed orders and norm sign the choices differ by powers of $3+2\sqrt2$.
For the product estimate, primes exceeding $\sqrt{\log M}$ have
total multiplicity at most $2\log M/\log\log M$ for large $M$,
and $2e+1\le3^e$. The remaining $O(\sqrt{\log M})$ primes each
contribute $O(\log\log M)$ to the logarithm.

For the first type fix $C=w_i/w_j$. Necessarily $C\ne1$ by
distinctness. Write $w=w_j$ and let $v$ be the element on the
remaining line. When the chosen pair includes the diagonal, take
it as $j$, replacing $C$ by $C^{-1}$ if needed. The corner
identity gives
$$
 v^2+v^{-2}=a w^2+b w^{-2}+c,\qquad
 (a,b,c)=
 \begin{cases}
 (1+C^2,1+C^{-2},-6) & \text{two sides},\\
 (1-C^2,1-C^{-2}, 6) & \text{a side and the diagonal}.
 \end{cases}
$$
Thus $Y_0=w^2(v^2-v^{-2})$ satisfies
$$
 Y_0^2=\big(aw^4+(c-2)w^2+b\big)\big(aw^4+(c+2)w^2+b\big).     \tag{2}
$$
Here $ab\ne0$. The two quartics have no common root, and a
repeated root would force $ab=4$ or $16$. In the second case
of the table $ab<0$. In the first, $ab=2+C^2+C^{-2}$, and the
exceptional values require $C=1$ or $C=2\pm\sqrt3$, all excluded
since $C\ne1$ and $C\in K$. Hence (2) has eight simple branch
points and genus three. The splitting field has degree a power of
two, by solving for $w^2$ then taking square roots. Given a point
from a grid, $v^2$ is recovered by adding the sum and difference
of $v^2,v^{-2}$. Positivity gives $v$ and primitivity fixes the
scale as in the [earlier reconstruction](count.md#1-eliminating-the-unshared-power).

For the second type the curves are precisely (4) and (5) of that
same argument, according as $k$ is a side or the diagonal. Their
construction, genus calculation and reconstruction only use that
$C$ is positive of norm one and is not a unit. Again the branch
points split in an extension of degree a power of two.

For an individual $C=w_i$ its denominator follows by reducing
$(\pm z_i+\sqrt2\,y_i)/x$ by the gcd. The corner identity again
gives (2) for the two remaining elements $w,v$. For $i=3$ take
both sides as $w,v$, giving $a=b=-1$ and
$c=6+C^2+C^{-2}>8$. For $i$ a side take $w$ on the diagonal,
giving $a=b=1$ and $c=6-C^2-C^{-2}=4-4z_i^2/x^2$. Here
$-4<c<4$ and $c\ne0$ by size and distinctness. In both cases
$ab=1$ and $c\notin\{0,\pm4\}$, so (2) again has eight simple
branch points splitting by successive quadratic extensions.

All three types admit a degree-eight polynomial model integral after
multiplying through by $M^4$ and absorbing the square on the left.
For (4) and (5) first multiply through by $t^4$ as there. In every
case both embeddings of each resulting coefficient are $O(M^4)$,
since $MC$ and $M/C$ are integral and the expressions use at most
fourth powers of $C^{\pm1}$. The [rank argument](count.md#2-a-rank-bound-from-the-branch-points)
thus bounds the Jacobian rank over $K$ by
$O(\log(3M)/\log\log(3M))$. Applying the
[uniform rational-point bound](count.md#3-counting-grids) and
multiplying by the number of choices of $C$ proves the theorem.

## 2. Removing one or two prime powers

For fixed $M_0$ there are at most $\mathcal B(M_0)$ grids with
$$
                  x=M_0 q^e,\qquad q\nmid M_0
$$
as the prime $q$ and exponent $e>0$ vary. Indeed at $q$ at
least two lines are locally primitive by the
[corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner).
Orient these two to have equal orders. Their quotient has denominator
dividing $M_0^2$, since its orders over $q$ cancel, and all remaining
absolute orders are bounded by twice the corresponding exponent of
$M_0$. Apply the first part of the theorem with $M=M_0^2$.
The third line may have any sharing at $q$.

Call a prime of $x$ free if it divides none of the three gcds.
If $x=M_0 QR$ with $Q,R$ powers of distinct free primes occurring
to their full exponents, there are at most $\mathcal B(M_0)$ grids for
fixed $M_0$. This permits arbitrary partial sharing at $M_0$.

Indeed orient all three lines to agree at $R$. At $Q$, some
two of their three orders have the same sign and hence are equal.
The corresponding quotient has denominator dividing $M_0^2$,
since its orders cancel over $Q,R$ and any remaining order has
absolute value at most twice the corresponding exponent in $M_0$.
Apply the first part of the theorem with $M=M_0^2$.

The same $\mathcal B(M_0)$ bound holds with $R$ free and $Q$ fully
shared on a line $k$, still allowing arbitrary sharing at $M_0$.
Orient at $R$. Equal orders at $Q$ on the other two lines $i,j$
give a quotient as before. For opposite orders put
$C=w_iw_j/w_k^2$. Its denominator divides $M_0^4$, so only the
unit case remains.

If $C$ is a unit, the three local orders satisfy $d_i+d_j=2d_k$
at every prime. Two absolute orders equal the full exponent.
The third cannot be strictly between zero and that exponent, as
none of the three orders could then be the average of the others.
Thus every prime power is either free with all orders equal, or
fully shared on line $k$ with opposite orders on the other two.
In particular any partial sharing at $M_0$ excludes a unit.

Put $G=G_k$ and $J=x/G$. The
[unit calculation](README.md#3-opposite-orders-twice-on-one-line)
applies through the side case $m=2$, now with arbitrary coprime
$G,J$. Indeed the same coprimalities hold prime by prime by the
orders just found. Thus the only remaining possibility has
positive coprime coordinates $C_0,H$ satisfying
$$
       J^2=2H^2-C_0^2,\quad 1/2<C_0/H<2,\quad
                   G^2\mid C_0H,\quad C_0H/G^2\mid35 .
$$
The final divisibility follows from the two gcd bounds there,
since after dividing out $G^2$ the remaining product divides
$b^2-a^2$ in that notation. One coordinate is coprime to $Q$
and hence divides $35M_0^2$. This gives $\mathcal B(M_0)$ choices
for that coordinate. If $H$ is fixed, $J+C_0\sqrt{-1}$ divides
$2H^2$ in the Gaussian integers. If $C_0$ is fixed, $J+H\sqrt2$
divides $C_0^2$ in $K$'s integer ring, and $H<2C_0$ bounds both
real absolute values by a constant times $C_0$. Since their product
is $C_0^2$, only boundedly many unit translates occur per ideal.
In either principal ring the number of ideal divisors is
$\mathcal B(M_0)$ by the same product estimate as in §1, with
at most two primes over each rational prime. Hence there are
$\mathcal B(M_0)$ possible $J\ll M_0^2$. The individual-element
bound at $w_k$ with denominator $J$ finishes this case.

Finally, if $Q,R$ are both fully shared on the same line $k$,
then $x/G_k$ divides $M_0$, giving the bound immediately.

If the two powers are fully shared on **different** lines the
[coordinate divisibility](separate.md) gives the same conclusion.
Together these cases allow any two powers to be removed provided
neither of them is strictly partially shared.

## 3. Fixing the smallest of three prime powers

Write $x=PQR$, with $P$ the smallest power. Under the hypotheses
of the three-prime consequence §2 applies directly with $M_0=P$,
removing $Q,R$. This gives the asserted bound for fixed $P$.
As $P\le Y^{1/3}$, summation gives (1).

It follows in particular that for every fixed $M_0$ and **any**
number of prime divisors in $M_0$, one may vary $Q,R$ and
their exponents simultaneously in §2. The bound counts the
union of the grids over those choices.
