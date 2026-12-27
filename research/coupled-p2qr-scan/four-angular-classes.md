# Four angular classes by elementary descent and divisibility

**AI-generated working proof, 2026-12-27.** This note derives four cases
of [Christopher D. Long's proposed exclusion, Theorem 2][long]. It has
not been peer reviewed.

**Claim.** A primitive magic square of nine distinct positive squares
with center root $e=p^2qr$ for distinct primes cannot realize indices
1, 9, 10 or 15, counting from zero among the `false` entries of
[class_table.h](class_table.h). The same proof works for
$e=P^2QR$ with pairwise coprime $P,Q,R>1$ supported on split primes,
provided each prime has the row of its group multiplied by its exponent
in $P,Q,R$ respectively, up to the orientation choices below.

The claim is about these four matrices. It requires no classification
of the other classes and no bound on a search. The
[local audit](../independent-2026-audit/lavault-and-prime-support.md)
explains the indexing. Long treats 9 by a [zero coefficient][zero],
10 by a [doubled coefficient][characters] and 1 and 15 by
[paired coefficients][pairs]. Here the exact denominators give the
same square-area obstruction for 9 and 10. For 1 and 15 we specialize
his determinant and polynomial approximation in [Sections 1 and 7][pairs]
and his [stronger divisibility estimate][gap]. This avoids elliptic
curve calculations in all four cases.

## 1. Signs, phases and denominators

Adding the four lines through the center counts the whole grid plus
three extra centers. Since the grid sums to three times the magic sum,
that sum is $3e^2$. If the two top corners have offsets $x,y$ from the
center, the top middle and right middle offsets are $-x-y,x-y$.
Opposite offsets cancel. For an opposite pair of squares $r^2,t^2$
put $g=(r+t)/2+i(r-t)/2$. The roots have the same parity, so $g$
is a Gaussian integer and

```math
g\bar g=e^2,\qquad \operatorname{Im}\big((g/e)^2\big)=(r^2-t^2)/(2e^2).
```

Thus this imaginary part gives the signed offset divided by $e^2$.

Recall the [Gaussian encoding](rigidity.md#1-the-exact-coupled-system).
Unique factorization in $\mathbb Z[i]$ follows by rounding both
coordinates of a quotient to the nearest integers, giving a Euclidean
remainder of at most half the divisor's norm. Every prime dividing
$e$ must split. Indeed if $2\mid e$, reduction of $g\bar g$ modulo
four makes both coordinates even for every pair. If an odd prime
dividing $e$ stays prime in $\mathbb Z[i]$, it divides $g$ or $\bar g$,
again dividing both coordinates. Either case contradicts primitivity.
An odd prime that factors must have two conjugate factors of prime
norm, nonassociate since that norm is odd and nonsquare.

For a split prime $\ell=\pi_\ell\bar\pi_\ell$ with $\ell^k\parallel e$,
the exponents in $g$ are $k+j,k-j$ above $\ell$. Thus its contribution
to $(g/e)^2$ is
$(\pi_\ell/\bar\pi_\ell)^{2j}$. The squared unit is a sign. Conjugating
a column changes the sign of its imaginary part, and reversing a row
amounts to changing the choice of $\pi_\ell$.

Let $\pi,\beta,\gamma$ be the products of the chosen Gaussian primes
with multiplicities in $P,Q,R$ respectively. Define

```math
U=(\bar\pi/\pi)^2,\qquad Y=(\beta/\bar\beta)^2,\qquad
Z=(\gamma/\bar\gamma)^2,\qquad V=YZ,\qquad W=Z/Y.
```

We used the inverse phase for the first row since its entries are
negative. In column order the monomials are as follows.

| Index | Canonical form | Corner $A$ | Corner $B$ | Edge $C$ | Edge $D$ |
| ---: | --- | --- | --- | --- | --- |
| 1 | `I0:0000/0101/0110` | $U/V$ | $U^2V$ | $U^2W$ | $U^2/W$ |
| 9 | `I2:0000/01*0/01*1` | $U^2/V$ | $U^2V$ | $U$ | $U^2W$ |
| 10 | `I2:0000/010*/011*` | $U^2/V$ | $U^2V$ | $UW$ | $U^2$ |
| 15 | `I2:0000/0101/0110` | $U^2/V$ | $U^2V$ | $UW$ | $U^2/W$ |

Exchanging corners changes only the sign of their difference.
Negating the second corner interchanges the sum and difference.
After an overall sign reversal if needed, all assignments are therefore
covered by the eight choices of signs $\epsilon,\mu,\nu\in\{1,-1\}$ in

```math
a=\operatorname{Im} A,\quad b=\epsilon\operatorname{Im} B,\quad
c=\mu\operatorname{Im} C=a+b,\quad
d=\nu\operatorname{Im} D=a-b. \tag{1}
```

Write $N=P^2$ and $U=z+is=(h+ik)/N$. Both coordinates of $U$ have
reduced denominator $N$, and both coordinates of $V$ have reduced
denominator $(QR)^2$. More generally, if $\ell\mid N$ and
$f=v_\ell(N)$, either coordinate of $T=U^jY^uZ^v$ for $j\ne0$ has
$\ell$-adic valuation $-|j|f$. Indeed the valuations of $T,T^{-1}$
at $\pi_\ell$ are opposite with magnitude $|j|f$. Thus their sum and
difference have the smaller valuation. Dividing by $2$ or $2i$ does
not change it. The valuation on rationals is $v_\ell$. The same
calculation applies to the other two groups, and the phase formulas
have no denominators away from their groups since, for example,
$U=\bar\pi^4/P^2$. In particular

```math
h^2+k^2=N^2,\quad \gcd(h,k)=1,\quad hk\ne0,\quad
h\text{ odd},\quad k\text{ even},\quad 0<|z|<1.
```

The parity follows by expanding the fourth power of a Gaussian integer
of odd norm. Also $N\ge25$ since the smallest split prime is 5.

## 2. Indices 9 and 10

Write $V=m+in$. Both cases have $A=U^2/V$ and $B=U^2V$.
Before inserting signs the corner sum and difference are

```math
\operatorname{Im} A+\operatorname{Im} B=4zsm,\qquad
\operatorname{Im} A-\operatorname{Im} B=-2(z^2-s^2)n.
```

In index 9 the edge $C$ requires $\pm s$. It uses the sum for
$\epsilon=1$ and the difference for $\epsilon=-1$. In index 10 the
edge $D$ requires $\pm2zs$. It uses the sum for $\epsilon=-1$ and
the difference for $\epsilon=1$. The sum would force $4zm=\pm1$
or $2m=\pm1$ respectively, impossible with odd denominators.

For the difference put $J=h^2-k^2$. Equation (1) now requires

```math
n=\begin{cases}
\pm (k/2)N/J & (9),\\
\pm hk/J & (10).
\end{cases}
```

The odd integer $J$ is coprime to $hk$ and to $N$. Indeed a common
odd prime of $J,N$ divides both $2h^2$ and $2k^2$. Hence in either
case $|J|=(QR)^2$ by the exact denominator of $n$. As
$J\equiv1\pmod4$, its sign is positive. We obtain

```math
h^2+k^2=N^2,\qquad h^2-k^2=(QR)^2.
```

Since $k\ne0$, we have $N>QR$. The legs $N+QR,N-QR$ and hypotenuse
$2|h|$ form an integer right triangle of area $k^2>0$.

### Fermat's descent for square area

Choose an integer example with square area and least hypotenuse.
An integer right triangle has an even leg, so its area is integral.
A rational square that is integral is an integer square. Dividing out
any common factor of the sides preserves the square-area property, so
the example is primitive. Its legs and hypotenuse have the form

```math
2uv,\quad u^2-v^2,\quad u^2+v^2
\qquad (u>v>0,\ \gcd(u,v)=1,\ u,v\text{ of opposite parity}).
```

Indeed if $H,L$ are the hypotenuse and odd leg, $(H\pm L)/2$ are
coprime integers whose product is a square, giving $u^2,v^2$.
The area $uv(u+v)(u-v)$ is a product of four pairwise coprime factors,
so write $u=x^2,v=y^2,u+v=r^2,u-v=t^2$. The integers $r,t$ are odd.
Now $(r+t)/2,(r-t)/2$ are positive integer legs with sum of squares
$u=x^2$ and area $(r^2-t^2)/8=(y/2)^2$. The new hypotenuse
$x<u^2+v^2$ contradicts minimality. This excludes both indices.

## 3. Indices 1 and 15

Here the products $(AB,CD)$ are $(U^3,U^4)$ for 1 and $(U^4,U^3)$
for 15. Use $T_j=\operatorname{Re}(U^j)$, in particular

```math
T_2=2z^2-1,\qquad T_3=4z^3-3z,\qquad T_4=8z^4-8z^2+1.
```

### A signed square root

Put $\delta=\mu\nu$, $x=\epsilon\operatorname{Re}(AB)$ and
$y=\delta\operatorname{Re}(CD)$. For unit phases $A,B$ we have
$(x+ab)^2=(1-a^2)(1-b^2)$ by taking the real part of their product.
Applying the same identity to $C,D$ and substituting (1) gives

```math
\begin{aligned}
a^2+2xab+b^2 &= 1-x^2=\rho,\\
2(1+y)a^2+2(1-y)b^2 &= 1-y^2=\lambda.
\end{aligned}
```

Let $t=a/b$, well defined by the denominator calculation. Eliminating
$b^2$ gives $Lt^2+2Mt+K=0$ with

```math
L=\lambda-2\rho(1+y),\qquad M=\lambda x,\qquad
K=\lambda-2\rho(1-y).
```

Consequently $(Lt+M)^2=M^2-LK=\rho\lambda(4x^2+y^2-1)$.
A nonzero square root of $\rho\lambda$ is

```math
H=\operatorname{Im}(U^3)\operatorname{Im}(U^4)
=(1-z^2)(4z^2-1)(8z^3-4z).
```

Thus $w=(Lt+M)/H$ satisfies $w^2=4x^2+y^2-1$ and $|w|\le2$.
Using $t=a/b$ places the coefficient $1+y$ in $L$, which matters
for the sign at the denominator primes.

### One sign at all primes of $N$

At each $\ell\mid N$ reduce rational numbers of nonnegative valuation
modulo $\ell$. For index 1 the valuations of $a,b$ are $-f,-2f$,
so $t\equiv0$. For index 15 those of $c,b$ are $-f,-2f$, so
$t+1=c/b\equiv0$. Since $1/z\equiv0$, division of a polynomial in
$z$ by the corresponding power of $z$ leaves just its leading
coefficient modulo $\ell$. The leading terms are

```math
\begin{array}{c|cc|ccc}
 &x&y&L&M&H\\ \hline
1 &4\epsilon z^3&8\delta z^4&256\delta z^{10}&-256\epsilon z^{11}&-32z^7\\
15&8\epsilon z^4&4\delta z^3&512\delta z^{11}&-128\epsilon z^{10}&-32z^7
\end{array}
```

Indeed $L$ leads with $2x^2y$ and $M$ with $-xy^2$.
Dividing $Lt+M$ by $z^{11}$ and $H$ by $z^7$ gives
$w/z^4\equiv8\epsilon$ for 1 and $w/z^4\equiv16\delta$ for 15.
Both signs are independent of $\ell$.

### A bounded integer

Choose an even quartic $F$ so that $F^2$ matches the terms of
degrees 8, 6 and 4 in $S^2$, scaling the square root to clear
denominators. Expanding with the displayed $T_j$ gives

```math
\begin{array}{c|c|c|c}
 & S & F & S^2-F^2\\ \hline
1 &\epsilon w &T_4+2T_2-1 &4(z^2-1)\\
15 &128\delta w &256T_4+32T_2-1 &-16256z^2-577
\end{array}
```

At every $\ell\mid N$, the ratios $S/z^4,F/z^4$ reduce to the same
unit, 8 or 2048 respectively.
Hence $v_\ell(S+F)=-4f$ while $v_\ell(S^2-F^2)\ge-2f$. Factoring
gives $v_\ell(S-F)\ge2f$. Away from $N$ both $F$ and $S^2$ are
integral since they are integer polynomials in $z$, hence so is $S$.
It follows that $S-F$ is an integer divisible by $N^2$.

But $|T_j|\le1$ and $|w|\le2$ give $|S-F|\le6$ in index 1 and
$|S-F|\le256+256+32+1=545$ in index 15. Both bounds are strictly
below $N^2\ge625$. This forces $S=F$, whereas both residuals in
the last column are strictly negative for $|z|<1$. This excludes
the last two matrices for every choice in (1).

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-intermediate.md
[zero]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-zero.md#3-even-c-including-the-pattern-0114
[characters]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#a-doubled-coefficient
[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
[gap]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-gap-extension.md#1-a-stronger-denominator-estimate
