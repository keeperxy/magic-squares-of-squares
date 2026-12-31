# Extending the mixed diagonal bound to one twelfth

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [mixed setting](mixed_twelfth.md) at either of the
two largest coefficient corners of a primitive magic grid of
nine distinct positive squares. Suppose the corner root is
$x=p^kq^j=PQ$ with two distinct prime divisors, an incident
side has progression gcd $A=p^g>1$, and the incident diagonal
has progression gcd $B=q^h>1$.

**Theorem.** Under these hypotheses at every height,
$$
                             h/j<1/12 .
$$
Together with [the side bound](mixed_extension.md) this
gives $k>12g$ and $j>12h$ separately.

## 1. Four intervals

Use $\rho=2k/g-1$ and $\sigma=2j/h-1$. The
[earlier diagonal bound](mixed_diagonal.md) gives $\sigma>10$.
Suppose $\sigma\le23$. As in that proof we have $\rho>39$
by [the one-twentieth bound](mixed_double_change.md), and
the only possible sign cases are $\theta=0$ and $1$. From
the signed norm in §1 of the earlier diagonal proof we have
$$
              A^{\rho-1}=p^{2k-2g}<64q^{4j}.              \tag{1}
$$

Use the odd Laurent monomials, signs, nonvanishing test and
real bounds of the [two-change proof](mixed_double_change.md).
The [data](mixed_high_diagonal.json) specify an indicator
$\alpha$ equal to zero when the bounded slope belongs to the
diagonal, $\theta$, interval endpoints $L,U$ for the bounded
slope, integers $d,z$, a residue prime and sparse vectors with
the same format as there. Write $C$ for the largest
absolute bound over these vectors.
We use $[10,23]$ for $\theta=0$ and
$[10,12],[12,15],[15,23]$ for $\theta=1$.

## 2. Removing the pole when both signs change

Suppose $\theta=0$. At the prime of the unbounded slope
the order weights are $(1,\rho)$ or $(1,\sigma)$.
The [checker](mixed_high_diagonal.py) first verifies that every term
including the conjugates has pole index at most one in $Z$.
It then verifies that the entire coefficient of $Z^{-1}$
vanishes as a series in $X$. Consequently every surviving
Laurent monomial has nonnegative $Z$-degree. A normalized
order of at least $d$ for weights $(1,39)$ therefore holds
for every larger slope.

Here are details of the polynomial test. Use the expansion
given by the function $\texttt{expanded}$ in
[mixed_double_change.py](mixed_double_change.py). In either
place the unit part has the form
$$
               S^b E_0^i F_0^j
$$
times a fixed coordinate factor. Here $S^2=U_0$ with constant
term one, the integer $b$ already incorporates the branch
sign in the exponent, and $E_0,F_0$ are the corresponding
normalized midpoint series. For the coefficient at $Z^{-1}$
we may set $Z=0$ in all three series. This gives
$$
                   S(X,0)^2=1/(1-X^2) .
$$
Group terms by the two bits $i,j$, the coordinate and
$b\bmod2$. In each group put $D=1-X^2$ and take
$m\ge\max\lfloor b/2\rfloor$. Removing the common unit factors
and multiplying by $D^m$ leaves the Laurent polynomial
$$
                  \sum c_{r,b} X^{-r}D^{m-\lfloor b/2\rfloor}.
$$
The function $\texttt{remove}$ checks that each coefficient is
zero using the binomial theorem. Since a fixed power of $X$
uses only one parity of $r$, the two sign adjustments still
preserve all cancellations as in the two-change proof.

The checker verifies order at least $d$ at weights
$(1,L),(1,U)$ for the bounded slope and $(1,39)$ for
the unbounded one. Interpolation between endpoints and the
pole test thus give
$$
                          (AB)^d\le C .
$$

## 3. One agreement

When $\theta=1$, let
$\Delta=d-2(U+1)\ge3$. At the bounded slope $\sigma$
the checker verifies normalized order at least
$$
            d+2(\sigma-U)=\Delta+2(\sigma+1)
$$
in weights $(\sigma,1)$ at both endpoints. Interpolation gives
the same bound throughout. Above $p$ every term including the
conjugates has pole index $l\le1$. For $z>0$ the checker
verifies order at least $z-38$ in weights $(1,39)$,
hence at least $1+z-\rho$ in $(1,\rho)$ as in the
[earlier diagonal proof](mixed_diagonal.md). For $z=-4$
it verifies $r\le3$ for every term, giving the same lower
bound directly. Thus
$$
      B^\Delta q^{4j} A^z\le C A^{\rho-1},\qquad
      B^\Delta A^z<64 C
$$
by (1). By §1 of [the one-twelfth proof](mixed_twelfth.md)
we have $A^4<5B/2$. Consequently
$$
 \begin{array}{ll}
  z>0: &B^\Delta < 64 C/7^z,\\
  z=-4: & B^{\Delta-1}<160 C .
 \end{array}
$$

## 4. Checking the finite ranges

Enumerate both prime powers within the resulting bounds and
use the traces from §§1 and 6 of the
[one-twelfth proof](mixed_twelfth.md).
For every $j$ in the given interval for $\sigma$ require
$p^2 A^{38}<64q^{4j}$ by (1). First require $A^2\mid v$
with denominator $q^{2j-h}$ for $\theta=0$ or $q^h$ otherwise.
Then for every $k\ge20g+1$ allowed by (1) require $B^2\mid u'$
with denominator $p^{2k-g}$.

Across the four intervals 63,995 tuples meet the preliminary tests,
counting any overlap at endpoints. Of these 2,316 pass the first
divisibility and none passes both. This proves the theorem.

## Reproduction

After verifying [the previous bound](mixed_diagonal.md),
keep [mixed_double_change.py](mixed_double_change.py),
[mixed_diagonal.py](mixed_diagonal.py),
[mixed_extension.py](mixed_extension.py),
[mixed_side.py](mixed_side.py),
[mixed_common.py](mixed_common.py) and the JSON file alongside
the checker. Use standard Python 3.9 or later with assertions enabled.

~~~sh
python3 -B mixed_high_diagonal.py
~~~

The interval lines give $\alpha,\theta,L,U,d,z$, the residue
prime, the number of vectors, the bit length of $C$, the
bounds on $A,B$ and an optional product bound. The final lines
give $\alpha,\theta,L,U$, the number of tuples $(p,g,q,h,j)$
and the counts after each test.

~~~text
bounds 0 0 10 23 15 0 5 4 286 32039 77809 544669
bounds 0 1 10 12 34 36 5 3 185 8 2297 None
bounds 0 1 12 15 44 33 3 3 258 14 18916 None
bounds 0 1 15 23 65 -4 5 2 242 18 47501 None
finite 0 0 10 23 55451 1642 0
finite 0 1 10 12 46 10 0
finite 0 1 12 15 1013 94 0
finite 0 1 15 23 7485 570 0
~~~
