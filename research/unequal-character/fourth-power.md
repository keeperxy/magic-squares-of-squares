# Fourth powers and prime supports for arbitrary exponents

Use the [main proof](README.md) with $n=k+1\ge3$ and
$f(T)=uT^n+wT+v$. Let $D$ be the reduced denominator of the rational
circle point $Z=\sqrt T$ of (2). The primes of $D$ are exactly those
with nonzero step $j$ in Section 6 of the main proof. No fourth offset
is used below.

**Claim.** Every prime $p\mid D$ must have $v/u$ a fourth power modulo
$p$. Moreover
$$
                    f(T)/f(1)\in\mathbb Q(i)^{\times4}             \tag{1}
$$
in either of the following situations.

* For $111$, $Y^2+vY+1$ does not divide $f(Y)$ in $\mathbb Q[Y]$.
* For $211$, $f(1)f(-1)\ne0$.

For the remaining signs, Section 4 gives a different explicit factor
in place of $f(1)$.

Under either hypothesis, the following bounds hold.

| Additional condition | Lower bound on the number of distinct primes of $D$ |
| --- | ---: |
| $f(1)=u$, $n\ge5$ | 4 |
| $f(1)=-u$ or $f(1)=4u$ | 2 |

For example $(-1,1,1)$ always requires at least two such primes.
When $(u,v,w)=(1,-1,1)$ and $n$ is even, four are required for
$n\ge6$. These count individual primes. The primes can occur in
groups with equal normalized rows. Section 5 gives separate bounds
for primes common to the three phases with equal valuations.

## 1. Endpoints

Write $Z=\xi/\bar\xi$ with $\xi\bar\xi=D$ and $\xi,\bar\xi$ coprime
in $\mathbb Z[i]$. This follows by extracting the prime powers from
$X+iY$ in (2), whose norm is $D^2$. The remaining unit is real by
parity and can be absorbed in $\xi^2$.
Set $H=VZ^n$. Thus
$$
                U=HZ^n,\qquad V=HZ^{-n},\qquad W=HZ^{2-n}.
$$
At a prime of $\xi$ let $h>0$ be its valuation on $Z$. With $t$ the
valuation on $V$, the three valuations in the order $V,W,U$ are
$t,t+2h,t+2nh$. The maximum absolute value must occur twice, since
the imaginary part of a phase of nonzero valuation has valuation
minus its absolute value, and the coefficients are units at this
odd prime. Hence $t=-nh$. In particular $H$ is a unit at every
prime over $D$, and $nh$ is even since $V$ is a square.

Thus $D^n$ is a square and we can take $J\in\mathbb Z[i]$ with
$J^2=\xi^n$. In the odd $n$ case the exponents on $\xi$ are even,
and we may choose the sign of $Z$ so that the unit on $\xi$ is a
square. This changes neither $T$ nor $D$. Now $H$ is a square on the
rational circle. Write $H=(\eta/\bar\eta)^2$ with $\eta,\bar\eta$
coprime and $A=\eta\bar\eta$ odd and prime to $D$. Indeed a rational
unit square root has odd real part since it may be taken to be the
product of an odd-real-part root of $V$ and $J/\bar J$. The latter
has odd real part as $J\bar J$ is odd. The same factor extraction as
for $Z$ applies.

The real quantity $q=Vf(T)$ equals its conjugate. At any prime of
$\bar\xi$ compare the leading terms by multiplying by $HZ^{-n}$.
Reduction gives $uH^2=v$ there. Since $H$ is a square and the residue
field is $\mathbb F_p$, this proves the first assertion. In particular
$u\ne v$ forces $p\equiv1\bmod8$. For $v/u=-1$ this follows from
order eight. For $v/u\in\{\pm2,\pm1/2\}$ it follows from the
supplementary law for 2 since $p\equiv1\bmod4$.

## 2. A small rational factor

Consider the two real numbers
$$
 q=uU+vV+wW,\qquad q'= -uU^{-1}+vV+wW .
$$
By the [common orientation argument](../laurent-certificates/proof.md#2-counting-the-necessary-patterns)
applied at individual primes, there are integers $a,b$ such that
$$
             q=a A^2/D^n,\qquad q'=b D^{n-2}/A^2 .              \tag{2}
$$
Indeed at each $p\mid A$ all three terms of $q$ have the same
positive valuation $2v_p(A)$ at one place, and $q'$ has valuation
at least $-2v_p(A)$. At each $p\mid D$ all three terms of $q'$ have
positive valuation at least $(n-2)v_p(D)$ at one place, and $q$ has
valuation exactly $-nv_p(D)$ by the unique least term. These values
or bounds apply to rational valuations since $q,q'$ are real and in
$\mathbb Q(i)$. No other denominators occur.

Taking the norm of $q-uU=vV+wW$ gives
$$
          ab=D^2qq'=\big((v+w)^2-u^2\big)X^2
                    +\big((v-w)^2-u^2\big)Y^2 .              \tag{3}
$$
Let $p$ be any odd prime dividing $a$. We have $p\nmid D$.
At both conjugate places, $q/V=f(T)$ has positive valuation by (2),
since $V$ has valuation at most $2v_p(A)$. This also works for an
inert prime, where there is just one place. Thus $z=T\bmod p$
at a chosen place and $z^{-1}$ are common roots of $f$ in the
algebraic closure of $\mathbb F_p$. Multiplying the two equations
gives
$$
                   u^2=v^2+w^2+vw(z+z^{-1}).
$$

For $211$ this forces $z=\pm1$. Nonzero $f(1),f(-1)$ have absolute
values 2 or 4, impossible at an odd prime. For $111$ we get
$z^2+vz+1=0$ and $z^{n-2}=v/u$. If $p\ne3$, $z$ has exact order 3
for $v=1$ or 6 for $v=-1$. The same power identity therefore holds
at the complex roots of $Y^2+vY+1$, contradicting the nondivisibility
assumption. At 3 the right side of (3) is $3X^2-Y^2$ or $3Y^2-X^2$,
so any factor of 3 occurs only once by coprimality.

Finally $q\equiv f(1)\bmod32$ by the phase normalization. Since
$D^n/A^2$ is an odd square, for $111$ we have $a\equiv f(1)\bmod8$
with $a\in\{\pm1,\pm3\}$, forcing $a=f(1)$. For $211$ we have
$v_2(a)=v_2(f(1))\le2$ and $a/f(1)\equiv1\bmod8$, so again $a=f(1)$.
Using $V=HZ^{-n}$ in (2) gives the integral equality, valid for
all signs,
$$
 a\bar\eta^4
   =\bar\xi^{2n} f(T)
   =u J^4+\bar\xi^{2n-2}(v\bar\xi^2+w\xi^2).                \tag{4}
$$
Since $\bar\xi^{2n}=\bar J^4$, this proves (1) when $a=f(1)$.
More generally $f(T)/a$ is a fourth power, and reduction at the
primes of $\bar\xi$ shows that $u/a$ is a fourth power modulo
every $p\mid D$.

## 3. Splitting the supporting primes

The last parenthesis in (4) is nonzero by $T\ne\pm1$. Also
$|J|=D^{n/4}$, and
$$
       |\eta| \le \left(\frac{|u|+|v|+w}{|f(1)|}\right)^{1/4}D^{n/4}.
$$
When $f(1)=u$ we have $v=-w$ and the constant is at most $3^{1/4}$.
Factor $\bar\eta^4-J^4$ into the four differences
$\bar\eta-\epsilon J$ with $\epsilon\in\{\pm1,\pm i\}$.
At each prime of $\bar\xi$ only one difference can vanish modulo the
prime, since $J$ is a unit there. It absorbs at least the full
valuation of $\bar\xi^{2n-2}$ at that prime. If the primes are
distributed among $r$ of the four factors, taking absolute values
of their product gives
$$
                        D^{n-1}\le(1+3^{1/4})^r D^{nr/4}.
$$
For $n\ge5$ this rules out $r=1,2$ since $D\ge5$. If $r=3$ then
$D\ge5\cdot13\cdot17$ by splitting, and for $n=5$ this lower bound
can be squared since $D$ is a square. Thus $D^{(n-4)/4}$ exceeds
$(1+3^{1/4})^3$ also in this case. All four factors must occur.

When $f(1)=-u$ the factors are $\bar\eta^2\pm iJ^2$. When $f(1)=4u$
they are $2\bar\eta^2\pm J^2$. Each has absolute value at most
$3D^{n/2}$ by the same height bound. If a single factor absorbed all
the primes we would have $D^{n/2-1}\le3$. This is impossible since
$D\ge5$ and $D$ is a square for $n=3$. Hence both factors must occur.

## 4. The factor $a$ for all other signs

The following formulas complete the fourth-power test (4). In
the last two rows the sign can be fixed by the congruences below.
The pattern $(-2,1,1)$ is already impossible by (3) of the main proof.

| Case | Factor |
| --- | --- |
| $111$ with $g(L)=L^2+vL+1$ dividing $f(L)$ | $a=u\big((2+v)X^2+(v-2)Y^2\big)$ |
| $211$, $f(-1)=0$ | $\lvert a\rvert=\lvert f(1)X\rvert\gcd(X,f'(-1))$ |
| $211$, $f(1)=0$ | $\lvert a\rvert=4\lvert Y\rvert\gcd(Y,f'(1))$ |

For any odd $p\nmid D$, the minimum of the valuations of $f(T)$
and $f(T^{-1})$ at a chosen place over $p$ equals $v_p(a)$, by (4)
and the coprimality of $\eta,\bar\eta$.

In the first row $\bar\xi^4g(T)=(2+v)X^2+(v-2)Y^2=C$ is rational.
Thus $C$ divides $a$, since $C$ is odd and prime to $D$. There is
no further factor of 3 by (3). At any other odd prime dividing $a/C$,
the reductions $z,z^{-1}$ from Section 2 are distinct and would
both annihilate $f/g$. Thus $f'$ would vanish at both. But at these
roots $f'(z)=nvz+1$ and $f'(z^{-1})=nvz^{-1}+1$, which cannot both
vanish. Now $a\equiv f(1)\bmod8$, $C\equiv 2+v\bmod8$ and
$f(1)=u(2+v)$ fix the sign. In particular
$f(T)/(u g(T))$ is a fourth power since $\bar\xi^4g(T)=C$.

In either $211$ row put $c=\pm1$ for the root of $f$ and $L=X$
if $c=-1$ or $L=Y$ if $c=1$. The right side of (3) is a signed
power of 2 times $L^2$. For any odd $p\mid L$ both $T-c$ and
$T^{-1}-c$ have valuation $d=v_p(L)$. In the Taylor expansion of
$f$ at $c$, the linear term has valuation $d+v_p(f'(c))$ and the
others have valuation at least $2d$. Since (3) gives $v_p(a)\le2d$,
we obtain
$$
                   v_p(a)=d+\min(d,v_p(f'(c))).
$$
For $c=-1$ the power of 2 is determined by $a/f(1)\equiv1\bmod8$
as before. This also fixes the sign and requires
$X/\gcd(X,f'(-1))\equiv\pm1\bmod8$.
For $c=1$ the two surviving patterns have $ab=8Y^2$. We have
$q\equiv0\bmod32$ and $q'=q-2u\operatorname{Re}U$, so
$b/2\equiv-u\bmod8$ by (2). This fixes the sign of $a$ through (3),
and $v_2(a)=2+2v_2(Y)$. By Section 7 of the main proof,
$v_2(f'(1))\ge v_2(Y)+4$, giving the last formula.

## 5. The primes outside $D$

The prime factors of $A$ have equal valuations on all three phases.
They are disjoint from the primes of $D$. They account for the rest
of the support since the phases are $HZ^n,HZ^{-n},HZ^{2-n}$.
In particular the least common multiple of the three reduced
hypotenuses is $AD^{n/2}$. From (2) we have
$$
                    |b|D^{n-2}<4A^2,                      \tag{5}
$$
since $|q'|<4$ by distinctness in the triangle inequality. Here
$b\ne0$ by (3), since neither coordinate vanishes and 3 is not a
rational square. Thus $A>1$.

**Claim.** For $n\ge5$, at least two distinct primes divide $A$
in each of the following cases.

* For $111$, $g(L)=L^2+vL+1$ divides $f(L)$.
* For $211$, $|f(1)|=2$ and $f(-1)\ne0$.

In the first case, if $v=-1$ and $n$ is odd with $n\ge11$, at least
four distinct primes divide $A$.

To see this, write out the second equality of (2) and multiply by
$A^2 Z^n\bar\xi^2$. This gives
$$
       u\bar\eta^4\bar\xi^2+b\xi^{2n-2}
                       =\eta^4(v\bar\xi^2+w\xi^2).          \tag{6}
$$
In the first case $b=v/u$ by (3) and Section 4. In the second,
$a=f(1)$ and (3) gives $|b/u|$ equal to $4X^2$ or $4Y^2$ if
$|u|=1$, and $X^2$ if $|u|=2$. In either case choose
$s\in\mathbb Z[i]$ with $s^2=-b/u$. The two factors
$$
                       \bar\eta^2\bar\xi\pm s\xi^{n-1}
$$
are nonzero by (6), and at most one is divisible by any given prime
of $\eta$ since their sum is a unit at that prime. Each has absolute
value at most $A\sqrt D+\sqrt{|b|}D^{(n-1)/2}<3A\sqrt D$ by (5).
If just one absorbed all the primes of $\eta$, its absolute value
would be at least $A^2$. Hence $A<3\sqrt D$ and $D^{n-3}<36$ by (5).
This is impossible for $n\ge6$ since $D\ge5$, and for $n=5$ since
$D$ is a square.

Finally suppose $v=-1$ in the first case and $n$ is odd. Then
$-b/u=1$ and $\xi$ is a square by the choice in Section 1. This
time use all four factors
$$
         \bar\eta\sqrt{\bar\xi}-\epsilon\,\xi^{(n-1)/2},
              \qquad \epsilon\in\{\pm1,\pm i\}.
$$
Each prime of $\eta$ divides only one, which must absorb its entire
power in $\eta^4$. Each absolute value is less than
$(1+\sqrt2)\sqrt A D^{1/4}$ by (5). If at most three factors
occur we get
$$
 A^2\le(1+\sqrt2)^3 A^{3/2}D^{3/4},\qquad
 D^{(n-5)/4}<\sqrt2(1+\sqrt2)^3 .
$$
This is impossible for $n\ge11$ and $D\ge25$.
