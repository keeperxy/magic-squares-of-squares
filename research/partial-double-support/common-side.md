# A cubic bound on a side shared at both primes

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

Suppose the [one gcd carrying both primes](README.md) is on a
side. Write $x=p^kq^\ell$ for one of the two largest coefficient
corners and $G=p^gq^h$ for the side gcd, where $0<g<k$ and
$0<h<\ell$ by the [full-power exclusion](../full-double-support/).
Then
$$
                             \boxed{G^3<2x.}
$$
Consequently if $3g\ge k$ and $3h\ge\ell$ then $G^3=x$.
In particular $x=p^2q^3$, $G=pq$ is impossible. The proof uses
both remaining midpoints and allows arbitrary positive exponents.

## 1. Two local choices of signs

Write the nine roots in coefficient order as
$$
 \begin{pmatrix}
 x&y_t&t\\
 B&e&C\\
 E&F&D
 \end{pmatrix},
 \qquad (x,t)=G,\qquad (x,E)=(x,D)=1 .
$$
Here $0<D<x$, $t<\sqrt2 x$ and $0<e<x$. We allow independent
signs on $B,C,E,F$, keeping $D,e$ positive. Normalize these six
unit roots by putting
$$
 b=B/e,\quad c=C/e,\quad d=D/e,\quad a=E/e,\quad f=F/e,\qquad
 X=x^2/e^2,\qquad T=t^2/e^2 .
$$
The progression equations give
$$
 \begin{aligned}
 b^2&=1+(X-T)/2,   & c^2&=1+(T-X)/2,\\
 d^2&=2-X,         & a^2&=2-T,       & f^2&=2-(X+T)/2 .
 \end{aligned}                                                    \tag{1}
$$
At $r=p,q$ all six roots are units, $d^2\equiv2$ and
$\operatorname{ord}_r X>\operatorname{ord}_r T=2s$, where
$s=\operatorname{ord}_r G$. Choose the signs so that at $p$
$$
                   b\equiv c\equiv1,\qquad a\equiv f\equiv d .
$$
At $q$ we necessarily have $a/d\equiv-b$. In fact $E/B$ and
$D/e$ are the two ratios defining the orders of the primitive
lines. They agree at $p$, so must be opposite at $q$ by the
[primitive trace argument](../double-series/README.md#1-the-common-variable-and-height-recurrence).
Both $c$ and $f/d$ can have either sign at $q$.

## 2. Five small expressions

If $b\equiv c\equiv1$ at $q$, this holds at both primes.
Then $b-1,c-1$ have order $2s$ at each by (1), so
$$
               2(b+c-2)=-(b-1)^2-(c-1)^2
$$
gives $G^4\mid B+C-2e$. This difference is nonzero by
distinctness and the same identity over the reals. It is even,
and $|B+C|\le2e$ by $B^2+C^2=2e^2$. Thus $G^4<2x$.

For every other case use the following table. The signs in the
first column are those of $(b,c,f/d)$ at $q$, with $*$ arbitrary.
In each row let $N=e^2(L-R)$, a rational integer.

| Signs | $L$ | $R$ | $L^2-R^2$ |
|---|---|---|---|
| $+,-,+$ | $8df$ | $4b+12-T-7X$ | $-4(b-1)^2((b-1)(b+7)+8X)$ |
| $+,-,-$ | $8af$ | $4b+12-5T-3X$ | $4(b-1)^2((b-1)(7b+1)-8X)$ |
| $-,+,*$ | $da$ | $2c-T$ | $-2T(c-1)^2$ |
| $-,-,*$ | $2da$ | $bc+3-T-X$ | $(bc-1)(3(bc-1)+2(T+X))$ |

The identities follow by squaring and using (1). At both
primes $L+R$ reduces to $32,32,4,8$ respectively. Each last
column has order exactly $6s$. In the first two rows $b-1$
has order $2s$ and $b+7,7b+1$ are units. In the third row
$c-1$ has order $2s$. In the last row $bc\equiv1$ and
$(bc)^2-1=-(X-T)^2/4$ gives order $4s$ for $bc-1$.
Thus $N\ne0$ and $G^6\mid N$ in every row.

## 3. Size and parity

All roots are odd. The first two integers $N$ are divisible
by eight since $-4Be-12e^2$ and both $t^2+7x^2,5t^2+3x^2$
are divisible by eight. The last two are even.

We have $|E|<\sqrt2 x$, $|B|,|C|,|F|<\sqrt{3/2}\,x$ and
$|BC|\le e^2$. In the first two rows the three terms
$e^2L$, $4Be$ and $e^2(R-4b)$ have absolute values below
$14x^2,5x^2,13x^2$ respectively. For the last of these bounds
use $0<12e^2<12x^2$ and $0<t^2+7x^2,5t^2+3x^2<13x^2$.
Thus $|N|<32x^2$. In the last two rows the same bounds on the
roots give $|N|<8x^2$. In the fourth row use
$|x^2+t^2-3e^2|<3x^2$, giving $2\sqrt2+1+3<8$.
As $G$ is odd, division by eight or two
now gives $G^6<4x^2$ as asserted.
