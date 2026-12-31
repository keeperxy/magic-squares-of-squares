# A free prime and arbitrary unequal order gaps

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $K=\mathbf Q(\sqrt2)$ and let $a,b$ be integers with $0<a<b$.
Write
$$
 g=\gcd(a,b),\qquad m=a/g,\qquad n=b/g,\qquad D=m+n.
$$
For general gaps the [free-prime discriminant](free-discriminant.md)
has the following form with $z=T^{2g}$ and $U=-VW$.
$$
 \begin{aligned}
 F(T)=f(z)={}&6+Uz^D+U^{-1}z^{-D}
              +Vz^m+V^{-1}z^{-m}+Wz^n+W^{-1}z^{-n},\\
 \kappa={}&(-V)^n/(-W)^m .
 \end{aligned}                                                   \tag{1}
$$

**Theorem.** For nonzero complex $V,W$, the smooth projective
model of $2y^2=F(T)$ has genus at least $2(a+b-g)-1\ge3$.
For $V,W\in K$ of norm one the genus is exactly
$$
 \begin{cases}
  2(a+b)-1   &\kappa\ne1,\\
  2(a+b-g)-1 &\kappa=1 .
 \end{cases}                                                     \tag{2}
$$
Over an algebraically closed field of characteristic greater
than seven, $F(T)$ is nonsquare for every $VW\ne0$.

For primitive proper grids, fixing just the reduced gaps $(m,n)$ and $\kappa$
gives finiteness. In particular, for fixed $M,d$ there are
only finitely many grids at a large corner $x=Mq^d r^\gamma$
with $q$ shared strictly partially, $r$ free and $q,r$ distinct
primes not dividing $M$. Both primes and $\gamma\ge1$ may vary.
There is no effective height assertion.

## 1. A fixed rational curve

Put $A=-Vz^m$ and $B=-Wz^n$. The equation $f(z)=0$ becomes
$$
 A+A^{-1}+B+B^{-1}+AB+(AB)^{-1}=6,\qquad A^n/B^m=\kappa .        \tag{3}
$$
Every nonzero pair satisfying the second equation comes from a
unique $z$. Indeed for $um+vn=1$ take
$z=(A/(-V))^u(B/(-W))^v$.

The first equation has the rational parametrization
$$
 A(t)=\frac{-2(t+7)}{(t-1)(t+1)},\qquad
 B(t)=-\frac{(t-5)(t-1)}{(t+3)(t+7)} .                          \tag{4}
$$
We use only the parameters where both coordinates are finite
and nonzero. Substitution verifies the equation and gives
$$
         tA(A-1)=2A(A+1)B+A^2-7A+2 .
$$
Thus distinct such parameters give distinct pairs except
possibly over $A=1$, which forces $B=1$. Precisely the roots
of $t^2+2t+13=0$ map there. This point is a node, since in
local coordinates $A=1+u,B=1+v$ the quadratic part of the
left side of (3) minus 6 is $2(u^2+uv+v^2)$.

It suffices to count preimages of $\kappa$ under
$\phi=A(t)^n/B(t)^m$. Its zeros occur at $-7,-3,\infty$
with orders $D,m,n$, and its poles at $-1,1,5$ with orders
$n,D,m$. In particular it has degree $2D$, all preimages of
$\kappa$ lie in the indicated domain of (4), and
$$
 \frac{\phi'}{\phi}
    =\frac D{t+7}+\frac m{t+3}-\frac n{t+1}
                    -\frac D{t-1}-\frac m{t-5}.                 \tag{5}
$$
The numerator over the product of the five linear denominators
has degree at most four.

## 2. Four different critical values

Work first over $\mathbf C$. By Rolle's theorem there is a
critical point of $\phi$ in each of
$$
 (-\infty,-7),\quad(-7,-3),\quad(-1,1),\quad(1,5).
$$
For the first interval use the coordinate $1/t$ and for the
last two use $1/\phi$. By (5) these four points are simple and
exhaust the critical points away from the zeros and poles.

Two involutions separate their values. Direct substitution gives
$$
 \begin{array}{c|cc}
       & A & B\\\hline
 \iota(t)=-1-12/(t+1)& A(t)^{-1} & B(t)^{-1}\\
 \sigma(t)=-3+16/(t+3)& B(t)^{-1} & A(t)^{-1}.
 \end{array}
$$
Here $\sigma$ takes the first interval onto the second. On the
first interval
$$
    0<A(t)<|B(t)|^{-1}<1
$$
because $A>0$, $B<0$,
$-B-1=-16(t+1)/((t+3)(t+7))>0$ and
$1+AB=(t-1)(t+7)/((t+1)(t+3))>0$.
Since $n>m$, this gives
$$
       |\phi(t)|=A^n|B|^{-m}<A^m|B|^{-n}
                              =|\phi(\sigma(t))|<1 .
$$
The maxima of $|\phi|$ on the first two intervals are attained
at the respective critical points, since the endpoint values
vanish. The displayed inequality makes the first maximum strictly
smaller than the second. Finally $\iota$ takes these intervals
onto the last two respectively and inverts $\phi$. Thus the
four critical values even have distinct absolute values, all
different from 1.

Consequently the fiber at any $\kappa\ne0,\infty$ consists of
$2D$ distinct parameters, except at those four values where it
has $2D-1$. Only the fiber at 1 loses a point when passing to
pairs via (4), since its two parameters above the node coalesce
there. In particular the two losses never occur together.

Since $z^Df(z)$ has degree $2D$ and nonzero constant, there are
at least $2D-2$ simple roots of $f$. At $\kappa=1$ there are
exactly $2D-2$ simple roots and one double root, because both
partial derivatives in (3) vanish at the node. Every simple
root gives $2g$ simple roots of $F$ and the poles of $F$ are
even. Riemann–Hurwitz gives the stated lower bound.

## 3. Norm-one coefficients and grids

No critical value from §2 belongs to $K$ with norm one.
Otherwise, by uniqueness, the critical parameter $t$ over it
would itself lie in $K$. Indeed every conjugate over $K$ would
be a critical parameter over the same value. Since conjugation
in $K$ inverts this value, uniqueness gives
$\bar t=\iota(t)$, hence
$$
                         N(t+1)=-12 .
$$
This is impossible because 3 is inert in $K$, so its valuation
on a norm is even. Thus for norm-one coefficients only the
loss at the node is possible. This proves (2).

For the grid interpretation, write $w_1,w_2$ for the two side
elements and $w_3$ for the diagonal as in the
[oriented construction](README.md#1-the-free-power-and-the-signs).
At a chosen place over $q$, order their valuations increasingly
and let $a,b$ be the two adjacent gaps in order of **size**.
With strict partial sharing and opposite primitive orders, the
three valuations are $-d,\pm e,d$ with $0<e<d$, so the gaps
are $d-e,d+e$. Attach to each gap the square of the ratio of
the element of higher order to that of lower order, multiplied
by $-1$ for the pair of sides and by $+1$ otherwise. Denote
the resulting two values in order of size of the gap by $-A,-B$.
The extreme signed ratio is $-AB$. All have norm one and
[the discriminant identity](count.md#1-eliminating-the-unshared-power)
gives
$$
            2y^2=6-A-A^{-1}-B-B^{-1}-AB-(AB)^{-1},
                            \qquad y\in\mathbf Q .               \tag{6}
$$

For fixed $m,n,\kappa=A^n/B^m$ choose integers $u,v$ with
$nu+mv=1$. There is a unique $s\in K^\times$ such that
$$
                    A=\kappa^u s^m,\qquad B=\kappa^{-v}s^n ,
$$
by the same coprimality argument as in §1. This makes (6)
a single fixed curve $2y^2=f(s)$ with $V=-\kappa^u,W=-\kappa^{-v}$.
By §§1–3 its genus is
$$
         D-1+\mathbf{1}_{D\ {\rm odd}}-\mathbf{1}_{\kappa=1}\ge2,
$$
since both poles have order $D$ and $D\ge3$.
By [Faltings' theorem](https://link.springer.com/article/10.1007/BF01388432)
there are finitely many such points over $K$, including only
finitely many exceptional points on the affine model. With
the ordering and labels fixed, positivity determines the two
adjacent ratios from $A,B$. These give $w_1/w_3,w_2/w_3$ and
the [reconstruction](count.md#1-eliminating-the-unshared-power)
using $y$ fixes the grid up to bounded multiplicity.

For fixed $m,n$ it even suffices to bound the denominator of
$\kappa$. Indeed the large-corner bounds on the $w_i$ and their
inverses bound $|\kappa|$ and $|\bar\kappa|=|\kappa|^{-1}$ in
terms of $m,n$. Only finitely many elements of $K$ have bounded
denominator and both real embeddings bounded.

Finally take $x=Mq^d r^\gamma$ as in the statement. Orient
the three lines to agree at $r$. Equal primitive orders at $q$
give a quotient with denominator dividing $M^2$, handled by
the [fixed-denominator theorem](ratios.md). Otherwise $m,n$
have only finitely many possibilities. The orders of $\kappa$
cancel at $q$ since $na=mb$, and at $r$ by the orientation.
At each prime of $M$ their absolute values are at most
$4(m+n)$ times its multiplicity in $M$, by the squared
ratios defining $A,B$. Thus the denominator divides
$M^{4(m+n)}$. This proves the finiteness assertion.

## 4. Reduction in positive characteristic

Work over an algebraically closed field of characteristic greater
than seven. For $D\ge6$, (4) and (5) still apply, with all six
zero and pole locations distinct. The numerator of (5) is
nonzero since the characteristic cannot divide both $m,n$.
A point of multiplicity $k$ above $\kappa$ gives a zero of
order at least $k-1$ in (5). Thus the fiber has at least
$2D-4$ distinct parameters, giving at least $2D-5>D$ distinct
nonzero roots of $f$ even allowing the collision over the node.
Some root has odd multiplicity. It retains odd multiplicity
upon substituting $T^{2g}$, since the inseparability degree is odd.

For $3\le D\le5$ it suffices to exclude a polynomial square
$z^D f(z)=H(z)^2$. This would be necessary if all nonzero
roots of $f$ had even multiplicity.

* $D=3$ gives $(m,n)=(1,2)$. Write
  $H=Lz^3+Bz^2+Cz+R$. Then $LR=\epsilon=\pm1$,
  $2LB=W$, $2RC=W^{-1}$ and $BC=\epsilon/4$.
  The middle coefficient gives $5\epsilon=12$.
  The coefficient at $z^4$ gives $B^2+2LC=V=-L/(2B)$,
  hence $2B^3=-(1+\epsilon)L$. This rules out $\epsilon=-1$,
  while $\epsilon=1$ would require characteristic seven.
* $D=4$ gives $(1,3)$, exactly the
  [coefficient comparison](free-discriminant.md#coefficient-comparison)
  with the two adjacent coefficient names interchanged.
* $D=5$ gives $(2,3)$ or $(1,4)$. Write $H=\sum_{j=0}^5 h_jz^j$
  with $h_5=L,h_0=R$ and $LR=\epsilon=\pm1$.
  For $(2,3)$ the missing terms at degrees 9 and 1 force
  $h_4=h_1=0$. Degree 8 gives $2Lh_3=W$, while degree 6
  gives $h_3^2=0$, impossible.
  For $(1,4)$ comparison at the upper end gives
  $h_4=W/(2L)$, $h_3=-W^2/(8L^3)$, $h_2=W^3/(16L^5)$.
  The lower end gives $h_1=W^{-1}/(2R)$,
  $h_2=-W^{-2}/(8R^3)$, $h_3=W^{-3}/(16R^5)$.
  Thus $h_2h_3$ would equal both $\epsilon/64$ and
  $\epsilon/256$, impossible.

This proves uniform nonsquareness in the claimed characteristics.
