# A shifted descent for pairs containing a corner

**Proposed computer-assisted proof, 2026-12-27.** This is
unrefereed AI-generated mathematics. The [certificate](corners.gp)
uses the [common routines](fields.gp) of the
[number-field descent](descent.md). It covers 48 additional fields.
There is no height or prime-support bound.

**Theorem.** For coprime odd indices $11\le n\le19$, $1\le m<n$,
no two proportional columns can include a corner. Together with
the [main note](README.md) and the [test at 31](even-index.md)
this excludes pairs containing a corner through $n=20$.

Indeed for opposite parities the only even index through 20 with
a prime factor $\pm1\bmod8$ is 14, excluded by that test.

## 1. Choice of the extra offset

Use $s=\sin\theta$ as in the main note. We may replace $s$ by
$-s$ since all the indices under consideration here are odd and
both signs of each offset are available. Choose $s>0$. Thus
$1\pm s$ are nonzero squares and $v_2(s)\ge3$.

An additional offset up to sign is
$$
                       T_n(s)+\delta T_m(s).
$$
Two corners give both signs. The sum when $3\nmid nm$ is already
excluded by [§4 of the main note](README.md#4-two-odd-indices-prime-to-3).
For every other case we use the original descent with (2) there,
$b=1$, except for the following list.

* For the difference at $11:7$, $13:1$, $13:9$, $17:9$, $19:7$,
  $19:9$, $19:15$, and the sum at $13:9$, $15:11$, $19:9$,
  use the shifted descent below with $(c,d)=(1,\delta)$.
* For the difference at $11:5$ and $13:11$, two corners are already
  excluded by the sum. In a mixed pair the other corner has value
  $T_n(s)-T_m(s)$ up to sign. Use the remaining edge, whose
  coefficients $(c,d)$ are $(2,-1)$ if the larger column is a
  corner, or $(1,-2)$ if the larger column is an edge.

This gives 34 fields with the original descent and 14 with the
shifted one. We give all details of the latter. It uses a different
elliptic curve and tracks a particular first half using rational
square roots. This reduces the choices that must be compared at
the different places above 2.

## 2. A square in the field

Write $f=cT_n+dT_m$, $q=c+d$ and set
$$
  G(Y)=Y^n(1-f(1/Y)),\qquad
  G_0(Y)=\begin{cases}
           G(Y)/(Y-q)& |q|=1,\\
           G(Y)&\text{otherwise}.
         \end{cases}
$$
In the first case $G(q)=0$. Take $r_0$ a root of $G_0$, let
$K=\mathbb Q(r_0)$ and take $r=-r_0$ for $c=2$, $r=r_0$ otherwise.
This choice makes $r-1$ a unit. The certificate checks that $G_0$
is monic integral and irreducible, its order index has no odd
prime divisor, $r$ is integral with positive valuation at every
place over 2, and $r$ is a unit at every odd prime.

The norm of $1-r_0 s$ is $1-f(s)$, divided by $1-qs$ when
$|q|=1$. This is a nonzero rational square, as is the corresponding
quantity with $-s$. Thus $1-rs$ has square norm. At an odd prime
where $s$ has negative valuation the valuation is even, by the
square denominator of $s$. At an odd prime where $s$ is integral,
a zero of $1-rs$ prescribes the reduction of $r$ uniquely. As in
[§2 of the descent](descent.md#2-passing-from-the-norm-to-a-square-class)
this gives one prime of residue degree one and forces even valuation.
Also $1-rs$ is a square at all dyadic places by Hensel's lemma and
is positive at all real places with $r<0$.

Put $A=2r$, $B=r-1$. Use $S$ consisting of the dyadic places and
the odd primes dividing $A-B=r+1$. As in the original descent, write
$V_S$ for the square classes of even valuation outside $S$, $h$ for
its dimension in this note, $g$ for the number of dyadic places and
$C$ for localization at all dyadic places. Add to $C$ the valuation
parities at the odd primes in $S$ and the signs at the real places
with $r<0$. The certificate verifies rank $h$ of this augmented map.
Consequently
$$
                            1-rs\in K^{\times2}.               \tag{1}
$$
The extra rows matter. In some cases localization at 2 alone is
not injective.

## 3. A specified half

Use $E:y^2=x(x+A)(x+B)$ and the two square classes $\Delta$ of
[§3 of the descent](descent.md#3-comparing-halves). Write
$$
               a^2=1-s,\qquad b^2=1+s,\qquad z^2=1-rs
$$
with $a,b\in\mathbb Q$, $z\in K$. Choose $a,b\equiv1\bmod4$ at 2.
Over $K$ take the points
$$
              P=(r(s-1),rabz),\qquad P_0=(-r,r).
$$
Their three differences from the roots $e_1=0,e_2=-2r,e_3=1-r$
are $(-ra^2,rb^2,-z^2)$ and $(-r,r,-1)$ respectively.

Choose $R_1,R_2,R_3$ square roots of $-r,r,-1$ with product $-r$
in an algebraic closure. Use the [halving formulas][halving] with
$(R_1a,R_2b,R_3z)$ for a half $J$ of $P$ and $(R_1,R_2,R_3)$ for
a half $J_0$ of $P_0$. For roots $d_1,d_2,d_3$ these formulas give
$$
   x(J)-e_i=(d_i+d_j)(d_i+d_k),\qquad
   y(J)=-(d_1+d_2)(d_1+d_3)(d_2+d_3)
$$
where $i,j,k$ are distinct. Flipping the signs of $d_j,d_k$ adds
$T_i=(e_i,0)$. Indeed the new difference from $e_i$ times the old
one equals $(e_i-e_j)(e_i-e_k)$, the abscissa rule for adding $T_i$.
The double fixes the sign of the point since $P,P_0$ are not of
order two.

Every automorphism over $K$ therefore adds the same point of order
dividing two to $J$ and $J_0$. It follows that
$$
                   H=J-J_0\in E(K),\qquad 2H=P-P_0 .
$$
Changing just the sign of $z$ replaces $J$ by $-J+T_3$, so it
replaces $H$ by
$$
                              -H+T_3-P_0 .                    \tag{2}
$$

### The dyadic branches

Normalize a dyadic valuation by $v(2)=1$. Set
$j=v_2(s)-1\ge2$ and $t=v(r)>0$. Let $H^+$ be the local value
with the branch $z\equiv1\bmod4$. The same notation $P^+$ applies
to $P$ with that branch. With $U=abz$ on this branch the addition
formula gives
$$
 X=x(P^+-P_0)=\left(\frac{U+1}{s}\right)^2+1-r-rs .
                                                               \tag{3}
$$
Thus $4^j X$ is a square unit of residue 1. The first summand
gives such a unit after scaling and the correction has valuation
at least 4 after scaling.

The point $H^+$ is the unique half of $P^+-P_0$ with negatively
valued abscissa. To see the negative valuation, work in a splitting
field of the $R_i$. We have
$$
 \begin{gathered}
  v(a-1)=v(b-1)=j,\qquad v(a-b)=j+1,\qquad v(z-1)=j+t,\\
  v(R_1+R_2)=(t+1)/2,\qquad v(R_1+R_3)=v(R_2+R_3)=0 .
 \end{gathered}
$$
The valuation of $R_1+R_2$ uses $R_1/R_2=\pm i$.
Replacing $R_1,R_2,R_3$ by
$R_1a,R_2b,R_3z$ changes each pair sum by a relative amount of
valuation at least $j$. For $R_1+R_2$ use
$(a-1)(R_1+R_2)+(b-a)R_2$. Thus the differences of the abscissas
and of the ordinates of $J,J_0$ have valuation at least
$(t+1)/2+j$. The ordinate sum has valuation $(t+1)/2+1$.
The abscissas cannot coincide since $P\ne\pm P_0$. The negative
valuation of the slope for $J-J_0$ proves the assertion.

For uniqueness, put $Z=1/X=4^j u$ with $u$ a square unit of residue 1.
Use $R^2=1+AZ$, $D^2=1+BZ$ with both roots $1\bmod4$. Among
the four abscissas $(1\pm R)(1\pm D)/Z$ only
$(1+R)(1+D)/Z$ has negative valuation. Each minus choice replaces
a factor of valuation 1 by one of valuation at least $2j-1$.

### Successive halves

The calculation of [the last half](descent.md#the-last-half)
still works for a square unit $u$ of residue 1. For $j>2$ the
next reciprocal abscissa is again $4^{j-1}$ times such a unit.
At $j=2$ the resulting local classes are
$$
                     ([1+4(A+B)],[1+4B]).                   \tag{4}
$$
Indeed the scaling first gives an extra factor $u^{-1}$, a square,
and $4u(A+B)$ and $4uB$ can be replaced by $4(A+B)$ and $4B$
modulo terms of valuation strictly greater than 2. In particular
$H^+$ gives the initial step with these choices. At each dyadic
place $H$ differs in square class from $H^+$ only by a possible
addition of
$$
                   \Delta(T_3-P_0)=([-r(1-r)],[r(1+r)])      \tag{5}
$$
by (2). This is a more specific choice than arbitrary local
2-torsion.

## 4. The two comparisons

Start with the map on $V_S^2$ given by $C$ in both coordinates.
Add the odd-prime rows of (7) of the original descent, requiring
even valuation for the first class at each odd prime in $S$. Also
add a real sign row at each real place, requiring a positive second
class when $r>0$ and a positive first class when $r<0$. Indeed
$-2r$ is the smallest root for $r>0$ and 0 the smallest root for
$r<0$. A difference from the smallest root cannot be negative,
and the root convention there gives a positive product.

Use this map as the first $2h$ columns of two matrices.

* For $N$ adjoin $g$ columns, one copy of (5) at each individual
  dyadic place with zeros elsewhere.
* For $Q$ adjoin the $2g$ independent local choices of (7) of the
  original descent, using $L_{K_v}/D_{K_v}$ there. Both matrices
  have zeros on the added rows in the new columns.

The certificate verifies
$$
      \operatorname{rank}N=2h+g-1,\qquad
      \operatorname{rank}Q=2h+2g-2 .                          \tag{6}
$$
For $N$ the kernel is generated by the global classes of $T_3-P_0$
and a 1 at every dyadic place, by the rank and (5). For $Q$ the
kernel is given by the global classes and local images of a single
point in $L_K/D_K$ as in [the original proof](descent.md#the-local-choices).

Let the target consist of (4) at all places over 2 and zero on the
other rows. Except for the special case below, the certificate
shows that the target belongs to neither image. If $j=2$ initially,
the global half $H$ would put the target in the image of $N$.
For $j>2$, its dyadic choices give a kernel vector of $N$, so all
branches of $z$ agree. Change the global sign if necessary so that
$H$ is the particular half $H^+$ everywhere above 2.

We can now continue with $Q$. Whenever a global point differs
from the chosen local points by elements of $L_{K_v}$ and the
chosen points have zero classes, the kernel of $Q$ supplies a
global torsion point to subtract. This both makes the global
classes zero and reduces the local differences to $D_{K_v}$.
A global half exists and its differences from the next local halves
lie in $L_{K_v}$. Thus no injectivity of $C$ alone is needed.
Eventually the target would have to belong to the image of $Q$,
which is impossible.

## 5. The extra step at $13:11$ with $(c,d)=(1,-2)$

Here there is only one dyadic place, of ramification index 2 and
residue degree 6, with $v(r)=1$. Choose $z$ on the positive branch
there from the start. In (3), $U^2=(1-s^2)(1-rs)$ gives
$v(U-1)\ge3$. Consequently $4^j X\equiv1\bmod8$, since
$((1+U)/2)^2\equiv1\bmod8$. This stronger precision persists
through the steps with $j>2$. At $j=2$ the next abscissa $Y$ has
$$
                 4Y\equiv1+4(A+B)\equiv5\pmod8 .
$$
The certificate verifies that the two classes (4) are zero here.
We therefore take one more half.

Write $w=4Y$ and choose local roots
$$
                   p^2-p=A/w,\qquad l^2-l=B/w .
$$
We can take $p\equiv1+A/5\bmod8$ since $v(A)=2$. For the other
root the certificate supplies a unit solving $l^2-l\equiv B/5$
modulo 8. Both derivatives are units, giving exact lifts with
these residues. The halving formula with the roots $2p-1,2l-1$
gives abscissa
$$
                       wpl\equiv(5+A)l\pmod8 .
$$
Both required coordinates are units. Their classes with the usual
zero rows give a new target, which the certificate checks is
outside the image of $Q$. This finishes the proof.

## 6. Reproduction

From the repository root with PARI/GP 2.19.0 or later run

~~~sh
gp -fq -s 384M research/proportional-columns/corners.gp
~~~

The [common routines](fields.gp) use the class-number certificates,
checked generators and local calculations described in
[§5 of the descent](descent.md#5-exact-computation). For the shifted
fields the augmented rank in §2 certifies independence of the
generators modulo squares. All matrices and the two final targets
are checked over $\mathbb F_2$.

[halving]: https://arxiv.org/abs/1702.02255
