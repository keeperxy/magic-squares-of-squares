# One partial side at a large corner uses less than half the exponent

**2026-12-31. Proposed computer-assisted proof, AI-generated and
unrefereed.** No height bound or grid search enters the proof.
The only finite calculation in §4 concerns 48 elements of
$\mathbb Z[\sqrt2]$ and eleven unit powers.

Use the four ordered corner roots $a<b<c<d$ in coefficient order
and the notation of the [two-prime theorem](two-primes.md).
Thus for $x=c$ or $d$ the neighbors have roots $z_1,z_2$, the
opposite root is $z_3<x$, and $x^2+z_i^2=2y_i^2$. Assume a
primitive proper grid.

**Theorem.** Let $x=p^k q^\ell$ have exactly two distinct prime
divisors. Suppose only one incident progression has nontrivial
gcd, on a side $t$, and its gcd is $G=p^g$. Then
$$
              \boxed{2g<k,\qquad p^{7g-3k}<152.}
$$
In particular a second or first power of $p$ cannot occur in
this pattern. The case of a gcd divisible by both primes has
[separate restrictions](../partial-double-support/).
For two distinct primes the [one-side determinant](../single-side/)
uses the theorem below to prove $6g<k$ and $p^g<10^6$.

The argument applies more generally to $x=PQ$ with $P=p^k$,
$\gcd(P,Q)=1$ and $Q>1$, allowing $Q$ composite with arbitrarily
many prime factors. The extra hypothesis is that there is one
choice of the three endpoint signs for which the ratios
$\pm z_i/y_i$ agree at every prime dividing $Q$. This is automatic
when $Q=q^\ell$. In this generalization assume explicitly
that $0<g<k$ and retain the same gcds, one side with gcd
$p^g$ and two primitive lines.

The main step is to divide a signed sum by **one more factor**
than the rational integer $Q^2$ supplied by the trace. This gives
a small algebraic integer. A divisibility already known for one
of the two factors then holds on the other as well.

## 1. The two factors

Write $s_1=s_2=1$, $s_3=-1$. Use the chosen signs and put
$$
 Z_j=\pm z_j,\qquad v_j=Z_j+\sqrt2 y_j,\qquad w_j=v_j/x .
$$
The $w_j$ are positive of norm $-1$. For the moment allow $t$ to
be either a side or the diagonal. Let $i,j$ denote the primitive
lines. In the two-prime case $0<g<k$ follows from the
[two-prime theorem](two-primes.md), since no other line or
prime could supply the required partial exponent.

The two primitive lines have opposite orders over $p$. Otherwise
$w_i/w_j$ would be a unit by agreement at $Q$, contradicting
[the one-step theorem](../progression-descent/one-step.md).
Permute $i,j$ so that $w_t$ has the same signs of the orders
over $p$ as $w_i$. As in the
[factorization lemma](../partial-double-support/README.md#1-proof-of-lemma-1),
write
$$
 \begin{aligned}
 w_i&=\sigma\tau,& w_j&=\sigma/\tau,& w_t&=\sigma\omega,\\
 Q\sigma&=R+H\sqrt2,& P\tau&=A+B\sqrt2 .
 \end{aligned}
$$
Here $\sigma$ is a positive square root of $w_i w_j$, and $\tau$
one of $w_i/w_j$. Indeed the orders of those products are even
at split primes, and the remaining totally positive units in
$\mathbb Z[\sqrt2]$ are squares. The same construction works
for composite $Q$, one split prime at a time. The orders of
$\tau,\omega$ over $p$ are $\pm k,\pm(k-g)$ with the same
orientation, and all other finite orders vanish. Write
$\nu=\operatorname{Norm}(\sigma)=\pm1$. Then
$$
 R^2-2H^2=\nu Q^2,\quad A^2-2B^2=-\nu P^2,\quad
 \gcd(R,H)=\gcd(A,B)=1,\qquad p\nmid AB .
$$

Form the signed norm expression
$$
 T=\sum_l s_l v_l^2=3x^2+2\sqrt2 Y,\qquad Y=\sum_l s_l Z_l y_l .
$$
At each $q^\ell\parallel Q$ use the place where all $v_l$ have
order $2\ell$. There $T$ has order at least $4\ell$. Since
$T+\bar T=6x^2$, its order at the opposite place is $2\ell$.
The orders of $Q\sigma$ are $2\ell,0$ in this order. Thus
$$
 Y=Q^2Y_0,\quad Y_0\in\mathbb Z,\qquad
 3P^2+2\sqrt2Y_0=(R+H\sqrt2)(C_0+C_1\sqrt2)                   \tag{1}
$$
with **both** $C_0,C_1$ integral. Moreover $p\nmid Y_0$. At
each place over $p$ exactly one of $v_i,v_j$ is a unit, and
$v_t$ is divisible by $p$.

Here are useful absolute bounds. For $r_l=z_l^2/x^2$,
$r_1+r_2=1+r_3<2$. Cauchy–Schwarz gives
$$
 |Y|/x^2\le\sqrt{(r_1+r_2)(2+r_1+r_2)/2}
             +\sqrt{r_3(1+r_3)/2}<3 .
$$
Let $w_*=\sqrt2+\sqrt3$. Since $1/w_*<w_l<w_*$,
also $1/w_*<\sigma<w_*$. If $\nu=1$, this gives
$|R|<\sqrt3 Q$, $|H|<Q$. If $\nu=-1$ it gives
$|R|<\sqrt2 Q$, $|H|<\sqrt{3/2}\,Q$. Inverting (1) now yields
$$
 \begin{aligned}
 Q^2|C_0|&\le 3P^2|R|+4|Y_0 H|<19P^2Q,\\
 Q^2|C_1|&\le 3P^2|H|+2|Y_0 R|<15P^2Q .
 \end{aligned}                                                 \tag{2}
$$

## 2. Transferring the partial power

Suppose $t$ is a side. The primitive lines then have opposite
coefficients $s_i=-s_j$. Since
$$
          z_i^2-z_j^2=8RHAB,\qquad
          s_i(z_i^2-z_j^2)=x^2-z_t^2,
$$
we have $v_p(RH)=2g$. Precisely one of $R,H$ has order $2g$.
Taking the rational coordinate of (1) gives
$$
                       R C_0+2H C_1=3P^2 .                  \tag{3}
$$
The other coordinate is $R C_1+H C_0=2Y_0$ with $p\nmid Y_0$.
If $p\mid R$ then $C_0$ is a unit at $p$ by this equality, and
$v_p(C_1)=2g$ by (3) since $2g<2k$. If $p\mid H$, then
$C_1$ is a unit at $p$ and $v_p(C_0)=2g$. In particular
the coordinate carrying this divisibility cannot be zero.
By (2) we have
$$
                        G^2 Q<19P^2 .                       \tag{4}
$$

For comparison, if $t$ is the diagonal then
$v_p(R^2+2H^2)=2g$ by the
[diagonal calculation](../partial-double-support/README.md#2-proof-of-theorem-2).
Expanding $Q^2(C_0+C_1\sqrt2)=\nu(R-H\sqrt2)(3P^2+2\sqrt2Y_0)$
modulo $P^2$ gives
$$
   Q^4(C_0^2+2C_1^2)\equiv8Y_0^2(R^2+2H^2)\pmod{P^2}.
$$
Consequently $v_p(C_0^2+2C_1^2)=2g$, giving $GQ<29 P^2$.
The stronger power in (4) uses the side assumption.

## 3. Combining the opposite bounds

Return to a side. The [parallel progressions](../least-corner-method/README.md#1-a-tenth-power-from-two-second-differences)
give $G^{10}<32d^2$. This local calculation only needs primitivity,
$v_p(x)=k>g=v_p(z_t)>0$ and the upper bound $d$ on every root.
The two unit rows can be taken opposite and parallel to the
row from $x$ to $z_t$, in either order of the endpoints.
As $d<\sqrt2 x$ this gives $G^5<8P Q$. Combining with (4),
$$
                         G^7<152P^3 .                       \tag{5}
$$
If $2g>k$, then $G^7/P^3=G p^{3(2g-k)}\ge7^4$, impossible.
If $2g=k$, then $G<152$ and $x=P Q<19G^4$. Since $G$ is odd,
$x<19\cdot151^4<10^{10}$. The existing
[least-root bound](../progression-descent/least-scan.md) would
suffice at this point. We give a short independent route using
only the relative units.

## 4. An exact check for the half exponent

Suppose $k=2g$. Then $Z=\tau/\omega=w_i/w_t$ has norm one
and orders $g,-g$ at $p$ in some order. Thus
$$
 Z=(u+v\sqrt2)/G,\qquad u^2-2v^2=G^2,\quad \gcd(u,v)=1.
$$
The orders of $\tau$ are twice those of $Z$. Write
$\lambda=1+\sqrt2$. Then
$$
               \tau=\lambda^m Z^2,\qquad \omega=\lambda^m Z .
$$
Inverting all $w_l$ if necessary we may take $v>0$. The bounds
$w_*^{-2}<Z<w_*^2$ imply $0<v<2\sqrt3 G$.
The exact relation is
$$
 m\log\lambda=-\tfrac32\log w_i-\tfrac12\log w_j+2\log w_t ,
$$
so $|m|\log\lambda<4\log w_*<6\log\lambda$ and $|m|\le5$.

Define $r+h\sqrt2=\lambda^m(u+v\sqrt2)$ and
$A+B\sqrt2=\lambda^m(u+v\sqrt2)^2$.
With $\epsilon=s_i$ the norm of
$$
 \begin{aligned}
 L+M\sqrt2
   &=P^2\big(\epsilon(\tau^2-\tau^{-2})+\omega^2\big),\\
 L&=G^2(r^2+2h^2),\qquad M=4\epsilon AB+2G^2rh
 \end{aligned}
$$
equals the norm of $T/Q^2$, since the latter element is
$\sigma^2(L+M\sqrt2)$. Hence $9G^8-L^2+2M^2=8Y_0^2$.

Here is the full rational-integer check. It even allows $G$
to be any odd number below 152 in the two split residue classes
and prime to 15. Neither 3 nor 5 splits. There are 48 triples
$(G,u,v)$ in this enlargement and no match to the norm condition.

~~~python
from math import gcd, isqrt

def unit_power(u, v, m):
    # Multiply u + v sqrt(2) by (1 + sqrt(2))^m.
    sign = 1 if m >= 0 else -1
    for _ in range(abs(m)):
        u, v = sign*u + 2*v, u + sign*v
    return u, v

count = 0
for G in range(7, 152, 2):
    if G % 8 not in (1, 7) or gcd(G, 15) != 1:
        continue
    for v in range(1, isqrt(12*G*G) + 1):
        u = isqrt(G*G + 2*v*v)
        if u*u - 2*v*v != G*G or gcd(u, v) != 1:
            continue
        count += 1
        for m in range(-5, 6):
            r, h = unit_power(u, v, m)
            A, B = unit_power(u*u + 2*v*v, 2*u*v, m)
            L = G*G*(r*r + 2*h*h)
            for sign in (-1, 1):
                M = 4*sign*A*B + 2*G*G*r*h
                D = 9*G**8 - L*L + 2*M*M
                if D >= 0 and 8*isqrt(D//8)**2 == D:
                    raise ValueError((G, u, v, m, sign))
print(count)
~~~

This proves $2g<k$. The case $k>2g$ is subject to (5) but
remains open.
