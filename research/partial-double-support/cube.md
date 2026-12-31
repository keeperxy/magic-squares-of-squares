# A common gcd cannot take a third of both prime powers

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Use [one progression gcd with two primes](README.md) at either
of the two largest coefficient corners in a primitive grid of
nine distinct positive squares. Write
$$
             x=p^kq^\ell,\qquad G=\gcd(x,t)=p^gq^h,
              \qquad 0<g<k,\quad 0<h<\ell .
$$
Here $t$ can be a neighboring or the opposite corner root.

**Theorem.** In every such grid
$$
                       \boxed{\min(g/k,h/\ell)<1/3.}
$$
If both shares are at least a third, the [side quadrics](common-side.md)
or the [diagonal quartics](common-diagonal.md) force $x=G^3$.
We exclude this equality by retaining one more term of the local
calculation. The finite check consists of norms of elements of
$\mathbf Z[\sqrt2]$. It has no height parameter and uses no grid search.

## 1. A common value at two places

Assume $x=G^3$. The other two progressions through $x$ are primitive.
For each incident endpoint $v$, put
$$
       w_v=(\pm v+\sqrt2\,y_v)/x,\qquad 2y_v^2=x^2+v^2 .
$$
These are positive of norm $-1$. As in the
[common-variable argument](../double-series/README.md#1-the-common-variable-and-height-recurrence),
the two primitive lines have different order signs up to reversal.
At the two places where $w_t$ has poles choose the primitive line
$i$ and its sign so that $w_i$ has poles at both as well. Indeed
there are only two sign patterns up to reversal. With $r=p,q$ and
$s=\operatorname{ord}_r G$, the two orders at this place are
$-2s,-3s$ respectively. The other places over these primes have
opposite orders, and there are no further finite orders.

Thus $w_t^3/w_i^2$ is a positive unit of norm $-1$. Put
$\lambda=1+\sqrt2$. We have
$$
                w_t^3/w_i^2=\lambda^m,\qquad |m|\in\{1,3,5\}.
$$
Indeed $w_v^{\pm1}<\sqrt2+\sqrt3$ for all three lines and
$(\sqrt2+\sqrt3)^5<\lambda^7$.

Write $Y=\lambda^{2m}$. Since the signed endpoint is
$x(w_v-w_v^{-1})/2$, at each selected place
$$
             \frac{4t^6}{x^2 i^4}
               =Y\frac{(1-w_t^{-2})^6}{(1-w_i^{-2})^4}
               \equiv Y\pmod {r^{2s}} .                        \tag{1}
$$
Here $i$ denotes the actual root at the selected endpoint. In
particular, if a rational integer polynomial $P$ satisfies
$P(Y)\equiv0$ to these orders, then
$$
               G^2\mid N_{\mathbf Q(\sqrt2)/\mathbf Q}(P(Y)).  \tag{2}
$$
The conjugate value is integral. The places need not be selected
using the same residue of $\sqrt2$ at the two primes.

## 2. Shared side

In the [side notation](common-side.md#1-two-local-choices-of-signs)
put $X=x^2/e^2$, $T=t^2/e^2$. Here $i$ is $D$ or $E$,
so $i^4/e^4\equiv4\bmod r^{2s}$ and (1) gives
$$
                        T^3/X\equiv Y\pmod {r^{2s}} .
$$
The case $G^4<2x$ is impossible since $G>2$. For each remaining
row of the [table](common-side.md#2-five-small-expressions)
set $n=N/x^2$. It is a nonzero integer since $G^6=x^2$.
At both places $\operatorname{ord}_r(T,X)=(2s,6s)$.
The four values of $(L-R)/T^3$ in table order reduce modulo
$r^{2s}$ to
$$
                    1/64,\quad -1/64,\quad -1/32,\quad -1/32.
$$
In the first two rows $(b-1)/T\equiv-1/4$ and in the third
$(c-1)/T\equiv1/4$. In the last row
$(bc-1)/T^2\equiv-1/8$. Substitution in $L^2-R^2$ and division
by $L+R$ gives the four values. Hence $n=(L-R)/X$ is congruent
to the indicated constant times $Y$ at both places.

In the first two rows $8\mid n$ and $|n|<32$. In the last two
$2\mid n$ and $|n|<8$. Absorbing the sign in $j$, (2) must
therefore hold for one of the following polynomials:
$$
        P(Y)=64j-Y\quad\text{or}\quad 512j-Y,
             \qquad j=\pm1,\pm2,\pm3 .                         \tag{3}
$$

## 3. Shared diagonal

Use $X=x^2/z^2$ and $T=t^2/z^2$ of the
[diagonal calculation](common-diagonal.md#1-the-local-signs).
Now $i$ is $z$ or $c$, with $c^2/z^2=X+T-1$. Thus
$$
                      T^3/X\equiv Y/4\pmod {r^{2s}} .
$$
Use $n=N/x^4$ for the [three quartics](common-diagonal.md#2-the-quartics).
In counting powers of $T,X$ give them weights $1,3$ respectively.
All terms of weight less than six vanish in $N/z^4$. In order
$(+,+),(-,+),(+,-)$ the terms of weight six are
$$
             -15XT^3-\tfrac38 T^6,\qquad
             -18XT^3-\tfrac3{16}T^6,\qquad XT^3/8 .             \tag{4}
$$
In the first two cases the mixed coefficients follow from the
displayed expansions there. For the pure $T^6$ coefficients set
$X=0$. The radical parts of the first two expressions become
$$
 \begin{aligned}
  &64(1-T)\sqrt{1+T}+64\sqrt{(1-T)(1-2T)}
                    -50\sqrt{(1-T^2)(1-2T)},\\
  &32\sqrt{(1-T)(1-2T)}+32(1-T)\sqrt{1+T}
                    -25\sqrt{(1-T^2)(1-2T)} .
 \end{aligned}
$$
The second is half the first. The coefficients of $T^6$ in
the three radicals including their polynomial multipliers
$(1-T),1,1$ are $-49/1024,-757/1024,-1$, respectively.
For the last case in (4), the rationalized expression for
$U-V-4S$ has initial term $T^3/4$ and the prefactor is $X/2$.

The series have integral coefficients at $r$, so $x^4=G^{12}$
divides $N$. After division by $X^2$ all higher weights vanish
modulo $r^{2s}$. In particular $n$ is an integer satisfying (2)
for the polynomial in the corresponding row.

| Signs | $P(Y)$ | Range of $n$ |
| --- | --- | --- |
| $(+,+)$ | $128n+480Y+3Y^2$ | $-1616<n<3253$, $n\equiv7\bmod8$ |
| $(-,+)$ | $256n+1152Y+3Y^2$ | $\lvert n\rvert<794$, $n\equiv0\bmod8$ |
| $(+,-)$ | $32n-Y$ | $\lvert n\rvert<5$ |

The upper bounds are those for the quartics. The congruences
follow by reducing their integer formulas modulo eight, using
oddness. In the first row, the possibly negative terms $-78z^4$
and $-2t^4$ together exceed $-314x^4$. The coefficient of $ab$
has absolute value at most $640x^2$ since $|z^2-t^2|<x^2$.
Thus its contribution has magnitude below $960x^4$. The last
two terms together have magnitude below $342x^4$ since
$|zc|\le(x^2+t^2)/2<x^2$ and $|af|,|bf|<3x^2/2$.
This gives the stated lower bound. These tests allow $n=0$
whenever the congruence permits it.

## 4. Integer certificate

The trace $t_0=Y+Y^{-1}$ is $6,198$ or $6726$, since
$\lambda^2+\lambda^{-2}=6$ and $|m|=1,3,5$. For
$P(Y)=a+bY+cY^2$ the absolute norm is
$$
            |u^2+t_0uv+v^2|,\qquad u=a-c,\quad v=b+ct_0 .
$$
There are $3(12+608+199+9)=2484$ norm evaluations from (3) and
the table. Run the [certificate](cube.py) with Python 3.9 or later.

~~~sh
python3 -B research/partial-double-support/cube.py
~~~

Each integer is positive. None is divisible by $p^2q^2$ for
distinct primes $p,q$ in the eligible classes, $\pm1\bmod8$
on the side and $1\bmod8$ on the diagonal. The smaller prime
cannot exceed the fourth root of the integer, and the larger
cannot exceed the square root after division by the smaller
prime's square. Trial division in these two ranges is sufficient.
This contradicts (2) in every case and proves the theorem.
