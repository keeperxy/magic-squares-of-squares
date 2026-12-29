# The missing matching block with equal endpoint signs

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Consider a primitive proper grid in the notation of
[the deficient midpoint theorem](midpoint-axis.md).
Suppose the exceptional row at $M=p^k$ omits the corner $a$, has
full indices on the other three slots, and has **equal endpoint signs**.
Suppose the remaining rows are full and all have the same parity.
Assume the root gcds on the outer lines at $1\pm a$ have square product.

**Theorem.** Neither matching block can be empty if the other contains
at most one prime. The two nonmatching blocks may contain arbitrarily
many primes, and the exponents are unrestricted.

In particular, for four distinct center primes of width one this
excludes equal endpoint signs when the square axis is the one
through the missing corner. Indeed the
[endpoint restrictions](../split-edge/) give three distinct full
directions of one parity and the [deficient midpoint theorem](midpoint-axis.md)
requires both nonmatching blocks. Deleting the $b$ slot is injective
on the four directions of a given parity.

## 1. The phases and the two height scales

Reversing $b$ and interchanging $c,d$ if necessary, take $Y_1=1$.
Write $N=Y_2$. We have $N>1$, since otherwise $Z_c=Z_d$.
Write the phases at $X_1,X_2,N,M$ as $\beta_1,\beta_2,\rho,\lambda$
respectively, in the orientation of the deficient midpoint theorem.
In particular $\rho=\gamma/\bar\gamma$ and
$\lambda=\pi/\bar\pi$ with primitive Gaussian parameters of odd real
part and norms $N,M$. The full parity $\epsilon$ and a sign $\zeta$
give
$$
 Z_a=\beta_1\beta_2\rho,\qquad
 Z_b=(\beta_1\beta_2/\rho)^\epsilon\lambda^\zeta,\qquad
 Z_c=F/\rho,\quad Z_d=F\rho,\quad F=(\beta_1/\beta_2)\lambda .
$$
Here and below $\epsilon,\zeta\in\{1,-1\}$. The formula follows
by using $+,\epsilon,+,+$ and $+,\epsilon,-,-$ on the two
nonmatching blocks and $+,-\epsilon,-,+$ on $N$.

Write $\gamma=r+\mathrm i s$ and $C+\mathrm iD=\gamma^4$. Since
$a=(c+d)/2=\Im(F^2)\Re(\rho^2)$, where $a$ is integral at $p$ and
$\Im(F^2)$ has denominator of exact order $2k$ there,
$$
 M^2\mid C=(r^2-s^2+2rs)(r^2-s^2-2rs).
$$
The two factors are nonzero and coprime by primitivity and parity.
As $M$ is a prime power, one factor is divisible by $M^2$, so
$$
                    M^2\le\sqrt2 N.                             \tag{1}
$$
In particular $2$ is square at the split prime $p$, by completing
the square in that factor and using $p\nmid rs$. Thus $p\equiv1\bmod8$.

Set $\delta=\epsilon\zeta$ and take four vertices
$$
\begin{aligned}
 u&=Z_a Z_b^{-\epsilon} Z_c/Z_d=\lambda^{-\delta},&
 x&=Z_a Z_b^{-\epsilon} Z_d/Z_c=u\rho^4,\\
 v&=Z_a Z_b^\epsilon Z_c Z_d,&
 w&=Z_a Z_b^\epsilon/(Z_c Z_d).
\end{aligned}
$$
Thus the poles of $x$ consist of the pole of $u$ with the same
order and a single other pole from $\rho^4$. The phases $u,v,w$
are units at that other place.

## 2. A Laurent polynomial vanishing at the second pole

Use the [quartic equation](axial-bound.md#1-a-quartic-equation).
The second identity in (2) there becomes
$2(vw-ux)=\epsilon(u-x)(v+w)$, which does not affect the elimination
since the sign is squared. The first identity, the square root
$h^2=R_a-(R_c-R_d)/2$ and
$$
 T=h/Z_a,\qquad T^2=1+\frac{1/v-1/w}{2x}
$$
are unchanged. At the pole of $\rho$ choose the sign so $T\equiv1$.
We have $x\ne\pm u$ by the support of $\rho$, and $T\ne0$
by the axial square identities. With
$$
 L=2u^2x^5+2u^3x^4-x^3+5ux^2-u^2x+u^3,\qquad Z=(ux^3+1)/T
$$
the [other square root](axial-poles.md#2-a-pole-of-order-three)
gives a Gaussian rational $y$ with
$$
 y^2=(4u^4+1)x^4+6u^2x^2+u^4+4,\qquad
 Z^2=x\{L-(x-u)y\}/2.                                          \tag{2}
$$
In particular $|y|\le4$, $|Z|\le\sqrt{10}<4$.

Use the integer coefficients in [the verifier](split_x.py) for
$$
       P=\sum c_{J,h,w,j}\,u^{J-j-2h-4w}x^j y^h Z^w ,
       \qquad h,w\in\{0,1\}.
$$
Here $h,w$ are just exponents. Each monomial $u^i x^j y^h Z^w$
has $j\ge0$ and satisfies
$$
 j+2h+3w\le17,\qquad i+j+w\ge0,\qquad i+j+4h+4w\le23.            \tag{3}
$$
The sum of absolute coefficients weighted by $4^{h+w}$ is
$B=653462445328885$, so $|P|\le B$. The sum of coefficients
with $h=w=0$ is odd. At two, $u,x\equiv1\bmod4$, and $T$ is a
unit by its definition and the square of $h$. Thus $y,Z$ reduce
to zero at $1+\mathrm i$ by (2) and the definition of $Z$.
Consequently $P\ne0$.

At odd places away from $MN$ and at the zero of $\rho$, both
$u$ and $1/u$ are units and $x$ is integral. Thus (2) gives
integrality there. At the pole
of $u$, the pole orders of $u,x,y,Z$ are bounded above by
$k,k,4k,4k$ respectively by (2). At its zero, $u,x$ have order
$k$, $y$ is integral and $Z$ has order at least $k$. By (3),
multiplication of $P$ by the 23rd power of the reduced Gaussian
denominator of $u$ clears its poles at both places over $p$.

Finally take $z=1/x$, $Y=z^2 y$, $S=z^3 Z/u$ at the pole of
$\rho$. Both $Y,S$ are integral and $S\equiv1$ by the choice of
$T$. The identities (2) become
$$
 \begin{aligned}
 Y^2&=1+4u^4+6u^2z^2+(4+u^4)z^4,\\
 S^2&=1+W,\qquad
 W=uz-\frac{1+Y}{2u^2}z^2+\frac{5+Y}{2u}z^3-\frac12z^4+\frac u2z^5 .
 \end{aligned}
$$
The verifier checks a single truncated polynomial identity.
In $z^{17}P$ substitute $x=1/z$, $y=Y/z^2$ and
$$
                 Z=uz^{-3}\sum_{l=0}^{20}\binom{1/2}{l}W^l .
$$
On reducing powers of $Y$ by its monic equation, the result
vanishes modulo $z^{21}$. The check is over rational Laurent
coefficients in $u$, with no negative powers of $z$ by (3).
The binomial coefficients have only powers of two in their
denominators. The displayed sum has square $1+W$ modulo $z^{21}$
and agrees with $S$ modulo the prime, so it agrees with $S$
modulo $z^{21}$ by factoring the difference of squares.
Thus $P$ is divisible locally by $z^4$, or equivalently by
$\bar\gamma^{16}$.

Taking absolute values of nonzero Gaussian integers now gives
$$
          N^8\le B M^{23/2},\qquad M^9\le256B^2<3630^9,          \tag{4}
$$
where the second inequality uses (1).

## 3. Finite check

Run the following command from the repository root.

~~~sh
python3 research/hadamard/split_x.py
~~~

For $M<3630$ enumerate primitive Gaussian parameters for $\lambda$
of odd real part and imaginary part divisible by four since
$M\equiv1\bmod8$. Use positive coordinates, retaining both signs
of $B_0$ when $A_0+\mathrm i B_0=\pi^4$. For $\gamma$ too, take
positive coordinates by an overall conjugation and a sign.
Only $r^2+s^2\le\lfloor(B^2 M^{23})^{1/16}\rfloor$ is needed.
The divisibility in (1) requires
$$
                    s/r\equiv\pm1\pm\sqrt2\pmod{M^2}.
$$
The verifier finds all roots modulo $M$ by direct testing and
lifts each uniquely modulo $M^2$ by the invertible derivative.
It permits composite norms satisfying these same tests.

The [aligned determinant](common-parts.md#2-denominators-and-a-norm-identity)
requires $4\Re(ux)^2+\Re(u/x)^2-1$ to be a rational square.
Indeed the determinant calculation there uses the signed corner
product and the signed edge product and works for either parity.
With $x=u\rho^4$, clearing denominators shows that
$$
      \big(A_0(C^2-D^2)\pm2B_0CD\big)^2-(M^2 CD)^2
$$
must be an integer square. The counts are 130 norms with slopes,
176 triples $(M,r,s)$, 384 signed determinant trials, 303
nonnegative integers and **zero squares**.
