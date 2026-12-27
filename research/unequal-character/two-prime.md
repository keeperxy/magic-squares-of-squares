# Two-prime exclusions for arbitrary exponents

**Claim.** Take the three phases in the [main proof](README.md)
with equal additive coefficient magnitudes. Suppose the absolute
multiplicative coefficients are $1,k,k+1$, with $k\ge2$ arbitrary.
Then at least three distinct primes occur in the reduced denominators
of the three phases together. In particular a two-prime center root
is impossible in this family, even with arbitrary exponents.

For additive magnitudes $211$ we prove the same conclusion except
possibly when $f(1)f(-1)=0$ and $u\ne v$. The exact outstanding
patterns are listed at the end. All these claims concern triples
alone.

The [two-prime hourglass argument](../three-offsets/two-prime-hourglass.md)
uses a one-prime expansion of a square root and gives an exponent gap
for $111$ without assuming this character. Here the character and the
[fourth-power calculation](fourth-power.md) allow an approximation to a
fourth root at the one prime. We give its Padé identity below.
In fact the estimates apply to each group of primes choosing the same
local root, and the finite calculation allows composite $D$ throughout.

## 1. The remaining $111$ pattern

Use the notation of [the fourth-power calculation](fourth-power.md).
The main proof handles $n=k+1\le20$, so take $n\ge21$.
Under a two-prime hypothesis, $D$ and $A$ are powers of distinct
primes since both exceed one. Section 5 of that calculation rules out
the case where $L^2+vL+1$ divides $f(L)$. If $v=-1$ then $f(1)=u$.
If $v=1$ and $u=-1$ then $f(1)=-u$. Both contradict Section 3.

Thus $f(L)=L^n+L+1$, $n\not\equiv2\bmod3$, and $a=3$. In fact we
shall rule out a prime power $D$ in this pattern without any assumption
on the number of primes in $A$. We have
$$
      q=3 A^2/D^n,\qquad |\eta|=\sqrt A<D^{n/4},\qquad
      (1+T+T^n)/3\in\mathbb Q(i)^{\times4}.                 \tag{1}
$$
The strict inequality follows from $|q|<3$ and the equality condition
in the triangle inequality.

## 2. A Padé identity

For $r\ge s\ge1$ and $\alpha=1/4$ or $1/2$ put
$$
  P_{r,s}(t)=\sum_{j=0}^r \binom{r+s-j}{s}\binom{s+\alpha}{j}t^j,\qquad
  Q_{r,s}(t)=\sum_{j=0}^s \binom{r+s-j}{r}\binom{r-\alpha}{j}t^j .
$$
Then
$$
                   Q_{r,s}(t)(1+t)^\alpha-P_{r,s}(t)         \tag{2}
$$
has exact order $r+s+1$ at $t=0$. Indeed extract the coefficient of
$z^s$ from
$$
                 (1+z)^{r-\alpha}(1+z+t)^{s+\alpha}.
$$
Expanding in $t$ gives $P_{r,s}$ through degree $r+s$, since for
$r<j\le r+s$ the coefficient $\binom{r+s-j}{s}$ vanishes. At degree
$r+s+1$ the coefficient is $(-1)^s\binom{s+\alpha}{r+s+1}\ne0$.
On the other hand substituting $z=(1+t)y$ and compensating by
$(1+t)^{-s}$ gives
$$
 (1+t)^\alpha [y^s]\,(1+y)^{r+s}
                  \left(1+\frac{ty}{1+y}\right)^{r-\alpha}
       =(1+t)^\alpha Q_{r,s}(t).
$$
Write $P_m,Q_m$ for the diagonal pair with $r=s=m$.
Consequently $P_m Q_{m-1}-Q_m P_{m-1}$ for $m\ge2$ is a nonzero
constant times $t^{2m-1}$, by (2) and the degree bound.

All the binomial series coefficients here are integral at odd primes.
In each consecutive product with step 4 or 2, every odd prime power $p^d$
occurs at least $\lfloor j/p^d\rfloor$ times among the $j$ numerators.
The denominator at 2 has exponent at most $3j$ or $2j$ respectively
since $v_2(j!)\le j$. Thus for $\alpha=1/4$, $8^m$ clears $P_m,Q_m$.
For $|t|=1$,
$$
               8^m\big(|P_m(t)|+|Q_m(t)|\big)\le3\cdot64^m .
$$
Indeed $\binom{2m-j}{m}\le4^m$ and the other binomial coefficients
are bounded by $\binom{m+1}{j}$ and $\binom{m}{j}$, respectively.

## 3. Bounding primes with the same local root for $111$

Use $\alpha=1/4$. Write $\Delta=Z^{-2}=\bar\xi^2/\xi^2$ and
$B=\eta/\bar\eta$, so
$H=B^2$. The equality of $q$ and its conjugate gives
$$
     B^4(1+\Delta^{n-1}+\Delta^n)=1+\Delta+\Delta^n.
$$
At each Gaussian prime of $\bar\xi$, $\Delta$ has positive valuation.
Choose the unique $\epsilon\in\{\pm1,\pm i\}$ congruent to $B$ modulo
the prime. Write $\rho$ for the product of the full prime powers of
$\bar\xi$ choosing this $\epsilon$, and $D_\epsilon=\rho\bar\rho$. Then
$$
       B\equiv\epsilon(1+\Delta)^{1/4}
                           \pmod{\rho^{2(n-1)}} .            \tag{3}
$$
Here the binomial series converges and has reduction 1. Taking fourth
powers proves the congruence since the other three linear factors
are units at this place.

Let $m=\lfloor(n-2)/2\rfloor$. For $j=m,m-1$ form
$$
       F_j=8^j\xi^{2j}
            \big(\eta Q_j(\Delta)-\epsilon\bar\eta P_j(\Delta)\big)
               \in\mathbb Z[i].
$$
At least one is nonzero by the determinant after (2). For such a $j$,
$\rho^{4j+2}$ divides $F_j$ by (2) and (3), since $2j+1\le n-1$.
Taking complex absolute values gives
$$
 D_\epsilon^{2j+1}\le |F_j|<3\cdot64^j D^{j+n/4}.
$$
If $D_\epsilon=D$, as must happen for a prime power, it follows that
$$
 \left(\frac{D}{4096}\right)^{j+1-n/4}
               <3\cdot64^{n/2-j-2}\le24.
$$
The exponent on the left is at least $(n-6)/4\ge15/4$, so
$D<16384$. This bound is independent of $n$.

## 4. Two more bounds for doubled weights

We continue to require $n\ge21$. As before we work with a common
local root at every prime of $\bar\xi$, a condition automatic for a
prime power $D$.

### Equal endpoints and a root at $1$ or $-1$

Take $(u,v,w)=(1,1,2)$ with $f(-1)=0$, or $(-1,-1,2)$ with $f(1)=0$.
Then $n$ is even, in the second case by (3) of the main proof.
The same calculation as in (3) here gives
$B\equiv\epsilon(1+2u\Delta)^{1/4}\pmod{\bar\xi^{2(n-1)}}$.
Use $F_j$ at $2u\Delta$ with $4^j$ in place of $8^j$ since the
argument now supplies one power of 2 per degree. This time
$$
  4^j\left(|P_j(2u\Delta)|+|Q_j(2u\Delta)|\right)\le4\cdot48^j
$$
by the same binomial bounds with $3^{j+1}+3^j$ in place of
$2^{j+1}+2^j$. Also $|\eta|<\sqrt2 D^{n/4}$ from $|q|<4$ and
$|a|\ge1$. Thus
$$
  (D/2304)^{j+1-n/4}<4\sqrt2\cdot48^{n/2-j-2}\le4\sqrt2.
$$
As $j+1-n/4\ge(n-4)/4\ge9/2$, this gives $D<4096$.

Put $L=|X|$ for $u=1$ or $L=|Y|$ for $u=-1$, and
$h=L/\gcd(L,n-2)$. Section 4 of the fourth-power calculation gives
$$
   h\equiv\epsilon_0\bmod8,\qquad
   a=\epsilon_0\,4L^2/h,\qquad \epsilon_0\in\{1,-1\}.
$$
Indeed for $u=1$ use $a/4\equiv1\bmod8$ and $L$ odd. For $u=-1$
use $b/2\equiv1\bmod8$ and $ab=8Y^2$. If $h$ is a square then
$a/u$ is the square of a Gaussian integer $s$. In (4) of that
calculation this gives the factors $s\bar\eta^2\pm J^2$, each of
absolute value less than $3D^{n/2}$ since $|a| A^2<4D^n$.
At each prime of $\bar\xi$ at most one factor can be divisible by
that prime. If one factor absorbed all the primes its absolute value
would be at least $D^{n-1}$, impossible. Thus square $h$ already
requires two primes and it suffices to check nonsquare $h$.

### The case $(u,v,w)=(2,1,1)$

Here $a=4$ and $A<D^{n/2}$. Conjugate (4) of the fourth-power
calculation to get
$$
       (2\eta^2/\xi^n)^2=1+\Delta+2\Delta^n.
$$
Thus $2\eta^2/\xi^n\equiv\epsilon(1+\Delta)^{1/2}
\pmod{\bar\xi^{2n}}$ with $\epsilon=\pm1$.
Use $\alpha=1/2$ and the two pairs with
$$
 s=\lceil(n-2)/4\rceil,\ \lceil(n-2)/4\rceil+1,
                      \qquad r=n-1-s.
$$
Their determinant is a nonzero multiple of $t^n$. It has order at
least $n$ by (2), and its unique term of highest degree comes from
the larger $r$ paired with the larger $s$, with both leading
coefficients nonzero. Thus at least one of
$$
      4^r\xi^{2s}\big(2\eta^2 Q_{r,s}(\Delta)
                         -\epsilon\xi^n P_{r,s}(\Delta)\big)
$$
is nonzero. It is integral by $n+2s\ge2r$ and the denominator bound
in Section 2. Also $\bar\xi^{2n}$ divides it. At $|t|=1$ each of
$|P_{r,s}(t)|,|Q_{r,s}(t)|$ is at most $2^{r+s}2^r$ since
$|\binom{s+1/2}{j}|,\ |\binom{r-1/2}{j}|\le\binom rj$ for $0\le j\le r$
when $r>s$. For the first bound, up to $j=s+1$ compare with
$\binom{s+1}{j}$. From $j=s+1$ onward the absolute values are at
most 1 since their successive ratios are below 1.
Consequently
$$
        D^{n/2-s}<2^{4r+s+2}\le2^{13n/4-1/2}.
$$
Since $n/2-s\ge(n-5)/4$ and $n\ge21$, this yields $D<2^{17}$.

For clarity, without requiring the same local choices, the two
estimates in this section give
$$
    D_\epsilon^{2j+1}<4\sqrt2\cdot48^j D^{j+n/4},\qquad
    D_\epsilon^n<2^{4r+s+2}D^{n/2+s}
$$
in the respective cases. Indeed only the divisibility of the
nonzero approximation at the chosen primes is needed. When $h$ is a
square in the equal-endpoint case, the two factors $s\bar\eta^2\pm J^2$
must already split the primes between them, independently of the
fourth-root choices for $B$.

## 5. A finite calculation with no cutoff on $n$

Write $\xi=r+is$ up to a unit and conjugation with $r>s>0$ coprime
and of opposite parity. This permits $T$ up to inversion, which
preserves the fourth-power condition. Put $X=r^2-s^2$, $Y=2rs$.
For every $p\mid D$ we require $u/a$ and $v/u$ to be fourth powers modulo $p$
by the fourth-power calculation. Thus in the $111$ case we check 3,
for $(u,u,2)$ as in Section 4 we check $au$,
and for $(2,1,1)$ we check 2.

For $111$ also $9\mid Y$. Indeed $f(T)=q/V$ vanishes modulo 3 and $T$ reduces
to $1$ or $-1$ since it is a square on the rational circle. The latter
is impossible by $f(-1)=\pm1$. Thus $3\mid Y$. The imaginary part of
$q/V$ vanishes modulo 9 since $3\mid q$ and $V$ is also a square.
But the imaginary part of $f(T)$ has valuation $v_3(Y)$, by expanding
at 1 with $f'(1)=n+1$ a unit and $\operatorname{Im} T=2XY/D^2$.

Enumerate the possible pairs $(r,s)$ and, for the equal endpoints
in Section 4, both signs $u$ and the indicated nonsquare divisors $h$.
At each listed prime $\ell\nmid Da$, reduce $f(T)/a$ in
$(\mathbb Z/\ell\mathbb Z)[i]$. The fourth root is integral there
since its fourth power is integral. Keep only the residues $n\bmod720$
for which the value is a fourth power, including zero, and require
$n\not\equiv2\bmod3$ in the $111$ case. This works since $T^{720}=1$,
which the program checks directly. Intersect the residue sets for the
same candidate as the primes are added.

| $(u,v,w)$ | Initial | 5 | 7 | 11 | 13 | 17 | 19 | 23 | 37 | 41 | 61 | 73 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| $(1,1,1)$ | 91 | 38 | 38 | 25 | 19 | 8 | 8 | 5 | 0 | 0 | 0 | 0 |
| $(u,u,2)$ | 667 | 497 | 475 | 475 | 226 | 81 | 81 | 65 | 16 | 6 | 1 | 0 |
| $(2,1,1)$ | 1665 | 838 | 409 | 409 | 137 | 28 | 28 | 9 | 1 | 1 | 0 | 0 |

The standalone [finite verifier](prime_power.py) computes every fourth
power in each residue ring by squaring twice. Run it from the
repository root with Python 3.8 or newer.

~~~sh
python3 -B research/unequal-character/prime_power.py
~~~

## 6. Scope

This finishes $111$. In the doubled-weight case with $f(1)f(-1)\ne0$,
Section 5 of the fourth-power calculation covers $|f(1)|=2$. For
$|f(1)|=4$ either $f(1)=4u$, covered by Section 3 there, or we have
$(2,1,1)$, just excluded. Equal endpoints in the remaining cases
were handled above, and $(-2,1,1)$ is impossible by (3) of the
main proof. Thus for a two-prime triple only the following patterns
remain open here, all with $n\ge21$.

| Parity of $n$ | $(u,v,w)$ |
| --- | --- |
| Even | $(-1,2,1),(2,-1,1)$ |
| Odd | $(-1,1,2),(1,2,1),(-2,-1,1),(1,-2,1)$ |

For $(1,-2,1)$ one must further have $1152\mid n+1$ with every
prime factor of $n$ equal to $\pm1\bmod8$ by Section 7 of the main
proof. This list concerns triples. For full squares with two primes
there is a [separate exclusion](../prime-support/two-block-exponent-one.md).
