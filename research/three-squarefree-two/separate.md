# Two fully shared powers on different lines

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

Let $x=c$ or $d$ in a primitive proper grid. Write
$x=MQR$ with $Q,R$ powers of two distinct primes, both
coprime to $M$. Suppose $Q$ divides $G_i$ and $R$ divides
$G_j$ for different lines $i,j$ at $x$. The cofactor $M$ is
arbitrary. As usual $G_i=(x,z_i)$ and $w_i=(\pm z_i+\sqrt2 y_i)/x$.

**Theorem.** For fixed $M$ the number of such grids is at most
$$
        \mathcal B(M)=
        \exp\!\left(O\left(\frac{\log(3M)}{\log\log(3M)}\right)\right).
$$
There are also explicit height bounds,
$$
 \begin{array}{ll}
  QR<192M^6 & \text{for two sides},\\
  QR<36864M^{12} & \text{for a side and a diagonal}.
 \end{array}
$$
This completes the [other placements](ratios.md#2-removing-one-or-two-prime-powers)
of two powers that are free or shared in full. The proof here
uses only a divisibility and two binary norm equations.

## 1. A fixed product

Let $k$ be the third line. Orient $w_i,w_j$ so that the orders
of $w_i,w_k$ are opposite above the prime of $R$, and those of
$w_j,w_k$ are opposite above the prime of $Q$. This is possible
since $w_i$ has order zero above $Q$ and $w_j$ above $R$.
Then
$$
                   h=w_iw_jw_k,\qquad S=w_iw_j,\qquad V=w_i/w_j
$$
have norms $-1,1,1$. The denominator of $h$ divides $M^3$.
By the [product bound and unit exclusion](../progression-extension/three-whole.md#2-the-product-of-the-three-elements-is-never-a-unit)
both $h$ and $1/h$ lie below $(1+\sqrt2)^3$, and $h$ is
not a unit. Thus
$$
                E=M^6(6-h^2-h^{-2})\in\mathbf Z,\qquad
                          0<|E|<192M^6.                          \tag{1}
$$
Indeed the expression in parentheses is rational and would vanish
only at the positive units $(1+\sqrt2)^{\pm1}$. For the size use
$(1+\sqrt2)^6+(1+\sqrt2)^{-6}=198$.
There are at most $\mathcal B(M)$ choices of $h$ by the
[ideal-order count](ratios.md#1-three-types-of-genus-three-curves)
with norm sign fixed.

Write $S=(A+B\sqrt2)/D$ in lowest terms, $D>0$. At each prime
of $Q,R$ exactly one factor of $S$ is a unit, the other has
orders equal to the positive and negative exponents. Thus
$$
               QR\mid D,\qquad D\mid M^2 QR,\qquad
                 A^2-2B^2=D^2,\qquad (A,D)=(B,D)=1 .
$$
Here $D$ is odd, and the coprimalities follow from minimality
and the norm. In particular $A>0$ and $B\ne0$.

## 2. One coordinate divides the fixed integer

Put $\epsilon=1$ for two sides. In the mixed case take $i$
on the side, $j$ on the diagonal, and $\epsilon=-1$.
Expanding the corner identity gives
$$
 (S+\epsilon/S)(V+\epsilon/V)
          =6+\epsilon(w_k^2+w_k^{-2}).
$$
Using $w_k=h/S$ therefore gives
$$
       6-h^2-h^{-2}=(S+\epsilon/S)
               \left(V+\epsilon/V-h^2/S-\epsilon S/h^2\right). \tag{2}
$$
We claim $A\mid E$ for $\epsilon=1$, and $B\mid E$ otherwise.
Take a prime $\ell$ of the indicated coordinate. It is prime
to $D$ and therefore to $QR$. At every place above $\ell$
the element $S$ is a unit. Normalize orders by $v(\ell)=1$,
also for the ramified prime 2. With $m=v_\ell(M)$ the absolute
orders of $V$ are at most $2m$. Those of $h=S w_k$ are at
most $m$. Hence the bracket in (2) has order at least $-2m$.
The other factor is $2A/D$ or $2\sqrt2 B/D$ respectively.
Multiplication by $M^6$ proves the claim at every such prime.

## 3. Recovering the grid

For two sides, $0<D\le A\le |E|$ proves the height bound.
For each positive divisor $A$ of $|E|$, the possible
$D+B\sqrt{-2}$ divide $A^2$ in the norm Euclidean ring
$\mathbf Z[\sqrt{-2}]$, since $D^2+2B^2=A^2$.
There are only two units and at most two primes over each
rational prime, giving at most $\mathcal B(M)$ possibilities.
Indeed the elementary divisor estimate used for $h$ applies to
every nonzero integer of size $O(M^{12})$.

In the mixed case, $B$ is a nonzero signed divisor of $E$.
Use $(A-D)(A+D)=2B^2$ with both factors positive, so
$D<B^2$ and there are again at most $\mathcal B(M)$ choices.

Finally $S$ and $h$ give $w_k$. The first factor in (2) is
nonzero, so the corner identity gives $V+\epsilon/V$, with
at most two choices for $V$. Positivity recovers $w_i,w_j$
from $S,V$. Their signed endpoint ratios are
$(w_a-w_a^{-1})/2$ for $a=i,j,k$. These determine the grid
up to scale and boundedly many permutations, and primitivity
fixes the scale. The product of a fixed number of bounds
$\mathcal B(M)$ is still of that form.
