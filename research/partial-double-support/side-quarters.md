# One quarter of both prime exponents on a shared side

**2026-12-31. Proposed proof using the computer-assisted third bound,
AI-generated and unrefereed.**

Use the [common side notation](common-side.md). Thus
$x=p^kq^\ell$ is one of the two largest coefficient corners
in a primitive grid of nine distinct positive squares and
$G=(x,t)=p^gq^h$ is a side gcd, with $0<g<k$, $0<h<\ell$.
The other two incident gcds are one.

**Theorem.** For arbitrary such exponents,
$$
              p^{\min(g,4g-k)}q^{\min(h,4h-\ell)}<\sqrt{30}.
                                                               \tag{1}
$$
In particular, if both shares are at least $1/4$, then $x=G^4$.
The [one-third theorem](cube.md) supplies a prime where the
leading term in a quadratic expression cannot cancel.

## 1. The six quadrics

Recall the coefficient array, the signs and the normalized roots:
$$
 \begin{pmatrix}
 x&y_t&t\\ B&e&C\\ E&F&D
 \end{pmatrix},
 \qquad (b,c,a,f,d)=(B,C,E,F,D)/e,\quad
 X=x^2/e^2,\quad T=t^2/e^2 .
$$
At $r=p,q$ write $n=\operatorname{ord}_r x$,
$s=\operatorname{ord}_r G$. Then $n>s$,
$\operatorname{ord}_r X=2n$ and $\operatorname{ord}_r T=2s$.
As in [the sign calculation](common-side.md#1-two-local-choices-of-signs),
choose signs so that $b,c,a/d,f/d$ all reduce to one at $p$.
At $q$ we have $a/d\equiv-b$. In the table the signs are
$(b,c,f/d)$ at $q$, with $*$ arbitrary.

Take $\rho^2=2$ locally with $\rho\equiv d\bmod r$. Each
row gives an integer $N$ by specifying $N/e^2$. With $u$
as in that row we have at both primes
$$
                 \frac{N}{e^2 u}\equiv c_4 T^4
                      \pmod{(T^5,XT,X^2)}                     \tag{2}
$$
in the local power series ring. In the two rows with
$u=\pm\rho$, use $+\rho$ at $p$ and $-\rho$ at $q$.

| Signs | $N/e^2$ | $u$ | $c_4$ |
|---|---|---|---|
| $+,+,*$ | $(b+c-2)^2$ | $1$ | $1/256$ |
| $+,-,+$ | $15d-24f+8bf+ca$ | $\rho$ | $-27/2048$ |
| $+,-,-$ | $3a+4f+6ba-12bf-cd$ | $\pm\rho$ | $33/4096$ |
| $-,+,*$ | $-3d+2a+2cd-ca$ | $\rho$ | $-1/512$ |
| $-,-,+$ | $-(d+a-2f)^2$ | $1$ | $-1/2048$ |
| $-,-,-$ | $16f-9bd-3ba-7cd+3ca$ | $\pm\rho$ | $27/2048$ |

To verify (2), take $R(v)=\sqrt{1+v}$ with constant one.
At $p$ the five factors $b,c,d/\rho,a/\rho,f/\rho$ are
$$
 R((X-T)/2),\quad R((T-X)/2),\quad R(-X/2),\quad
 R(-T/2),\quad R(-(X+T)/4).
$$
This follows directly from the progression equations.
At $q$ each product in a row changes by the same sign, precisely
the one already included in $u$. For the coefficient of $X$,
set $T=0$ and use $R(v)\equiv1+v/2\bmod v^2$. It vanishes in
all six rows. For the other coefficients set $X=0$ and use
$$
       R(v)\equiv1+v/2-v^2/8+v^3/16-5v^4/128\pmod{v^5}.
$$
These substitutions give the last column. All coefficients
are integral at odd primes.

## 2. Nonvanishing and the bound

By (2) at each prime,
$$
          \operatorname{ord}_r N\ge\min(8s,2n+2s)
                                   =2n+2\min(s,4s-n).
$$
By [the one-third theorem](cube.md) some prime has $n>3s$.
There all three generators of the ideal in (2) have order
strictly above $8s$. Every $c_4$ is a unit there, since the
primes dividing $x$ are $\pm1\bmod8$ and the only odd primes
in the numerators are 3 and 11. Thus $N\ne0$.

Every row gives an even integer $N$, since the roots are odd.
The bounds $D,e<x$, $|E|<\sqrt2 x$ and
$|B|,|C|,|F|<\sqrt{3/2}\,x$ give, in table order,
$$
        |N|/x^2< 20,\ 59,\ 39,\ 11,\ 24,\ 50
$$
respectively by the triangle inequality. In particular the
second bound uses $15+24\sqrt{3/2}+12+\sqrt3<59$.
Using both odd prime powers and the factor two in $|N|<60x^2$
gives (1). If $k\le4g$ and $\ell\le4h$ with one strict,
the left side of (1) is at least seven, a contradiction.
