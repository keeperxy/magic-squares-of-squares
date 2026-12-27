# Four unmarked directions with balanced diagonal offsets

**2026-12-27. Proposed proof, unrefereed.** There is no height
cutoff, exceptional polynomial or restriction to prime powers
in one direction. This deals with a different case from the
[two balanced axes](balanced-directions.md).

Let a primitive proper grid $E+iA+jB$ have center $E=e^2$, $e>0$.
Put $C=A+B$, $D=A-B$. Assume
$$
 E\mid CD .
$$
Thus every prime of $e$ has a balanced exception in one of $C,D$.
These are the two **edge slots** of the
[Gaussian formulation](../endpoints/README.md#1-four-phases).
A direction here is a normalized Gaussian index row modulo
simultaneous negation, with **no** additional root signs retained.
Its block is the product of the full prime powers of $e$ in
that direction.

## Theorem

Suppose there are at most four directions. Then there are exactly
four, and they must split **three to one** between the two
exceptional slots. After choosing which slot is $C$ and orienting
the first column positively, the only possible pattern in column
order $A,B,C,D$ is
$$
 \begin{array}{c|rrrr}
 \text{block}&A&B&C&D\\ \hline
 a&1&s&0&1\\
 b&1&s&0&-1\\
 c&1&-s&0&t\\
 d&1&-s&w&0
 \end{array}
 \qquad s,t,w\in\{1,-1\}.
 \tag{1}
$$
In particular the minority direction **must** have the same
relative sign of $A,B$ as the unique majority direction with
that sign. The blocks $a,b,c,d$ are pairwise coprime. They obey
$$
 \begin{gathered}
  3d<c<ab<cd,\qquad
  \sqrt{41}\,ac<b^2d,\qquad \sqrt{41}\,bc<a^2d,\\
  \boxed{\quad e<
  \min\left\{(a^3/(3\sqrt{41}))^3,\ (b^3/(3\sqrt{41}))^3,\
             c^4/9,\ d^8/41^2\right\} .\quad}
 \end{gathered} \tag{2}
$$
Consequently **fixing any one whole block gives an effective
finite search**. Moreover
$$
 \boxed{\quad\omega(e)\ge8.\quad}
$$
Here $\omega$ counts distinct prime divisors. In both signs
$\omega(ab)\ge3$, and if $d$ is a prime power then $a,b$
each have at least two distinct prime divisors and $c$ has
at least three.

The [marked-orbit theorem](../global-gaussian/orbit-support.md)
already requires five labels retaining extra information. Here
we work on the coarser Gaussian directions themselves. We use
the [edge inequality](../prime-support/edge-norm.md), the common
two-column comparison of the marked proof and a fourth-power
divisibility at the opposite slot. The main new restriction is
on how repeated primes can occur without adding any directions.
The surviving case (1) is **not** excluded at arbitrary height.

## 1. Physical phases

Choose every root $1\bmod4$, including the signed center root
$e_0=\pm e$. For offset $L$ write $x^2=E+L,\ y^2=E-L$ and
$$
 z_L=\frac{x+y+\mathrm i(x-y)}{2e_0},\qquad
 W_L=z_L^2=\frac{xy+\mathrm i L}{E}.
$$
Every prime $p\mid e$ is $1\bmod4$ by primitivity and the
opposite-pair norm equation. It divides just one of $C,D$, and
$A,B$ are both units. Since $A\equiv\pm B$ and the other
diagonal is $\pm2A$ modulo $p$, both a square and twice that
square occur among the entries up to sign. Thus $p\equiv1\bmod8$.

For $p^k\parallel e$ choose the Gaussian prime $\pi_p$ with
odd real part so the exponent of $z_A$ at it is $k$. The
normalized exponents of $z_L$ at this prime are $0$ for the
exceptional offset and $\pm1$ otherwise, by the
[Gaussian valuation formula](../prime-support/block-balance.md).
The signs have no extra unit ambiguity. Indeed $z_L\equiv1\bmod4$
at two since $x-y$ is divisible by eight and $x+y\equiv2e_0\bmod8$.
For the latter use $(x+y)/2\equiv e_0\bmod4$, as the two signed
roots are $1\bmod4$ and equal modulo eight. Each
$\pi_p/\bar\pi_p$ is also $1\bmod4$, so the remaining Gaussian
unit is one. Compare [the half-angle calculation](../global-gaussian/two-edges.md#1-the-lift-and-a-congruence).

For a product $N$ of whole prime powers of $e$ set
$$
 \alpha_N=\prod_{p^k\mid N,\ p^k\parallel e}\pi_p^k,\qquad
 F_N=\frac{\alpha_N^4}{N^2}
     =\frac{U_N+\mathrm i V_N}{N^2}.
$$
We likewise use signed products such as $F_a/F_b$, taking
$\alpha_a\bar\alpha_b$ and norm $ab$ in this definition. For
each nonempty product, $U_N,V_N$ are nonzero coprime integers
with $U_N^2+V_N^2=N^4$, by disjoint Gaussian support. They are
units modulo every prime of $N$. Also
$$
 U_N\text{ is odd},\qquad 16\mid V_N,\qquad 15\mid V_N .
 \tag{3}
$$
The 2-part follows by expanding the fourth power, since the
imaginary part of $\alpha_N$ is divisible by four. Modulo three
fourth powers of units in $\mathbb F_9$ are $\pm1$, and modulo
five they are 1 in both split components.

Let $H$ be the product where the $B$ sign is positive, and $J$
the product where it is negative. Then $W_A=F_H F_J$ and
$W_B=F_H/F_J$. Neither group is empty since $A\ne\pm B$.
Taking imaginary parts gives the exact identities
$$
 C=2 V_H U_J,\qquad D=2 U_H V_J . \tag{4}
$$
In particular any group of primes with the same $B$ sign and
the same exceptional slot has block **strictly smaller** than
the whole opposite-sign group. Its square divides one of the
two coordinates from that other group, of absolute value
strictly below the square of that group.

## 2. Why a three-to-one split is necessary

Let $L$ be the product of all blocks exceptional at $C$ and $M$
the analogous product for $D$. Both exceed one since otherwise
$E$ would divide a nonzero offset of absolute value less than
$E$. For the $C$ exceptions write the ordinary signs as
$(1,\sigma,\tau)$ on $A,B,D$.

We use the following grouped form of the edge inequality. For
either corner $A$ or $B$, partition the $C$ exceptions by the
sign of $D$ relative to this corner. Let $X$ be the product on
one side of the partition and $Y=L/X$. If $X>1$ then
$$
 \sqrt{41}\,X<Y^2 M . \tag{5}
$$
Indeed, orient $W_D$ or its inverse to match the chosen corner
on this side. The quotient by the corner phase has exponent
zero on $X$, absolute exponent two on $Y$ and one on $M$,
as a monomial in the $F$'s. At the chosen prime over each
$p\mid X$ where these oriented phases have poles, their ratio
reduces to a single fixed $\pm2$ modulo $p^{2v_p(e)}$, since
$D\equiv2A\equiv-2B$ there. More explicitly the difference
between a phase and twice $\mathrm i$ times its imaginary
part is its inverse, negligible relative to the pole to order
$4v_p(e)$. The sign in the comparison is fixed throughout $X$.
Thus $X^2$ divides the same Gaussian norm
$N(\beta^2\pm2\bar\beta^2)$ with $N(\beta)=Y^2M$ as in
[§1 of the edge inequality](../prime-support/edge-norm.md#1-the-two-comparisons).
The norm bound there applies unchanged since $5\nmid Y^2 M$.
The same reasoning exchanges $C,D$.

If the $C$ exceptions occupy at most two directions, then $L<M$.
Indeed if $\tau$ or $\sigma\tau$ is constant use (5) with
$X=L$. Otherwise the two signs both vary, so $\sigma$ is
constant. Use (4) and the strict comparison following it.
The same argument for $D$ would give $M<L$ if it too occupied
at most two directions. Thus with at most four directions
the split must be three to one. Changing $B$ to $-B$ if necessary
assume the three are at $C$.

Among the three, two have the same $B$ sign $s$, with opposite
$D$ signs. Label them $a,b$ as in (1), and the third $c$.
The fourth block $d$ is exceptional at $D$. Applying (5) once
with each corner gives the two strict comparisons in (2), since
$c$ is paired with $a$ in one partition and with $b$ in the other.
It remains to determine the $B$ sign on $d$.

## 3. A fourth-power comparison

We use this elementary lemma. Suppose $T,N$ are disjoint nonempty
products of our blocks, allowing signed factors in $F_N$, and
$Z$ is either $U_N$ or $V_N$. Then
$$
 T^4\mid 25N^4-16Z^2\quad\Longrightarrow\quad 3T<N .
 \tag{6}
$$
If $Z=V_N$, divide by $25T^4$ to obtain a positive integer $q$
by (3). It is $1\bmod32$ since $N,T\equiv1\bmod8$, and $1\bmod3$
since $3\mid V_N$. It cannot be one since that would make
$N^4-T^4=(4V_N/5)^2$, contrary to
[Fermat's right-triangle theorem][F]. Hence $q\ge97$, giving (6).

If $Z=U_N$, the numerator is $9N^4+16V_N^2$. Dividing by $9T^4$
gives a positive integer $q$ which is $1\bmod32$ and $1\bmod5$.
The value one is impossible by the same theorem applied to
$T^4-N^4=(4V_N/3)^2$. The next possibility $161=7\cdot23$
is impossible since $7\nmid9N^4+16V_N^2$ by coprimality and
$-1$ nonsquare modulo seven. Hence $q\ge321$ and
$9\cdot321\,T^4<25N^4$, proving (6). In both uses of Fermat,
a nonzero square $m^4-n^4$ would produce a right triangle of
square area. With legs
$m^4-n^4,2m^2 n^2$ the area is
$m^2n^2(m^4-n^4)$, a square, and the hypotenuse is $m^4+n^4$.

We recall a useful calculation modulo $p^{4k}$ for $p^k\parallel T$.
If $R^2+S^2=N^4$ and $p^{2k}\mid R$ then
$S\equiv\pm N^2\bmod p^{4k}$ by factoring the difference of
squares. Also $U_T/V_T$ and $V_T/U_T$ square to $-1\bmod p^{4k}$.
The sign in the first assertion may vary with the prime. The
product of the two possible linear factors in (6) will remove it.

### The sign on $d$ cannot be $s$

Suppose it is $s$, so the two groups in (4) are $abd,c$ in
some order. Put $K=ab$ and
$$
 F_a/F_b=(U+\mathrm i V)/K^2 .
$$
We have $K<c$ by (4), since $a,b$ both omit $C$. Also
$W_D=F_a F_b^{-1} F_c^t$, giving
$$
 D=d^2(V U_c+t U V_c).
$$
For each $p^k\parallel c$ take congruences modulo $p^{4k}$.
When $s=1$, the divisibility $c^2\mid V_{abd}$ from (4) gives
$U_{abd}\equiv\pm(abd)^2$. Comparing the two formulas for
$D$ gives
$$
 V(U_c/V_c)+t U\equiv\pm2K^2 .
$$
Square after moving $tU$ and use $(U_c/V_c)^2\equiv-1$.
This gives $5K^2\equiv\pm4U$. When $s=-1$, instead
$c^2\mid U_{abd}$ and $V_{abd}\equiv\pm(abd)^2$.
The comparison is $V+tU(V_c/U_c)\equiv\pm2K^2$, giving
$5K^2\equiv\pm4V$. In either case
$$
 c^4\mid25K^4-16Z^2,\qquad Z=U\ \text{or}\ V
$$
with the same coordinate at every prime. By (6), $3c<K$,
contradicting $K<c$.

### The remaining sign

Now the groups are $K=ab$ and $cd$, with $s$ the sign on $K$.
We have $c<K<cd$ directly from (4), and
$$
 C=w(Kc)^2 V_d
$$
since $W_C=F_d^w$. For $s=1$ we have $d^2\mid U_K$, so
$V_K\equiv\pm K^2\bmod p^{4k}$ at each $p^k\parallel d$.
Comparing with (4) gives
$$
 w c^2\equiv\pm2\big(U_c(U_d/V_d)-V_c\big)\pmod{p^{4k}},
$$
whence $5c^2\equiv\pm4V_c$ as above. For $s=-1$ use
$d^2\mid V_K$ to obtain
$w c^2\equiv\pm2(V_c(U_d/V_d)+U_c)$, whence
$5c^2\equiv\pm4U_c$. Thus
$$
 d^4\mid25c^4-16Z^2,\qquad
 Z=\begin{cases}V_c&s=1,\\ U_c&s=-1.\end{cases} \tag{7}
$$
This time (6) gives $3d<c$.

## 4. Effective bounds and preliminary prime counts

Multiplying the two comparisons from (5) gives
$41c^2<ab\,d^2<cd^3$, so $c<d^3/41$. Also
$b<a^2 d/(c\sqrt{41})<a^2/(3\sqrt{41})$, and similarly with
$a,b$ exchanged. Use $e=abcd<(ab)^3$ and $e<(cd)^2$ to obtain
all the claimed bounds.

For any product $N$ as above, write $\alpha_N=x+\mathrm i y$.
The four factors of
$$
 V_N=4xy(x-y)(x+y)
$$
are pairwise coprime away from two, each of absolute value less
than $\sqrt{2N}$. Thus if an odd square $T^2\mid V_N$ has at
most two distinct prime divisors then $T^2<2N$.
Similarly $U_N=(x^2-y^2-2xy)(x^2-y^2+2xy)$ has relatively
prime odd factors of absolute value at most $\sqrt2\,N$.

If $s=1$, (4) gives $c^2\mid V_K$. But $2K<2cd<c^2$, so
$c$ has at least three prime divisors. If $s=-1$, (4) gives
$K^2\mid V_{cd}$, while $2cd<c^2<K^2$. Thus $K$ has at least
three prime divisors. In this case $c^2\mid U_K$ and
$\sqrt2 K<\sqrt2 cd<c^2$, so $c$ has at least two.

We also record two inequalities. First, $240\mid V_N$ by (3)
and every block is coprime to 240. Thus
$$
  K>\sqrt{240}\,c \quad(s=1),\qquad
  K<cd/\sqrt{240}\quad(s=-1). \tag{8}
$$
Second, if $d$ is a power of one prime then by the linear
congruence preceding (7) the whole $d^4$ divides a single
$5c^2\pm4Z$, so $d^2<3c$. When $s=-1$ there is the stronger
bound
$$
 d^2<3c/\sqrt2 . \tag{9}
$$
In fact $Z=U_c$ here. Writing $\alpha_c^2=x+\mathrm i y$
gives $x^2+y^2=c^2$ and $5c^2\pm4U_c$ is $9x^2+y^2$ or
$x^2+9y^2$. Neither is a square by
[the small elliptic obstruction](../prime-support/edge-norm.md#2-a-small-elliptic-obstruction).
The quotient by $d^4$ is therefore at least two, proving (9).

## 5. A comparison to order four times the prime exponent

The following refinements of (5) apply to **individual** prime
powers, with no uniform choice of a fourth root at other primes.
$$
 \begin{array}{c|c|c}
  &p^k\parallel\text{block}&p^{4k}\text{ strictly below}\\\hline
 s=1 &a &6b^2c\\
 s=1 &b &6a^2c\\
 s=-1&c &6Kd
 \end{array} \tag{10}
$$

For $s=1$, at $p^k\parallel a$ use the Gaussian prime at which
$F_K$ has a pole of order $2k$. Since $K^2\mid U_{cd}$, we have
$\operatorname{Im}F_{cd}\equiv\pm1\bmod p^{4k}$ by (3) and
the norm identity. Moreover $W_D=F_a F_b^{-1} F_c^t$ has a pole
of the same order. By (4),
$$
 W_D-W_D^{-1}
   =2\mathrm i(F_K+F_K^{-1})\operatorname{Im}F_{cd}.
$$
After division by $F_K$ the two inverse terms contribute zero
modulo the chosen Gaussian prime to order $4k$. Hence
$$
 W_D/F_K=F_b^{-2}F_c^t\equiv\pm2\mathrm i
$$
to that order. At a prime of $b$ use $W_D^{-1}$ in place
of $W_D$, changing the sign of the right side. The quotient
becomes $F_a^{-2}F_c^{-t}$.

For $s=-1$ take $p^k\parallel c$ at the pole of $F_{cd}$.
Now $c^2\mid U_K$, so $\operatorname{Im}F_K\equiv\pm1\bmod p^{4k}$.
Use $W_D^t$ in place of $W_D$. Since
$D/E=2\operatorname{Re} F_{cd}\operatorname{Im}F_K$,
the quotient $W_D^t/F_{cd}=F_a^t F_b^{-t} F_d^{-1}$
is again congruent to $\pm2\mathrm i$ to order $4k$.

In each case the quotient is $(\beta/\bar\beta)^2$ with
$\beta$ a Gaussian integer of norm respectively $b^2c,a^2c,Kd$,
prime to $p$. As $(1\pm\mathrm i)^2=\pm2\mathrm i$ and the
two roots for each sign are distinct modulo the prime, it
follows that
$$
 p^{4k}\mid N(\beta-\zeta\bar\beta)
 \quad\text{for some }\zeta\in\{1+\mathrm i,1-\mathrm i,
                                   -1+\mathrm i,-1-\mathrm i\}.
$$
This positive norm is at most $(1+\sqrt2)^2 N(\beta)<6N(\beta)$.
The norm cannot be zero since $|\zeta|=\sqrt2$. This proves (10).

## 6. At least eight prime divisors

First suppose $s=1$. If both $a,b$ were prime powers, multiplying
the first two rows of (10) would give $K<6c$, contradicting (8).
Hence $\omega(K)\ge3$. If $d$ is a prime power, neither $a$ nor
$b$ can be one. Indeed if $a$ were one, then
$$
 41b^2c^2<a^4 d^2<6b^2c d^2 ,
$$
contrary to $d^2<3c$. The argument for $b$ is symmetric.
Since $\omega(c)\ge3$, we get at least $4+3+1$ primes when
$d$ is a prime power, and at least $3+3+2$ otherwise.

Now let $s=-1$. We already know $\omega(K)\ge3$ and
$\omega(c)\ge2$. If $\omega(d)\le2$ then $d^2\mid V_K$
gives $d^2<2K$ by §4. If $a$ were a prime power,
$a^2\mid V_{cd}$ would give $a^4<2cd$ by the single-factor
bound in §4. But (2) would imply
$$
  \sqrt{41}\,K c<a^3 d<(2cd)^{3/4}d ,
  \qquad K<\frac{2^{3/4}}{\sqrt{41}}d^{7/4}c^{-1/4}
           <d^2/2,
$$
impossible. The same holds for $b$, so $\omega(K)\ge4$ in
this case.

Finally if $d$ is a prime power then $c$ must have at least
three prime divisors. Otherwise it has two and multiplication
of (10) for those two gives $c^2<6Kd$. By (8) and (9),
$$
 c^2<6Kd<\frac{6c d^2}{\sqrt{240}}
       <\frac{18}{\sqrt{480}}c^2 ,
$$
a contradiction. The lower counts for $\omega(K),\omega(c),\omega(d)$
are therefore $4+3+1$, $4+2+2$, or $3+2+3$ according as the
last count is one, two or at least three. This proves the theorem.

[F]: https://kconrad.math.uconn.edu/blurbs/ugradnumthy/congnumber.pdf#page=3
