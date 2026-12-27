# A seventh-multiple obstruction

**Lemma.** For $s\in\mathbb Q$ with $0<|s|<1$, neither of
\[
  f(s)=w^2,\qquad f(s)=-7w^2,\qquad
  f(s)=1-24s^2+80s^4-64s^6
\]
is possible over $\mathbb Q$.

The two signs are needed because a seventh-multiple factor of a
square cosine quotient can share a prime with the preceding factor.
The identity is
\[
 \frac{\cos(7\phi)}{\cos\phi}=f(\sin\phi),\qquad
 \frac{\sin(7\phi)}{\sin\phi}=-f(\cos\phi).
\]
The following proof uses an elliptic quotient for each square class.
It includes the descent so that the rank assertions do not depend on
a database search or a numerical rank calculation.

## 1. The quotients

Direct substitution gives the following implications.

| Condition | Point $(x,y)$ | Curve |
|---|---|---|
| $f(s)=w^2$ | $(1/(4s^2)-2,w/(8s^3))$ | $E_1: y^2=x^3-7x-7$ |
| $f(s)=-7w^2$ | $(28s^2-12,49w)$ | $E_2: y^2=x^3+x^2-114x-127$ |

We prove $E_1(\mathbb Q)=\{O\}$ and
$E_2(\mathbb Q)=\{O,(16,\pm49)\}$. The latter abscissa would give
$s^2=1$.

## 2. A common cubic field

Let $t^3-t^2-2t+1=0$ and $K=\mathbb Q(t)$. The polynomial has no
rational root, discriminant $49$, and one real root in each of
$(-5/4,-6/5),(2/5,1/2),(7/4,2)$. The two cubics on the right in
Section 1 have respective roots in $K$
\[
 \rho_1=t^2+t-2,\qquad \rho_2=2-7t.
\]
Substitution verifies both. Each generates $K$ since neither is
rational and the degree is prime. Their polynomial discriminants are
$7^2,7^8$ respectively.

By the Minkowski ideal-class bound every ideal class of $K$ contains
an integral ideal of norm at most
$3!\sqrt{|\operatorname{disc} K|}/3^3\le14/9$. Thus the class number
is one, and field discriminant 1 is impossible by the same bound.
Consequently $\mathcal O_K=\mathbb Z[t]$. The prime 7 has just one
prime above it, of residue degree one, since the polynomial of $t$
reduces to $(T-5)^3$ modulo 7.

Order the embeddings by increasing $t$. The units $-1,-t,t-1$ have
signs $(-,-,-),(+,-,-),(-,-,+)$. They give all eight signatures,
which by Dirichlet's unit theorem exhaust the unit group modulo
squares. The $\rho_1$ conjugates increase in this order, as is seen
from the isolating intervals, and the $\rho_2$ conjugates decrease.

## 3. Descent and the check at 2

Take any affine rational point on $E_i$ with $x=A/B^2$ in lowest
terms. The square denominator follows from the monic integral cubic
by considering negative valuations. The norm of
$\alpha=A-B^2\rho_i$ is $(B^3 y)^2\ne0$. At each rational prime
dividing the norm, only one prime of $K$ divides $\alpha$ and its
residue degree is one. For 7 we already saw this. Otherwise $B$ is
a unit there and $\rho_i$ must reduce to $A/B^2$.
Since $\mathbb Z[\rho_i]$ has index a power of 7, this specifies a
unique linear factor at the prime in question. Thus all ideal
valuations of $\alpha$ are even.

By the class number and the unit signatures, $\alpha$ is a square
unless its signs are mixed. Since $x$ lies either above all three
real roots or between the least and the middle, the mixed case gives
\[
  \alpha=u_i\gamma^2,\qquad u_1=-t,\quad u_2=t-1,\qquad
  \gamma\in\mathcal O_K.
\]
Here the ordering of the conjugates is essential.

Reduce modulo 4 in the basis $1,t,t^2$. The pair of coefficients
of $t,t^2$ on the left is $(0,0)$ for $B$ even and respectively
$(3,3),(3,0)$ for $B$ odd. The right side needs only the residues of
$\gamma$ modulo 2. For the seven nonzero residues, the following
pairs result from $t^3=t^2+2t-1$.

| $\gamma\bmod2$ | $-t\gamma^2$ | $(t-1)\gamma^2$ |
|---|---|---|
| $t^2$ | $(3,0)$ | $(0,1)$ |
| $t$ | $(2,3)$ | $(2,0)$ |
| $t+t^2$ | $(3,1)$ | $(0,1)$ |
| $1$ | $(3,0)$ | $(1,0)$ |
| $1+t^2$ | $(2,2)$ | $(1,1)$ |
| $1+t$ | $(1,1)$ | $(1,2)$ |
| $1+t+t^2$ | $(2,1)$ | $(3,3)$ |

There is no match in either column. A zero residue for $\gamma$
would make $\alpha$ zero modulo 4, impossible also for even $B$
because then $A$ is odd.

Thus $x-\rho_i$ is a square in $K$ in every case. This makes the
point divisible by 2 over $\mathbb Q$. Explicitly take the three
conjugates $r_j$ of a square root and choose the common sign so
$\prod r_j=-y$. Put $h=\sum_{j<k}r_jr_k$ and $l=\sum_jr_j$.
Then $(x+h,-y-lh)$ is a rational half. The coordinates are symmetric,
and substitution in the tangent formula proves the doubling assertion.
This is the usual [halving formula](https://arxiv.org/abs/1702.02255)
with Galois-invariant symmetric functions.

By finite generation the two rational groups now have rank zero.
At the good primes $3,5$ the point counts are $1,5$ on $E_1$ and
$3,3$ on $E_2$, by substitution of all residues in the two cubics.
Injectivity on prime-to-residue-characteristic torsion makes the
first group trivial and bounds the second by 3. The displayed
points on $E_2$ attain the bound, proving the lemma.
