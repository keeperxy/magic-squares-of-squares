# Two primes at either large corner require a partial common factor

**2026-12-31. Proposed AI-generated proof, unrefereed.**
There is no bound on the height, the center primes or their exponents.

Use a primitive grid of nine distinct positive integer squares.
As in the [signed norm argument](README.md), its four coefficient
corner roots have order $a<b<c<d$, with $a^2+d^2=b^2+c^2$.
Each of the six pairs has a square as its arithmetic mean at the
level of the entries.

**Theorem.** Suppose $x=c$ or $d$ has exactly two distinct prime
divisors. At least one prime power $p^k\parallel x$ occurs to
exponent **strictly between 0 and $k$** in the gcd of $x$ and
one other corner root. Thus a squarefree $c$ or $d$ needs at
least three primes. In particular **neither can be a product of
two primes**, including a repeated prime by the [prime-power
exclusion](README.md).

**Stronger consequence.** Every nonzero exponent shared with
another corner is strictly partial. See the
[case split for a whole power](no-whole-power.md), which uses the
theorem above when the other power is unshared.

The main case reduces a product of three elements of norm $-1$
to a unit with just three possible exponents. Two of the resulting
curves use the [side calculation](../side-sextic/) and the
[diagonal calculation](../diagonal-seventeen/) over quadratic
fields. We give all the other rational-point checks in §5.

## 1. From two primes to one unit

Write $z_1,z_2$ for the neighbors of $x$, $z_3$ for its opposite
and $y_i$ for the corresponding midpoint roots. Thus
$$
 x^2+z_i^2=2y_i^2,\quad z_1^2+z_2^2=x^2+z_3^2,\qquad
 G_i=\gcd(x,z_i)=\gcd(x,z_i,y_i).
$$
All roots are odd, the $G_i$ are pairwise coprime, and all primes
of $x$ split in $\mathbb Z[\sqrt2]$. Recall that $z_3<x$ and
$d<\sqrt2 x$. Suppose for a contradiction that at either prime
of $x$ each order in $G_i$ is zero or the full order in $x$.

Put $\lambda=1+\sqrt2$. With independently chosen signs write
$$
                   w_i=\frac{\pm z_i+\sqrt2 y_i}{x}.
$$
These elements are positive of norm $-1$. Reversing one sign
inverts $w_i$. At the two places over $p^k\parallel x$ the orders
are $k,-k$ in some order if $p\nmid G_i$, and both zero if
$p^k\mid G_i$. They are units away from $x$. The positive units
of norm one are exactly $\lambda^{2m}$, $m\in\mathbb Z$.

* If all lines are primitive, the three strings of two local
  signs have at most two values up to reversal. Two lines are
  therefore in the same unit orbit, contrary to the
  [one-step theorem](../progression-descent/one-step.md).
* If both primes occur in the $G_i$, they cannot occur on the
  same line, since a distinct positive multiple of $x$ cannot
  be below $\sqrt2 x$. If they occur on different lines, each
  prime imposes alignment on a different pair of lines. Choose
  a sign on the common line and then on the two others to
  satisfy both conditions. This contradicts the [alignment
  obstruction](README.md#4-how-much-alignment-is-possible) at $c,d$.

It remains that one line $t$ has $G_t=G>1$, a whole prime power,
and the other two $i,j$ are primitive. Put $J=x/G$, the other prime
power. Choose the signs so all three orders agree at a place over
the prime of $J$. At the prime of $G$, lines $i,j$ must then have
opposite orders, again by the alignment obstruction. Consequently
$$
                 \frac{w_iw_j}{w_t^2}=\lambda^{2m}.
$$
Invert all three elements if necessary, so $m\ge0$. Since
$(\sqrt2+\sqrt3)^{-1}<w_l<\sqrt2+\sqrt3$ for each $l$, we have
$\lambda^{2m}<(\sqrt2+\sqrt3)^4<\lambda^6$. Thus
$$
                          m\in\{0,1,2\}.                       \tag{1}
$$

## 2. Four primitive coordinates

Write
$$
 w_t=\frac{r+h\sqrt2}{J},\qquad R+H\sqrt2=\lambda^m(r+h\sqrt2),
 \qquad A+B\sqrt2=\frac{G w_i}{\lambda^m w_t}.
$$
Here $r=\pm z_t/G$, $h=y_t/G>0$ are odd and coprime.
The orders of the final expression at the prime of $G$ are
zero and $2v_p(G)$, and all other finite orders vanish.
Thus $A,B$ are coprime integers and both are prime to $G$.
Also $R,H$ are coprime integers, since the change of coordinates
has determinant $\pm1$. We have
$$
 \begin{aligned}
 J^2&=2h^2-r^2,\qquad 0<|r|/h<2/\sqrt3,\\
 A^2-2B^2&=(-1)^m G^2,\qquad R^2-2H^2=(-1)^{m+1}J^2,\\
 z_t^2&=G^2r^2,\qquad z_i^2=(RA+2HB)^2,\qquad
 z_j^2=(RA-2HB)^2 .                                          \tag{2}
 \end{aligned}
$$
For the last expression $w_j=\lambda^{2m}w_t^2/w_i$ gives
$xw_j=(-1)^m(R+H\sqrt2)(A-B\sqrt2)$ before squaring.
The estimate for $r/h$ follows from $z_t<\sqrt2 x$.
All four of $R,H,A,B$ are nonzero since $z_i^2\ne z_j^2$.

## 3. The exceptional line is a side

Take $i$ to be the other side, $j=3$. Then
$z_i^2-z_j^2=x^2-z_t^2$ gives
$$
                4RHAB=G^2(h^2-r^2).                            \tag{3}
$$

**Case $m=0$.** Then $R=r,H=h$. As $rh$ is odd and coprime
to $h^2-r^2$, while $G$ is prime to $AB$, equation (3) gives
$|r|h=G^2$ and $4|AB|=|h^2-r^2|$. Hence
$$
 (A^2+2B^2)^2=G^4+8A^2 B^2=(h^4+r^4)/2.
$$
This forces $|r|=h$ by §5, contrary to distinctness.

**Case $m=1$.** Then $R=r+2h>0$ and $H=r+h$. Cancel $H$ in
(3). We obtain $4RAB=G^2(h-r)$, with $G^2\mid R$. Put
$R=\delta G^2$. In fact $\delta\mid3$ since $\delta\mid h-r$
and $\gcd(r,h)=1$. Solving the two linear equations gives
$$
    h=\delta(G^2+4AB)/3,\qquad r=\delta(G^2-8AB)/3.
$$
Now $G^2=2B^2-A^2$ and $2(G^2+4AB)^2-(G^2-8AB)^2=(3J/\delta)^2$
by the equation for $J^2$. Thus the
[two-square obstruction](../side-sextic/) with $(a,b)=(A,B)$
gives $G=1$, impossible.

**Case $m=2$.** Here $R=3r+4h$ and $H=2r+3h$ are positive odd
integers with $1/2<R/H<2$. The latter follows already from
$-5/4<r/h<2/\sqrt3$. Since $G$ is a prime power, $G^2$ divides
one of $R,H$ by (3). The other must divide $h^2-r^2$.
But
$$
 \gcd(R,h^2-r^2)\mid7,\qquad \gcd(H,h^2-r^2)\mid5,
$$
by reducing $R,H$ modulo $h-r$ and $h+r$. Thus both are at most
14, contradicting $G^2\ge49$.

## 4. The exceptional line is the diagonal

Here $|r|<h$ since $z_t<x$. Put $Q=R^2+2H^2$. Adding the last two
squares in (2) and using $z_i^2+z_j^2=x^2+z_t^2$ gives
$$
             Q(A^2+2B^2)=G^2(4h^2-r^2).                       \tag{4}
$$
Indeed $(R^2-2H^2)(A^2-2B^2)=-x^2$. As $A^2+2B^2$ is prime
to $G$, write $Q=\delta G^2$ with $\delta\mid4h^2-r^2$.

For $m=2$ we would have
$$
 Q/J^2=\big((\lambda^m w_t)^2+(\lambda^m w_t)^{-2}\big)/2>3
$$
because $w_t>1/\lambda$. This contradicts (4) as $A^2+2B^2\ge G^2$
and $4h^2-r^2=2J^2+r^2<3J^2$.

For $m=0$, $\delta$ divides $\gcd(r^2+2h^2,4h^2-r^2)$,
which divides 3 since $r,h$ are odd and coprime. Modulo 8,
$Q\equiv3$ forces $\delta=3$. Equations (2) and (4) now give
$$
            A^2=h^2,\quad G^2=h^2-2B^2,\quad J^2=h^2+6B^2.
$$
These are impossible by §5 with $B\ne0$.

For $m=1$ we have $Q=3r^2+8rh+6h^2$. Its common divisor with
$(2h-r)(2h+r)$ divides 17. Indeed substitution of $r=2h$ gives
$34h^2$ and of $r=-2h$ gives $2h^2$, with both linear factors odd
and prime to $h$. Hence $\delta=1$ or $17$. Put $z=1+r/h>0$.
Then (2) and (4) yield
$$
 \begin{aligned}
 J^2/h^2&=1+2z-z^2,&\delta G^2/h^2&=1+2z+3z^2,\\
 \delta A^2/h^2&=1-2z^2,&\delta B^2/h^2&=1+z+z^2/2.
 \end{aligned}
$$
If $\delta=1$, the first pair consists of squares on either side
of $(1+z)^2$, each at distance $2z^2$. This is impossible by §5.
If $\delta=17$, the [three-twist theorem](../diagonal-seventeen/)
forces $z=-2/5$, also impossible.

## 5. Three elementary rational-point calculations

We include the details to avoid a dependence on a rank database.
Consider the curves
$$
 D_1:\ y^2=x^3+4x,\qquad
 D_2:\ y^2=x(x+2)(x+8),\qquad
 D_3:\ y^2=x^3-4x.
$$
Their rational points are respectively the identity and

* $(0,0),(2,\pm4)$ on $D_1$,
* $(0,0),(-2,0),(-8,0)$ on $D_2$,
* $(0,0),(\pm2,0)$ on $D_3$.

For the rank, use the [two-isogeny formula](../side-sextic/#2-the-rank-is-at-most-one)
over $\mathbb Q$. For coefficients $a,b$ in
$y^2=x(x^2+ax+b)$ each image class $d$ has a squarefree signed
representative dividing $b$, satisfying
$$
          w^2=d u^4+a u^2 v^2+(b/d)v^4,\quad \gcd(u,v)=1.
$$
The other curve has parameters $-2a,a^2-4b$. The product of
the two image sizes is $2^{2+\mathrm{rank}}$.

* On $D_1$ the sign gives at most $\{1,2\}$. On its partner
  $(0,-16)$ the class $-1$ occurs at $(0,0)$. The class $2$ fails
  since $2u^4-8v^4$ is 2 modulo 4 for odd $u$ and 8 modulo 16 for even $u$.
* On $D_2$ the class $-2$ occurs, and $2$ fails modulo 3 since
  the quartic reduces to $2(u^2+v^2)^2$. The partner $(-20,36)$
  has nonnegative abscissas and contains the class 2 at $(2,0)$.
  The class 3 fails since $3u^4-20u^2v^2+12v^4$ is 3 modulo 4
  for odd $u$ and 12 modulo 16 for even $u$.
* On $D_3$ there are at most four classes. Its partner $(0,16)$
  only has positive classes and $2u^4+8v^4$ fails just as for
  the partner of $D_1$.

So the ranks are zero. The group orders at the good primes 5 and
11, by counting the square values of the cubics, are $(8,12)$,
$(4,16)$ and $(4,12)$ in curve order. Reduction at each prime is
injective on prime-to-residue-characteristic torsion. These counts
bound the rational torsion orders by four, as the factor 5 is
absent at 11 and the factor 11 absent at 5.

Here are the applications.

* If $2C^2=h^4+r^4$ with $rh\ne0$, take
  $(x,y)=(2r^2/h^2,4r C/h^3)$ on $D_1$. Thus $r^2=h^2$.
* If $G^2=h^2-2B^2$ and $J^2=h^2+6B^2$, take
  $(x,y)=(G^2/B^2,GhJ/B^3)$ on $D_2$. This is impossible for $GB\ne0$.
* If $u^2-2z^2$ and $u^2+2z^2$ are squares, say $v^2,w^2$,
  then $(u^2/z^2,uvw/z^3)$ is on $D_3$ for $z\ne0$.
  Its abscissa cannot be a positive rational square.

This completes the proof. It does not address a prime for which
both a nonzero common exponent and a nonzero remaining exponent
occur on the same progression.
