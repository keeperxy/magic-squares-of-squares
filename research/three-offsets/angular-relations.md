# Repeated exponents in a three-offset relation

Take three nonzero rational offsets of distinct absolute values. For each
offset $r$, require $1\pm r$ to be rational squares. Choose a phase
$U=e^{iA}$ on the rational unit circle with imaginary part $r$ and real
part $1\bmod 4$ at 2. Such a phase is a square on that circle. Indeed, if
$1\pm r=s_\pm^2$, put
\[
 z=(s_++s_-)/2+i(s_+-s_-)/2.
\]
Then $z\bar z=1$ and $\operatorname{Im}(z^2)=r$. Choose the signs to give
$z$ odd real part. A primitive integral Pythagorean triple has odd
hypotenuse and its even leg is divisible by 4, so
$U=z^2\equiv1\bmod 8$ in $\mathbb Z_2[i]$.

Assume that, up to independent signs,
\[
 \sin A\pm\sin B=\pm b\sin C,\qquad b\in\{1,2\}.
\]
These are the $111$ and $211$ conditions respectively. Suppose the phases
also admit a multiplicative relation with equal exponent magnitudes on
the two labels on the left. After inverting phases it reads
\[
 U_A^aU_B^a=U_C^c,\qquad a,c>0,\quad\gcd(a,c)=1. \tag{1}
\]
Equivalently the corresponding three Gaussian valuation columns have
this primitive relation. A rational Gaussian unit of norm one with zero
valuation everywhere is in $\{\pm1,\pm i\}$, and the congruence at 2
leaves only $1$. Thus dividing out a common factor of the exponents is
legitimate.

**Theorem.** For $211$ one must have
\[
 \boxed{\quad 3\mid a,\qquad
 \gcd\big(c(c-2a)(c+2a),210\big)=1.\quad} \tag{2}
\]
In fact all three quotients
\[
 \frac{\cos(j\theta)}{\cos\theta},
 \qquad j=c,\ |c-2a|,\ c+2a, \tag{3}
\]
are positive rational squares for the same rational circle point
$e^{i\theta}$ defined below. The reduced hypotenuse of the doubled
offset is a **perfect cube** admitting a coprime factorization into
two integers, each at least its eighth root. In particular no one
prime power can exceed its seven-eighths power. At least **three**
distinct prime factors are necessary if $2a/c<5/6$ or
$6/5<2a/c<10$.

For $111$ one must have $\gcd(c,210)=1$.
In the sum case (S) one must have $a$ odd, $c\equiv\pm1\bmod 8$, and
no prime $3\bmod8$ can divide $c$.

For **both patterns**, each divisor $j>1$ of $c$ requires two
different primes $1\bmod 4j$ in the center outside the hypotenuse
of $C$, all distinct as $j$ varies. In particular **an hourglass
of type $111$ with a two-prime center would need both primes in
each reduced hypotenuse**, even allowing arbitrary prime powers.
[The exponent gap](two-prime-hourglass.md) applies this to exclude
all such center roots $p^kq$ for $1\le k\le16$.

**Independence criterion.** In any $211$ triple where some prime
occurring in the hypotenuses is missing from the doubled label, either
the three phases are independent or the cube and factorization
conditions above hold. In particular if the doubled label has
prime-power hypotenuse the phases are independent, and the common
center root has at least three distinct primes.

**Corollary.** For either additive pattern, two of the three primitive
hypotenuses must share two distinct primes at which their relative
Gaussian orientations disagree. In particular a frustrated six-cycle
without a frustrated four-cycle is impossible. This corollary assumes
no multiplicative relation. Section 10 gives a complementary condition
on the two largest coefficients of any relation, with no equality
assumption on them.

Christopher D. Long's
[zero-coefficient note](https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-zero.md)
gives the common-angle argument, the $111$ exclusions for $2\mid c$
or $3\mid c$, and the $211$ exclusions for $4\mid c$ or $3\mid c$.
We include the reduction to make the additional restrictions explicit.
The key extra steps are the sine product for $c\equiv2\bmod4$, the two
shifted cosine indices in (3), descents at the multipliers 5 and 7,
and the comparison at conjugate Gaussian primes in Section 7.
The corollary also follows by combining Long's
[three unit coefficients](https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md)
with the [coherence theorem](../prime-support/hourglass-sunit.md).
All the arguments here concern triples alone.

## 1. Half-angles and denominators

Choose rational circle points $e^{iH}=z_Az_B$ and $e^{iK}=z_A/z_B$
where $z_A,z_B$ are odd-real-part square roots. Thus
$e^{i(H+K)}=U_A$, $e^{i(H-K)}=U_B$. Put
\[
 g=\gcd(c,2),\qquad n=c/g,\qquad m=2a/g.
\]
Then $\gcd(n,m)=1$ and
\[
 e^{iH}=\pm V^n,\qquad U_C=\pm V^m,\qquad
 V=e^{i\theta}=(X+iY)/D
\]
for a primitive integral triple with $X,D$ odd, $4\mid Y$, $D>0$.
In fact the group of rational circle points with odd real part modulo
$\{\pm1\}$ embeds by valuations in a free abelian group. In this group
$m[H]=n[C]$, and if $rn+sm=1$ we can take $[V]=r[H]+s[C]$.
No nonzero power of $V$ has either coordinate zero, since otherwise
$V$ would have finite order and the third offset would vanish.
Also neither coordinate of $e^{iK}$ vanishes, by distinctness.

At an odd split prime $p$, the exponent of $p$ in the denominator of
either coordinate of a rational circle point $Z$ is $|v_\pi(Z)|$,
where $\pi\mid p$. This follows by adding or subtracting $Z,Z^{-1}$.
Inert primes never occur. In particular both coordinates of $V^j$
have denominator $D^{|j|}$ for $j\ne0$. At every prime outside $D$
the denominator of either coordinate of $e^{iK}$ has **even** exponent,
since $e^{iH}e^{iK}=U_A$ is a square and $e^{iH}$ is a local unit.

Addition and subtraction give the alternatives
\[
 2\sin(n\theta)\cos K=\pm b\sin(m\theta), \tag{S}
\]
\[
 2\cos(n\theta)\sin K=\pm b\sin(m\theta). \tag{D}
\]
Every cosine of a multiple of $\theta$ is odd at 2, and
$v_2(\sin(j\theta))=v_2(\sin\theta)+v_2(j)$ by the binomial expansion
for odd $j$ and then doubling. Hence (S) requires
\[
 1+v_2(n)=v_2(b)+v_2(m). \tag{4}
\]

We use one elementary consequence of Fermat's right triangle theorem.
For $e^{iu}$ rational on the circle with $\sin(2u)\ne0$,
$|\cos(2u)|$ cannot be a rational square. Indeed replace $u$ by
$u+\pi/2$ if necessary to make the cosine positive. The squares
$1,1-\sin^2u,1-2\sin^2u$ would form a progression of nonzero square
difference. With outer roots $r>t$ and middle root $s$, the triangle
of legs $r+t,r-t$ and hypotenuse $2s$ would have square area.
For an alternative certificate see the rank calculation for $E_1$ in
[Long's elliptic certificates](https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#elliptic-certificates).

## 2. Excluding every even value of $c$

Now $m$ is odd, so $V$ is a square on the rational circle, because
$V^m=\pm U_C$ is one and $-1=i^2$. In particular $D$ is a square.
In (D) no odd prime outside $D$ can divide both $\cos(n\theta)$
and $\sin(m\theta)$. Reduction of $V$ at a Gaussian prime above it
would give $V^{2n}=-1,\ V^{2m}=1$, incompatible since $m$ is odd.
The even denominator exponents of $\sin K$ therefore force all prime
exponents in the numerator of $\cos(n\theta)$ to be even. Thus
$|\cos(n\theta)|$ is a square, contradicting the preceding paragraph
applied to a square root of $V^n$.

In (S), (4) leaves just $b=2$ and $n,m$ odd. They cannot coincide,
since that gives $|\cos K|=1$. Now
\[
 0\ne(\sin(n\theta)\sin K)^2
   =\sin((n+m)\theta)\sin((n-m)\theta). \tag{5}
\]
The two positive indices $n+m,|n-m|$ are $2k,2l$ in some order,
with $k$ even, $l$ odd and $\gcd(k,l)=1$. An odd prime in the numerator
of $\cos(k\theta)$ cannot divide $\sin(k\theta)$. Nor can it divide
$\sin(2l\theta)$, since $V^{2k}=-1$ and $V^{4l}=1$ would give
contradictory values for $V^{2kl}$. Thus after expanding
$\sin(2k\theta)$ in (5), that prime occurs to even exponent in
$\cos(k\theta)$. Its denominator is a square and its numerator is odd,
so $|\cos(k\theta)|$ is a square. This time use the rational half-angle
$V^{k/2}$ to conclude the contradiction.

## 3. Three cosine quotients

We now have $n=c$ odd and $m=2a$ even. By (4) only $111$ with $a$
odd can use (S). For odd $j>0$ put
\[
 F_j=\frac{\cos(j\theta)}{\cos\theta},\qquad
 G_j=\frac{\sin(j\theta)}{\sin\theta}.
\]
Their exponents at $p\mid D$ are $-(j-1)v_p(D)$, even.
The binomial expansion gives $F_j\equiv1$ and $G_j\equiv j\bmod8$.
Outside $2D$ we use
\[
 \begin{aligned}
 p\mid X &: \quad v_p(F_j)=v_p(j),\qquad
 v_p(\sin(m\theta))=v_p(\cos\theta)+v_p(m),\\
 p\mid Y &: \quad v_p(G_j)=v_p(j),\qquad
 v_p(\sin(m\theta))=v_p(\sin\theta)+v_p(m).
 \end{aligned} \tag{6}
\]
Indeed apply the odd-prime lifting formula to $-V^2$ in the first
line and $V^2$ in the second. For a Gaussian unit $T$ locally congruent
to 1, $v_\pi(T^h-1)=v_\pi(T-1)+v_p(h)$ follows by the binomial theorem,
first for $h$ prime to $p$, then for $h=p$. All primes here are
unramified. In particular $F_j,G_j$ are integral outside $D$.

In (D), **$F_n$ is a positive rational square**. At a prime
$p\nmid 2DX$ dividing $\cos(n\theta)$, we cannot have
$\sin(m\theta)\equiv0$. Otherwise $V^{2n}=-1,\ V^{2m}=1$ would give
$V^4=1$ by coprimality, thus $V^2=-1$ and $p\mid X$. Hence the
denominator restriction on $\sin K$ makes $v_p(F_n)$ even.
At $p\mid X$ only $p\mid n$ needs attention, and then (6) makes
$v_p(\sin K)=-v_p(n)$, which must be even. Finally $F_n\equiv1\bmod8$
rules out a negative square.

For $211$ we have two more indices. Indeed
\[
 (\cos(n\theta)\cos K)^2
    =\cos^2(n\theta)-\sin^2(m\theta)
    =\cos((n+m)\theta)\cos((n-m)\theta).
\]
Thus $F_{n+m}F_{|n-m|}$ is a nonzero square. The two odd indices are
coprime. A common odd prime of the corresponding cosine numerators
would give $V^{2(n+m)}=V^{2|n-m|}=-1$, hence $V^2=-1$. At such primes
(6) gives $v_p(F_j)=v_p(j)$, positive for at most one index.
Thus the two quotients are coprime outside $D$. As before both are
positive squares. This proves (3).

## 4. The multipliers 3, 5 and 7

Suppose $F_j$ is a square for some odd $j$, and $q\mid j$ with
$q=3,5$ or $7$. Set $\phi=(j/q)\theta$. Write
\[
 F_j=F_{j/q}L_q,\qquad L_q=\frac{\cos(q\phi)}{\cos\phi}.
\]
An odd prime outside $D$ common to the two factors must divide
$\cos\phi$, so (6) for the angle $\phi$ gives $v_p(L_q)=v_p(q)$.
Thus all prime exponents of $L_q$ are even except possibly at $q$.
Since $L_q\equiv1\bmod8$, the only possibilities are $L_q=w^2$,
or $q=7$ and $L_7=-7w^2$. Write $s=\sin\phi$.

* For $q=3$, $w^2=1-4s^2$. Then $x=4s^2$ gives a nonzero ordinate
  $y=4s\cos\phi\, w$ on $y^2=x(x-1)(x-4)$.
* For $q=5$, $w^2=1-12s^2+16s^4$. Then $x=16s^2$,
  $y=16s w$ give a nonzero ordinate on
  $y^2=x(x^2-12x+16)$.
* For $q=7$, $L_7=1-24s^2+80s^4-64s^6$. Both classes are impossible
  by the [seventh-multiple lemma](seventh-multiple.md), since
  $0<|s|<1$.

Section 6 excludes the first two points. This excludes 3, 5 and 7 from every
index in (3). Since each of $n,n-m,n+m$ is prime to 3, necessarily
$3\mid m$, proving (2). For $111$ in (D) this gives $\gcd(c,210)=1$.

## 5. The remaining sum case for $111$

Here $G_n$ is a signed rational square. Indeed at any odd $p$ outside
$D$ dividing both $\sin(n\theta)$ and $\sin(m\theta)$ we have
$V^{2n}=V^{2m}=1$, so $p\mid Y$. The proof for $F_n$ now applies to
$G_n$ with the second line of (6) and $\cos K$ in place of $\sin K$.
In particular $c=n\equiv\pm1\bmod8$.

For any prime $q\mid n$, use
$\phi=(n/q)\theta$ and
\[
 G_n=G_{n/q}\,\frac{\sin(q\phi)}{\sin\phi}.
\]
The last quotient is $q\bmod8$, and all its exponents away from $q$
are even by the same common-factor argument as in Section 4.
For $q=7$ it must therefore be $-w^2$ or $7w^2$. But it is also
$-f(\cos\phi)$ for the polynomial in the
[seventh-multiple lemma](seventh-multiple.md), impossible.

Now let $q\equiv3$ or $5\bmod8$. Then $q$ occurs in the last
quotient to odd exponent, necessarily in the numerator,
and also divides $G_{n/q}$. In particular $q\nmid D$ and
$q\mid\sin\phi$. If $q\nmid Y$ then $q\nmid\sin(m\theta)$ by
coprimality, so (S) forces $q$ into the denominator of $\cos K$.
If $q\mid Y$ the same conclusion follows from (6) and $q\mid n$.
Thus **$q$ must split in $\mathbb Z[i]$**, ruling out every prime
$q\equiv3\bmod8$.

To exclude 5, factor the sine quotient one step earlier. Up to
sign $P=X+iY$ is a square $\eta^2$ in $\mathbb Z[i]$, where $\eta=u+iv$
has odd real part. Indeed $P$ and $\bar P$ are coprime, have product
$D^2$, and the unit factor is real by parity. For odd $n$ we have
\[
 D^{n-1}G_n=
 \frac{\operatorname{Re}(\eta^n)}u\,
 \frac{\operatorname{Im}(\eta^n)}v.
\]
The two factors are coprime integers since $\eta^n$ has coprime
coordinates. Their product is a signed square. Suppose $5\mid n$
and write $\eta^{n/5}=h+ik$. The first factor is
\[
 (h/u)(h^4-10h^2k^2+5k^4).
\]
Only 5 can divide both factors in this display. The quartic is
$1\bmod8$ since $h$ is odd and $k$ even, so it must be a positive
square even at 5. Dividing by $h^4$ gives
$w^2=1-10t^2+5t^4$ with $t=k/h\ne0$. Thus $x=5t^2,y=5tw$
is a point of nonzero ordinate on $y^2=x(x^2-10x+5)$,
excluded next.

## 6. The three descent certificates

For $y^2=x(x^2+Ax+B)$ use the
[standard 2-isogeny descent](https://www.math.kent.edu/~yu/research/comp.pdf#page=3)
as in [the hourglass note](../prime-support/hourglass-sunit.md).
The dual coefficients are $-2A,A^2-4B$. If $I,I'$ are the two
square-class images, $2^{\mathrm{rank}}=|I||I'|/4$. The classes are
represented by signed squarefree divisors $b_1$ of $B$ and require
\[
 N^2=b_1r^4+Ar^2s^2+(B/b_1)s^4,\qquad \gcd(r,s)=1.
\]
All three original curves have nonnegative abscissas. For the first
two only $1,2$ need be considered.

* For $A=-5,B=4$, class 2 requires
  $2r^4-5r^2s^2+2s^4$ square. With both variables odd this is
  $7\bmod8$, and with exactly one odd it is $2\bmod4$.
  The dual has $B'=9$, hence at most four classes.
  This is Long's $E_-$ calculation.
* For $A=-12,B=16$, class 2 requires
  $2r^4-12r^2s^2+8s^4$ square. With $r$ odd this is $2\bmod4$,
  and with $r$ even, $s$ odd it is $8\bmod16$.
  The dual $y^2=x(x+4)(x+20)$ has at most eight classes
  $\{\pm1,\pm2,\pm5,\pm10\}$. Class 2 would require
  $2r^4+24r^2s^2+40s^4$ square, excluded by exactly the same two
  residues. Since the image is a subgroup, its size is at most four.
* For $A=-10,B=5$ the image lies in $\{1,5\}$ and the dual has
  $A'=20,B'=80$. Its classes $\pm2$ would require
  $\pm2r^4+20r^2s^2\pm40s^4$ square, excluded modulo 4 for $r$ odd
  and modulo 16 for $r$ even. Its class $-1$ requires
  $-r^4+20r^2s^2-80s^4$ square, impossible modulo 4 for odd $r$.
  For $r=2u$ and odd $s$, divide by 16 to get
  $-u^4+5u^2s^2-5s^4\equiv3\bmod4$. As the dual image contains
  the class of 80, these tests leave just $1,5$.

Thus all three curves have rank zero. Directly counting $1+\sum_{x\in
\mathbb F_p}(1+\chi_p(x^3+Ax^2+Bx))$, with $\chi_p(0)=0$, gives
good reduction counts $8,8$ at $5,7$ for the first curve, $4,4$
at $3,7$ for the second, and $2,8$ at $3,11$ for the third. Hence
the torsion orders divide 8, 4 and 2 respectively. On the first
curve no nonzero 2-torsion point can be
halved. Its abscissa minus each of the other roots would have to be
a square by the [halving criterion](https://arxiv.org/abs/1702.02255).
For the largest root the differences are 4 and 3, and for each
smaller root one is negative. The second curve has just one nonzero
rational 2-torsion point, $(0,0)$. The duplication formula would
require $x^2=16$ for a half of this point, and neither $4$ nor $-4$
gives a real ordinate. This leaves only points of order dividing two
on each curve.

## 7. A Gaussian comparison for two square quotients

Return to $211$. Here $3\nmid X$. Otherwise $V$ reduces to $\pm i$
modulo 3, and since $3\mid m$, $3\nmid n$, (6) and (D) give
$v_3(\sin K)=v_3(m)>0$. Thus $e^{iK}$ reduces to $\pm1$ and
$e^{iH}$ to $\pm i$. This would make $U_A$ reduce to $\pm i$, whereas
the squares in the norm-one group modulo 3 are $\pm1$.
Consequently $D\ge13$. Indeed $D>1$ has only split prime factors,
and $D=5$ would give $|X|=3$.

Let $r>s>0$ be relatively prime odd indices for which $F_r,F_s$
are squares. Put $P=X+iY$, so $|P|=D$ and $P,\bar P$ are coprime.
For $j=r,s$ there is an odd positive integer $W_j$ with
\[
  W_j^2=D^{j-1}F_j,\qquad 2XW_j^2=P^j+\bar P^j.
\]
Integrality follows from the denominator calculation and the $W_j$
are prime to $D$. Set $l=(r+s)/2$ and $T=2XW_rW_s$. Then
\[
 T^2=(P^r+\bar P^r)(P^s+\bar P^s),\qquad |T|\le 2D^l. \tag{7}
\]
For each prime of $\bar P$ there is one sign $\epsilon$ such that
$T\equiv\epsilon P^l$ at that prime. It is the same sign to the full
power in $\bar P^s$ by (7), since the opposite factor is a unit.
This partitions the rational prime powers in $D$ into two coprime
products. Write $D_1$ for either product and $P_1$ for the part of
$P$ above it. Each $p^v\parallel D$ occurs in $P$ as a Gaussian prime
to power $2v$, so $|P_1|=D_1$.

The nonzero rational integer $T-\epsilon(P^l+\bar P^l)$ is divisible
by $\bar P_1^s$ and hence by $P_1^s$ as well. Nonvanishing follows
from the exact difference of squares
\[
 T^2-(P^l+\bar P^l)^2
   =D^{2s}(P^{(r-s)/2}-\bar P^{(r-s)/2})^2\ne0 .
\]
Thus on **each** side of the partition
\[
 \boxed{D_1^{2s}\le4D^{(r+s)/2}.} \tag{8}
\]
If $r<3s$, both sides must be nonempty. Otherwise $D_1=D$
would imply $D^{(3s-r)/2}\le4$, contradicting $D\ge13$.

Among the three indices in (3) one can choose $r>s$ with
$r/s\le1+\sqrt2$. They are pairwise coprime, and distinct since
$m=2n$ would give $n=1,m=2$, contradicting $3\mid m$.
If $m<n$, use $r=n+m,s=n$. Otherwise put $t=(m-n)/n$. After
division by $n$ the indices are $1,t,2+t$. For $t<1$ the smaller
of $1/t,2+t$ is at most $1+\sqrt2$, and for $t>1$ the smaller of
$t,1+2/t$ is at most 2. Hence $D$ has at least two distinct prime
factors, so $D\ge65$.

In fact $D_1\le D^{7/8}$ on both sides. By (2) we have $s\ge11$,
since $s=1$ allows no odd $1<r<3$. Taking logarithms in (8) gives
\[
 \frac{\log D_1}{\log D}
 \le\frac{2+\sqrt2}{4}+\frac{\log 2}{11\log65}<\frac78.
\]
The reduced hypotenuse of the doubled label is $D^a$ since
$U_C=\pm V^m$ and $m=2a$. Thus it is a cube by (2) and the splitting
of $D$ gives the asserted splitting of the hypotenuse.

### Forcing three prime factors

For the three indices in (3) we can extend the different-sign test
to any pair $r>s$ with $r<11s$. The ratios $r=3s,7s$ are excluded
by (2). For $3s<r<7s$ put $k=1$, and for $7s<r<11s$ put $k=2$.
In each case $2ks<l<2(k+1)s$. Form
\[
 R=\sum_{j=0}^k {1/2\choose j}
   (P^{l-js}\bar P^{js}+\bar P^{l-js}P^{js}),\qquad
 b=\min((k+1)s,l-ks).
\]
We have
\[
  \bar P_1^b\mid T-\epsilon R \tag{9}
\]
in $\mathbb Z[i,1/2]$. Indeed, divide (7)
by $P^{2l}$ at a prime of $\bar P_1$, and put $v=\bar P/P$. The
right side is $(1+v^r)(1+v^s)$. Squaring the first $k+1$ binomial
terms for $(1+v^s)^{1/2}$ gives this product modulo $v^{(k+1)s}$
because $r>(k+1)s$. The sign is fixed modulo the prime and 2 is
invertible, so the approximation holds to this same precision for
the chosen square root. The conjugate terms of $R$ cost at most the
reduction in precision to $l-ks$.

Take $d=2$ for $k=1$ and $d=8$ for $k=2$. Then $d(T-\epsilon R)$
is a nonzero rational integer. Indeed $v_2(T)=1$ and every parenthesis
in $R$ has valuation 1 since $P\equiv1\bmod2$. The last term has
strictly smallest valuation, using the coefficients $1,1/2,-1/8$.
By conjugation in (9) and the triangle inequality,
\[
 D_1^{2b}\le d|T-\epsilon R|\le 42D^l.
\]
Since $2b>l$ and $D\ge65$, $D_1=D$ is impossible.

To see the consequence for three indices, at each prime of $\bar P$
choose the reference residue $W_j/P^{(j-1)/2}$ for one index.
The other two such residues equal this one up to sign, since all
three squares are $P/(2X)$ modulo the prime. The sign of a pair
in (7) is precisely the product of its two signs. Thus if $D$ has
only two prime factors there are just two sign vectors up to overall
negation. Two indices must have the same vector up to negation,
so the sign for this pair is constant over $D$.

Consequently $D$ needs at least **three** prime factors whenever
the largest index divided by the smallest is less than 11. In terms
of $m/n$ this holds for
\[
 0<m/n<5/6\qquad\text{or}\qquad 6/5<m/n<10 .
\]

Finally a prime absent from this hypotenuse but occurring in the
others has equal exponent in those two by the denominator lemma.
Its row forces equal absolute coefficients on those columns in
any multiplicative relation. Neither can be zero, and if the third
coefficient were zero the two absolute offsets would coincide.
This proves the independence criterion. If the doubled label has
prime-power hypotenuse there must be another prime by the coherence
theorem. Independence requires at least three primes because each
split rational prime contributes only one valuation row.

## 8. The center root and its extra primes

For either additive pattern put
\[
  W^2=
  \begin{cases}
  D^{n-1}F_n &\text{in (D)},\\
  D^{n-1}|G_n| &\text{in (S)}.
  \end{cases}
\]
Sections 3 and 5 show that $W$ is a positive odd integer prime to $D$.
Let $e$ be the least common multiple of the three reduced hypotenuses.
Then
\[
 \boxed{e^2=D^{\max(n,m)}W^2,\qquad
 \omega(e)\ge\omega(D)+2(\tau(c)-1).} \tag{10}
\]
Here $\omega$ counts distinct prime factors and $\tau$ counts positive
divisors. More precisely, for each divisor $j>1$ of $c$ there are
two primes dividing $W$ congruent to $1\bmod 4j$, all distinct.

First consider an odd prime outside $D$. In (D) write
$\sin(m\theta)/\cos(n\theta)$ as the quotient of
$\sin(m\theta)/\cos\theta$ by $F_n$. The first factor is integral
there and is a unit whenever the second vanishes modulo the prime,
by (6) and coprimality as in Section 3. Thus the exact denominator
exponent of $e^{iK}$ is $2v_p(W)$. The same argument in (S) uses
$\sin(m\theta)/\sin\theta$ and $G_n$. All primes of $W$ therefore
split. Both $U_A,U_B$ have this denominator exponent since $e^{iH}$
is a unit there.

At $p\mid D$, the denominator exponent of $e^{iK}$ from (S) or (D)
is $\max(m-n,0)v_p(D)$. Taking the larger absolute Gaussian valuation
of $e^{i(H+K)},e^{i(H-K)}$ adds this to $nv_p(D)$, giving the first
formula in (10). In particular $D$ is a square if $n>m$.
Recall that $n=c$ and $m=2a$ throughout these cases.

For the prime count, write $P=X+iY=\pm\eta^2$ with $\eta=u+iv$
as in Section 5. Take the Lehmer pair
\[
 (\alpha,\beta)=
 \begin{cases}
 ((1+i)\eta/\sqrt2,(1-i)\bar\eta/\sqrt2)&\text{in (D)},\\
 (\eta,\bar\eta)&\text{in (S)}.
 \end{cases}
\]
These are algebraic integers by their squares. Their product is
$D$ and their squared sum is $2(u-v)^2$ or $4u^2$, respectively,
nonzero and coprime to $D=u^2+v^2$. The ratio is $\pm iV$ or
$\pm V$ and has infinite order. For the Lehmer sequence with
numerator $\alpha^k-\beta^k$ and denominator $\alpha-\beta$ at
odd $k$ or $\alpha^2-\beta^2$ at even $k$, we have
\[
 |\widetilde u_{2n}|
 =\left|\frac{(\alpha^2)^n-(\beta^2)^n}{\alpha^2-\beta^2}\right|
 =W^2.
\]

For each divisor $j>1$ of $n$, **both** $j$ and $2j$ have primitive
prime divisors of their Lehmer terms. Use
[Bilu, Hanrot and Voutier](https://doi.org/10.1515/crll.2001.080)
for indices above 30, and Theorem C, Table 2 there for the remaining
indices. By $\gcd(n,210)=1$ the only relevant defective indices in
that table are 13 and 26. Their squared sums up to sign are 1 and
7, respectively, whereas ours is even. The small-index corrections
of [Voutier](https://arxiv.org/abs/2411.07909) do not affect these
indices.

For $k=j,2j$ the primitive prime divisor $p$ avoids
$(\alpha^2-\beta^2)^2$ and all earlier terms. It divides
$\widetilde u_{2n}$ since $k\mid 2n$, so $p\mid W$ and $p$ splits.
At a prime above $p$ the ratio $\alpha/\beta$ reduces to an element
of $\mathbb F_p^\times$, since it is in $\mathbb Q(i)$, and has
exact order $k$ by primitivity. The conjugate reduction just inverts
the ratio, so the order depends only on the rational prime. These
orders distinguish all primes obtained because all $j$ are odd.
Also $j\mid p-1$ and $4\mid p-1$,
giving the assertion and (10).

For $211$ under (1), a center supported on fewer than four primes
now requires $c=1$. For $111$, suppose the center has just two prime
divisors and some hypotenuse uses only one. Take that label as $C$.
The three valuation columns have rank at most two, and the missing
prime forces equal absolute coefficients on $A,B$ as in the
independence criterion. Hence (1) holds. The other prime is the
entire support of $D$, so (10) forces $n=c=1$. But then $W=1$,
contradicting the first formula in (10).

### Primitive rows for $211$

In this case put $u=\sin C$ and, after absorbing signs,
$\sin A=u+v,\ \sin B=-u+v$. This is possible in (D) by swapping
$A,B$ if necessary. In the array with values
$e^2(1+iu+jv)$ for indices $i,j\in\{-1,0,1\}$, the two outer rows
consist of squares. **Each outer row has coprime roots.** If the
middle row is also complete, it too has coprime roots.

Indeed a prime $p$ common to the roots of an outer row is odd and
cannot divide $e$ by primitivity. In its residue field
$u=\pm1$ and $v=0$. Hence $U_C^2=-1$ and $U_AU_B=1$, since the
first two sines are opposite and equal to $\pm1$. This gives
$V^{2m}=-1,\ V^{2n}=1$ modulo a Gaussian prime above $p$, impossible
since $n$ is odd.

For the middle row, $|v|=|\sin(n\theta)\cos K|$. At primes of $D$,
$m\ne n$, so (D) gives either a pole of $\sin K$ or a zero and
thus a pole of $\cos K$ of the same order or a unit, respectively.
At primes of $W$, $\cos K$ has its full denominator and
$\sin(n\theta)$ is a unit since $\cos(n\theta)$ vanishes there.
Thus $v$ has reduced denominator exactly $e^2$ by (10).
This proves the assertion for the middle row. In particular a
full square in this case would have primitive rows on this axis.

## 9. A four-cycle is necessary

Write $h_j$ for the reduced hypotenuse of $z_j$, so that the offset
has denominator $h_j^2$. For each split prime $p$ choose $\pi\mid p$.
The signed valuation of $U_j$ there is
$2\sigma_{pj}v_p(h_j)$ with $\sigma_{pj}=\pm1$ whenever $p\mid h_j$.
By [Sections 2 and 4 of the hourglass note](../prime-support/hourglass-sunit.md)
each maximum hypotenuse exponent occurs at least twice and the
orientation signs cannot be made constant in each row by column
inversions.

Suppose that for every pair of columns $i,j$ the product
$\sigma_{pi}\sigma_{pj}$ is independent of the shared prime $p$.
Label each pair sharing a prime by this product. If the graph on the
three columns is a forest, or a triangle with label product $+1$,
then successive column switches along a spanning forest make all
labels $+1$. That is the forbidden coherent orientation. A triangle
with label product $-1$ is therefore required. No prime can occur in
all three columns, since it alone would give product $+1$.

Switch columns to make all three labels $-1$. Each prime now occurs
in just two columns with equal exponent and opposite orientations.
This gives $U_AU_BU_C=1$ by the normalization at 2. For $211$ this
contradicts (2) with $a=c=1$. For $111$, invert the third phase and
use $C=A+B$ modulo $2\pi$. In (S) with $n=1,m=2$ one obtains
$\cos K=\pm\cos H$, and in (D) one obtains $\sin K=\pm\sin H$.
Both imply $H+K$ or $H-K$ is a multiple of $\pi$, forcing a zero
offset. This proves the corollary.

## 10. The two largest coefficients of an arbitrary relation

Suppose there is any multiplicative relation. Order its labels $i,j,k$
by decreasing absolute coefficient, allowing ties. Then the pair
$i,j$ has **constant relative orientation** at all common primes.
In fact, switch columns to make the coefficients nonnegative. At
least two columns have nonzero coefficient since no offset vanishes.
In every row at least one of $i,j$ is extreme by the denominator lemma.
If both indices were nonzero with the same sign, their weighted sum
in absolute value would exceed the second coefficient times the
maximum index magnitude. The last column could not cancel it.
This proves the assertion even with zero third coefficient.
In particular three pairwise orientation disagreements imply
independence.

Put $G_l=e/h_l$ for the gcd of the two integer roots opposite
one another at label $l$ in the primitive array. These three gcds
are pairwise coprime. The largest-coefficient pair satisfies
\[
 \begin{array}{ll}
 111:& G_iG_j>G_k^2,\\[2pt]
 211:& G_iG_j>L\displaystyle\prod_{p\mid e}p^{v_p(b_0)}.
 \end{array} \tag{11}
\]
Here in the second line take integer offsets $a_0,a_0+b_0,a_0-b_0$
with $a_0,b_0>0$ around $e^2$, and $L$ the product of the two
outer-row gcds as in [the parallel progression note](parallel-progressions.md).
In particular if the product of the two largest gcds is at most the
right hand side for $211$, the three phases are independent.

For the proof use the original square roots of the phases, so their
Gaussian valuation magnitudes are $v_p(h_l)$. Of the two points
$z_i z_j,z_i/z_j$, one has reduced denominator $G_iG_j$. Indeed,
constant relative orientation allows subtraction of the magnitudes
at every prime, and at most one is below $v_p(e)$. The product of
the two denominators is $e^2$. Choose signs of the offsets (inverting
phases as necessary) so their difference is the remaining signed
offset for $111$, or has magnitude $b_0$ or $2b_0$ for $211$.
The addition formula as in (10) of the parallel progression note
factors the absolute difference of the two integer offsets as twice
the product of the primitive real numerator of $z_i z_j$ and the
primitive imaginary numerator of $z_i/z_j$, taken in absolute value.
Both are nonzero and strictly smaller than their denominators.

In the first case $G_k^2$ divides the difference and is prime to
$G_iG_j$. In the second, each prime of $e$ dividing $b_0$ is prime
to all the $G_l$, since $e,a_0,b_0$ have no common prime.
All this divisibility must therefore go to the numerator with
denominator $G_iG_j$, the other denominator containing the primes
in question. For $211$ each numerator is also divisible by $L$,
coprime to $e$, by the same outer-row reduction as in the parallel
progression note. This proves (11).

These arguments leave open both independent triples and dependencies
outside the exclusions above.
