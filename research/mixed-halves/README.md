# Half powers on a side and a diagonal

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

**Theorem.** In the [side and diagonal setting](../side-diagonal/),
$n=m=2$ is impossible. Thus a large coefficient corner
$x=A^2B^2$, with $A=p^g,\ B=q^h$ powers of distinct primes,
cannot have gcds $A,1,B$ with its two neighbors and its opposite,
respectively. In particular $k+\ell\ge5$ in this pattern, since
$k+\ell=4$ would force $k=\ell=2$ and $g=h=1$.

The extra midpoint $2s^2=z_2^2+z_3^2$ lets us form an odd multiple
of $A^2$ of absolute value below $448$.

## 1. The unit

Put $M=AB$, $\rho=\sqrt2$, $\lambda=1+\rho$. The
[sign theorem and ratio bounds](../side-diagonal/README.md#2-two-ratios-and-a-signed-norm)
give agreement of lines 1 and 3 and
$$
 B^2<A^3,\qquad A^4<(100/41)B^3,\qquad
 u^2-2v^2=A^6,\qquad A^3<u<3A^3,\quad B^2\mid u
$$
for integers $u,v$. Here $p\equiv\pm1\bmod8$, $q\equiv1\bmod8$.
In fact $A\ge23$. The only smaller pairs allowed by the inequalities
are $(7,17),(17,41)$. The odd quotient $u/B^2$ must be $3$ in the
first case and $3,5,7$ in the second. These give $v^2$ congruent
to $20,15,3,10$ respectively modulo 25, all impossible.
Consequently $B>48$ and $M\ge1127$.

Use $w_i=(Z_i+\rho y_i)/x$, $Z_i=\pm z_i$, and put
$Z=w_1/w_3$, $t=1/w_2$. At the [two zeros of $Z$](../side-diagonal/toric.md#2-quartics-in-two-units)
the orders are
$$
\begin{array}{c|rrr}
 & Z&t&w_3\\ \hline
 p&g&2g&-2g\\
 q&h&2h&h .
\end{array}
$$
The conjugate orders are opposite and all others zero. Thus
$t/Z^2$ is a positive unit of norm $-1$, say $\lambda^d$ with $d$
odd. Inverting all three $w_i$ and switching places if necessary
makes $d>0$. Since $w_i^{\pm1}<\sqrt2+\sqrt3<10/3$ and
$w_3^{\pm1}<\lambda$, we have $Z^{\pm1}<8$ and $d\le5$.

Write $Z=(\alpha+\beta\rho)/M$. The orders show that $MZ$ is integral
and a unit at one place above each prime of $M$. Thus $\alpha,\beta$
are integers and $\gcd(\beta,M)=1$ by $\alpha^2-2\beta^2=M^2$.
The corner identity gives
$$
 (1-Z^2)t^2(w_3^2-w_1^{-2})=1-6t^2+t^4 .
$$
Modulo $1-Z^2=-2\rho\beta Z/M$ in $\mathbf Z[\rho,1/M]$ we have
$t^2=\lambda^{2d}Z^4\equiv\lambda^{2d}$. Dividing by this unit gives
$$
                  4\beta\mid \lambda^{2d}+\lambda^{-2d}-6 .
$$
Indeed the right side is a rational integer, and its product with
$1/(2\rho\beta)=\rho/(4\beta)$ belongs to the ring. Since
$\gcd(4\beta,M)=1$ the divisibility holds in $\mathbf Z$.
For $d=3,5$ this bounds $|\beta|$ by $48,1680$ respectively.
But $Z^{-2}=\lambda^d w_2>3\lambda^d/10$ exceeds $4,24$
respectively, so $|\beta|/M=(Z^{-1}-Z)/(2\rho)$ exceeds $1/2,3/2$.
Both contradict $M\ge1127$. Hence $d=1$.

## 2. Two small quadratics

Put $a=\epsilon t w_3$, $b=\epsilon t/w_3$ for a common sign.
Cancel $1-Z^2$ in the corner identity using $Z^2=t/\lambda$
and $\lambda^2+\lambda^{-2}=6$. This gives
$$
         ab=t^2,\qquad a^2-\lambda b^2/t=(1+t/\lambda)(1-\lambda^2t^2).
                                                               \tag{1}
$$
Scale six signed roots by the same factor to obtain
$$
\begin{aligned}
 (X,Y,D,U,V,R)
 &=\frac{2t}{x}(x,Z_2,\epsilon Z_3,y_2,\epsilon y_3,\delta s)\\
 &=\left(2t,1-t^2,a-b,\frac{1+t^2}{\rho},\frac{a+b}{\rho},R\right),
 \qquad 2R^2=Y^2+D^2 .
\end{aligned}
$$
At $p$ choose $\epsilon,\delta$ to make $a,R$ reduce to one.
This is possible by (1) since $b$ has order $4g$ there.
At $q$ the orders of $a,b$ are $3h,h$, so $R$ reduces to
$\eta/\rho$ with $\eta=\pm1$.

The following table gives the substitutions at the indicated places.
All congruences are local, with $t$ of order $2g$ or $2h$.
$$
\begin{array}{c|cc}
 &p\pmod{t^3}&q\pmod{t^2}\\ \hline
 a&1+(\rho-1)t/2-(15+6\rho)t^2/8&-\lambda t b\\
 b& t^2 & b^2\equiv(1-\rho)t\\
 R&1+(\rho-1)t/4-(59+14\rho)t^2/32&
            \eta(1+(1-\rho)t/2)/\rho
\end{array}                                                     \tag{2}
$$
Indeed at $p$ take the square roots with constant term one in
(1) and $2R^2=Y^2+D^2$. At $q$ use (1) first for $b^2$ and then
$a+\lambda tb=t(t+\lambda b^2)/b$, of order at least $5h$.

We want a quadratic vanishing to the orders in (2). Omitting
$U^2,V^2,R^2$ leaves 18 coefficients. The terms $1,t,t^2$ at $p$
and $1,b,t,tb$ at $q$ impose just 14 rational linear conditions
after separating the two coordinates in $\mathbf Q(\rho)$.
The following choices have small coefficients and odd sums.
$$
\begin{aligned}
 F_+={}&X(7X-9Y+3D-4U+8R)+Y(12Y-6D+24U+8V-24R)\\
       &+D(-4D-16U+16V+24R)-U(4V+24R)-8VR,\\
 F_-={}&X(-5X-2Y-8D+7U-6V+9R)+Y(-32Y+32U+2V+32R)\\
       &+D(-24D+18U-4V+16R)+U(16V-64R)+16VR .
\end{aligned}
$$
Substituting (2) and collecting those terms gives
$$
       F_\eta\equiv0\pmod{t^3}\ \text{at }p,\qquad
       F_\eta\equiv0\pmod{t^2}\ \text{at }q .
$$
Let $N$ be the same quadratic on the six **unscaled** signed roots.
Then $N/x^2=F_\eta/(4t^2)$ has order at least $2g$ at $p$ and
at least zero at $q$. Its only possible denominator primes are
$p,q$, so it is an integer divisible by $A^2$. It is odd because
all roots are odd and both coefficient sums are three.
Yet bounding the absolute values of the six roots divided by $x$
by $(1,3/2,1,5/4,1,5/4)$ gives
$$
      |N|/x^2\le
      \begin{cases}299&(\eta=1),\\895/2&(\eta=-1)\end{cases}
      \quad < 23^2\le A^2 .
$$
This is the contradiction.
