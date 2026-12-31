# Only the first odd unit remains at exponents three, five and seven

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
This completes the unit restriction in [the paired-point reduction](README.md)
for $n=5,7$, and also covers $n=3$. It is independent of the
Jacobians and of the heights of the entries.

Use $t=w_2/w_1=(u+v\sqrt2)/M$, $W=w_1w_2=(U+V\sqrt2)/M^{2n-1}$,
with the signs of [§1](README.md#1-signs-at-the-two-primes).
Here $M$ has two distinct prime divisors, $M\ge119$,
$u^2-2v^2=M^2$, $\gcd(u,v)=1$ and $u>M$. As in §2, invert all
three positive elements if necessary so
$$
      w_3=\lambda^m t^n,\qquad \lambda=1+\sqrt2,\qquad
      m>0\text{ odd},\qquad \lambda^{-1}<w_3<\lambda .
$$

**Claim.** $m=1$.

The sharp bound needed for the two neighbor lines is
$$
 \frac{u}{M}=\frac{2y_1y_2-Z_1Z_2}{x^2}
 \le \frac{y_1^2+y_2^2+(z_1^2+z_2^2)/2}{x^2}
 = 1+\frac{z_1^2+z_2^2}{x^2}<3.
$$
As $u/M=(t+t^{-1})/2$, this gives $\lambda^{-2}<t<1$,
whence $m<2n+1$. For $m\ge9$ we also have
$t^{-1}>\lambda^{(m-1)/n}\ge\lambda^{8/7}>(3+\sqrt5)/2$.
The last inequality follows from $\lambda^8>1000>(8/3)^7$.
Hence such $m$ require
$$
                          3/2<u/M<3.                          \tag{1}
$$

Write $\lambda^m=a_m+b_m\sqrt2$. The rational coordinate of
$\lambda^m(u+v\sqrt2)^n$ equals $Z_3$. Modulo $u$, since $n$ is
odd, this is $2^{(n+1)/2}b_m v^n$. Now
$uU=2M^{2n}+Z_3^2$, $M^2\equiv-2v^2\bmod u$, and $u$ is
odd and prime to $v$. It follows that
$$
                           u\mid b_m^2-1 .
$$
Every prime of $u$ is $1$ or $3\bmod8$ since $-2$ is a
square there. Retaining only these factors gives the table.
The recurrence to obtain it is $b_1=1,b_3=5$,
$b_{m+4}=6b_{m+2}-b_m$.

| $m$ | $b_m$ | Part of $b_m^2-1$ supported at $1,3\bmod8$ |
|---:|---:|---:|
| 3 | 5 | $3$ |
| 5 | 29 | $3$ |
| 7 | 169 | $3\cdot17$ |
| 9 | 985 | $3\cdot17\cdot41$ |
| 11 | 5741 | $3^2\cdot11\cdot41$ |
| 13 | 33461 | $3^2\cdot11$ |

Thus $m>1$ would mean $m=9$ or $11$ and
$$
                u\in\{123,369,451,697,1353,2091,4059\}.
$$
Since $u+v\sqrt2=(r+s\sqrt2)^2$ by the argument in
[§3](README.md#3-two-points-on-one-curve), we need
$u=r^2+2s^2$ with $\gcd(r,s)=1$ and $M=|r^2-2s^2|$.
The only primitive representations for these seven integers
satisfying (1), up to signs, are
$$
 (u,|r|,|s|,M)=(123,5,7,73),\ (1353,31,14,569),\
                              (4059,53,25,1559).
$$
One way to check completeness uses the norm Euclidean ring
$\mathbb Z[\sqrt{-2}]$. For $3,11,17,41$ take the elements
$1+\sqrt{-2},3+\sqrt{-2},3+2\sqrt{-2},3+4\sqrt{-2}$
respectively. For each prime power of $u$, take its entire
power on that element or its conjugate, by primitivity.
Up to simultaneous conjugation this gives at most four
products per $u$. In all three surviving products $M$ is
prime, a contradiction. This proves the claim.

The conclusion reduces the three exponents to the same
paired-point question on the polynomials $S_n$. It makes no
assertion that every such curve has only the known points.
