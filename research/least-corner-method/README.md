# Two parallel progressions at the least corner

**2026-12-31. Proposed AI-generated proof, unrefereed.** The unrestricted
problem and the least prime-power corner remain open.

Three results in this directory apply without a height cutoff.

* The [uniform cofactor bound](uniform.md) removes an arbitrary prime
  power from the least root in a seven-root height estimate. In
  particular it bounds the prime-power case independently of the base.
  It uses the explicit number-field abc inequality.
* The argument below couples two parallel progressions and restricts
  the exponent of a common divisor on the third.
* The [product comparison](product.md) allows at most two ordered grids
  per prime and primitive product exponent, across all choices of the
  lines. If two exist, the smaller exponent of the least root is twice
  that of the common divisor.

In a primitive proper grid in coefficient order, write the corner roots
as $a<b<c<d$, so $a^2+d^2=b^2+c^2=2e^2$. Write $y_z$ for the midpoint
root between $a$ and $z$, for $z=b,c,d$, with $y_d=e$. The four
coefficient corners are the four side midpoints in the magic square.

**Theorem.** Suppose $a=p^k$ is a prime power. By the
[prime corner theorem](../progression-descent/prime-corner.md) there is
a unique $t\in\{b,c,d\}$ with $G=\gcd(a,t,y_t)=p^g>1$, and $g<k$.
For a line to $z$ its sign at $p$ means the value of $z/y_z$ modulo $p$
after cancelling the common power of $p$. There are two possible values,
the square roots of 2. The following restrictions hold at every height.

| Condition | Necessary inequality |
|---|---|
| $t=b$ | $10g<7k$ |
| $t=c$ | $3g<2k$ |
| $t=c$ and the lines to $c,d$ have equal signs | $19g<12k$ |
| The two primitive lines have equal signs, $t$ a side endpoint | $17g<2k$ |
| The two primitive lines have equal signs, $t=d$ | $9g<2k$ |

The first three rows use all nine entries. Their main input is an exact
valuation for the two parallel lines opposite and adjacent to a line
whose three roots have a common divisor. It applies even when $a$ has
other prime factors. The last two rows use only seven entries.

## 1. A tenth power from two second differences

Let $t=b$ or $c$ and let $z$ be the other one. Permute the coefficient
grid into the following order, displaying roots instead of squares.
$$
\begin{matrix}
 a & y_t & t\\
 U & e & S\\
 z & R & d
\end{matrix}
\qquad
 U=y_z,\quad 2S^2=t^2+d^2,\quad 2R^2=z^2+d^2 .
$$
For this section take any odd prime $p$ with $v_p(a)=k>g=v_p(t)>0$.
It divides neither $z$ nor $d$ by primitivity. The two bottom rows
have the same step in their squares,
$$
 h=(t^2-a^2)/2,\qquad v_p(h)=2g .
$$
Both rows consist of units at $p$, and $2e^2-R^2=y_t^2$ has order $2g$.
Also $p\ge7$, since $z^2\equiv2U^2\pmod p$.

In each of these two rows choose the signs of the endpoints so they
agree with their middle root modulo $p$. Denote the resulting signed
second differences by $D_1$ for the bottom row and $D_2$ for the middle
row. Then
$$
                v_p(8D_1^2-D_2^2)=10g.                         \tag{1}
$$

Indeed for either signed row $L,M,N$ put $D=L+N-2M$. Then
$$
 D(L+N+2M)=-(N-L)^2,\qquad (N-L)(N+L)=2h .
$$
Both $L+N$ and $L+N+2M$ are units at $p$, so $v_p(D)=4g$.
Using $L+N\equiv2M\pmod{p^{4g}}$ gives
$$
 \frac{16D^2}{h^4}
 =\frac{256}{(N+L)^4(L+N+2M)^2}
 \equiv M^{-6}\pmod{p^{4g}} .
$$
Thus $16(8D_1^2-D_2^2)/h^4$ is congruent modulo $p^{4g}$ to
$$
 \frac{8e^6-R^6}{R^6e^6}
 =\frac{y_t^2(4e^4+2e^2R^2+R^4)}{R^6e^6}.
$$
The factor in parentheses reduces to $12e^4$ modulo $p$. This proves
(1), including nonvanishing.

All the roots are odd, so $4\mid 8D_1^2-D_2^2$. Since $|D_i|<4d$,
$$
                    4p^{10g}\le |8D_1^2-D_2^2|<128d^2 .
                                                                    \tag{2}
$$
In particular, each such prime power separately satisfies
$p^{10g}<32d^2$. The endpoint signs can depend on the prime.

## 2. Keeping the constant in the least-entry bound

Write
$$
 v_z=z+\sqrt2 y_z,\quad
 Y=b y_b+c y_c-d e,\quad N_0=9a^4-8Y^2 .
$$
By the [least-entry norm](../progression-descent/least-entry.md#2-a-small-positive-conjugate),
$$
                         0<N_0<3a^6/b^2 .
$$
In fact $N_0\ge49$ for $a>1$. Oddness gives $N_0\equiv1\pmod{16}$.
The values 17 and 33 are impossible since $N_0\equiv Y^2\pmod3$,
and $3\mid N_0$ would imply $9\mid N_0$. If $N_0=1$, then
$3a^2+2|Y|\sqrt2$ is a positive unit of norm one. Writing
$q=3+2\sqrt2$, $q^m=U_m+V_m\sqrt2$ gives $U_m=3a^2=U_1a^2$ with
$m>1$, excluded by the [square quotient lemma](../progression-descent/quotients.md).
This is the computer-assisted input for the constant in this section.

Let $P=(d-c)^2-2(e-y_c)^2$ and $\beta=v_c/v_d$.
Then $1/\sqrt2<c/d<\beta<1$ and $P=a^2(1-\beta)^2/\beta$,
as in the [pair argument](../progression-descent/least-entry.md#3-comparing-the-large-corners).
If an odd $Q$ divides $P$, then $P\ge4Q$ by parity. Consequently
$$
 \frac{2\sqrt{Q\beta}}{a}\le1-\beta
 <\frac{b^2-a^2}{(1+c/d)d^2},\qquad
 d^2<\frac{a b^2}{2\sqrt Q}<\frac{3a^7}{98\sqrt Q}.             \tag{3}
$$
Here $\sqrt\beta(1+c/d)>1$.

For $a=p^k$, the two orders of $v_z$ over $p$ are $2k-g_z,g_z$,
where $g_t=g$ and the other $g_z$ are zero. This follows by dividing
out $p^{g_z}$ and using the norm $-a^2$. The larger order occurs at
the place determined by the sign of the line.
If $t=c$ or $d$, then $Q=G$ always works in (3). Indeed at the place
where the primitive element has order $2k$, both elements have order
at least $g$, and $P$ is the norm of their difference.
If the signs agree we can take $Q=a^2/G$ by the same argument.

For $t=b$ take $Q=1$. For $t=c$ use the choices just proved. Combining
(2) and (3) gives
$$
                 G^{10}<\frac{48a^7}{49\sqrt Q}.
$$
These are precisely the first three strict inequalities in the table.

## 3. A ratio of the two primitive positive elements

Suppose the two primitive lines have equal signs. Their positive
elements have identical orders at all finite places. The ratio of
the larger to the smaller is $q^m$ for some $m>0$. It cannot be the
ratio $v_d/v_c<\sqrt2$. Hence $t=c$ or $d$, and
$$
                  q^m\le v_d/v_b<d/b .
$$
As $Q=G$ works in (3), its first upper bound gives
$$
                         a>2\sqrt G\, q^{2m}.                   \tag{4}
$$

By the [trace calculation](../progression-extension/README.md#3-a-trace-bounds-the-exceptional-gcd),
$G^2\mid U_m$ for $t=d$ and $G^2\mid V_m$ for $t=c$.
In the first case $q^m>U_m\ge G^2$. In the second write
$(1+\sqrt2)^m=A+B\sqrt2$. Then
$$
 V_m=2AB,\qquad A^2-2B^2=(-1)^m,\qquad U_m=A^2+2B^2 .
$$
Since $G$ is an odd prime power and $A,B$ are coprime, $G^2$ divides
one of them, so $q^m>U_m\ge G^4$. Substitution in (4) proves the
last two inequalities. They do not require the square quotient lemma
once the stated gcd pattern is assumed.

## 4. Limits

When the primitive signs differ, the primitive positive elements
satisfy $v_i v_j/a^2=q^m$ instead of a unit ratio. The comparison
with $d/b$ in §3 no longer follows. The two parallel progressions
in §1 require an imprimitive side, so the argument gives no exponent
restriction for an imprimitive diagonal with this product relation.
Even on a side the bounds allow arbitrarily large $k$ relative to
$g$. The proof does not exclude every prime power or every single
match.
