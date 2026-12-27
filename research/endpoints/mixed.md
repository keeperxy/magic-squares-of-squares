# The mixed relation of type 1122

This part of the [endpoint proof](README.md) needs only four rational
unit-circle squares with imaginary parts $a,b,c=a+b,d=a-b$, all nonzero
and distinct in absolute value. Write them as $U_a,U_b,U_c,U_d$.

**Lemma.** No multiplicative relation with absolute coefficients
$1,2,1,2$ in this order is possible, for any signs.

The proof below works directly with the Gaussian phases. The positive
sign uses two twists of one elliptic curve over $\mathbb Q$. For the
negative sign we use [Long's Eisenstein factorization][cover] and give
a direct map to the twist and a short [descent](descent.md). In particular
we do not need to determine the rational points of either hyperelliptic
curve in [Long's reduction][reduction].

## Elimination on the circle

Negate the coefficients together if necessary. Write the relation as
$U_a U_c^\sigma U_b^{2r} U_d^{2s}=1$, with $r,s,\sigma=\pm1$. Put

$$
 U=U_a,\qquad W=rU_b^r,\qquad t=rs U_b^r U_d^s,\qquad [z]=z-z^{-1}.
$$

The three phases are still squares on the rational circle, since $-1=i^2$.
The imaginary parts of $W,t/W$ are $b,d$. Thus $t$ is nonreal, since
otherwise $|b|=|d|$. Its real part is nonzero as well, since $\pm i$
are not squares in $\mathbb Q(i)$. Since $U_c^\sigma=t^{-2}/U$ we have
$$
 [U]=[W]+[t/W],\qquad \sigma[t^{-2}/U]=2[W]+[t/W].
$$
Adding $t^{-2}$ times the first equation to $\sigma$ times the second
eliminates $U^{-1}$. The result is
$$
 U=A W+B/W,\qquad A=\frac{q(t)}{t(t^4-1)},\quad B=\frac{p(t)}{t^4-1},
$$

| $\sigma$ | $q(t)$ | $p(t)$ |
|---|---|---|
| $+1$ | $1-t+t^2-2t^3$ | $1-t+2t^2-t^3$ |
| $-1$ | $1-t-t^2+2t^3$ | $1-t-2t^2+t^3$ |

## Positive sign

Here $A+B=-1/t$. Neither numerator vanishes since both cubics are
irreducible over $\mathbb Q$ by the rational root test. Subtract
$|A+B|^2=1$ from $|AW+B/W|^2=1$ and multiply by $W^2$ to obtain
$$
 (W^2-1)(A\bar B W^2-\bar A B)=0 .
$$
We have $b\ne0$, so $W^2=\bar A B/(A\bar B)$. In particular
$$
 UW=-t B/\bar B,\qquad U/W=-t A/\bar A.                 \tag{1}
$$

**Square class.** We claim $p(t)$ is a square or five times a square
in $\mathbb Q(i)$. Write $p^*(T)=T^3p(1/T)$ and likewise for $q$.
At a Gaussian prime with $v(t)>0$, $p(t)$ is a unit. If $v(t)<0$
then $v(p(t))=3v(t)$ is even. For $v(t)=0$ use
$$
 \operatorname{Res}(p,p^*)=-5,\qquad
 \operatorname{Res}(p,q)=5,\qquad \operatorname{Res}(p,q^*)=-5 .
$$
These are determinants of the cubic Sylvester matrices. If $v(t)=0$
and $v(p(t))>0$ away from 5, the other three evaluations are units.
Since $W^2=t^2 p(t)q^*(t)/(p^*(t)q(t))$, the valuation of $p(t)$ is
even. At the two primes over 5, (1) gives $B/\bar B$ a square, and
$B/\bar B=-t^4 p(t)/\overline{p(t)}$. Thus the two valuations of $p(t)$
have the same parity.

Unique factorization now gives $p(t)=\epsilon e w^2$ with $e=1$ or 5
and $\epsilon$ a Gaussian unit. The square $t$ on the rational circle
reduces to 1 modulo $2\mathbb Z_{(2)}[i]$, as does $p(t)$.
Hence $w$ is a unit at 2. Such a unit has square 1 modulo 2 by
reducing its two coordinates. This forces $\epsilon=\pm1$, both squares.

**Two twists.** Put $z=1/t$ and $P(Z)=Z^3-Z^2+2Z-1$. Since
$p(t)=t^3P(z)$ and $t$ is a square, we have a point $(z,v)$ over
$\mathbb Q(i)$ on $v^2=eP(z)$, where $z\bar z=1$ and $z\notin\mathbb R$.
Use the [two cubic descents](descent.md#absolute-discriminant-23).

* If $e=5$, then $(5z,5v)$ lies on $E_5$. Its sum with its conjugate
  is rational and therefore the identity. Opposite points have equal
  abscissas, contradicting $z\notin\mathbb R$.
* If $e=1$, call the point $L$. The point $\bar L-L$ is nonzero and
  conjugation negates it. Its coordinates are $(h,ik)$ for rational
  $h,k$, so $(-h,k)$ belongs to $E_{-1}$. Thus $\bar L=L+(0,\pm i)$.
  The abscissa in this addition gives
  $$
     1/z=(v\mp i)^2/z^2+1-z .
  $$
  Substituting $v^2=P(z)$ yields $\pm 2iv=z-2$, hence
  $z(4z^2-3z+4)=0$. The quadratic has discriminant $-55$ and no
  root in $\mathbb Q(i)$.

## Negative sign

Write $t=x+iy$. The equation $|AW+B/W|=1$ gives
$$
 \begin{aligned}
  (2\operatorname{Im}(A\bar B W^2))^2
   &=4|A|^2-(1+|A|^2-|B|^2)^2\\
   &=\frac{4x^4+12x^3-15x^2-12x+12}{4x^2y^2}.
 \end{aligned}
$$
For the second equality, $|A|^2-|B|^2=-1/(2x)$ and
$16x^2y^2|A|^2=2(t^3+t^{-3})-3(t^2+t^{-2})-2(t+t^{-1})+7$.
Thus the numerator on the right is a rational square.

Take a rational circle square root $(m+in)/l$ of $t$ in lowest terms.
Since $t$ is nonreal, $mn\ne0$. The identity $m^2+n^2=l^2$ gives
$\gcd(m,n)=1$, opposite parity and $3\mid mn$.
Substitute $x=(m^2-n^2)/(m^2+n^2)$
and clear the fourth power of the denominator. The integer
$$
 H^2+3J^2,\qquad H=m^4-14m^2n^2+n^4,\qquad
 J=2mn(m^2-3n^2)
$$
is a square. Let $s_0^2=-3$. The two factors $H\pm s_0J$ are coprime
in the Euclidean ring $\mathbb Z[(1+s_0)/2]$. They are units at 2 and
3. Any other common prime would divide $H,J$ with $m,n$ units,
so $m^2=3n^2$ and $H=-32n^4$ in its residue field, impossible.
The units modulo squares are represented by $\pm1$, and the reduction
$H+s_0J\equiv1\bmod s_0$ fixes the positive class. With $u=m/n$ we get
$$
 V^2=u^4-14u^2+1+2s_0u(u^2-3),\qquad V\in\mathbb Q(s_0).
$$

For **each** sign of $V$ put
$$
 X=2u^2+2s_0u-5-2V,\qquad Y=(12-2X)u-s_0(X-1).
$$
Expansion gives $Y^2=X^3+X^2-33X-129$. By the
[descent for this cubic](descent.md#absolute-discriminant-888),
the sum of this point and its conjugate is the identity. Hence $X$ is
rational for both signs. The two abscissas add to $4u^2+4s_0u-10$,
which is nonrational since $u\ne0$. This finishes the lemma.

[reduction]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-characters.md#L110-L133
[cover]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/genus-three-covers.md#L15-L70
