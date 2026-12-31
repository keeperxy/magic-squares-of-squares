# Two half powers in a single gcd

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**

At either of the two largest coefficient corners of a primitive
proper grid let
$$
           x=p^k q^\ell,\qquad G=\gcd(x,z_t)=p^g q^h,\quad g,h>0
$$
for distinct primes $p,q$. Use the [double-support notation](README.md).
The other two lines are primitive.

**Theorem.** On a side or on the diagonal,
$$
                           \min(g/k,h/\ell)<1/2 .
$$
In particular the equality $G^2=x$ is impossible. Both cases at
equality reduce to the impossibility of rational solutions of
$r^4+s^4=t^2$ with $rs\ne0$.

## 1. A side

Suppose to the contrary that $2g\ge k$ and $2h\ge\ell$.
Then $G^2/x$ is an integer supported on primes at least seven.
The [side bound](README.md#results) is $G^2<3x$, so $G^2=x$.
Write
$$
        A=p^g,\quad B=q^h,\qquad P=p^k=A^2,\quad Q=q^\ell=B^2,
$$
ordering the primes so $P>Q$. By the [primitive factorization and
cross-divisibilities](README.md#results) we have
$$
 \begin{gathered}
 R^2-2H^2=\nu Q^2,\qquad C^2-2D^2=-\nu P^2,\qquad \nu=\pm1,\\
                   P\mid RH,\qquad Q\mid CD,\qquad
 |R|,|H|<\sqrt3\,Q,\qquad |C|,|D|<\sqrt3\,P .
 \end{gathered}
$$
Both pairs are coprime, with neither coordinate zero.
Thus $P<\sqrt3 Q$. If $\nu=-1$, the second norm is positive,
so $P<|C|<\sqrt3 P<3Q$ and $|D|<P<2Q$.
The odd $C$ and even $D$ are then both indivisible by $Q$,
contradicting coprimality and $Q\mid CD$.

Hence $\nu=1$. Now $|H|<Q<P$, so $P\mid R$ and $|R|=P$
by the size bound. It follows that
$$
              H^4+(AB)^4
           = \left(\frac{P^2-Q^2}{2}\right)^2+P^2 Q^2
           = \left(\frac{P^2+Q^2}{2}\right)^2 ,
$$
a contradiction by §3.

## 2. The diagonal

Here we keep $P=p^k$, $Q=q^\ell$, $A=p^g$, $B=q^h$ without
an ordering. As in the [full-power proof](../full-double-support/README.md#3-a-diagonal-and-two-choices-of-sign),
use the two other midpoint roots $2r_m^2=z_m^2+z_t^2$ for
$m=i,j$. Write
$$
 U=2y_i y_j,\quad W=\pm2r_i r_j,\quad I=Z_iZ_j,\qquad
 X=U+I,\quad Y=U-I ,
$$
where $Z_m=\pm z_m$. Choose the endpoint signs so the primitive
elements $w_i,w_j$ have equal orders over $q$ and opposite
orders over $p$, as in [Lemma 1](README.md#1-proof-of-lemma-1).
Thus $2X=x^2(S+S^{-1})$ for $S=w_iw_j$, a unit at $p$ with
orders $\pm2\ell$ over $q$. In particular $p\mid X$ and
$q\nmid X$. Since $X+Y=2U$ is prime to $pq$, the identity
$$
                 XY=x^2(2x^2+z_t^2)
$$
implies $P^2A^2\mid X$ and $Q^2B^2\mid Y$.
In particular $A^4\mid X$ and $B^4\mid Y$.

The other two identities are
$$
       W^2-U^2=2(z_t^4-x^4),\qquad
       W^2-I^2=z_t^2(x^2+2z_t^2).
$$
The first gives $W\equiv U\bmod A^4$ after choosing the
sign of $W$, and $W\equiv\pm U\bmod B^4$. If the latter
sign is positive, $G^4\mid W-U$. If it is negative, then
$$
           G^4\mid W+I=(W-U)+X=(W+U)-Y .
$$
These two possible multiples are nonzero by the identities
and $0<z_t<x$. Also
$U<2x^2$, $|W|<2x^2$, $|I|<x^2$, by bounding each product
by the corresponding sum of squares.

If $2g\ge k$ and $2h\ge\ell$, then $x\mid G^2$.
Since either multiple has absolute value below $4x^2$, this
forces $G^2=x$. All midpoint roots are odd, so $W-U$ is
divisible by four. In the positive-sign case this would give
$4x^2\mid W-U$, impossible. In the negative-sign case $W+I$
is odd and has absolute value below $3x^2$. Thus
$$
                           W+I=\delta x^2,\qquad\delta=\pm1 .
$$
Set $t_0=z_t/x$ with $0<t_0<1$. The identity for $W^2-I^2$ gives
$$
        2\delta I=x^2(1+t_0^2)(1-2t_0^2).
$$
Using $z_i^2+z_j^2=2y_t^2=x^2(1+t_0^2)$ now yields
$$
            (Z_i+\delta Z_j)^2=4y_t^2(1-t_0^2).
$$
Consequently both $1-t_0^2$ and $(1+t_0^2)/2$ are rational
squares. Write $t_0=(1-r^2)/(1+r^2)$ with
$r=\sqrt{1-t_0^2}/(1+t_0)>0$. Then
$$
           \frac{1+t_0^2}{2}=\frac{1+r^4}{(1+r^2)^2}.
$$
This contradicts §3 as well.

## 3. The elementary descent

If two nonzero rational fourth powers sum to a square, clear
denominators and take $r^4+s^4=t^2$ with $r,s,t$ positive
integers and $t$ least. Then $r,s$ are coprime, one even
by reduction modulo 16, say $s$. Parametrizing the primitive
right triangle gives
$$
       r^2=u^2-v^2,\qquad s^2=2uv,\qquad t=u^2+v^2 .
$$
Here $u,v$ are coprime and $u$ is odd by reduction modulo four.
Thus $u=a^2,v=2b^2$. Parametrize the primitive triangle with
legs $r,v$ and hypotenuse $u$. Then $v=2mn$, $u=m^2+n^2$
with $m,n$ coprime and positive. As $mn=b^2$, both $m,n$ are
squares. Their square roots give another solution with
hypotenuse $a<t$, contrary to minimality.
