# Three multiplicative relations among the offset phases

**Proposed proof, 2026-12-27.** This is AI-generated research, without
peer review. The argument uses descent on elliptic curves and two
genus-two Jacobians. It is independent of any search or census.

**Theorem.** In a magic square of nine distinct positive squares, the
four signed Gaussian phases cannot satisfy a multiplicative relation
whose sorted absolute coefficients are
$$
 (0,1,1,4),\qquad (0,1,2,2),\qquad (0,2,2,3).
$$
This covers every placement of the coefficients and every choice of
signs. There is no restriction on the valuation rank, number of primes,
multiplicities or grouping of primes. In particular these three types
are excluded at normalized widths $(2,2,1,1)$.

In fact only the three active offsets are used. The result holds for
any triple of nonzero rational offsets $d_j$ for which $1\pm d_j$
are rational squares and whose additive relation has absolute weights
$(1,1,1)$ or $(2,1,1)$. The forbidden absolute coefficients on this
triple are $(1,1,4),(1,2,2),(2,2,3)$.

The distinction that matters is whether the repeated multiplicative
coefficients occur on **equal additive weights**. In the unequal case
the norm of a difference gives a square condition. For $(1,2,2)$ and
$(2,2,3)$ this condition, multiplied by a square from the rational
circle, gives two curves with just two rational points each.

## 1. Conventions and common angle

Divide the offsets by the central square. In the
[Gaussian model](../width-six/README.md#1-four-signed-phases) the
offsets are $a,b,a+b,a-b$. Dropping one edge leaves a signed sum with
three unit weights, covered by Section 3. Dropping one corner leaves a
signed sum with weight two on the other corner and unit weights on the
edges. If the two repeated exponents are on the edges, use Section 3.
If they are on the corner and one edge, use Section 2.

Use the phase $U_j$ on the rational unit circle with imaginary part
$d_j$ and real part $1\bmod 4$ at 2. Indeed, given
$1\pm d_j=r_\pm^2$, put
$$
 z_j=\frac{r_++r_-}{2}+i\frac{r_+-r_-}{2}.
$$
It has norm one and $\operatorname{Im}(z_j^2)=d_j$. A rational unit
vector in lowest terms has odd denominator, one odd coordinate and
the other divisible by 4, by reduction modulo 4 and 8. Choose signs of
the roots so that $z_j$ has odd real part. Then $U_j=z_j^2$ has real
part $1\bmod32$ and imaginary part $0\bmod8$. This specifies $U_j$
uniquely. Changing the sign of the offset inverts the phase.

In terms of the normalized rows $m_l$ and signs $s_j$ of the Gaussian
model, $U_j=\prod_l X_l^{s_j m_{lj}}$. Indeed, each generator is the square
of a rational circle point with odd real part. The product has the
specified imaginary part and real part $1\bmod32$, which selects
$U_j$ uniquely. Thus a kernel vector of the
**signed** columns gives an exact relation. Equivalently a product
with trivial Gaussian valuations is a Gaussian unit, necessarily $1$
by its congruence at 2.

Name the two phases with repeated exponent magnitude $U_A,U_B$ and the
third $U_C$. Invert them as needed, retaining all signs in the additive
equation, so that
$$
 (U_AU_B)^r=U_C^q.
$$
Write $U_A=e^{iA}$ and likewise for $B,C$. Choose rational square
roots with odd real part, and set $e^{iH}=z_Az_B$, $e^{iK}=z_A/z_B$.
Then $U_A=e^{i(H+K)}$ and $U_B=e^{i(H-K)}$. The following table gives a
rational circle point $V=e^{i\theta}$ of odd real part with
$e^{iH}=\pm V^n$ and $U_C=V^m$.

| $(r,q)$ | $V$ | $n$ | $m$ |
|---|---|---:|---:|
| $(1,4)$ | $U_C$ | 2 | 1 |
| $(2,1)$ | $e^{iH}$ | 1 | 4 |
| $(2,3)$ | $U_C/e^{iH}$ | 3 | 4 |

For the last row use $e^{4iH}=U_C^3$. No nonzero power of $V$ has a
zero coordinate, since the only roots of unity in $\mathbb Q(i)$ are
$\pm1,\pm i$ and $U_C$ has both coordinates nonzero. Put
$$
 s=\sin\theta,\qquad c=\cos\theta,\qquad x=s^2.
$$
In particular $0<x<1$ and both $x$ and $1-x$ are rational squares.

## 2. Unequal additive weights

Label the doubled offset $A$. For independent $\delta,\epsilon=\pm1$,
the equation is
$$
 2\sin A+\delta\sin B=\epsilon\sin C.
$$
The Gaussian number $2U_A-\delta U_B^{-1}$ has imaginary part
$\epsilon\sin C$ and squared modulus $5-4\delta\cos(2n\theta)$.
Its real part $t$ therefore satisfies
$$
 t^2=\cos^2(m\theta)+4-4\delta\cos(2n\theta).                 \tag{1}
$$
This removes $\epsilon$.

### Exponents $(1,1,4)$

Here $(n,m)=(2,1)$. For $\delta=1$ the right side is
$(1-x)(1+32x)$. Hence $y=st$ satisfies
$y^2=x(1-x)(1+32x)$. With $X=-32x,\ Y=32y$ this gives
$$
 Y^2=X(X-1)(X+32).
$$
For $\delta=-1$ we get $t^2=32x^2-33x+9$. Set $u=(1-x)/x$,
$X=9u$ and $Y=9sct/x^2$. Then
$$
 Y^2=X(X^2-15X+72).
$$
In both cases $Y\ne0$, since $0<x<1$ and (1) gives
$t^2\ge\cos^2(m\theta)>0$. This is impossible by the
[elliptic calculations](elliptic.md#1-curves-with-a-rational-point-of-order-two).

### Exponents $(1,2,2)$ and $(2,2,3)$

Here $m=4$ and $n=1,3$ respectively. If $\delta=-1$, replace $\theta$
by $\theta+\pi/2$ in (1), exchanging the roles of the squares $x,1-x$.
This negates $\cos(2n\theta)$ and preserves $\cos(4\theta)$.
Use $s,c,x$ for the resulting coordinates in this paragraph. Then
$$
 \begin{aligned}
 t^2&=(1-8x+8x^2)^2+8\sin^2(n\theta)=F_n(x),\\
 F_1(x)&=64x^4-128x^3+80x^2-8x+1,\\
 F_3(x)&=64x^4-112x^2+56x+1 .
 \end{aligned}
$$
The additional square $x(1-x)$ is useful here. Put
$u=(1-x)/x$, $w=sct/x^3$. We obtain
$$
 \begin{aligned}
 w^2&=u h_n(u),\qquad h_n(u)=(1+u)^4F_n(1/(1+u)),\\
 h_1(u)&=u^4-4u^3+62u^2+12u+9,\\
 h_3(u)&=u^4+60u^3+62u^2-52u+9 .
 \end{aligned}                                                    \tag{2}
$$
The [genus-two descent](genus-two.md) proves that each curve has just
$\infty$ and $(0,0)$ over $\mathbb Q$. This contradicts $0<u<\infty$.

## 3. Equal additive weights

We include this argument to cover all placements, even those eliminated
before a width census. Following [Long's common-angle argument][long],
write $\sin A\pm\sin B=\pm b\sin C$, where $b=1$ or $2$.
The two possibilities are
$$
 2\sin(n\theta)\cos K=\pm b\sin(m\theta),\qquad
 2\cos(n\theta)\sin K=\pm b\sin(m\theta).                   \tag{3}
$$
Here $\cos K$ is odd at 2 by the choice of square roots.
Since $s$ is divisible by 4 and $c$ is odd at 2, the valuation of
$\sin(j\theta)$ is $v_2(s)+v_2(j)$ for $j=1,2,3,4$ by doubling and
tripling. The first equation would give $1+v_2(n)=v_2(b)+v_2(m)$,
impossible in all three rows of the table.

Write $D$ for the odd denominator of $V$ in lowest terms. At an odd
prime $p\nmid D$ the denominator exponent of $\sin K$ is even. Indeed
$e^{iK}=U_A/e^{iH}$ with $U_A$ a square on the rational circle and
$e^{iH}=\pm V^n$ a local unit. Thus at a Gaussian prime over $p$ the
valuation of $e^{iK}$ is even. If nonzero, its absolute value is the
denominator exponent by subtraction of the inverse. If zero, $\sin K$
is integral there.

For $(n,m)=(2,1)$ the second equation of (3) reads
$2(1-2x)\sin K=\pm b s$. For $(3,4)$ it simplifies after cancellation
of $2c$ to
$$
 (1-4x)\sin K=\pm 2b s(1-2x).
$$
In each case the factor on the left, $1-2x$ or $1-4x$, has denominator
$D^2$. No odd prime in its numerator divides the right side. Hence its
numerator has only even prime exponents by the denominator observation.
Both factors are $1\bmod8$, so the square has positive sign.

For $(n,m)=(1,4)$ we get $\sin K=\pm 2b s(1-2x)$.

* If $b=2$, then $\cos^2 K=(1-4x)(1-12x+16x^2)$. At any odd prime of
  the numerator of $1-4x$, the second factor reduces to $-1$. Thus
  $1-4x$ is again a positive square.
* If $b=1$, take $X=1/x$ and $Y=\cos K/s^3$. This gives
  $Y^2=X^3-4X^2+16X-16$, which has
  [no finite rational point](elliptic.md#2-the-irreducible-cubic).

Finally $1-2x=v^2$ would give $(2x-1,2scv)$ on $Y^2=X(X-1)(X+1)$.
Similarly $1-4x=v^2$ would give $(4x,4scv)$ on $Y^2=X(X-1)(X-4)$.
The ordinates are nonzero since $V$ has infinite order. This contradicts
the [elliptic calculations](elliptic.md#1-curves-with-a-rational-point-of-order-two)
and completes the proof.

## Sources and scope

Christopher D. Long's [zero-coefficient note][long] gives the
common-angle and denominator argument and already covers the equal
additive weights for $(1,1,4)$ and $(2,2,3)$. See also the project's
[three-offset note](../three-offsets/angular-relations.md) for more
general equal-weight restrictions, including $(1,2,2)$ with $b=2$.
Long's [short characters][short] use elliptic quotients and give
certificates for three of the elliptic curves used here. The unequal
weights in Section 2 require a separate calculation. The linked
descents supply all the rational-point exclusions used in this note.

No restriction on any other primitive character is claimed. In
particular, the three exclusions alone do not rule out the whole width
list $(2,2,1,1)$.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-zero.md
[short]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#elliptic-certificates
