# A uniform class-group obstruction for two edges

**Proposed theorem, 2026-12-27.** This is unrefereed AI-generated
mathematics. The theorem applies to every coprime ratio $n:m$ with
$n>m\ge1$ and $n\ge3$. It gives a necessary alternative, leaving
open whether either alternative can occur in a magic square.

We use the [Gaussian reduction](README.md#1-the-underlying-circle-points)
and the [elliptic descent](descent.md). For edges the last local
obstruction of that descent can be proved uniformly, without a rank
computation, by pairing the first coordinate with a suitable global
element. The class groups below control the earlier steps of the
descent, when choices at different places have to agree globally.

## 1. Statement

Take the polynomial $G$ of [§1 of the descent](descent.md#1-two-choices-of-field),
using $(b,\delta)=(2,-1)$ in (2) for odd indices and (3) for opposite
parities. We show below that $G$ is separable. Write $I$ for the index
of $\mathbb Z[Y]/(G)$ in its integral closure in $\mathbb Q[Y]/(G)$.
Thus even for a reducible polynomial this takes account of collisions
between factors. For a number field $L$ let $h_2(L)$ denote the order
of its **ordinary ideal class group modulo the classes of the primes
over 2**. In particular $h_2$ here is a quotient order, not a 2-part.

Define the following fields.

* **Odd indices.** Put $a=(n+m)/2$, $b=(n-m)/2$ and let $z>1$
  solve
  $$
                (z^a-1)(z^b-1)=2 .
  $$
  Put $K=\mathbb Q(z)$, $u=2/(1+z^2)$. Use the two fields
  $K(i)$ and $K(\sqrt u)$.
* **Opposite parity.** Take $r$ a root of $G$ at the simple factor
  $Y^2+Y+1$ modulo 2. Put $K=\mathbb Q(r)$,
  $W=(1+ir)/(1-ir)$. Use the one field
  $$
                 L=K(i,\sqrt{1+W},\sqrt{1-W}).
  $$
  One may use just $K(i)$ if no dyadic completion of $K$ contains $i$.
  This simplification applies, for example, if for each divisor $j>1$
  of $n+m$ or $n-m$ some power of 2 is $-1\bmod j$.

**Theorem.** If the two edges have proportional Gaussian columns in
ratio $n:m$, at least one of the following holds.

1. Some prime $p\equiv1\bmod8$ divides $I$.
2. One of the indicated fields $L$ has even $h_2(L)$. More precisely
   it has a quadratic extension $L(\sqrt c)$ with $c\in K^\times$
   unramified at every finite prime and split at every dyadic and
   real place.

For the special odd family $(2^k+1):(2^k-1)$ the
[single-place argument in §4](descent.md)
already gives the obstruction using just the class number of $K$.

## 2. The global and local steps

Assume neither conclusion holds. By the
[Hilbert $S$-class field theorem][class], a class of $K^\times$
with even valuations at the odd primes that becomes a square at all
dyadic and real places of an indicated $L$ becomes a square in $L$.
Indeed adjoining its square root there could only give an extension
as in conclusion 2. We use this observation also when $K$ has real
places but $L$ has none.

Use $X,A,B$ from the descent, with $r=2z/(1+z^2)$ in the odd case.
Below we verify that $G(r)=0$, $K=\mathbb Q(r)$, and $B,A-B$ are
units away from 2. In both cases $X+B$ has even valuation at every
odd prime of $K$. To see this, apply [§2 of the descent](descent.md#2-passing-from-the-norm-to-a-square-class)
to the **whole product** of fields defined by $G$. Its norm identity is
unchanged. A prime above an odd $p$ where the integral $X+B$ vanishes
prescribes just one value of the generator, since the two signs cannot
both work. It also gives an extremal corner $f=\pm1\bmod p$.

At such a prime 2 is a square. So is $-1$. Indeed the other corner
cannot be zero. Otherwise the two edge sines would both be extremal,
so $q^{2n}=q^{2m}=-1$ for the point $q$ of the main note. This is
impossible for opposite parities. For odd indices it forces $q^2=-1$,
giving $s=\pm1$ and $T_n(s)-T_m(s)=0$ instead of an extremal corner.
With one corner extremal the two edge conditions require the other
corner and its negative to be squares. Thus $p\equiv1\bmod8$.
By hypothesis $p\nmid I$, so there is just one prime of residue
degree one in the whole product with the prescribed reduction, and
no prime of larger residue degree with that reduction. Its valuation
must be even by the square norm. This proves the assertion.

Consider the curve
$$
                  E:\quad y^2=x(x+A)(x+B)
$$
and its two square classes $\Delta=([x],[x+A])$, with the root
convention of [§3 of the descent](descent.md#3-comparing-halves).
Call the places above 2 the dyadic places. For $F=K$ or $K_v$ write
$D_F=E[2](F)\cap2E(F)$, $L_F=\{P:2P\in D_F\}$ as there.
The notation $L_F$ refers to a group of points, independently of
the fields $L$ in the theorem.

In both cases we prove the following three properties.

* **Detection.** A global class with even valuations at all odd
  primes, trivial at all dyadic places, is trivial in $K$.
* **Agreement.** If a global point has local classes
  $\Delta(\ell_v)$ with $\ell_v\in L_{K_v}$ at every dyadic place,
  there is one $\ell\in L_K$ with $\ell_v-\ell\in D_{K_v}$ everywhere
  above 2.
* **Obstruction.** No global point has local classes
  $$
       \big([1+4(A+B)]_v,[1+4B]_v\big)+\Delta(\ell_v)
                                                        \tag{1}
  $$
  at every dyadic place, for any choices $\ell_v\in L_{K_v}$.

Here detection applies to $X+B$, since it is locally square at 2.
It supplies a point at $X$. All coordinates of $\Delta$ have even
valuations at odd primes, since the three roots are pairwise distinct
there. Detection therefore supplies global halves whenever the local
classes are zero. Agreement permits the subtraction of one global
torsion point after each such halving, restoring the local differences
to $D_{K_v}$. The [last half](descent.md#the-last-half) then requires
(1), contradicting obstruction. We prove these properties next.

## 3. Odd indices

### The field

Put $P(Z)=(Z^a-1)(Z^b-1)-2$. The positive integers $a,b$ are coprime
and of opposite parity. There is one real root above 1 by monotonicity.
There are none elsewhere. For positive $Z<1$ the product is at most 1.
For $Z<-1$ it is negative, and for $-1<Z<0$ it is less than 2 since
one exponent is even. The endpoints are immediate. In particular $K$
has one real embedding and odd degree.

The polynomial $P$ has simple roots. A repeated root gives, on putting
$D=Z^a$, the equations
$$
          Z^b=(D+1)/(D-1),\qquad b(D^2-1)+2aD=0 .
$$
Thus $D$ and $Z^b$ are real and so is $Z$, contrary to the unique,
simple real root. No two roots are reciprocal. Comparing $P(Z)$
with $Z^nP(1/Z)$ would give $Z^n=1$, $Z^m=-1$, impossible for odd $n$.
Also $|P(i)|^2=4$. From $Z^n-1=Z^b(Z^m+1)$ we get
$$
                Z^n+Z^{-n}-Z^m-Z^{-m}=4 .
$$
Hence $2Z/(1+Z^2)$ gives a root of $G$ for each root $Z$ of $P$.
These $n$ images are distinct by the reciprocal test, proving
separability of $G$ and $K=\mathbb Q(r)$.

Both $z$ and $1+z^2$ are units away from 2, the latter by
$|P(i)|^2=4$. Also $z\pm1$ are units away from 2 by $P(\pm1)$.
Thus for
$$
 r=\frac{2z}{1+z^2},\quad w=\frac{z^2-1}{z^2+1},\quad
 u=\frac{2}{1+z^2}
$$
we have $r^2+w^2=1$ and $r,w,u$ are units away from 2. Here
$A=-1,B=-r^2$. The [dyadic lemma](odd-dyadic.md) proves that at
**every** dyadic place $r$ has positive valuation and $-1,u$ are
both nonsquares.

### Detection and agreement

If a global class trivial at the dyadic places is as in detection,
it becomes a square in $K(i)$. Hence its class over $K$ is 1 or
$-1$, and the dyadic lemma leaves only 1.

Over $K$ and over every dyadic completion, precisely one nonzero
point of order two is divisible by two, namely $(1,0)$. Indeed
$1-r^2=w^2$ and $-1$ is a nonsquare. One basis of $L_F/D_F$ is
$(0,0)$ and a half of $(1,0)$ with abscissa $1+w$. Their respective
classes are
$$
                       (1,-1),\qquad (u,w),                  \tag{2}
$$
since $1+w=z^2u$. Here and below a representative 1 denotes the
trivial class.

For agreement let the global classes be $(c,d)$. The local classes
of $c$ are $u^{\epsilon_v}$ for $\epsilon_v\in\{0,1\}$. At the
real embedding $c$ is positive, since $x<0$ gives no real point and
the convention at $0$ uses $r^2$. Therefore $c$ becomes a square
in $K(\sqrt u)$. Its global class is 1 or $u$. By the lemma all
$\epsilon_v$ agree. Subtract the corresponding global multiple of
the second basis element. Now the second coordinate is locally
$\pm1$ and becomes square in $K(i)$, forcing its class over $K$ to
be $1$ or $-1$. Again all local choices agree. This proves agreement.

### The Hilbert symbol

Use the [quadratic Hilbert symbol][local] and its
[product formula][product]. In (1) the first coordinate has class
$5u^{\epsilon_v}$ at every dyadic place since $r$ has positive
valuation there. Pair this coordinate with $u$. At every place
$(u,u)_v=(u,-1)_v=1$, as $u$ is a norm from $K(i)$ by its formula.
The odd and infinite places give trivial symbols with the global
first coordinate by even valuation and positivity of $u$.

For a dyadic place with residue degree $f_v$,
$$
                     (5,u)_v=(-1)^{f_v v(u)}
$$
in integer valuation. Indeed $\mathbb Q_2(\sqrt5)$ is the unramified
quadratic extension and a local uniformizer acts by Frobenius.
The product of these symbols is $-1$. To check the parity, the
positive valuation of $r$ implies $z\not\equiv0$ and
$v_2(1+z^2)<1$ with $v_2(2)=1$. At $z\not\equiv1$ that valuation
is zero. At $z\equiv1$ it is $2v_2(z-1)$ by the expansion of
$z^2+1$. Thus $v(1+z^2)$ is even everywhere above 2 and
$\sum f_v v(u)\equiv[K:\mathbb Q]\bmod2$. This contradicts the
product formula and proves obstruction.

## 4. Opposite parity

### The field and its places at 2

Here $A=1$, $B=-1/r^2$. Use $H_j$ of
[§1 of the descent](descent.md#opposite-parity-two-edges). Since
$(1+iY)^{2j}=(1-Y^2+2iY)^j$,
$$
       H_j(Y)\equiv jY(1+Y^2)^{j-1}\pmod2,\qquad
       G(Y)\equiv (Y+1)^{2n-2}(Y^2+Y+1)\pmod2 .
$$
The simple quadratic factor gives one unramified quadratic completion
$K_{v_0}$, and the residue of $r$ is a primitive cube root there.
It is the only such place in the whole product defined by $G$.

We have $G(0)=1$ and $G(\pm i)=\mp i\,2^{2n-2}$. Every root $r$
therefore gives $W=(1+ir)/(1-ir)$, a root of
$$
         (W^{n+m}-1)(W^{n-m}+1)=4iW^n .                       \tag{3}
$$
This is the sine equation after multiplying by $W^n$. Conversely
the substitution is invertible, since $W=-1$ is no root of (3).
At 2, (3) has $2n-2$ simple roots with residue different from 1
by coprimality of the odd integers $n+m,n-m$. The two roots of $G$
lifting the simple quadratic factor give two more distinct roots of
(3), both reducing to 1. This proves separability. The polynomial $G$
has no real root. Two real sines averaging to 1 would both be 1,
impossible by opposite parity.

There is $w\in K^\times$ with $w^2=-(1+r^2)$. Indeed write
$(1+iY)^j=C_j(Y)+iD_j(Y)$ for real integral polynomials. Then
$$
       1-\frac{2H_j(Y)}{(1+Y^2)^j}
           =\frac{(C_j(Y)-D_j(Y))^2}{(1+Y^2)^j}.
$$
At $r$ the left sides for $n,m$ sum to zero. Neither vanishes,
by the same argument using the powers of $W$. Their quotient gives
the assertion since $n-m$ is odd. The values of $G$ at $0,\pm i$
also show that $r,1+r^2$ are units away from 2.

At a place $v\ne v_0$ above 2, the residue of $W$ in $K_v(i)$ has
odd order $j>1$ dividing $n+m$ or $n-m$. In fact the two places
of the root equation with residue 1 are already accounted for.
Let $F_0$ be the unramified extension of $\mathbb Q_2$ generated by
the root of unity $\zeta$ of order $j$ lifting that residue.
The simple-root property in (3) gives
$$
                  K_v(i)=F_0(i),\qquad W\equiv\pm\zeta\pmod4 .
                                                               \tag{4}
$$
Indeed $\zeta$ or $-\zeta$ is a root of the left side in (3) and
the derivative is a unit. The lift generates a field containing
$\zeta$ by Hensel lifting the residue root of unity.

If $-1$ is a power of 2 modulo $j$, the automorphism of $F_0(i)$
taking $\zeta$ to $\zeta^{-1}$ and $i$ to $-i$ sends $W$ to $1/W$
by (3) and uniqueness of the lift. It fixes $r$ and proves
$i\notin K_v$. In particular $j\ne3$ whenever $i\in K_v$.
At $v_0$ the field is unramified, so $i\notin K_{v_0}$ too.

### Torsion classes at 2

The roots of the cubic are $0,-1,1/r^2$. Where $i$ is absent, none
of the three nonzero points of order two is divisible by two, since
$1+1/r^2=-(w/r)^2$. The basis $(0,0),(-1,0)$ has classes
$$
                            (-1,1),\qquad(-1,-1).             \tag{5}
$$
This applies over $K$ as well, by $v_0$.

Where $i$ is present all three are divisible by two. A basis now uses
halves of those same two points. Their **first** classes are
$$
                            1-W^2,\qquad 1-W .                \tag{6}
$$
Indeed the first half has abscissa $i/r=(1+W)/(1-W)$. For the
second take $T=i(1+ir)/w$, so $T^2=W$. An abscissa is
$$
          -1+\frac{2iT}{1-W}=\frac{(T+i)^2}{1-W},
$$
using $(2iT/(1-W))^2=1+1/r^2$.

The two classes in (6) are independent. By (4) it suffices to show
that $1\pm\zeta$ and $1-\zeta^2$ are nonsquares even modulo 4 in
$F_0(i)$. A unit of $F_0$ that is a square modulo 4 in $F_0(i)$
must be a square or a negative square modulo 4 in $F_0$. Indeed
$\mathcal O_{F_0(i)}=\mathcal O_{F_0}[i]$ by Eisenstein at $i-1$.
For $(c+di)^2$ to have imaginary part zero modulo 4, one of $c,d$
is even. For $1\pm\zeta$ test the two signs against
$(1+\eta)^2$, where $\eta^2=\zeta$ in the odd-order roots of
unity. Every candidate root has this same reduction, hence this
same square modulo 4. The four differences divided by 2 reduce,
up to sign, to
$$
        \eta,\quad 1+\eta+\eta^2,\quad \eta+\eta^2,\quad 1+\eta .
$$
None vanishes since $j\ne1,3$. This also works for $1-\zeta^2$.
Thus the first classes alone detect the two coefficients in (6).

### Detection and agreement

For any $c\in K^\times$ with even odd-prime valuations and local
classes in the span of the first classes (5) or (6), the class
becomes a square in $L$. There are no real places and all the
listed first classes become squares above 2. We claim that over $K$
it is already $1$ or $-1$.

To prove this put $F=K(i)$ and let $\sigma$ denote its nontrivial
automorphism over $K$. Over $F$ the only possibilities are
$1,1+W,1-W,1-W^2$ modulo squares, by the elementary description
of the square classes killed by adjoining square roots. The middle two
are impossible. We have $\sigma W=1/W$ and $T\sigma T=-1$. If
$c=(1\pm W)d^2$ with $d\in F$, then $\sigma d/d$ would be one of
$\pm T,\pm iT$, all of norm $-1$ instead of 1. Finally
$1-W^2=-4ir/(1-ir)^2$ has class $2r$ over $F$, since $-i$ has class
2 there. This would give $c$ class $\pm2r$ over $K$, impossible by
valuation parity at the unramified $v_0$. This proves the claim.
When (6) never occurs, using just $L=F$ gives the claim directly.

Detection follows since $-1$ is nonsquare at $v_0$. For agreement
apply the claim first to the first coordinate. Its class is $\pm1$,
so at every place with $i$ the first class is trivial. By independence
in (6) the whole local torsion choice is zero modulo $D_{K_v}$ there.
Thus the second coordinate has class $\pm1$ at every dyadic place
and the claim applies to it too. Both global classes now come from
one point of $E[2](K)$ by (5). Where $i$ is absent, (5) determines
the local choice uniquely. Where $i$ is present, all of $E[2]$ lies
in $D_{K_v}$. This proves agreement.

### The Hilbert symbol

Pair the first class in (1) with 2. The classes in (5) contribute 1
since $2$ is a norm from adjoining $i$. At the places of (6), the
classes $1\pm W$ also pair trivially with 2. Indeed they differ by
factors in $1+4\mathcal O$ from $1\pm\zeta$, by (4). These latter
units are in $F_0$ and their symbols with 2 become trivial over
$F_0(i)$, an extension of degree two. Factors in $1+4\mathcal O$
give at most an unramified quadratic extension by the equation
$Z^2+Z=c$ for a square root of $1+4c$, and $v(2)=2$ in $F_0(i)$.

It remains to pair $1+4(1-1/r^2)$ with 2. Away from $v_0$ above
2 the parenthesis reduces to zero and the element is a square.
At $v_0$ the parenthesis has trace 1 in $\mathbb F_4/\mathbb F_2$.
Thus adjoining its indicated square root gives the unramified
quadratic extension there and the symbol is $-1$ since $v_0(2)=1$.
All odd places contribute 1 by even valuation. This contradicts
the product formula and proves the theorem.

[class]: https://math.ucla.edu/~sharifi/notes/iwasawa-ch01.html
[local]: https://www.math.ucla.edu/~sharifi/notes/algnum-ch09.html
[product]: https://www-users.cse.umn.edu/~garrett/m/number_theory/Notes_2011-12.pdf#page=183
