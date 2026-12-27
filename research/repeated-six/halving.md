# The quadratic for exponent six and both cubics for exponent three

**Proposed proof, 2026-12-27.** AI-generated mathematics, unrefereed.

**Lemma.** Let $X,X+1$ be nonzero rational squares with $v_2(X)\le-4$.
None of the following is a rational square.
$$
 \begin{aligned}
 &9X^2-46X+73,\\
 &X^3+71X^2-49X+9,\\
 &9X^3-49X^2+71X+1.
 \end{aligned}
$$

We adapt the [successive halving argument][descent]. In the quadratic
field the kernel of localization is nontrivial, and a point of order
eight enters the comparison. In the cubic field there are two places
over 2, and we allow separate local choices of halves.

## 1. The local calculation

Over a field $K$ specified below put
$$
 E:\quad Y^2=T(T+1)(T+\beta),\qquad
 \delta=([T],[T+1])
$$
in square classes. We use the [split 2-descent][descent] with kernel
$2E$ over $K$ and over its completions. Write $D=(0,0)$ and
$J=(-1,0)$. Thus
$$
 \delta(D)=([\beta],1),\qquad \delta(J)=([-1],[1-\beta]).
$$
When $\lambda^2=\beta$, the point
$L=(\lambda,\lambda(1+\lambda))$ satisfies $2L=D$.

At a place over 2 let $v(2)=1$. In all cases $\beta$ is a unit with
residue 1. Consider a local point with $\delta=(1,1)$ and
$$
        q=1/T=4^m u,\qquad m\ge2,\qquad u\equiv1\pmod8 .
$$
Choose roots $R^2=1+q$, $S^2=1+\beta q$ congruent to 1 modulo 4.
By the [halving formula][halves] one local half has abscissa
$$
                   T'=(1+R)(1+S)/q .
$$
Indeed use roots of the three factors with ratios $R,S$ to the
first root. Their common sign adjusts the product to $-Y$.
For $v(c)\ge4$ the indicated root satisfies
$(1+\sqrt{1+c})/2\equiv1+c/4\bmod8$, by rationalizing
$\sqrt{1+c}-1$. Hence
$$
 \begin{aligned}
 4^{m-1}T'&\equiv1+4^{m-1}(1+\beta)\pmod8,\\
 4^{m-1}(T'+1)&\equiv1+4^{m-1}\beta\pmod8 .
 \end{aligned}
$$
For $m>2$ this gives trivial class and the same condition with
$m$ decreased by one. For $m=2$ the local half has class
$$
                           (1,[5]).                          \tag{1}
$$
Indeed $v(4(1+\beta))>2$ and $v(4(\beta-1))>2$. A unit differing
from 1 by valuation greater than 2 is a square by Hensel's lemma.
Initially we have $T=X$ and the condition on $u$ holds since $X$
is a rational square.

## 2. The quadratic

Take $K=\mathbb Q(z)$ with $z^2=-2$ and put
$$
       r=\frac{23+8z}{9}=\frac{1-6z}{(1-z)^2},\qquad
       \beta=-r,\qquad 1-\beta=\frac{-8z}{(1-z)^2}.
$$
The polynomial in the first row is $9N(X-r)$. The integers
$\mathbb Z[z]$ are norm Euclidean by rounding the two coefficients,
with units $\pm1$. The elements $z,1-z,1-6z$ have norms $2,3,73$
respectively. Let $P=(z)$ and use integer order $v_P$ with
$v_P(2)=2$. In particular $v_P(1-\beta)=7$.

### Extracting a square and locating the kernel

If $N(X-r)$ is a square, $X-r$ has even order at every prime away from 2.
Outside 3 this follows from $X$ being a square at poles and from
the reduction $r=X$ determining at most one degree-one prime
elsewhere, since $z=(9r-23)/8$. Above 3, when $X$ is integral the
valuation at $(1-z)$ is $-2$. When $X$ has a pole, the valuation
at the other prime is $v_3(X)$, even. The norm settles the other
valuation in both cases. At $P$, $X-r$ is locally a square by
$v_2(X)\le-4$.

The squares of units modulo $z^5$ are
$$
                 1,\qquad (1+z)^2=-1+2z .                   \tag{2}
$$
To check this, square $1+a z+b z^2+O(z^3)$ with $a,b\in\{0,1\}$.
These congruences also suffice for squareness by Hensel's lemma.
In particular $-1$ is nonsquare at $P$. The ideal of $X-r$ is a
square, so the unit test gives $X-r\in K^{\times2}$. This gives
a global point of abscissa $X$ with trivial $\delta$.

For arbitrary global points both coordinates of $\delta$ are
in the span of
$$
                     -1,\quad z,\quad 1-z,\quad \beta .
$$
Indeed at all primes outside the three listed above the roots are
integral and separated, so the valuations are even. For the second
coordinate the factor $\beta$ is unnecessary since at $(1-6z)$
the root $-1$ is separated from the other two. This includes the
torsion points by the formula for $D,J$.

The first three classes are independent locally at $P$ by valuation,
reduction modulo $z^2$ and (2). The fourth is a local square.
Consequently the only possible global images trivial at $P$ are
$1$ and $\delta(D)$, writing $1$ for the identity pair. Moreover
**neither 3 nor 5 belongs to the local span** of these global classes.
Both have valuation zero and are $1\bmod z^2$, which leaves only
the classes $\pm1$, excluded by (2).

### An order-eight point

Take $\lambda^2=\beta$ with $\lambda\equiv1\bmod z^5$.
There are local square roots $a^2=\lambda$, $b^2=1+\lambda$ with
$$
                 a\equiv 3-6z,\qquad b\equiv z-2\pmod{z^5}.
$$
For a direct check put $a_0=3-6z,b_0=z-2$. Both $a_0^2$ and
$b_0^2-1$ are $1\bmod z^5$, and
$$
        v_P(a_0^4-\beta)=14,\qquad
        v_P((b_0^2-1)^2-\beta)=13.
$$
Factoring and using $v_P(2)=2$ gives orders 12 and 11 for
$a_0^2-\lambda,b_0^2-1-\lambda$. Hensel lifting gives the
asserted roots since $v_P(a_0)=0,v_P(b_0)=1$.

Thus $\delta(L)=1$. Use $a,b,ab$ as roots at $L$, adjusting their
common sign as necessary. A half $M$ of $L$ has abscissa
$$
                 (a+b)a(1+b)\equiv99-36z\equiv3\pmod{z^5}.
$$
So the first coordinate of $\delta(M)$ is $[3]$.

### Comparing the successive halves

At each step retain a global point with trivial global $\delta$
whose localization differs from the chosen local point by an element
of $\langle L\rangle$. This holds initially. Take any global half
and the prescribed local half from Section 1. Their difference lies
in $\langle M,J\rangle$ since its double lies in $\langle L\rangle$
and $E[2]=\langle D,J\rangle$. Translate the global half by $J$
if necessary to leave a multiple of $M$ alone. The multiple must be
even, since an odd one would give first class $[3]$, impossible for
a global point. Thus the difference is in $\langle L\rangle$ and
has trivial local class.

For $m>2$ the global half now has locally trivial image, so translation
by $D$ if needed makes its global image trivial while preserving the
allowed difference. This continues to $m=2$, when (1) would require
the global second class to be $[5]$ locally. This is impossible.

## 3. The two cubics

Let $p(Z)=Z^3-Z^2+Z+11$, take $p(z)=0$ and $K=\mathbb Q(z)$, and put
$$
 w=5z^2-14z+30,\qquad
 \varpi=z+1,\qquad \eta=(z^2-2z-7)/2.
$$
Here $w$ has polynomial $g(W)=W^3-71W^2-49W-9$. The second and
third rows of the lemma are $N(X+w)$ and $9N(X+w^{-1})$.
Use $\beta=w,w^{-1}$ respectively.

### Arithmetic of the field

The polynomial $p$ is irreducible modulo 5 and has discriminant
$-3424$. The integer $(z^2+1)/2$ satisfies $T^3-T^2+6T-18=0$.
Together with $1,z$ it gives a basis of discriminant $-856$,
already maximal since $-856/4\equiv2\bmod4$. The discriminant
of $g$ is $-2^{13}\cdot107$, so $\mathbb Z[w]$ is maximal at
odd primes.

There is a place $Q$ with $K_Q=\mathbb Q_2$ and
$z\equiv-13\bmod32$, by Hensel lifting from $p(-13)=-2368$
and $p'(-13)=534$. The remaining quadratic factor is ramified
since the discriminant of the field is even. Call its place $P$.
Now $N(\eta)=-2$, $N(\varpi)=-8$ and at $Q$ we have
$\eta\equiv-2\bmod16$, $v_Q(\varpi)=2$. Thus
$(\eta)=Q$, $(\varpi)=P Q^2$ and both primes are principal.

The [Minkowski bound][minkowski] is $(4/\pi)(6/27)\sqrt{856}<9$.
The only other primes of norm below 9 are the unique linear primes
above 3 and 7, by reducing $p$ there and at 5. They are principal from
$N(z+2)=3$ and $N(z+3)=28$. Hence $K$ has class number one.
Also $(w)=(z+2)^2$ by $N(w)=9$ and reduction at $z=1\bmod3$.

### A kernel at one place

At $P$ we have
$$
 \varpi^3-4\varpi^2+6\varpi+8=0,\qquad
 \varpi^2\equiv2,\quad w\equiv3,\quad
 \eta\equiv(1+\varpi)^2\pmod{P^5}.
$$
Indeed $\varpi^2=4\varpi-6-8/\varpi$ gives the first congruence, and
$w=5\varpi^2-24\varpi+49$. Also $\eta=-5-4/\varpi$, so its difference
from $(1+\varpi)^2$ is $(4-6\varpi^2)/\varpi$. Unit squares modulo $P^5$
are $1,3+2\varpi$ by the same expansion as in (2).
It follows that $-1,w$ are independent at $P$ and that
$[5]=[-w]$ there.

At $Q$, $w\equiv1\bmod32$ since $N(1-w)=-128$ and
$v_P(1-w)=2$. Thus both choices of $\beta$ have residue 1
at both places. The classes with even valuations outside $P,Q,(z+2)$
have basis
$$
                 -1,\quad w,\quad 1+\varpi,\quad \varpi,\quad \eta .
                                                                  \tag{3}
$$
Indeed $w$ represents a unit class since $(w)=(z+2)^2$.
The [unit theorem][units] gives two unit dimensions, and the last
three entries supply the three independent prime parities.
The first four entries are independent at $P$, by the unit test,
$1+\varpi\not\equiv1\bmod P^2$ and the valuation of $\varpi$.
Hence the kernel of localization at $P$ is generated by $\eta$.
This has class $[-2]$ at $Q$, so simultaneous localization is
injective.

### The initial point

Write $X=A^2/B^2$ with coprime integers $A,B$. The assumption of a
square in the lemma gives square norm for $A^2+wB^2$ or $B^2+wA^2$,
respectively. Each differs from $X+\beta$ by a factor with even
valuations everywhere since $(w)=(z+2)^2$. At an odd prime dividing
either chosen expression the coefficient of $w$ must be a unit.
Thus its reduction determines $w$ uniquely, specifying one degree-one
prime by maximality at odd primes. The square norm forces even
valuation. At both places over 2, $X+\beta$ is locally square from
$v_2(X)\le-4$. By (3) and injectivity it is a global square.
Again start with a global point of abscissa $X$ and trivial class.

### Independent halves at the two places

For any global point the two coordinates of $\delta$ lie in (3),
since the roots are integral and separated outside the indicated
primes. At $Q$ choose $\lambda^2=\beta$ with
$\lambda\equiv1\bmod16$, possible by $\beta\equiv1\bmod32$.
Then $2L=D$ and $\delta(L)=(1,[2])$ locally.

Maintain a global point with trivial global class which equals the
chosen point at $P$ and differs at $Q$ by $O$ or $D$. Given a
global half, translate it by a global 2-torsion point to agree
exactly with the prescribed half at $P$. This is possible since the
whole 2-torsion is global. At $Q$ its difference from the prescribed
half now lies in $\langle L,J\rangle$ since the double is $O$ or $D$.

The global first class is trivial at $P$ for every $m\ge2$, hence
is $1$ or $[\eta]$. At $Q$ it is $[(-1)^a]$ where $a$ is the
coefficient of $J$ modulo two. Since $[\eta]=[-2]$ there, we must
have $a=0$ and trivial global first class. At $Q$ only a multiple
of $L$ remains.

For $m>2$ the global second class is also trivial at $P$. Its
possible values at $Q$ are $1,[-2]$, whereas the multiple of $L$
gives $1,[2]$. Thus the class is globally trivial and the multiple
is even. This proves the induction. At $m=2$ the second class at
$P$ is $[5]=[-w]$ by (1), so globally it is $[-w]$ or $[-w\eta]$.
Their classes at $Q$ are $[-1],[2]$. Neither can equal $[5]$ or
$[10]$ as required by (1) and the possible multiple of $L$. This
contradiction proves the two cubic assertions.

[descent]: ../unequal-character/README.md#the-curve-and-its-torsion
[halves]: https://arxiv.org/abs/1702.02255
[minkowski]: https://math.berkeley.edu/~apaulin/NumberTheoryNotes.pdf#page=25
[units]: https://kconrad.math.uconn.edu/blurbs/gradnumthy/unittheorem.pdf
