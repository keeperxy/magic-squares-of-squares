# Outer progressions and rational right triangles

**2026-12-29. AI-generated proposed proof, unrefereed.** There is
no hypothesis on the number, multiplicity or arrangement of the
primes in the center. The results are necessary conditions.

Consider the coefficient grid $e^2(1+ia+jb)$, $i,j=-1,0,1$, of a
primitive magic square of distinct positive squares. On each of the
four lines $i=\pm1$ or $j=\pm1$ take the positive gcd of the three
integer roots. Put
$$
 L=\text{product of those four gcds},\qquad
 \ell=(-1)^{(L-1)/2}L .
$$
Use the [aligned curves and their marked groups](README.md).
For either $q=q_\pm$, write $q^2=X+iY$, let $D$ be the denominator
of $q$ and denote the two edge products $l_+,l_-$ by
$u_1+iv_1=u+iv,\ u_2+iv_2=U+iV$. Write $[\,]$ for rational
square class, retaining signs.

**The common class.** For both parameters $X$ and both edges,
$$
 \boxed{[X+u_i v_i]=[X-u_i v_i]=[\ell],\qquad
        \kappa_X=[X\ell].}                                  \tag{1}
$$
In particular, writing $X_\pm=\ell N_\pm/D_\pm^2$,

* $N_\pm$ are positive integers supported on primes $1\bmod8$.
  Their gcd divides $L$.
* At every prime $p\mid e$ the integer $2\ell$ is a nonzero
  quadratic residue modulo $p$.

**The rank test.** A positive rational number is congruent if it is
the area of a rational right triangle. This depends only on its
square class by rescaling the sides. Put $f=2X-1,\ g=2X+1$.
If **either** marked group has its minimum rank ($2$ on $E_X$ or
$1$ on $F_X$), then $N_\pm$ for that parameter is a square and all
five numbers
$$
             L,\quad 2L,\quad 2L|f|,\quad 2L|g|,\quad 2L|fg|       \tag{2}
$$
are congruent. The five classes are distinct. In particular if
**either $L$ or $2L$ is noncongruent**, both aligned Jacobians have
rank at least eight, since each has $r_E\ge3,\ r_F\ge2$.
This includes the case of square $L$ by
[Fermat's descent](../coupled-p2qr-scan/four-angular-classes.md#fermats-descent-for-square-area).

## 1. Removing the denominators

The [separate squares for four full directions](../hadamard/README.md#2-two-separate-squares-on-an-aligned-pair)
give (1) for the corresponding aligned pairs since $\Im l_i^2=2u_i v_i$.
We give the valuation argument for arbitrary rows and *all* pairings.
The [two denominators](heights.md#1-choosing-an-edge) have product
$D_+D_-=e^2$, and the lowest denominator of $X$ is $D^2$.
The two edge denominators also have product $e^2$.

The two factors $X\pm u_i v_i$ have nonzero square product $w_i^2$
by [the marked orbits](README.md#1-the-marked-orbits), so their
valuations have equal parity. At an odd prime $p$ the smaller
valuation is
$$
          \min\big(v_p(X),v_p(u_i v_i)\big).                   \tag{3}
$$
For $p\mid e$ it is even. Indeed whenever either term has a pole,
each pole order is even, since the two coordinates of a circle
point have the same pole order. If neither has a pole, both pairs
of Gaussian indices cancel in the corresponding products. At least
three indices have full magnitude, so all four do. In particular
$e^2a,e^2b$ are units at $p$. As $a=vU,\ b=uV$, the two coordinates
of the integral edge must be units, the opposite edge having pole
order $2v_p(e)$.

Outside $2e$, both terms are integral. If (3) is positive, one of
$a=vU,b=uV$ vanishes modulo $p$. By
$X_+X_-=1-a^2-b^2$ the other is $\pm1$, exactly the condition
$p\mid L$. The four outer gcds are odd, pairwise coprime and
prime to $e$ by the [outer-line calculation](../hadamard/common-parts.md#3-where-the-common-factors-occur).

Conversely take $p\mid L$. Suppose $a=0,\ b=\pm1$ modulo $p$.
Then $v,U$ vanish and $u,V$ are units, by $a=vU$, $b=uV$ and
the two circle equations. Write $s=v_p(v),\ t=v_p(U)$ and put
$M=\Re W_a,\ N=\Re W_b$. Thus $M$ is a unit and
$$
 N^2=1-b^2=v^2+U^2-v^2U^2,\qquad v_p(a)=s+t .
$$
Consequently $v_p(N)\ge\min(s,t)$ with equality if $s\ne t$.
The valuation of the gcd of the three roots is
$\min(2v_p(N),s+t)/2=\min(s,t)$, by subtracting adjacent
squares on the line. Since $X_\pm=MN\mp ab$, (3) also equals
$\min(s,t)$ for **each** edge and **each** parameter. The case
$b=0,\ a=\pm1$ interchanges $a,b$ and the two edges.

Thus the valuations of $X\pm u_i v_i$ agree with those of $L$
modulo two at all odd primes. At 2 all four numbers $X\pm u_i v_i$
are $1\bmod8$,
fixing their signed class to $[\ell]$. This proves (1), using
$[1\pm u_i v_i/X]=\kappa_X$ from
[the halving identity](README.md#7-a-simultaneous-test-on-f).

## 2. The two remaining numerators

Both $X\pm u_i v_i$ have the sign of $X$, proving positivity
of $N_\pm$. Integrality follows from §1. At a prime $p\mid N_\pm$,
write $h=v_p(L)$. We have $p\nmid D_\pm$, so $q=H+iS$ is integral there and
$H^2=S^2=1/2$ modulo $p$. Thus 2 is a square. So is $-1$.
For $p\mid e$ this follows from splitting, while if $p\nmid e$
we can divide $w_i^2=X^2-u_i^2v_i^2$ by $p^{2h}$ and reduce.
Indeed $v_p(X)>h$ and (3) equals $h$, so $u_i v_i/p^h$
is a unit. Thus $p\equiv1\bmod8$.

If $p\mid\gcd(N_+,N_-)$ it lies outside $e$ and divides both
$X_\pm$. By $X_--X_+=2ab$ and $X_+X_-=1-a^2-b^2$ it divides $L$.
In the notation of §1 we must have $s=t=h$, since when $s\ne t$
both $X_\pm$ have valuation exactly $h$. Then $v_p(2ab)=2h$,
so at least one $X_\pm$ has valuation at most $2h$. This proves
$\gcd(N_+,N_-)\mid L$.

Finally take $p\mid e$. At least one of the two pairs of denominator
exponents (corners or edges) is $\{0,2v_p(e)\}$ by
[block balance](heights.md#1-choosing-an-edge). Thus we can choose
a corner product and an edge product with unequal denominator
exponents. If the corner dominates, $X=2H^2-1$ gives
$[\ell]=[2]$ locally by (1), since $X+u_iv_i$ divided by $2H^2$
is $1\bmod p$. If the edge dominates, dividing instead by $u_i^2$
gives a square root of $-1$ modulo $p$. At a split prime
$p\equiv1\bmod4$, either such root has the quadratic character
of 2, by the supplementary law for 2. This gives the second
assertion in both cases.

## 3. Four areas on a fixed curve

Use the choices $w_i$ and $\delta_i=u_i^2-v_i^2+2w_i$ in
[the two descent coordinates](README.md#6-the-dependence-of-the-two-tests-and-a-second-descent-coordinate).
For $X_-$ make the same substitution $b\mapsto-b$ as there.
Set
$$
 t_{i,\pm}=\frac{X\pm w_i}{v_i^2},\qquad \Delta=1-4X^2=-fg.
$$
For each edge these are the two roots of
$v_i^2t^2-2Xt+u_i^2=0$. Neither $0$ nor $\pm1$ is a root.
The identity $(X\pm w_i+u_iv_i)^2=2(X\pm w_i)(X+u_iv_i)$
gives $[t_{i,\pm}]=[2\ell]$ by (1).
The legs $|t^2-1|,2|t|$ give a rational right triangle with
hypotenuse $t^2+1$ and area $|t(t^2-1)|$.

We compute the four signed area classes. Put $B=[g\delta_1]$.
For the plus root,
$$
       [t_{i,+}^2-1]=[2X t_{i,+}-1]=[g\delta_i].
$$
The first equality uses the quadratic equation and the second is
[the half-point identity (12)](README.md#7-a-simultaneous-test-on-f).
The two classes for $i=1,2$ multiply to $[f]$ by
$\delta_1\delta_2=Z^2 f$ from (10) there.
For the two roots at one edge, evaluating the quadratic at $\pm1$
gives
$$
         (t_{i,+}^2-1)(t_{i,-}^2-1)=\Delta/v_i^4 .
$$
Thus the four classes of $t(t^2-1)$ are
$$
            [2\ell] B\cdot\{1,[f],[\Delta],[-g]\}.             \tag{4}
$$
They remain distinct on dropping signs. Indeed $f$ is nonsquare
by [the endpoint descent](README.md#3-a-rank-test-on-f),
$f\equiv1\bmod8$ excludes a negative square, and $g,fg$ are
$3\bmod8$ excluding either sign. All four have odd valuation
at 2, since $g,\delta_i,\ell$ are odd.

## 4. A test independent of the two edge products

If the marked rank on $E_X$ is two, then $\kappa_X=1$ by
[(9)](README.md#6-the-dependence-of-the-two-tests-and-a-second-descent-coordinate).
For one edge $[\delta_i]=[g]$ modulo $\Delta$ by
[the odd index argument](heights.md#1-choosing-an-edge). If instead
the marked rank on $F_X$ is one, [the rank-one test](README.md#7-a-simultaneous-test-on-f)
gives $\kappa_X=1$ and both $[\delta_i]$ in the span of $-1,f,g$.
In either case (1) makes $N_\pm$ a square for this parameter,
and $B$ belongs to the span of $-1,f,g$.

In fact $B$ is either $1$ or $[f]$. We have
$w_i\equiv1\bmod4$ from $M,N\equiv1\bmod32$,
$uU=(\Re W_c+\Re W_d)/2\equiv1\bmod4$ and $4\mid v,V$.
Thus $g\delta_i\equiv3\cdot3\equiv1\bmod8$, leaving just those
two classes. In particular for one of the two edges
$$
        t_{i,+}^2-1,\qquad 2X t_{i,+}-1,\qquad 2X t_{i,+}
        \quad\text{are all rational squares}.               \tag{5}
$$
Here the third assertion uses $[X\ell]=1$. Dropping signs in
(4) now gives the last four numbers of (2) up to squares. Taking
$t=X$ also gives area $|X|Y^2$, which has the class of $L$.
The odd valuation at 2 in (4) separates these four from $L$.
This proves the test. It gives no upper bound for the ranks when
all these conditions are met.
