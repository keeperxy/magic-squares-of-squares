# A square product of the outer progression gcds

**Proposed proof, 2026-12-27.** AI-generated mathematics, unrefereed.
The result is at every height. It is independent of the local tables for
the [diagonal quartic](README.md).

Use the four slots $(a,b,c,d)=(a,b,a+b,a-b)$, now in units of $e^2$.
All center rows are full. For step $b$ let $L_b$ be the product of the
two positive gcds, each taken over the three integer cell roots of an
outer progression of step $b$ and midpoint $1+a$ or $1-a$ after
normalization. In the Gaussian sign rows let $Y$ be the product of the
whole prime powers with $s_c\ne s_d$ and $X=e/Y$ the product with
$s_c=s_d$. No rank condition is needed for the lemma.

## 1. A two-class lemma

Suppose $L_b$ is a square. Let $x_j,y_j$ be the signed cell roots
divided by $e$, in the [ordinary convention](quotients.md#1-statement),
and write $R_j=x_j y_j$. Thus $x_j^2=1+j$, $y_j^2=1-j$. Put
$$
 A=(x_a+y_a)/2,\qquad B=(x_a-y_a)/2 ,
$$
negating both together if necessary for $A>0$. We have
$A^2+B^2=1$, $2AB=a$ and $R_a=A^2-B^2$.

By the [axial factorization](../four-prime-endpoints/quartic.md#3-the-sign-calculation)
the two numbers
$$
               p_1^2=R_a+(R_c-R_d)/2,\qquad
               p_2^2=R_a-(R_c-R_d)/2
$$
are nonzero rational squares, with $ep_1,ep_2$ odd integers. Indeed
the common sign in that factorization is positive. Both right sides
are $1\bmod4$ in the 2-adic integers and, after multiplication by
$e^2$, are that common sign times odd squares. This also gives $R_a>0$.
Choose their signs independently and put
$$
 V=(p_1+p_2)/2,\qquad U=(p_1-p_2)/2,\qquad T=A+V .
$$
We have $U^2+V^2=R_a$ and hence $|V|<A<1$, so $0<T<2$.

**Lemma.** For any such choices,
$$
            T>1/2\quad\Longrightarrow\quad T\notin\{Y/X,2Y/X\}.
            \tag{1}
$$
In particular this lemma does not require either class product to
consist of a single prime power.

Here is why these values can arise. Orient the rows with $s_a=+1$.
At a prime $p^k$ in $Y$ exactly one of $ep_1,ep_2$ vanishes modulo
$p^{2k}$ by the axial factorization, according as $(s_c,s_d)$ is
$(-,+)$ or $(+,-)$. For the other one the square is congruent to
$(2eA)^2$ modulo $p^{2k}$, since
$p_1^2+p_2^2=2R_a$ and $4A^2=2+2R_a$. The latter is a unit after
clearing $e^2$ since $R_a$ has full pole order $2k$. Thus in each
class the sign on **one** square root determines whether
$p^{2k}\mid eT$. With at most one prime in each of the two classes
we can satisfy both. More generally it suffices that the required sign
be common within each class. In either case $T=hY/X$ for some positive
integer $h$, because $eT$ is integral and divisible by $Y^2$.

## 2. A small integer

To prove the lemma, suppose $T=hY/X$ with $h=1$ or $2$ and $T>1/2$.
Put
$$
 w=(R_c+R_d)/2,\quad D=(R_c-R_d)/2=2UV,\quad
 H=A^2-V^2=B^2+U^2 .
$$
The identities $wD=-ab$ and $w^2+D^2=1-a^2-b^2$ give
$$
 (a^2+D^2)(a^2+w^2)=a^2,\qquad a^2+D^2=4H(1-H). \tag{2}
$$
The latter follows by substituting $a=2AB$, $D=2UV$.
In particular $U,V$ are nonzero. Consider
$$
    g=\frac{4-T^2}{H}
     =1+\frac{2A}{T}+\frac{4B^2}{H},\qquad H=T(2A-T). \tag{3}
$$
The second expression shows $2<g<9$ since $A/T>1/2$,
$A<1$, $T>1/2$ and $0<B^2/H<1$.

At any odd prime outside $e$ the coordinates are integral and $T$
is a unit. If $H$ vanishes modulo that prime then $A$ is a unit.
Equations (2) give $H\mid a^2=4A^2 B^2$ locally, hence $g$ is
integral by the second expression in (3).

At $p^k\parallel Y$ we have $v_p(T)=k$ and $v_p(A)=-k$, the latter
from $2A^2=1+R_a$. Hence $H=T(2A-T)$ is a unit. At
$p^k\parallel X$, orient the Gaussian prime so that the two edge signs
agree. Reducing the integral real parts $e^2R_c,e^2R_d$, they are a
common square root of $-1$ times $e^2c,e^2d$. Thus
$$
 e^4(a^2+D^2)\equiv e^4(a^2-b^2)=(e^2c)(e^2d)\ne0\pmod p.
$$
Now (2) gives $v_p(H)=-2k$ and $v_p(T)=-k$. This proves integrality
at both kinds of center prime using the first expression in (3).

At 2, the [dyadic bounds](../four-prime-endpoints/quartic.md#5-the-center-and-the-gaussian-imaginary-coordinates)
give $16\mid a,b$ and $R_j\equiv1\bmod128$. We have $A$ odd,
$B=a/(2A)$ divisible by 8, and $w$ odd. Thus $U,V$ are integral,
exactly one odd, and
$$
                  v_2(UV)=v_2(ab)-1.
$$
If $h=1$ then $V$ is even, so $H\equiv1\bmod8$ and
$g\equiv3\bmod8$. If $h=2$ then $U$ is even and
$v_2(U/B)=v_2(b)\ge4$. Hence $B^2/H\equiv1\bmod8$ and
$2A/T=1+H/T^2\equiv1\bmod8$ since $v_2(H)\ge6$.
This gives $g\equiv6\bmod8$.
Consequently $g$ is an integer and the two cases force $g=3,6$
respectively.

## 3. Two elementary descents

By (3),
$$
\begin{array}{c|c|c}
 g&A&B^2\\ \hline
 3&(T^2+2)/(3T)&(4-T^2)(T^2-1)/(9T^2)\\
 6&(5T^2+4)/(12T)&(4-T^2)(25T^2-4)/(144T^2).
\end{array}
$$
In the first case take $r=T$, $n=2$. In the second take $r=5T/2$,
$n=5$. In each case $(n^2-r^2)(r^2-1)$ must be a nonzero square.
This would give a point of abscissa $-r^2$ and nonzero ordinate on
$$
               E_n:\quad y^2=x(x+1)(x+n^2) .
$$

Here is a verification of the full rational point list. Use the
[two-isogeny calculation](../four-prime-endpoints/README.md#the-two-small-descents)
with $(L,D)=(1+n^2,n^2)$ and dual
$(-2(1+n^2),(n^2-1)^2)$. The original square classes are contained
in $\{1,-1,n,-n\}$. On the dual, abscissas are nonnegative, so
the possible classes are $1,3$ for $n=2$ and $1,2,3,6$ for $n=5$.
A class $d$ needs
$$
 d f^4-2(1+n^2)f^2g_0^2+((n^2-1)^2/d)g_0^4
$$
square for coprime integers $f,g_0$. When $3\mid d$, two units give
$2\bmod3$ and otherwise the valuation is one. For $n=5,d=2$, odd
$f$ gives valuation one at 2. If $f=2u$ and $g_0$ is odd, divide by
16 to obtain $2u^4-13u^2g_0^2+18g_0^4$. This is $7\bmod8$ for odd
$u$ and $2$ or $6\bmod8$ otherwise. Both curves have rank zero.

At 7 and 11 both curves have good reduction with eight points, by
substitution in the displayed equation. Thus the rational points
are exhausted by infinity, the three zero-ordinate points and
$(n,\pm n(n+1)),(-n,\pm n(n-1))$. Since neither 2 nor 5 is a square,
the required abscissa is impossible. This proves (1).

## 4. Consequence for a corner slot

Use the [minority row $s$ and distinguished slot $t$](README.md#1-three-simultaneous-quotients)
of the three-to-one case. Suppose $t$ is a corner. Choose the axes so
$s_c=s_d$, possible since exchanging the corners inverts the phase at
the difference slot. **Then $L_b$ cannot be a square** if the two
edge-flip majority blocks each consist of one prime power. In
particular this holds for exactly four prime divisors. Multiple primes
in the other two blocks are allowed.

Indeed the two blocks $Q_c,Q_d$ are precisely the two classes in
$Y$, one in each. Let $i$ be the other corner. Then
$X=P Q_i$ and $Y=Q_c Q_d$. If $L_b$ were square, §1 would give
$T=hY/X$. The axial bound $X^2<2Y^2$ from
[the common divisor](../prime-support/composite-blocks.md#composite-block-lemma)
implies $T>1/2$ and $h<2\sqrt2$. This contradicts (1). The argument
also works with multiple primes in each edge-flip block under the
common-sign condition of §1.

Every prime divisor of $L_b$ is $\pm1\bmod16$ by
[the axial reciprocity argument](../four-prime-endpoints/quartic.md#4-reciprocity).
Thus in the four-prime corner case at least one such prime must occur
to odd order among the two outer gcds. These are primes away from $e$.
