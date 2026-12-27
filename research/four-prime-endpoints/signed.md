# Four further elliptic curves at each full direction

**Proposed theorem and computer-assisted exclusions, 2026-12-27.**
AI-generated research, unrefereed. This strengthens the
[rank-two obstruction](README.md) when every row is full.

## 1. Statement

Use the notation of the [Gaussian reduction](README.md#1-isolating-one-direction)
and assume rank four. Let $s$ be any full direction at $p\mid e$.
Suppose every row is full. Put
$$
 G=\prod_{q\mid e}\rho_q^{m_q\cdot s},\qquad U_s=\xi G,\quad \xi\in\mu_4 .
$$
The exponents in $G$ are all even. In particular $G$ is the square
of a rational norm-one phase. Write $n$ for its least positive
integer denominator, a square divisible by $p$. Take each of the
following four choices of $(d,a)$ and either sign of $b$.

$$
 (d,a/n)=(1,\pm\Im G)\quad\text{or}\quad(2,\pm\Re G),\qquad
 b^2=n^2-a^2.
$$

Put
$$
 D=n^2+a^2,\quad A=4d^2D,\quad B=4d(3an-2D),\quad
 C=5n^2+8a^2-12an
$$
and use the curve
$$
 E:\qquad Y^2=X(X^2+BX+AC). \tag{1}
$$
The following three abscissas give rational points $P_1,P_2,P_3$.
Either sign of each ordinate works.
$$
 X_1=\frac{A(n-a)}{dn},\qquad
 X_2=\frac{2dDn}{n+a},\qquad
 X_3=2d(n-a)(3n-2a+2b).
$$
Write $T=(0,0)$ and $H=\langle P_1,P_2,P_3,T\rangle$.

**Theorem.** The three points are independent modulo torsion.
A proper grid requires, on **each** of the four curves, rank
at least four or rank three with
$$
 \gcd\big([E(\mathbb Q):H],\ \#E(\mathbb F_p)\big)>1.
$$
In the second case the common divisor is odd. This works also
when some rows are exceptional, provided every row has all four
indices of the same parity. This parity condition holds, for example,
for a midpoint at an even prime exponent.

**Consequences for a Hadamard configuration.** Suppose a single prime
$p$ occurs to exponent one in direction $s$, and all other rows are
full of the same parity as $s$ in the other three directions. Then
$G=\rho_p^{\pm4}$. The theorem excludes each of the following
**76 additional primes**, with no bound on the other prime powers.

~~~
 257  577  617  937 1097 1193 1201 1553 1609 1721 1777
1801 1889 1913 2089 2273 2281 2393 2689 2857 2969 3049
3137 3217 3257 3313 3361 3449 3529 3761 4057 4153 4201
4217 4297 4409 4457 4481 4513 4721 4801 4937 5209 5297
6121 6353 6361 6481 6529 6553 6569 6689 6841 6857 7129
7481 7489 7753 7793 7841 7993 8081 8161 8209 8233 8273
8537 8609 8713 9137 9241 9337 9521 9601 9721 9769
~~~

Together with the [first list](README.md#what-this-rules-out) and
the local and matching conditions in §6, this leaves only the
following possible prime divisors below 10000 for $e=pqrs$ squarefree
in the Hadamard case.
~~~
1217 1249 2113 2593 3089 4001 4657 4993 5569 5689 6089 7529 9377 9697
~~~
These fourteen primes survive the listed checks. Their realizability
in a grid is open.

## 2. Why all four curves are required

In the [two mixed pairings](count.md#2-a-determinant-square-for-every-pair-of-directions)
take the same starting vertex $s$. One pairing gives the square
$$
 F(u,v)=(1-2uv)^2+4(u-v)^2
$$
using signed imaginary coordinates of the two vertices, and the
other gives the same formula using signed real coordinates.
Indeed, changing $b$ to $-b$ and interchanging $c,d$ switches the
parity of the transformed signs while preserving the starting vertex
product. Here $b,c,d$ denote the slots, distinct from the numerical
parameters of §1.

In every vertex product the unit factor is the same modulo
$\{\pm1\}$, since changing an exponent $+1$ to $-1$ only changes
the unit by a sign. After removing units, each vertex product is a
rational circle square by the row parity hypothesis. Thus one
pairing uses imaginary coordinates of such squares and the other
uses real coordinates, possibly with signs in either pairing.
If $c_0^2+s_0^2=1$, then
$$
 1\pm2c_0s_0=(c_0\pm s_0)^2,\qquad
 1\pm(c_0^2-s_0^2)\in\{2c_0^2,2s_0^2\}.
$$
Finally $F(-u,-v)=F(u,v)$. Hence for each of the four choices in
§1 there is a $p$-integral rational $v$ with
$$
 u=a/n,\qquad F(u,v)=w^2,\qquad
 (1\pm u)/d,\ (1\pm v)/d\in\mathbb Q^{\times2}. \tag{2}
$$
Integrality follows from orthogonality of the second vertex to $s$
at $p$. Rank four excludes zero coordinates and coordinates $\pm1$.

Write $v=1-dz^2$. Expanding (2) gives
$$
 n^2w^2=A z^4+B z^2+C .
$$
It follows that
$$
 R=(Az^2,\ Anzw)\in E(\mathbb Q). \tag{3}
$$
The curve is smooth since $B^2-4AC=-16d^2(2a^2-n^2)^2\ne0$.
Put $r_\pm^2=(n\pm a)/(dn)$. Direct substitution gives
$$
 X_i+B+AC/X_i=
 \begin{cases}
 (2a^2-n^2)^2/(n^2r_-^2) & i=1,\\
 4(2a^2-n^2)^2/(n^2r_+^2) & i=2,\\
 4(b-a)^2/r_-^2 & i=3 .
 \end{cases}
$$
This verifies rationality of the marked points. The first is the
point from the automatic square at $v=u$.

## 3. Independence

We use the [abscissa homomorphism and descent formula](README.md#4-independence-for-every-rational-circle-parameter)
as in [Yu, §2][yu]. Write
$$
 L_+=3n-2a+2b,\quad L_-=3n-2a-2b,\qquad L_+L_-=C.
$$
The images of $P_1,P_2,P_3,T$ in the rational square-class group
are respectively
$$
 D,\qquad 2D,\qquad 2L_+,\qquad DL_+L_-.
$$
Here $n$ is a square. Thus it suffices to prove independence of
$2,D,L_+,L_-$.

We record the elementary descent needed below. There are no three
rational squares in progression of common difference $m=1$ or $2$.
Indeed the middle square would give an abscissa $X$ on
$Y^2=X(X^2-m^2)$ with $X>m$ if the smallest square is positive.
For $m=1$ the original and dual square-class images are contained
in $\{1,-1\}$ and $\{1,2\}$ respectively. For $m=2$ the bounds are
$\{1,-1,2,-2\}$ and $\{1\}$. The latter follows since the dual
curve has constant coefficient 16 in its quadratic and a class
2 would require $2f^4+8g^4$ square for coprime integers $f,g$.
The valuation at 2 is 1 or 3. These bounds give rank zero in both
cases by the two-isogeny formula. Good reduction at 3 has four
points, already accounted for by the identity and the three points
with zero ordinate. For smallest square zero a progression would
require both $m$ and $2m$ square. In particular no rational right
triangle has area one, since legs $x,y$ and hypotenuse $z$ give a
progression $((x-y)/2)^2,(z/2)^2,((x+y)/2)^2$ of difference $xy/2$.

Now $D$ cannot be a square, since $b^2,n^2,D$ would give difference
one after division by $a^2$. Nor is $D$ twice a square, since
$a^2,D/2,n^2$ would give difference two after multiplication by
$4/b^2$.

Neither of the odd integers $L_+,L_-$ is square. To see this,
express $a/n,b/n$ as $c_0^2-s_0^2,2c_0s_0$ in the real case or
$2c_0s_0,c_0^2-s_0^2$ in the imaginary case, with rational
$c_0^2+s_0^2=1$. The signs can always be arranged by exchanging
or negating $c_0,s_0$. For each of $L_+$ and $L_-$,
$$
 L_\pm/n=(x+2\sigma y)^2+y^2
$$
for a permutation $(x,y)$ of $(c_0,s_0)$ and some $\sigma\in\{1,-1\}$.
In the real case use $x=c_0$ and take $\sigma$ to be the displayed
sign. In the imaginary case both use $\sigma=-1$, taking $x=s_0$
for $L_+$ and $x=c_0$ for $L_-$. If this is square, division by $y^2$
gives $(t+2\sigma)^2+1$ square for $t=x/y$. Also $t^2+1=1/y^2$ is
square. Their product is $(t+\sigma)^4+4$. The rational right triangle
with legs $(t+\sigma)^2,2$ would have nonzero square area, since $t=-\sigma$
is impossible. Scaling gives area one. Finally $L_+L_-=C$ is
nonsquare by the [first independence lemma](README.md#4-independence-for-every-rational-circle-parameter).

The odd part of $D$ is coprime to $C$. An odd prime dividing both
cannot divide $n$ and must satisfy
$$
 (a/n)^2=-1,\qquad 3(1+4a/n)=0
$$
in its residue field. This leaves only 17, since 3 does not admit a
square root of $-1$. Modulo 17 a rational circle square with integral
coordinates has order dividing eight. Indeed the split norm-one group
has order 16 and the square root is also a unit at both primes above
17. Either coordinate of an eighth root has square $0,1$ or $1/2$,
none equal to $-1$ in this field. Thus the odd part of $D$ has an
odd-valuation prime outside $C$. This proves independence.

## 4. Reduction at the selected prime

The only nonidentity rational two-torsion point is $T$ by the
discriminant in §2. Independence proves rank at least three, and
in rank three it proves the index of $H$ odd. This uses
$\dim_{\mathbb F_2}E(\mathbb Q)/2E(\mathbb Q)=\mathrm{rank}+1$.

At $p\mid n$ the curve has good reduction, since $a,b$ are units,
$AC\equiv32d^2a^4$ and $B^2-4AC\equiv-64d^2a^4$. The first
marked point reduces to the identity by its pole. The second
reduces to $T$. The third reduces to another point of order two,
since $X_3\equiv4da(a-b)$ is a nonzero root of $X^2+BX+AC$
modulo $p$, using $b^2\equiv-a^2$. Thus $2H$ reduces to zero.

Every point in $H$ with square class $D$ belongs to $P_1+2H$
and hence reduces to the identity. But $R$ in (3) has that class
and its abscissa $A(1-v)/d$ is integral at $p$, so its reduction
is finite. If the rank equals three, put $I=[E(\mathbb Q):H]$.
Then $IR\in H$ still has class $D$ because $I$ is odd. Hence the
nonidentity reduction of $R$ has order dividing $I$. This proves
the theorem.

## 5. Arithmetic verification

Run the [proof script](signed.gp) with PARI/GP from the repository root.
The run here used version 2.17.3.

~~~sh
gp -fq -s 384M research/four-prime-endpoints/signed.gp
~~~

For each listed $p$, the script selects one of the four curves using
$G=\pi_p^8/p^4$. It also verifies 23
[two-prime blocks](quartic.md#6-several-primes-per-direction),
for 99 curves in total. Conjugation can be absorbed in the
coordinate signs.
The script checks the abscissas, all fifteen nonempty square-class
products and the upper bound three from [PARI's ellrank][gp].
It bounds the torsion order by a power of two using a gcd of good
reduction orders.

For each odd prime $\ell$ dividing $\#E(\mathbb F_p)$, the script
checks that the three marked points are independent modulo
$\ell E(\mathbb Q)$. It uses the [same reduction argument](README.md#6-finite-verification)
as for rank two, now with triples $(1,j,k),(0,1,k),(0,0,1)$.
A nonzero relation would survive at every good auxiliary prime $q$
after multiplication by $\#E(\mathbb F_q)/\ell$ whenever integral.
The first such informative prime produces a list of possible
relations. Later primes eliminate them all. The largest auxiliary
prime needed was 57943. There is no odd rational torsion, so no
tested $\ell$ divides the index. This contradicts §4.

## 6. The squarefree comparison

At commit `01c62e5f24f399e4736a58a921f142bb3e7bd4d3`,
[Long's block matching][blocks] first requires every prime to be
$1\bmod8$ for four same-parity singleton blocks at exponent one.
The [quartic matching][moving] then requires 2 to be a fourth
power at each prime, since every partner block is empty.
The local projection there requires a residue $t$ with $t,1+t,1-t$
all nonzero fourth powers. Signed choices of the original roots
can reverse entire columns of the sign matrix. This preserves the
same-parity condition.

For reproducibility, the following direct enumeration gives 135
primes below 10000 satisfying these three individual conditions.
Removing the 45 primes in the first list and the 76 in §1 gives
the fourteen displayed there.

~~~python
from math import isqrt

for p in range(9, 10000, 8):
    if any(p % q == 0 for q in range(2, isqrt(p) + 1)):
        continue
    fourth = {pow(x, 4, p) for x in range(1, p)}
    if 2 in fourth and any((1+t) % p in fourth and (1-t) % p in fourth
                           for t in fourth):
        print(p)
~~~

The determinants are from [Long's paired relation argument][pairs].
The additional constraint used here is that the two mixed pairings
give opposite coordinate types, and each signed coordinate of
a circle square supplies a square after the indicated translation
and division. The arithmetic result is a necessary condition at an
individual prime power. There is no bound here on the primes that
could occur in a general grid.

[yu]: https://www.math.kent.edu/~yu/research/comp.pdf#page=3
[gp]: https://pari.math.u-bordeaux.fr/dochtml/ref/Elliptic_curves.html#ellrank
[blocks]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/block-factors.md
[moving]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/moving-primes.md
[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md#1-two-determinant-tests
