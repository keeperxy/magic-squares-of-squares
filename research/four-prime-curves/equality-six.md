# Two more signs in the three-weight equality case

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**

Use the [signed-root conventions and equality case](equality.md).
Fix coprime $B,C>0$. Allow all permutations, switches and unit
constants in
$$
      Z^h=\kappa,\qquad h=(B+C,B,C,0),\qquad \kappa\in\mu_4 .
$$

**Fixed-weight theorem.** Primitive proper grids satisfying this
character and having at most **nine** distinct center primes form
an effectively finite set. No rank or exponent hypothesis is needed.
There are at least ten distinguishable boundary marks, in some
cases on a quadratic cover.

The main case is an edge of weight $B+C$ with an unused corner.
The unused corner can have a smaller denominator than the active
corner. We construct a different square root using both edges. Its
only correction factor, apart from units and squares, is either
$1$ or $1+z^4$ in the relative root $z$.

## 1. The two easy placements

Write $n=B+C$, $m=C$, interchanging $B,C$ as necessary. Use the
coordinates $U_j=Yz^j$ for $j=0,m,n$ and the remaining root $G$
as in [the equality proof](equality.md#1-the-three-active-roots).
The middle slot has the largest weight. The constant-$z$ case
gives no grids. For nonconstant $z$ discard the case $n=2$,
$a_0=a_n$, since then $E_m=0$. On the remaining components
the proof there gives
$$
 K=k(z,Y),\qquad Y^4=f^*/f,\qquad [K:k(z)]=4,\qquad
 [K(G):K]=4,\qquad k=\overline{\mathbf Q}.
$$
Here $T=z^2$, $f=a_0+a_mT^m+a_n T^n$, $f^*=f(1/T)$.
In particular the nonconstant part is a curve. Equivalently,
decompose the character locus into components, handling any
isolated points separately. For a fixed $z$ the equations give
finitely many $Y,G$ unless $f=f^*=0$, the excluded case.

Above zero the two oriented pole vectors and a useful value are
$$
   (1,1-2m/n,-1,\sigma),\qquad \sigma=\pm1,\qquad
                      (Y U_n)^2=a_n/a_0 .                       \tag{1}
$$
In each orientation the two signs of $Y U_n$ occur by multiplying
$Y,G$ by $\mathrm i$. Independently, negating $G$ changes the sign
of $G^\sigma/Y$. We seek four distinguishable points in each
orientation. Two more points on the full rays $(1,1,1,\pm1)$
are already supplied by [the equality proof](equality.md#3-the-fourth-root-and-the-marks).

If the middle slot is a corner, the ordinary multipliers have
equal absolute values. Both displayed ratios have values in
$\mu_4$ and this suffices.

Suppose both the middle slot and $G$ are edges. Then
$(Y U_n)^2=\pm1$ at zero, while $(G^\sigma/Y)^2=\pm2$ there.
We use
$$
                   V=Yz^{n/2},\qquad V^2=Y U_n.
$$
For odd $n$ pass to $z=s^2$. At a grid $z$ has even valuations
by $Y^4=f^*/f$ at every place where $z$ has nonzero order,
since the extreme coefficients are units at odd primes.
All circle points have order zero at the dyadic place. Hence $z$
is a Gaussian square up to a unit. One may arrange this square
directly by replacing $z$ by $\delta z$ and $U_j$ by $\delta^j U_j$
for a suitable $\delta\in\mu_4$, updating the signs in $f$.
The resulting square root has modulus one. The curve over $s$
still has both degrees four. Indeed the simple pole used for
$Y^4$ is over a nonzero finite value, and $M$ in the Laurent
square test stays nonsquare in $k(s)$. The unique quadratic
subfield of $k(s)/k(T)$ is $k(z)$ and $M$ is nonsquare there.
Thus the [same degree proof](equality.md#3-the-fourth-root-and-the-marks)
works unchanged.

For each value of $V^2$ there is a second sign to distinguish.
If $V^2=\pm1$ the two values of $V$ are Gaussian. If $V^2=\pm\mathrm i$
use $V/(G^\sigma/Y)$, whose square at the point is
$\pm\mathrm i/2$ and hence a Gaussian square. Negating $G$
reverses this latter sign, and negating $Y$ alone reverses $V$
in the former case. These operations preserve $V^2$ and the
orientation. This gives the eight desired points over zero.

## 2. A square class from the two edges

Let $G$ be a corner and the middle slot an edge. Take the other
corner in slot zero, so $|a_0|=2$, $|a_m|=|a_n|=1$. Put
$$
 X=\lambda_m U_m,\qquad W=\lambda_n U_n,\qquad
 A=XW,\quad L=W/X,\quad d=n-m,\quad j=n+m,
$$
where the $\lambda$'s are fourth roots of unity. Write
$c(P)=(P+P^{-1})/2$, $s(P)=(P-P^{-1})/(2\mathrm i)$.
Choose the two constants so that, with $H$ the offset of $G$,
$$
   E_0=s(Y^2)=\frac{s(X^2)+s(W^2)}2=s(A)c(L),\qquad
   \pm H=\frac{s(W^2)-s(X^2)}2=c(A)s(L).
$$
Define
$$
 R=c(A)c(L)+\mathrm i s(A),\qquad
 R'=c(A)c(L)-\mathrm i s(A),\qquad
                   RR'=1-H^2=c(G^2)^2 .                       \tag{2}
$$
Take $D=1+z^4$ when
$$
       m,n\ \text{both odd},\qquad
      (\lambda_n/\lambda_m)^2(-1)^{d/2}=-1 ,                    \tag{3}
$$
and take $D=1$ otherwise.

**Arithmetic claim.** At every grid there is a Gaussian rational
$V$ with
$$
                     V^2=\epsilon R/D,\qquad \epsilon\in\mu_4 . \tag{4}
$$
Neither $D$ nor $RR'$ can vanish at such a point. We check even
orders at every Gaussian prime. At an odd prime the orders of
$R,R'$ have the same parity by (2).

If $z$ has positive order then $Y$ has order $-n v(z)/2$ and
$A,L$ have positive orders $m v(z),d v(z)$. The identity
$$
               4W^2 R=(1-L)^2+(1+L)^2 A^2                      \tag{5}
$$
gives a unit on the right, and $D$ is a unit. Negative order
of $z$ follows by complex conjugation since $R'=\overline R$
and $\overline D/D$ is a square. If $z$ is a unit and $Y$
has nonzero order, $s(A)$ and $c(A)$ have the same even negative
order $-2|v(Y)|$, and $c(L)$ is integral. Thus the minimum of
the orders of $R,R'$ is $-2|v(Y)|$. In this case $D$ is a unit.
Indeed if (3) holds and $z^4=-1$ in the residue field, $c(L)$
vanishes there, contradicting $s(Y^2)=s(A)c(L)$ by the orders.

Suppose now that $z,Y$ are units. Positive order of both $R,R'$
requires $s(A)=c(L)=0$ in the residue field since $c(A)$ is a
unit when $s(A)$ vanishes. It follows that $Y^4=1$ and
$X^4=W^4=-1$, so $z^{4m}=z^{4n}=-1$. By coprimality $z^4$ has
order two, $m,n$ are odd and $L^2=-1$ gives (3). Conversely
under (3) at a prime of $1+z^4$, $c(L)$ vanishes, whence
$Y^4=1$ in the residue field and $A^2=X^2W^2=1$ there.

In this last situation let $b=v(1+z^4)>0$. We have
$$
 v(c(L))=b+v(d/2),\qquad v(s(A))=b+v(j/2).
$$
Indeed $L^2=(\lambda_n/\lambda_m)^2(z^4)^{d/2}$ and
$A^2/Y^4=(\lambda_n\lambda_m)^2(z^4)^{j/2}$. The second
difference from $1$ has the same order as $A^2-1$ since
$v(Y^4-1)=v(s(A))+v(c(L))>v(s(A))$. Now apply odd-prime lifting
to both powers of $-z^4$. At least one multiplier $d/2,j/2$
is a unit by coprimality. Thus
$$
            \min(v(R),v(R'))=\min(v(c(L)),v(s(A)))=b .
$$
This proves the parity claim at all odd primes.

At 2 every rational circle point has odd denominator with one odd
coordinate and one even coordinate. The real parts of $A$ and $L$
have the same parity since $A/L=X^2$. Thus exactly one coordinate
of $R$ is odd. Also $z^4\equiv1\bmod4$, so $1+z^4$ has Gaussian
order two at $1+\mathrm i$. This proves (4) by unique factorization.

## 3. The extra sign is geometric

The class of $R/D$ in $K^\times/K^{\times2}$ is fixed by
$Y\mapsto\mathrm iY$ since this negates $R$. The extension $K(G)$
kills exactly the span of the two independent classes $1\pm H$
by [the degree proof](equality.md#3-the-fourth-root-and-the-marks).
They are interchanged by that automorphism. Thus if $R/D$ becomes
a square, its class in $K$ is either trivial or $[1-H^2]$.
Both possibilities are fixed by the semilinear involution conjugating
constants and sending $Y,z$ to their reciprocals. But the product
of $R/D$ with its image is $(1-H^2)/(D\overline D)$, a nonsquare
in $K$ since $D\overline D$ is a square. This contradiction proves
that (4) gives a geometrically connected quadratic cover for every
twist.

Above zero the old sign $G^\sigma/Y$ takes two values in $\mu_4$
for each $\sigma$. By (5) the new function $2WV$ has square
$\epsilon$ there. When $\epsilon=\pm\mathrm i$, use $2WV/(YU_n)$
instead, whose square is $\pm2\mathrm i$ by (1). In either case
we get two opposite Gaussian values above **each** old point,
since the local radicand after rescaling is a unit. This proves
the count of eight over zero also in the last placement.

## 4. Counting primes on a lift

Use [one-pole functions](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively)
on the smooth projective curve carrying the extra sign, choosing
one lift of each of the two full points as well. The original signed
coordinates still detect every boundary point used. More explicitly
the one-pole functions are integral over the original affine
coordinate ring after normalization in the finite extension, since
they have no poles over that affine set. This bounds their
archimedean values even when the new coordinate in (4) itself
has a denominator. At a grid the extra coordinates are Gaussian
rational, so the two signs of any distinguishing function cannot
be seen at two extensions of the same Gaussian place. The
one-pole estimates apply to the difference from either prescribed
value since the function is regular at the marked point. The
opposite Gaussian place has reversed oriented orders of the
original coordinates. Thus one rational prime sees at most one
of the ten marks.

Set aside the finite singular and exceptional fibers as usual.
For at most nine primes one of the ten functions has bounded
denominators, yielding the effective finite list by the cited
argument. The finitely many twists, choices of signs and
placements do not affect effectiveness.
