# Four necessary orientations

**Proposed theorem, 2026-12-27.** This is unrefereed AI-generated
mathematics. The last case uses two finite Laurent identities, with an
[exact checker](orientation.py). There is no cutoff on height, width
or the number of primes.

Take two proportional columns of Gaussian indices, with coprime
$n>m\ge1$ and $n\ge3$. Use the [circle points of the main note](README.md#1-the-underlying-circle-points).
In particular the center root is $e=h^n$. Three columns have maximal
absolute index at every prime of $h$. The remaining column, called
the smaller column, has absolute index $m v_p(h)$ at $p$.

**Theorem.** All four relative sign patterns of the three maximal
columns must occur. In particular **at least four different primes**
divide the center root. This applies to every placement of the two
proportional columns.

The argument combines the [height of a triple][height] with
[comparisons between two full columns][compare]. The last step uses
the [Laurent method][laurent] with two variables of varying relative
weight, as in the project's [one wide row calculation][wide].

## 1. Signs and two inequalities

Write $X=q^n$, $Y=\epsilon q^m$, with $\epsilon=\pm1$. Let $W,V$
denote the two remaining maximal phases. We can multiply phases by
$-1$ to realize chosen signs of the offsets. Replacing a phase by
minus its inverse then reverses its indices and preserves its imaginary
part. At each $p\mid h$ use the place where $q$ has positive valuation.
In units of $2v_p(h)$ the four valuations of $X,Y,W,V$ are
$$
                     n,\ m,\ \sigma n,\ \tau n .
$$
Let $A,B,C,D$ be the products of $p^{v_p(h)}$ in the four cases
$(\sigma,\tau)=(+,+),(+,-),(-,+),(-,-)$, respectively. Their
product is $h$.

Every pair of maximal phases has both relative signs. Otherwise the
two columns agree up to sign, giving equal absolute offsets. Thus at
least three of $A,B,C,D$ are nontrivial. If just three occur we may
switch $W,V$ independently so that $D=1$. Then $A,B,C\ge5$.

When the smaller column is an edge, every $p\mid h$ is $1\bmod8$.
Indeed in integer units the smaller edge vanishes modulo $p$. The
other edge is twice a nonzero corner up to sign. Both offsets and
their negatives are squares modulo $p$ since the center vanishes.
Thus $-1,2$ are squares. In this case
$$
                      h\ge 17\cdot41\cdot73=50881.             \tag{1}
$$

Put $d=n-m$. For a pair of maximal phases let $H$ be the product
on **either** side of its partition by relative sign and $J=h/H$.

**Equal coefficients.** If the two corresponding offsets add or
subtract to give the smaller offset or twice that offset, then
$$
                              H^d<J^n .                       \tag{2}
$$
Invert one phase if necessary so the two phases $U,T$ have equal
valuations on $H$. At each $p\mid H$ take the place where both are
poles. Divide the relation of imaginary parts, written using
$Z-Z^{-1}$, by $T$. The inverse terms have relative valuation $2n$
and the smaller column gives at least $d$ in our units. Hence $U/T$
is congruent to a fixed sign modulo the prime ideal to exponent
$2d v_p(h)$. The sign is fixed because the switching and the relation
are global.

Up to sign $U/T=(\gamma/\bar\gamma)^{4n}$, where $N(\gamma)=J$ and
$\gamma$ is coprime to its conjugate. These are exactly the Gaussian
prime powers on the other side. Thus $H^{2d}$ divides one fixed
coordinate of $\gamma^{4n}$, by subtracting or adding its conjugate.
Both coordinates are nonzero since $J>1$ and the supports are disjoint.
Each has absolute value less than $J^{2n}$, giving (2).

**A triple containing both proportional columns.** For either of the
pairs $X,W$ and $X,V$ one has
$$
                         H^{n+m}<2h^n .                       \tag{3}
$$
Orient the third phase $Z$ to agree with $X$ on $H$. A linear relation
among the three offsets gives a rational number $L=aX+bY+cZ$, with
absolute coefficients $1,1,1$ or $2,1,1$ in some order. We have
$0<|L|<4$. Vanishing for three unit lengths would require a primitive
cube root of unity in $\mathbb Q(i)$. Vanishing for lengths $2,1,1$
or equality at the upper bound would force equal absolute offsets.
At places over $H$ with $X$ of positive valuation all three terms have
valuation at least $m$ in our units. At the other center primes the
lower bound is $-n$. Since $L$ is rational and integral off $h$ this
gives $H^{2m}\le |L|J^{2n}$, proving (3).

## 2. Cases settled by these inequalities

Suppose $D=1$. If the smaller column is a corner, the three maximal
offsets are a corner and the two edges. Every pair satisfies (2).
For $m<n/2$ multiply (2) for $H=AB,AC,BC$. This gives
$h^{2d}<h^n$, which is impossible.

For $m>n/2$, suppose the smaller column is a corner **or** the two
proportional columns are edges. Then $W,V$ have equal coefficients in
the sense of (2). In the second case they are the two corners. Taking
$H=BC$ yields $h^d<A^{n+d}$. On the other hand (3) for $AB,AC$ gives
$A^{n+m}<4h^d$. Consequently $A^{m-d}<4$, impossible since $A\ge5$.
Coprimality and $n\ge3$ exclude equality $m=n/2$.

## 3. A smaller edge and a larger corner with $m>n/2$

Choose signs so that
$$
           \Im W=\Im(X+Y),\qquad \Im V=\Im(2X+Y).
$$
Here $W$ is the other corner and $V$ the other edge. These equations
persist under the switches making $D=1$. Define real rationals
$$
 F=X+Y-W,\quad G=2X+Y-V,\quad H=Y+2W^{-1}+V,\quad
 Z=X/Y+Y/X .
$$
The identity $(X+Y-W)(X+Y+W^{-1})=1+Z$ gives
$$
                    K=1-FH=FG-2Z-1,\qquad |K|\le13 .          \tag{4}
$$
On $A,C$ the right side has valuation at least $-d$. Indeed $F,G$
both have valuation at least $m$ on $A$, and on $C$ the lower bounds
are $-n,m$, respectively.

On $B$ we claim $K$ has valuation **exactly** $2d$ in our units.
Here $X,Y,W$ have positive valuation and $V$ has negative valuation.
Using $W^{-1}=X^{-1}+Y^{-1}-F$ gives
$$
                 W=X/(1+X/Y-XF).
$$
Since $XF$ has valuation at least $n+m>d$, the difference $X-W$
has valuation $n+d$. Thus $F/Y=1+(X-W)/Y$ differs from 1 to order
$2d$. Also $H=Y^{-1}+2W+V^{-1}$ by conjugation, so $YH$ differs
from 1 to order at least $m+n>2d$. This proves the claim and
$K\ne0$.

Rationality in (4) gives $B^{4d}\le13(AC)^{2d}$. Combine
$B^{3d}\le\sqrt{13}\,h^d$ with $h^m<2 B^{n+m}$ from (3) for
$AC$. We obtain
$$
                  h^{d(2m-n)}<2^{3d}13^{(n+m)/2}.
$$
Writing $t=2m-n\ge1$ gives $n+m=3d+2t$. Taking the $dt$-th root
bounds $h$ by $2^3 13^{5/2}$, contrary to (1).

## 4. A smaller edge with $0<m<n/2$

This argument also gives a quantitative result. For **each** of the
four orientation products $P$, put $l=\min(m,n-2m)$. Then
$$
   h^{2l}\le M P^{16n+2l},\qquad
   M=\begin{cases}
       3550 & \text{if the larger column is a corner},\\
       52272 & \text{if both are edges}.
      \end{cases}                                             \tag{5}
$$
In particular (1) precludes $P=1$.

Use switches to put the chosen product at $D=P$. If a pattern is
absent take that pattern first. We may therefore assume the other
three directions all occur. Choose signs and labels so that
$$
 \Im W=\Im(aX+bY),\qquad \Im V=\Im(cX+fY),
$$
with $(a,b,c,f)=(1,1,2,1)$ for a mixed pair and
$(1/2,1/2,1/2,-1/2)$ for two edges. Set
$$
 R=W+W^{-1},\quad S=V+V^{-1},\qquad u=X/Y,\quad v=XY .
$$
The two real rationals $R,S$ have absolute values at most 2.
At each selected place $u,v$ have positive valuations $n-m,n+m$.
Let $E_{a,b}$ be the formal series with constant $a$ satisfying
$$
               E_{a,b}^2=(a(1-uv)+b(u-v))^2+4uv .
$$
Its coefficients have denominators powers of two, by the recurrence
dividing by $2a$. Thus it converges at the selected places. Write
$R_0=X^{-1} E_{a,b}$ and $S_0=X^{-1} E_{c,f}$. Then
$$
                          R=\sigma R_0,\qquad S=\tau S_0 .     \tag{6}
$$
Indeed $R^2=4+(W-W^{-1})^2$ gives the square identity above after
multiplication by $X^2$. If $W$ has positive valuation,
$X(W+W^{-1})$ has leading coefficient $a$ by its imaginary-part
equation. If negative, the leading coefficient is $-a$. The argument
for $V$ is the same.

### Two Laurent identities

Write $[i,j]=X^{(i+j)/2}Y^{(j-i)/2}$ for integers of equal parity.
For $r=m/n$ its valuation in our units divided by $n$ is
$$
                    w_r(i,j)=\tfrac12((1-r)i+(1+r)j).
$$
In particular $u=[2,0]$, $v=[0,2]$. Conjugation negates both indices.
Construct $U_3$ from the following terms by adjoining their conjugates
in the mixed case and **subtracting** their conjugates for two edges.

| Placement | Terms before adjoining the conjugates |
|---|---|
| Mixed | $6[1,-3]+12[1,-1]+38[1,1]+18[1,3]-6[3,1]+12[3,3]$ |
| Edges | $-4[1,-5]+928[1,-1]-96[1,3]-64[3,-3]+560[3,1]-8[3,5]+96[5,3]-4[7,1]+4[7,5]$ |

For a series $T$ let $[T]_k$ retain all terms with $w_r\le k$
for **some** $0<r<1/2$, filling in the opposite terms with the same
conjugation rule as for $U_3$. Terms prescribed twice agree and
are included just once. Put
$$
 U_0=[U_3R_0S_0]_0,\quad U_1=[U_3 S_0]_1,\quad U_2=[U_3 R_0]_1,
 \qquad J=U_0-U_1R-U_2S+U_3RS .
$$
The choice of truncations cancels all nonpositive weights at the
three pairs of signs in (6) other than $(-,-)$. For example, replacing
each truncation by its series would give
$(1-\sigma)(1-\tau)U_3 R_0 S_0$.

Here are the exact coefficient checks used below.

1. All $U_j$ have integral coefficients. Their weights are bounded
   below by $-8,-7,-7,-6$ respectively. Writing $\|\cdot\|$ for the
   coefficient one-norm, $\|U_0\|+2\|U_1\|+2\|U_2\|+4\|U_3\|=M$.
2. On each of $(+,+),(+,-),(-,+)$ all terms of $J$ have weight at
   least $\min(r,1-2r)$. For a term $[i,j]$ this requires just
   $i+j\ge0$, $i+2j\ge1$ and $i+3j\ge0$, testing $0,1/3,1/2$.
3. In the mixed case on $(-,+)$ the unique lowest term is
   $\tfrac{53}{2}[3,-1]$. For two edges on $(+,+)$ it is $400[-1,1]$.
   To check uniqueness, subtract the leading exponent and test
   nonnegative weight at both endpoints for every remaining term.
   The difference is nonzero, so its weight is positive in the interior.

The [checker](orientation.py) performs these three calculations using
rational arithmetic. From the repository root run

~~~sh
python3 -B research/proportional-columns/orientation.py
~~~

For reproducibility it suffices to truncate both $E$ series at total
degree 20. The missing terms have weight greater than 10 since
$w_r(u)>1/2$ and $w_r(v)>1$. After division by $X$ they have weight
greater than 9. Multiplication by $U_3$ and at most one other series
of weight at least $-1$ leaves weight greater than 2. Multiplication
by $U_1$ or $U_2$ likewise leaves weight greater than 2. Thus the
truncations and all asserted lowest terms are unaffected.

### From the identities to the bound

The distinguished leading coefficients are units at all center primes
by (1) and $53\equiv5\bmod8$. Since the distinguished pattern occurs,
$J\ne0$. It is rational in the mixed case and purely imaginary in the
edge case. In the latter case use $J/i$ for valuation comparisons.
The resulting rational is integral away from $h$ and has absolute
value at most $M$. Its valuation in our units is at least $l$ on the
other three products, and at least $-8n$ on $P$ by the bounds on the
four polynomials. Hence $(h/P)^{2l}\le M P^{16n}$, proving (5).
This finishes the theorem.

[height]: ../width-six/README.md#2-height-of-an-oriented-triple
[compare]: ../three-offsets/parallel-progressions.md#4-measuring-the-four-sign-patterns
[laurent]: ../laurent-certificates/proof.md
[wide]: ../one-wide-row/README.md
