# Full sharing at a large corner requires at least five primes

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
This strengthens the [three-prime result](three-whole.md). Local signs
may vary independently with the prime. The estimates apply to partial
as well as full common powers, without a height cutoff.

In a primitive magic square of nine distinct positive integer squares
use [coefficient order](README.md). Let $x=c$ or $d$ be one of the two
largest corner roots. Write $z_1,z_2$ for the neighbors and $z_3$ for
the opposite root, and put
$$
 G_i=(x,z_i),\qquad H=G_1G_2,\qquad J=G_3,\qquad G=HJ .
$$

**Theorem.** If $G=x$, then $x$ has at least **five distinct prime
divisors**. In particular a squarefree large corner with at most
four prime factors has a prime dividing none of the other three
corner roots.

**Quantitative form.** If $G$ has at most three distinct prime
divisors, then
$$
                G^5<19x^4,\qquad x<19(x/G)^5.                  \tag{1}
$$
In particular $G<2x^{4/5}$. The hypothesis in (1) bounds only the
number of primes in the gcds. Other prime divisors of $x$ are allowed.

Write
$$
 2y_i^2=x^2+z_i^2,\qquad 2r_i^2=z_i^2+z_3^2\quad(i=1,2),
 \qquad 2e^2=x^2+z_3^2=z_1^2+z_2^2.
$$
All roots are odd, the three $G_i$ are pairwise coprime, and the
primes of $x$ are $\pm1\bmod8$ by the
[basic corner facts](README.md#2-a-signed-norm-at-a-corner).
Each prime of $J$ also sees $-1$ as a square and so is $1\bmod8$.
We have $z_3<x$, $z_1,z_2<\sqrt2 x$, $e<x$ and $r_i^2<3x^2/2$.

## 1. A power on a side

For any $P=p^a\parallel H$ we claim
$$
                            P^{10}<12x^2.                        \tag{2}
$$
Write $P\mid G_t$, with $u$ the other side index. Arrange the
roots as
$$
 \begin{matrix}
 x&y_t&z_t\\
 y_u&e&r_t\\
 z_u&r_u&z_3 .
 \end{matrix}
$$
The last two rows consist of units at $p$ and have common step
$h=(z_t^2-x^2)/2$ in their squares. In particular
$P^2\mid h$ and $P^2\mid y_t^2=2e^2-r_u^2$. These divisibilities
suffice for the [two second differences](../least-corner-method/README.md#1-a-tenth-power-from-two-second-differences)
even if $P$ is the full power at $x$.

In each of the last two rows sign the endpoints $L,N$ to agree
modulo $p$ with their positive middle root $M$. Put $D=L+N-2M$,
writing $D_1$ for the bottom row and $D_2$ for the middle row. Then
$$
 (N-L)(N+L)=2h,\qquad D(L+N+2M)=-(N-L)^2.
$$
Both sums on the left are units at $p$, so $P^4\mid D$.
Also $D\ne0$ since $h\ne0$. In the local ring,
$$
 \frac{16D^2}{h^4}=\frac{256}{(N+L)^4(L+N+2M)^2}
                   \equiv M^{-6}\pmod{P^4}.
$$
As $8e^6-r_u^6$ is divisible by $2e^2-r_u^2$, we obtain
$$
           P^{10}\mid F=8D_1^2-D_2^2,\qquad F\ne0 .
$$
Here nonvanishing uses that 8 is not a square.

Both differences are even. Since $P^{10}\equiv1\bmod8$,
$$
                     F/(4P^{10})\equiv-(D_2/2)^2\pmod8.
$$
A positive value is at least four. In either row $|D|<4M$ by
$|L|+|N|<2M$, using distinctness. Thus
$$
 \begin{array}{ll}
 F>0:&16P^{10}\le F<8D_1^2<128r_u^2,\\
 F<0:&4P^{10}\le -F<D_2^2<16e^2 .
 \end{array}                                                    \tag{3}
$$
This proves (2).

## 2. Two powers on the sides

If $P,Q$ are full powers of distinct primes in $H$, then
$$
                              (PQ)^5<8x^2.                        \tag{4}
$$
If either uses the negative case of (3), the product of the bounds
for the tenth powers is below $48x^4$. Suppose both use the positive
case. If the two sides differ, use
$r_1^2+r_2^2=(x^2+3z_3^2)/2<2x^2$. Thus
$(PQ)^{10}<64r_1^2r_2^2<64x^4$.

If the side is the same, (4) follows directly when $r_u\le x$.
Suppose $r_u>x$. Then $z_u>x$ and $z_3>x/\sqrt2$, the latter
because $2r_u^2=z_u^2+z_3^2<x^2+2z_3^2$. If at either prime the
signed bottom endpoints are not both negative, then
$$
 |D_1|\le2r_u+|z_u-z_3|<(\sqrt6+1/\sqrt2)x<\sqrt{10}\,x .
$$
At that prime (3) gives a tenth power below $5x^2$, so by (2)
the product is below $60x^4$. Otherwise the two bottom differences
are identical. Then $(PQ)^4\mid D_1$ and $0<|D_1|<4r_u<5x$,
giving $(PQ)^{10}<(5x)^{5/2}<64x^4$. This proves (4) for
arbitrary choices of the two local sign patterns.

## 3. Up to three powers on the diagonal

Use the positive integers
$$
                  U=2y_1y_2,\qquad I=z_1z_2,\qquad W=2r_1r_2 .
$$
As in [the diagonal calculation](three-whole.md#4-counting-the-prime-powers),
$$
 U^2-I^2=x^2(2x^2+z_3^2),\qquad
 W^2-I^2=z_3^2(x^2+2z_3^2),\qquad
 U^2-W^2=2(x^4-z_3^4).
$$
Hence $0<I<W<U$, with $I<x^2$ and $U<2x^2$ by the
arithmetic-geometric mean. Moreover $H\mid U,I$.

At any $P=p^a\parallel J$ all three quantities are units at $p$.
The identities show that $I$ and $W$ are each congruent to $U$
or $-U$ modulo $P^4$. In particular $P^4$ divides one of $U\pm I$
and
$$
                              HP^4<3x^2.                          \tag{5}
$$
For any two such powers $P,Q$ of different primes, some pair of
$U,I,W$ has the same relative sign at the two primes. Indeed if
both signs relative to $U$ change, the sign of $I$ relative to
$W$ stays the same. So $(PQ)^4$ divides a nonzero sum or difference.
For a pair involving $I$ this has magnitude below $3x^2$.
For $U,W$, both are $2\bmod4$, so even $4(PQ)^4$ divides a
nonzero integer of magnitude below $4x^2$. Thus
$$
     (PQ)^4<3x^2,\qquad
     (PQ)^4<x^2\quad\text{if the signs of $W/U$ agree}.          \tag{6}
$$
Of three powers $P,Q,R$ at least two give the same sign of $W/U$.
Multiplying (6) over the three pairs yields
$$
                             (PQR)^8<9x^6.                        \tag{7}
$$

## 4. Quantitative conclusion

Suppose $G$ has at most three prime divisors, and write $j$ for
the number in $J$. If $j=0$, (2) gives
$G^5<(\sqrt{12}\,x)^3<19x^4$ since $x\ge7$.
If $j=1$, $H$ has at most two prime divisors, so $H^5<8x^2$
by (2) and (4), allowing $H=1$. Hence
$$
 G^{20}=(HJ^4)^5 H^{15}
       <(3x^2)^5(8x^2)^3=124416x^{16}<19^4 x^{16}.
$$
For $j=2$ use (2) and (6) to get
$G^{20}<(12x^2)^2(3x^2)^5<19^4 x^{16}$.
Finally for $j=3$, (7) gives $G^{20}<(9x^6)^{5/2}<19^4 x^{16}$.
This proves (1).

## 5. Full sharing with at most four primes

Suppose $G=x$. No single $G_i$ can equal $x$, since a distinct
positive multiple of $x$ cannot be below $\sqrt2 x$. Thus $x$
has at least two prime divisors, so $x>19$. By (1), it remains
to exclude exactly four primes. As $J\ne x$, let $T$ be the
largest prime power in $H$.

* If $J=1$, then $T^5<\sqrt{12}\,x\le\sqrt{12}\,T^4$, impossible.
* With one diagonal prime, (5) gives $J^2<3H$, so
  $T^{10}<12x^2<36H^3$. Of the three distinct side powers,
  all $\pm1\bmod8$, at least one is at most $T-8$. Thus
  $H\le T^2(T-8)$ and $T^4<36(T-8)^3$. But by the
  arithmetic-geometric mean applied to $8$ and three copies of
  $(T-8)/3$, we have $T^4\ge(2048/27)(T-8)^3$.
* With two diagonal primes, (6) gives $J<\sqrt3 H$.
  Therefore $T^5<\sqrt{12}\,HJ<6H^2\le6T^4$, impossible.
* With three diagonal primes we have $T=H$ and $J<3H^3$ by (7).
  Hence $T^5<3\sqrt{12}\,T^4$, so $T<11$. But
  $J<3\cdot10^3<17^3$, whereas each diagonal prime is at least 17.

This proves the theorem.

## 6. Counting sign patterns instead of primes

On each side separately group together the prime powers of $G_t$
with the same four endpoint signs in §1. On the diagonal group the
prime powers of $J$ by the pair of signs of $I/U,W/U$ in §3.
Call the product in each nonempty group a block.

**Corollary.** Full sharing requires at least five blocks. Estimate
(1) holds with at most three blocks, regardless of the number of
prime divisors. With at most four blocks and $H>1$ we have
$$
                         x<3\cdot10^6(x/G)^{20}.                 \tag{8}
$$

Indeed, within a side block the integers $D_1,D_2,F$ are fixed,
so the fourth and tenth power divisibilities multiply over the
constituent primes. The congruence in (3)'s proof holds for the
block as well. For a diagonal block the two signed congruences
hold modulo its fourth power by coprimality. Consequently (2)–(7)
hold unchanged for blocks. They are pairwise coprime, each is
$\pm1\bmod8$ and at least 7, and diagonal blocks are at least 17.
These are all the properties of prime powers used in §§4–5, so both
arguments apply with the number of blocks in place of the number of
prime divisors.

For (8) it remains to consider four blocks, of which $j\le3$ are
diagonal. If $j=0$, applying (4) to two disjoint pairs gives
$G^5<64x^4$. If $j=1$, multiplying (4) for the three pairs of
side blocks gives $H^{10}<(8x^2)^3$, hence
$$
 G^{20}=(HJ^4)^5H^{15}<(3x^2)^5(8x^2)^{9/2}<3\cdot10^6 x^{19}.
$$
For $j=2$ the bound for $G^{20}$ is $(8x^2)^4(3x^2)^5$ by (4)
and (6). For $j=3$ it is $(12x^2)^2(9x^6)^{5/2}$ by (2) and (7).
Both are below $3\cdot10^6 x^{19}$, proving (8).
