# A complex Padé estimate when the side and diagonal agree

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
Use the [notation and assumptions](README.md#1-the-three-patterns)
for a partial side and a partial diagonal. Suppose lines 1 and 3
agree, so the order rows are
$$
                (k-g,k,k),\quad (\ell,-\ell,\ell-h).
$$

**Theorem.** For every integer $d\ge2$ and $a=1,2$ put
$$
 \begin{aligned}
 L(n)&=\min\{n-2d-2a+3/2,\ 4d+2a+1/2-n\},\\
 K(m)&=\max\{2d+a-1,\ m-d-a-1/2\}.
 \end{aligned}
$$
Then
$$
              A^{L(n)} B^{-K(m)} < 2000000(d+1)^5\,9400^d .   \tag{1}
$$
In particular $A\ge20000 B^2$ is impossible for every integer
$n\ge151$ with $m\le n$, including nonintegral $m$.
This estimate alone does not settle comparable $A,B$.

## 1. The auxiliary element

Use the [Padé polynomials](../paired-pade/polynomials.md) $P,q$
of parameters $(d,a)$. The formula and missing block there hold
for $a=2$ in every degree by exactly the same product expansion.
The extra denominator and size estimates needed for $a=2$ are
proved in §3 below. Put
$$
          t=w_3/w_1,\qquad w=w_2,\qquad H=w_1+i/w_3 .
$$
In $\mathbf Q(\sqrt2,i)$ let $\tau$ negate both square roots.
Then $\tau H=i tH$, and the corner relation gives
$$
        (1-t^{-2})(tH)^2=w^2+w^{-2}-6+2i(t-t^{-1}).              \tag{2}
$$
At a pole of $t$ let $v(t)=-b$, $v(w)=-j$. The possible
$(b,j)$ are $(g,k),(h,\ell)$, with $j>b>0$. At the pole over
$p$ the reduction of $tH/w$ is that of $w_3/w$, so it has
the same value $\epsilon\in\{1,-1\}$ at all places above this
pole, by (2). At the pole over $q$ the reduction is that of
$i/(w_1 w)$. Since $q\equiv1\bmod8$, it is $\epsilon$ at
one of the two places and $-\epsilon$ at the other. At each
of the places with the chosen sign,
$$
 v\left(H-\epsilon\,\frac wt(1-t^{-2})^{-1/2}\right)\ge j .     \tag{3}
$$
Indeed the square of $(tH/w)\sqrt{1-t^{-2}}$ differs from one
to order at least $2j-b$ and the primes are odd.

For a common denominator $D$ from §3 define
$$
 \begin{aligned}
 P_*&=t^{2d}P(-t^{-2})=t^{-2d}P(-t^2),\\
 F&=D\left(P_* H-\epsilon\left(
       \frac wt\, t^{2d} q(-t^{-2})+\frac i w\,t^{-2d} q(-t^2)
                                  \right)\right).
 \end{aligned}                                                   \tag{4}
$$
Then $\tau F=i t F$ and $F$ is integral away from $p,q$.

In fact $F\ne0$. In the polynomials $P,q$, all coefficients
of $P$ are integral at 2, and the last coefficient of $q$,
at $k=2d+a-1$, has **strictly** lowest 2-adic order $-2d-a+1$.
For the latter assertion, the formula for the coefficient gives
the lower bound
$$
                d-k+v_2(d!)-v_2(k!)
$$
since $(2d+a-k)_d/d!$ is integral. It is attained at the
last coefficient, and it strictly decreases with $k$.
As $t,w,w_1$ are units at 2, the two terms of the real part
of $F/D$ have different 2-adic orders. Separating the real
and imaginary parts here uses the factor $i$ in (4).

## 2. The norm

If $A\le B$, inequality (1) follows at once, since
$L(n)\le d+1\le 2d+a-1\le K(m)$. Now assume $A>B$.
In this pattern [the ratio bound (3)](README.md#2-two-ratios-and-a-signed-norm)
gives
$$
 B^4<A^4<(100/41)B^{2m-1}.
$$
Since $B\ge17$, we have $m>2$.

At each place of (3) the errors from (3), from the missing block,
and from the last term of (4), in that order, have valuations
at least
$$
          j-2db,\qquad(4d+2a+1)b-j,\qquad j-(2d+2a-2)b.
$$
Indeed the series error starts at degree $3d+a$ in $-t^{-2}$,
and $q$ has degree $2d+a-1$. Thus $v(F\tau F)\ge2b L(j/b)$.
At the remaining pole over $q$, direct estimation in (4)
gives
$$
 v(F)\ge \min\{-j+(1-2d)b,\ j-(2d+2a-2)b\}=-j+(1-2d)b
$$
since $j/b=m>2$. Its contribution to $v(F\tau F)$
is at least $-2b(j/b+2d-1/2)$.

Taking the field norm, the order at $p$ is at least $4gL(n)$.
This also covers the case of an inert extension by $i$ there,
with residue degree two. The order at $q$ is at least
$2h(L(m)-m-2d+1/2)=-4hK(m)$. The absolute fourth root
of the norm is $\sqrt t\,|F|$. Therefore
$$
                       A^{L(n)} B^{-K(m)}\le \sqrt t\,|F| .      \tag{5}
$$

For the real estimate,
$t+t^{-1}<2(\sqrt6+\sqrt2)<\sqrt{60}$, $\sqrt t |H|<4$ and
$w/\sqrt t+\sqrt t/w<10$ by the bounds on the three $w_i$.
With $R_i$ of parameters $(d,1)$ write $S=\sum R_i60^i$.
Section 3 gives $|P_*|\le8(d+1)^2 S$ and
$|t^{\pm2d}q(-t^{\mp2})|\le16(d+1)^2S$. Thus
$$
            \sqrt t\,|F|<200(d+1)^2 D S.
$$
Use $D\le160(d+1)^2 64^d$ from §3 and
$S<60(d+1)(440/3)^d$ from
[the polynomial bound](../paired-pade/polynomials.md#5-a-uniform-bound)
by multiplying by $(60/36)^d$. This proves (1).

For the stated consequence take $(d,1)$ at $n=3d+1,3d+2$
and $(d,2)$ at $n=3d+3$. In every case $L(n)=d+1/2$
and $K(m)\le2L(n)$ for $m\le n$. If $A\ge20000B^2$, the
left side of (1) exceeds $20000^d$. This is impossible for
$d\ge50$ since $2^{50}>2000000\cdot51^5$ and
$(52/51)^5<2$.

## 3. The polynomial estimates

For $a=1$ take $D=2^{2d}\binom{4d+2}{2d+1}$ as in the
[denominator proof](../paired-pade/polynomials.md#4-clearing-denominators).
For $a=2$ one may take
$$
                  D=2^{2d+1}(d+1)(4d+5)\binom{4d+4}{2d+2}.
$$
The dyadic orders follow from §1 and the formula for $R_i$.
For odd primes it suffices to clear the $R_i$ because the
series has only dyadic denominators.

Here are the details of the extra factors for $a=2$. At any
odd prime power $m_0=2h_0+1$, abbreviate $h_0$ by $h$ within
this paragraph and the next two. Use the least residues
$v=i\bmod m_0$, $b=d\bmod m_0$, $b'=(b+h+2)\bmod m_0$.
Counting multiples of $m_0$ in the factors of
$$
             R_i=\binom di\frac{(2d+2)_i(d+5/2-i)_i}{(1/2)_{2i}}
$$
leaves a possible deficit
$$
         \left\lfloor(2v+h)/m_0\right\rfloor-[v>b]-[v>b'] .
$$
The binomial coefficient in $D$ contributes
$[(2d+2)\bmod m_0>h]$.

If $b\le h-2$ then $b'=b+h+2$. For $v\le b$ the floor is
at most one, and when positive $2b+2>h$. For $b<v\le b'$
only a floor of two needs attention, requiring $2b+2\ge h$.
Equality implies $m_0\mid4d+5$. Larger $v$ need no extra factor.

Otherwise $b'=b-h+1$. For $v\le b'$ the floor is at most
one, and positivity requires $2b-2h+1\ge h$. For $b'<v\le b$
a floor of two requires $2b-2h+1>h$. When the extra factor
is needed, $2b-2h+1$ is the least residue of $2d+2$ except
if $b=2h$, when $m_0\mid d+1$.
Equality in the first comparison implies $m_0\mid4d+5$.
Again $v>b$ needs no extra factor. Summing the counts proves
the formula for $D$.

For the size bounds write the parameter $a$ as a subscript.
For $0\le k\le2d$ the ratio of the coefficients at $s^k$
of $q_2$ and $q_1$ is
$$
              \frac{3d+1-k}{2d+1-k}
              \frac{d+k+3/2}{k+3/2}\le(d+1)^2 .
$$
The extra coefficient of $q_2$ at $2d+1$ has absolute value
at most the last coefficient of $q_1$, since their ratio in
absolute value is
$$
             \frac{1}{2(2d+1)}
              \frac{(2d+7/2)_d}{(2d+3/2)_d}<1 .
$$
Also the ratio of the two $R_i$ is at most $(d+1)^2$, from
the two rising factors. For $0<s<60$ this gives
$$
  P_2(s)\le(d+1)^2P_1(s),\qquad
  |q_2(-s)|\le ((d+1)^2+60)q_1(s)\le16(d+1)^2 P_1(s)
$$
using $q_1(s)\le2P_1(s)$ from
[the real estimate](../paired-pade/polynomials.md#3-two-real-estimates).
Its proof for $a=1$ works for every $s>0$ by positivity of the
integral for the tail starting at $2d$. Apply these bounds at
$t^{\pm2}$, where $t^{\mp2d}P_1(t^{\pm2})\le S$.
