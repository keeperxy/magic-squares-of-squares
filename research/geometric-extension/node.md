# A pole at the multiplicative fiber

This proves the nodal case of the [function-field theorem](family.md).
Suppose $q$ has a pole and $\rho\to\pm1$. Replace $\rho$ by
$-\rho$ if needed, which only changes the sign of $R$, so
$\rho\to1$. Set
$$
 t=1/q,\quad \delta=\rho^2-1,\quad w=v(t)>0,\quad n=v(\delta)>0,
 \quad T'=(-\rho,0).
$$
In the shifted abscissa $z=x-1$ the cubic and the two $S$
coordinates are
$$
 y^2=z(z^2+2z-\delta),\qquad z_\pm=\delta(1\pm1/t).
$$
On the smooth locus at $\delta=0$ the parameter
$$
 u=(y/z-\sqrt2)/(y/z+\sqrt2),\qquad u+u^{-1}=2+8/z
$$
is multiplicative. The origin maps to one and $T'$ to $-1$.
The point $R$ maps to $\ell=-(1+\sqrt2)^2$. See the
[nodal reduction calculation](../slope-obstruction/paired.md#3-a-fixed-unit-at-the-diagonal-primes).

The pair $P_\pm$ is formal of depth $w/2$ with leading logarithms
in ratio $\pm\mathrm i$, so $P_\pm,R$ are independent.
If the rank is at most three, any smooth point in the rational
span of the five, allowing torsion, has nodal parameter a root
of unity times a rational power of $1+\sqrt2$. Every formal
point in that span belongs rationally to the $P$ pair. In
particular a nonzero one has depth exactly $w/2$ and its
leading logarithm divided by a chosen $\sqrt t$ lies in
$\mathbf Q(\mathrm i)$.

If $n<w$, the $S_\pm$ are formal of smaller depth $(w-n)/2$.
We exclude the two remaining cases below.

## 1. Two smooth specializations, $n=w$

Put $b=\delta/t$, with limit $b_0\ne0$. The nodal parameters
$U,V$ of $S_+,S_-$ satisfy
$$
 U+U^{-1}=2+8/b_0,\qquad V+V^{-1}=2-8/b_0.
$$
We first classify the possibilities for trace sum four.
Write $\beta=1+\sqrt2$.

**Unit calculation.** If $U,V$ are roots of unity times
rational powers of $\beta$, we can invert and exchange them.
Apart from $U=V=1$, the possibilities with trace sum four are
$$
 \{\beta^2,-1\},\qquad
 \{\beta\exp(\mathrm i\pi/4),\beta\exp(-\mathrm i\pi/4)\}.       \tag{1}
$$
To see that the exponents must be integers, take a common
denominator $d$ and a cyclotomic field $K$ containing $\sqrt2$,
the phases and all $d$-th roots of unity. No positive real
$k$-th root of $\beta$ for $k>1$ lies in $K$. Every conjugate
of a real element of a cyclotomic field is real, excluding
even $k$ by the negative conjugate of $\beta$. For odd $k$
the unique real root over the chosen embedding would be fixed
over $\mathbf Q(\sqrt2)$ and hence a unit in
$\mathbf Z[\sqrt2]$ strictly between $1$ and $\beta$.
There is no such unit. Its even integer trace would lie in
$(2,2\sqrt2)$ for norm one or $(0,2)$ for norm minus one.
The Galois group of $K(\beta^{1/d})/K$ acts by a subgroup of
the $d$-th roots of unity and must have order $d$, since a
smaller order $j$ would put $\beta^{j/d}$ in $K$.
Independence of the powers modulo integer exponents forces
at least one pair in the trace sum to have integral exponent.
A remaining nonintegral pair would have to sum to zero,
which itself requires exponent zero.

Write $U=\beta^j e^{\mathrm i\theta}$ and
$V=\beta^k e^{\mathrm i\phi}$ with $j\ge k\ge0$ integers.
For $A_j=\beta^j+\beta^{-j}$ and $B_j=\beta^j-\beta^{-j}$
the equations are
$$
 A_j\cos\theta+A_k\cos\phi=4,\qquad
 B_j\sin\theta+B_k\sin\phi=0.
$$
If $j=k>0$ the phases are conjugates and $2\cos\theta=4/A_j$.
For $j\ge2$ all conjugates of $4/A_j$ have absolute value
less than one, impossible for a nonzero algebraic integer.
For $j=1$ this gives the second pair in (1). The case $j=k=0$
gives two ones. For $j>k$, $j\ge3$, the trace sum has absolute
value at least $B_j-A_{j-1}\ge8$. The pair $(j,k)=(2,1)$
would give $7\cos^2\theta+12\cos\theta-18=0$ with one
conjugate outside $[-1,1]$. For $k=0$, $j=1,2$ one needs
$\theta=0$. When $j=1$ one gets $\cos\phi=2-\sqrt2$ with
a conjugate greater than one. When $j=2$ one gets $V=-1$.
This proves (1).

**First pair.** Exchanging the signs of $q$ if needed, take
$b_0=-2$, $U=-1$, $V=\beta^2$. The point $S_++T'$ is formal
and has depth at least $w/2$ if nonzero. Hence
$v(x(S_+)+\rho)\ge w$ by translation, so $v(b+2)\ge w$.
Now $S_--R-T'$ is formal of depth at least $w$ since the
coordinates of $S_-,R,T'$ agree with their specializations
modulo elements of order at least $w$. For $S_-$ use that its
limiting ordinate is nonzero. Thus $S_-=R+T'$ exactly and
$$
 x(S_-)=\rho^2-b=\rho+2,\qquad q=(\rho-2)/(\rho-1).
$$
Then $x(S_+)+\rho=2\delta$, so
$x(S_++T')=-\rho+\rho/(\rho-1)=-\rho q$.
Its leading logarithm agrees up to sign with that of $P_-$.
A formal point in the span cannot have greater depth than
$w/2$ unless it is zero. Thus $S_++T'=\pm P_-$, incompatible
with the abscissas since $\rho$ varies.

**Second pair.** Now $b_0=\pm4\sqrt2\,\mathrm i$.
Both $W_\tau=4S_\tau-2R-T'$ are formal using (1).
If $v(b-b_0)\ge w$ they have depth at least $w$ and hence
are zero. Otherwise both have depth $v(b-b_0)$ and the ratio
of their leading logarithms has square
$(2-b_0)/(2+b_0)$. Indeed modulo terms of order at least $w$
the fiber is nodal, $R,T'$ are constant, and
$$
 \frac{d\log u(S_\tau)}{db}=
 \frac{\pm\sqrt2}{b\sqrt{2+\tau b}}
$$
at $t=0$. The nodal logarithm differs from the formal logarithm
at infinity by a common nonzero scalar. This squared ratio
does not belong to $\mathbf Q(\mathrm i)$, whereas the ratio
must belong to that field. Thus $W_+=W_-=O$ in every case.

This last identity is impossible for a varying $\rho$.
Both $z=z_+$ and $z_-=2\delta-z$ would have to solve the
same degree-sixteen polynomial. With
$$
 D(z)=\frac{(z^2+\delta)^2}{4z(z^2+2z-\delta)}
$$
the equation is $D(D(z))=z(2R+T')$, by duplication.
Clear denominators. The resulting polynomial is monic in $z$.
Specialize $\rho=2$, where $\delta=3$ and $z(2R+T')=0$
by (1) of the main note and translation by $T'$.
The polynomial becomes the square of
$$
 F(z)=(z^2+3)^4+3\big(4z(z^2+2z-3)\big)^2 .
$$
Modulo five the monic Euclidean remainders of $F(z),F(6-z)$
after the two inputs are
$$
 z^7-z^6+2z^3-z^2-z,\quad
 z^6+2z^5+z^4-2z^3+2z^2+z+1,\quad z^3+z^2-z+2,\quad 1 .
$$
The resultant is therefore not identically zero.

## 2. Two singular specializations, $n>w$

Write $d=n-w>0$. Choose signs so that the ordinates of $S_\pm$
are $\pm\sqrt2 z_\pm \sqrt{1+z_\pm/2-\delta/(2z_\pm)}$,
taking the square roots with constant one.
Then $L=S_++S_-$ tends to $T'$ and $U=L-T'$ is formal.
With $b=\delta/t$ the chord slope $f$ satisfies
$$
 f=(3t+b)/(2\sqrt2)+O((t,b)^2),\qquad
 x(L)+\rho=(3t-b)^2/8+O((t,b)^3).                         \tag{2}
$$
Here the errors belong to the indicated powers of the ideal
generated by $t,b$. Indeed the abscissa difference is $2b$,
which cancels from the numerator, and
$x(L)=f^2-1-2\delta$.

If $U=O$, translation by $T'$ gives
$(x(S_+)+\rho)(x(S_-)+\rho)=2\rho(\rho+1)$ and hence
$q^2=\rho(\rho+2)/(\rho^2-1)$. Then $\delta\sim3t^2$,
$z_+\sim3t$ and $D(z_+)\sim2t^2$. Translation by $T$ sends
$z$ to $-\delta/z$, so $2S_++T$ specializes to $z=-3/2$.
The trace $2+8/z=-10/3$ is not an algebraic integer, whereas
every nodal parameter in our group is an algebraic unit.

Suppose $U\ne O$. Translation by $T'$ gives
$$
 x(U)=-\rho+\frac{2\rho(\rho+1)}{x(L)+\rho}.
$$
The depth of $U$ is at least $\min(w,d)$ and equals this
minimum when $w\ne d$ by (2). It must be $w/2$, so $d=w/2$.
Writing $c\in\mathbf Q(\mathrm i)^\times$ for the leading
logarithm of $U$ divided by $\sqrt t$, we find
$$
 \frac{\delta^2}{32t^3}\longrightarrow c^2,\qquad
 \kappa:=\lim\frac{\delta^2}{8t^3}=4c^2 .
$$

For either $z=z_\pm$ the addition law gives
$$
 z(3S_\pm+T)=\frac{-\delta z(D(z)-z)^2}{(D(z)z+\delta)^2}.       \tag{3}
$$
Indeed $z(2S_\pm+S_\pm)z(2S_\pm-S_\pm)$ equals
$(D(z)z+\delta)^2/(D(z)-z)^2$.
As $D(z)\sim z^2/8$, the limit in (3) is
$-8k/(1+k)^2$ with $k=\pm\kappa$, interpreted as infinity
when $k=-1$. The point is smooth with trace $-k-1/k$, so
the nodal parameter is $-k$ or $-1/k$.
Since $\kappa$ is Gaussian rational and some positive power
of it is an integer power of $\ell$, that power must be one.
No nonzero power of $\ell$ is rational, by conjugation in
$\mathbf Q(\sqrt2)$. The Gaussian square $\kappa$ is therefore
$1$ or $-1$. Exchanging $q$ and $-q$ if necessary, take
$\kappa=1$. Now $c=\pm1/2$, hence $2L=2U=\pm P_+$ by comparison
of leading logarithms.

For clarity, the next coefficients rule out this last possibility.
Put $t=2s^2$ and $\delta=8s^3 g$ with $g\to1$, choosing the
sign of $s$. In $z_\pm=\delta(1\pm1/t)$ use the signed
ordinates above. The equation $x(2L)=1/(2s^2)$ is
$$
 1+D(f^2-2-2\delta)=1/(2s^2).
$$
Multiplying by $s^2$, the left side is regular with constant
in $s$ equal to $1/(2g^2)$. Its derivative in $g$ at one is
nonzero, so $g$ is a series in $s$.
For $g=1+a_1s+a_2s^2+O(s^3)$ the difference of the two
sides before multiplication is
$$
 (3/2-a_1)s^{-1}
 +3a_1^2/2-9a_1/2-a_2+23/8+O(s).
$$
Thus $a_1=3/2$, $a_2=-1/2$. Substitution into (3) gives
$$
 z(3S_++T)=-2-4s^3-\tfrac{11}{2}s^4+O(s^5),\qquad
 z(T')=-2-4s^3-6s^4+O(s^5).
$$
The nonzero formal point $3S_++T-T'$ has depth $2v(s)$
by translation by $T'$, contradicting the only allowed
nonzero depth $w/2=v(s)$. This completes the nodal case.
