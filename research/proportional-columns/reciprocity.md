# Quartic reciprocity with a switched Gaussian factor

**Proposed theorem, 2026-12-27.** This is unrefereed AI-generated
mathematics. All center heights and coprime ratios are allowed.

Assume $n>m$ are the indices of two proportional columns and $n$ is
even. Keep
$\alpha=x+iy$, $h=x^2+y^2$, $C=\Re(\alpha^4)$ and $s_j$ from
the [main note](README.md). Write
$$
          a=v_2(n),\qquad M=2^{4+a},\qquad C=D w^2
$$
where $D$ is the **signed** squarefree part.

**Theorem.** In every placement including a corner we have
$$
      h\equiv1\pmod{2M},\qquad C\equiv1\pmod{4M},\qquad
      D\equiv1\pmod{2M},\qquad M/2\mid y .                    \tag{1}
$$
When the smaller column is an edge we have $M\mid y$, including
the case of two edges. For two edges put $K=3^{1+v_3(n)}$. Then
$$
      h\equiv1\pmod{KM},\qquad C\equiv D\equiv1\pmod{2KM},
                  \qquad KM\mid y .
$$
The factor $K$ divides $h-1,C-1,D-1,y$ also for two edges
with $n$ odd and $m$ even.

For even $n$ we obtain **$n\ge514$ for two corners** and **$n\ge6782$
for a larger corner paired with a smaller edge**. The mixed case
with the larger index on the edge has $n>2^{33}$ by
[the main note](README.md#3-an-even-larger-index-in-a-pair-containing-a-corner).
If the smaller column is a corner, all four
[orientation products](orientations.md) are $1\bmod M/2$.

## 1. The factor and the two signs

Write $P=x^2-y^2$, $Q=2xy$ and $R_\pm=P\pm Q$. Each $R_\pm$ is
$1\bmod8$, since $x$ is odd and $y$ even. We have
$R_+R_-=C$, and every prime $p\mid C$ is $\pm1\bmod M$ by
[§2 of the main note](README.md#2-a-prime-of-the-even-index).
Thus both $R_\pm\equiv1\bmod M$. More precisely
$$
       R_\pm=\prod_{p\mid R_\pm}(p^*)^{v_p(R_\pm)},\qquad
       p^*=(-1/p)p\equiv1\pmod M .
$$
Indeed the signs are determined by reduction modulo 4.

Put $(d,k)=(2,3)$ for two edges and $(d,k)=(1,1)$ otherwise.
Take the full offset $(s_n+\epsilon s_m)/d$ with $\epsilon=\pm1$,
choosing its sign so the coefficient of $s_n$ is positive.
As in [§1 of the main note](README.md#1-the-underlying-circle-points),
write
$$
       t=\alpha/\bar\alpha,\qquad
       t'=t(\bar\gamma/\gamma)^2,\qquad
       \Im((t')^{2n})=(s_n+\epsilon s_m)/d .
$$
Here $\gamma\mid\alpha$ is the product of those Gaussian prime powers
that are conjugated in forming the second column. Inverting $t'$ if
needed to obtain the stated imaginary part just interchanges the
switched and unswitched sets. Take $\gamma$ with odd real part and
adjust its sign so it is primary, that is, $1\bmod 2+2i$.

Every prime $q$ of $N(\gamma)$ is $1\bmod8$. For $d=1$ these
are the primes on the side of disagreement for two full phases
whose imaginary parts have difference $\epsilon s_m$, giving
$q\equiv1\bmod M/2$. For $d=2$ the smaller column is an edge,
so all primes of $h$ are $1\bmod8$. Both facts follow from
[the order comparison](prime-orders.md#1-the-two-sides-of-an-equal-coefficient-pair).

Let $z=\gamma/\bar\gamma$. At $p\mid R_+$ the phase $t^2$ reduces
to $-i$ since $t=(P+iQ)/h$ and $P=-Q\bmod p$. At $p\mid R_-$ it
reduces to $i$. In both cases $s_n\equiv0$ and $s_m\equiv\pm1$,
so $(t')^{2kn}\equiv\epsilon t^{2m}$. Indeed for $d=2$ the
triple-angle formula takes a sine of $\pm1/2$ to $\pm1$,
and in both cases this determines the point. Hence
$$
                        z^{4kn}\equiv\epsilon(t^2)^{kn-m}.
$$
Choose an odd $b$ with $i^b=\epsilon i^{kn-m}$ and let
$b'\equiv b(kn/2^a)^{-1}\bmod4$. The last congruence has right
side $i^{-b}$ at $R_+$ and $i^b$ at $R_-$.

## 2. Interchanging numerator and denominator

Use the [Gaussian quartic symbol and its reciprocity law][quartic].
For an odd Gaussian prime $\pi$ the symbol $(\beta/\pi)_4$ is the
fourth root of unity congruent to $\beta^{(N\pi-1)/4}$ modulo
$\pi$, for $\beta$ prime to $\pi$. Extend multiplicatively in the
denominator.

For $p\mid R_\pm$, the symbol $(\gamma/p)_4$ reduces to
$z^{(p^*-1)/4}$ at a prime over $p$. In the split case the two
symbols at $\pi,\bar\pi$ multiply to $(\gamma/\pi)_4/(\bar\gamma/\pi)_4$
by conjugation. In the inert case
$\gamma^{(p^2-1)/4}\equiv(\bar\gamma/\gamma)^{(p+1)/4}$ by Frobenius.
Raising the indicated value to $kn/2^a$ now gives the known power
$z^{4kn}$ raised to $(p^*-1)/M$. Thus
$$
         (\gamma/R_\pm)_4=i^{\mp b'(R_\pm-1)/M}.              \tag{2}
$$
Indeed the sum of the exponents $(p^*-1)/M$ with multiplicities is
$(R_\pm-1)/M\bmod4$ by expanding the product, since $4\mid M$.

Both integers $R_\pm$ are primary and the reciprocity sign is 1
because $(R_\pm^2-1)/4$ is even. Modulo $\gamma$ we have
$x+iy=0$, giving $R_+/R_-\equiv i$ and $R_+R_-\equiv 8y^4$.
Consequently
$$
   \frac{(\gamma/R_+)_4}{(\gamma/R_-)_4}
      =(i/\gamma)_4,\qquad
   (\gamma/R_+)_4(\gamma/R_-)_4=(2/\gamma)_4^3 .
$$
For $d=1$ we have $(i/\gamma)_4=1$ since each prime of
$N(\gamma)$ is $1\bmod16$. Comparing
with (2) yields $4M\mid R_++R_--2$. Thus $P\equiv1\bmod2M$ and
$Q=R_+-P\equiv0\bmod M$, giving $M/2\mid y$. It follows that
$h=P+2y^2\equiv1\bmod2M$ and $C=P^2-Q^2\equiv1\bmod4M$.
Since every prime of $w$ is $\pm1\bmod M$, we have
$w^2\equiv1\bmod2M$. This proves (1).

Whenever the smaller column is an edge, 2 is a fourth power at
every prime of $N(\gamma)$ by the [order comparison](prime-orders.md).
The product identity and (2) give $4M\mid R_+-R_-$, so
$2M\mid Q$ and $M\mid y$. In particular $P\equiv1\bmod M$,
giving $h\equiv1\bmod M$ and $C,D\equiv1\bmod2M$.

For two edges of opposite parities, including the case of odd $n$,
put $K=3^{1+v_3(n)}$. At every $p\mid C$, $(t')^{2n}$ has
order 12 by [§2 of the main note](README.md#2-a-prime-of-the-even-index).
Thus $K$ divides the order of $t'$ and hence $p^*-1$. It follows
that $R_\pm\equiv1\bmod K$, giving $C,D,P\equiv1\bmod K$ and
$K\mid Q$. Since $P=x^2-y^2$ is 1 modulo 3, $3\nmid x$, so
$K\mid y$ and $h\equiv1\bmod K$ as well.

## 3. Consequences

Suppose now at least one column is a corner. By
[§3 of the main note](README.md#3-an-even-larger-index-in-a-pair-containing-a-corner)
we have $1<|D|\mid n$. If $|D|$ has at least two prime factors,
each is $\pm1\bmod32$, hence at least 31, so $n>514$. For a
single prime $p=|D|$, (1) requires $p\equiv\pm1\bmod64$. The
smallest such prime is 127, proving $n\ge254$. For two corners
the sign must be positive, and $2^{(p-1)/4}\equiv1\bmod p$ is also
necessary by the quartic test there. Below 257 the only possible
prime $1\bmod64$ is 193, with $2^{48}\equiv-1\bmod193$.
Thus $n\ge514$ for two corners.

If the smaller column is a corner, at least three of the four
orientation products are $1\bmod M/2$ by the
[prime-order theorem](prime-orders.md). Their product with the
fourth is $h$, so (1) supplies the remaining congruence.

## 4. A larger corner and a smaller edge

In this placement 5 and 17 do not divide $h$, by the
[fourth-power test at the center primes](prime-orders.md#1-the-two-sides-of-an-equal-coefficient-pair).
We claim that $D$ is a nonzero square modulo **both** 5 and 17.
At 5 the norm-one group has order 4, so $t^2=\pm1$. At 17 the
group has order 16 and $t^2$ has order dividing 8. Order 4 would
give $17\mid C$, impossible by $17\not\equiv\pm1\bmod M$. At
order 8 the smaller offset $s_m$ is $\pm3$ since $3^2=1/2$
modulo 17. If $4\mid n$, all full offsets vanish, impossible.
Otherwise $s_n=\pm1$ and the other corner is $\pm1\pm3$, whereas
the only residues $b$ with $1\pm b$ squares modulo 17 are
$0,\pm1,\pm3$. This rules out order 8. Thus $c=\pm1$ in both
residue fields and the claim follows from $C=h^2c$.

Suppose $n<6782$. Then $|D|\le n/2<3391$. A product of at least
two distinct primes $\pm1\bmod32$ in this range can only be
$31\cdot97$, which is a nonsquare modulo 5. Thus $|D|=p$ is
prime and $p\equiv\pm1\bmod64$ by (1). The additional tests at
5 and 17 leave just the following possibilities. The table gives
totally positive generators of norm $p$ in $\mathbb Z[\sqrt2]$.

| $p$ | $p\bmod31$ | $\pi_p$ | $\pi_p(8)\bmod31$ |
|---:|---:|---|---:|
| 191 | 5 | $17+7\sqrt2$ | 11 |
| 769 | 25 | $29+6\sqrt2$ | 15 |
| 1279 | 8 | $39+11\sqrt2$ | 3 |
| 1409 | 14 | $47+20\sqrt2$ | 21 |
| 1471 | 14 | $39+5\sqrt2$ | 17 |

For a direct check, retaining $64j\pm1$ below 3391 with
$1\le j\le53$ and $p^2\equiv1\bmod5$, $p^8\equiv1\bmod17$
adds only the composites $319,321,511,831,961,1089,1599,1919,$
$2049,2559,2881$ to the first column. In every row $p$ is a
square modulo 31 but the last column is a nonsquare. This contradicts
[the test at 31](even-index.md)
since the even index is $n$. Thus $n\ge6782$.

[quartic]: https://dummit.cos.northeastern.edu/teaching_fa22_4527/numthy_8_quadratic_integer_rings_v3.00.pdf#page=42
