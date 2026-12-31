# Solving a conic by descent through real quadratic extensions

**Development note, 2026-12-30.** This is a point search utility for
the magic-squares calculations. The final denominator-65 certificate
only uses exact points and checks them by substitution. Its validity
does not depend on this search, its class group calculations, any
choice of signs, or any running-time assumption.

## Reproducing the hard conic at denominator 65

Run from the directory containing [norm_tower.gp](norm_tower.gp).

~~~sh
gp -fq -s256M sixty_five_from_d.gp
~~~

[The direct example](sixty_five_from_d.gp) starts with the dual
curve and the vector D65. It constructs a solution of
$$
      X^2-DY^2=B Z^2,\qquad
      R=2U(\sqrt2-1),\quad \theta=-D/R,\quad B=\bar\theta
$$
over $H'=F(\sqrt2)$. Here $F$ is the real cyclic quartic with
generator $a$ used for $A=-63$, $h=8257$, $J=-3713$. Its quadratic
subfield is $\mathbf Q(\sqrt{101})$. The output gives three columns
in the basis $1,a,a^2,a^3,\sqrt2,a\sqrt2,a^2\sqrt2,a^3\sqrt2$.
It supplies a fresh point suitable for the tangent construction.
The original search used another point on the same conic.

The direct script was tested with PARI/GP 2.17.3 and 2.19.1.
The seeds and finite-field root choices select solutions of
small auxiliary equations whose further rational factorizations
were quick on those versions. This is version-sensitive.
[The alternative example](sixty_five_conic.gp) supplies two
intermediate solutions over $F$ explicitly, plus factorization
hints, so only the last quaternary form needs solving. It worked
on PARI/GP 2.17.3 and 2.19.1. It prints its output in the power
basis of the reduced quartic generator $r$ in place of $a$.
The two examples use no binary GP data files.

## The quadratic transfer

Let $K=k(\sqrt d)$ be one layer. Write $a=a_0+a_1\sqrt d$,
$g=ab=g_0+g_1\sqrt d$, and use $N$ for the relative norm. We
seek $X^2-aY^2=b$ in $K$, with $a,b\ne0$. At this point the letters
$a,b$ denote arbitrary conic coefficients.

First replace $a$ by $T=a(u^2-bv^2)$ in $k^\times$. To arrange
this, solve the quaternary form
$$
          x^2-N(a)y^2=(g_1/a_1)(z^2-N(g)t^2)
$$
over $k$. Set $u=x-a_0 y+a_1 y\sqrt d$ and
$v=z-g_0t+g_1t\sqrt d$. The coefficient of $\sqrt d$ in
$a u^2$ is $a_1(x^2-N(a)y^2)$, proving the assertion.
If $a$ is already in $k$ use $T=a$. If $b$ or $ab$ is in $k$,
the script first interchanges the norm slots or replaces $a$
by $-ab$ using the elementary conic identities.

Next solve $s^2-Tt^2=N(b)$ over $k$. Then
$$
          (b+s)^2-Tt^2=2(b_0+s)b.
$$
Write $C=2(b_0+s)$, changing the sign of $s$ if needed. If
$b\in k$, skip this step and use $C=b$ directly. A representation
of $C$ by the binary norm form over $K$ now comes from
$$
         x^2-Ty^2=(C/d)(z^2-dT w^2), \qquad x,y,z,w\in k .
$$
Indeed, the norm from adjoining $\sqrt T$ of
$$
       \sqrt d\,\frac{x+y\sqrt T}{z+w\sqrt d\sqrt T}
$$
equals $C$. Dividing $b+s+t\sqrt T$ by this element in the
case $b\notin k$ gives a representation $P^2-TQ^2=b$. Finally
$$
       \frac{P+uQ\sqrt a}{1+vQ\sqrt a}
$$
has norm $b$, yielding the desired solution in $K$.

These auxiliary forms have solutions whenever the original
conic has one, assuming nonsquare slots and handling the
base-field cases above. In fact $a(u^2-bv^2)=1$ is possible
by interchanging the slots, so the first imaginary-part equation
is soluble. Taking the relative norm of a representation of $b$
over $K$ gives the middle equation by transitivity through
$k(\sqrt T)$. For the final form, write a representation of $C$
as the norm of $A+B\sqrt d$ with $A,B\in k(\sqrt T)$. Since
$C\in k$, the trace of $A\bar B$ is zero, with the bar negating
$\sqrt T$. If $B\ne0$, then $A/B=m\sqrt T$, $m\in k$.
Consequently $C=N(B)(d-m^2T)$, giving the last form via
$z=1$, $w=m/d$ and $x+y\sqrt T=B(1-m^2T/d)$.
For $B=0$ the same conclusion follows by taking $z=0,w=1$
and $x+y\sqrt T=A\sqrt T$. The code treats square slots directly.

At 65 one has $N(D)=-221r_D^2$ and $g=DB$.
For the first quaternary form the sub-conic $t=0$ happens to be
soluble. Thus it suffices to solve $x^2+221y^2=(g_1/D_1)z^2$.
In the GP example $x,y,z$ have been scaled so that the point
used for the transfer has $u=(x-D_0 y/r_D)/D_1+(y/r_D)\sqrt2$
and $v=z/g_1$. With this convention the right side is
$(D_1/g_1)z^2$, called TG in the script. This special shortcut
need not hold for other conics.

## Solving the smaller forms

For $x^2-a y^2=b(z^2-c t^2)$, find a common value $\lambda$
with $(a,\lambda)_v=(c,\lambda/b)_v=1$ at every place. The code
builds a finite search space of $S$-units, first including all
archimedean places and the prime ideals dividing $2,a,b,c$.
It adds auxiliary primes if needed. The conditions are linear
over $\mathbf F_2$ in the exponents. At the remaining odd places
both arguments in each Hilbert symbol are units. Once a common
value is found, the two resulting ternary equations are solved
recursively. Over $\mathbf Q$ the base case uses GP's qfsolve.

Before applying the transfer to a ternary equation the program
reduces the coefficients. Multiplying by $ab$ and rescaling gives
the equivalent form $q=\langle ab,-b,-a\rangle$ of square
determinant. Write its coefficients as $d_i$. Start each variable
in a fractional ideal with local orders
$-\lceil v(d_i)/2\rceil$. At a prime with two coefficients of
odd order, impose the one linear relation over the residue field
that cancels the possible simple poles. An isotropic ternary
equation has such a relation. At an odd prime it amounts to
choosing a root of a unit modulo the prime. At a dyadic prime
the residue field is perfect. Reduce this integral lattice
by LLL for the positive definite majorant
$\sum_{\sigma,i}|\sigma(d_i)|\,\sigma(x_i)^2$.

Take two short vectors $u,v$ and put
$A=q(u)$, $l=\langle u,v\rangle$ and $B=Aq(v)-l^2$.
If $A=0$ we already have a point. Otherwise require $B\ne0$.
Let $D$ be the diagonal coefficient matrix and
$w=(Du\times Dv)/(ab)$. The vectors $u,Av-lu,w$ are
orthogonal with values $A,AB,B$. If $p^2+Bq_1^2=-A$ then
$$
          -Bq_1 u+p(Av-lu)+Aw
$$
is isotropic. The call to core3 uses the reduced slots $-B,-A$.
The optional redbal step shortens a known projective solution
by ideal scaling and rational parametrizations through the point.

If the third coordinate vanishes, redCon swaps a nonzero coordinate
into that slot and applies the same swap to the diagonal coefficients.
It restores the original coordinate order before returning. To test
all six permutations of three points, run the
[projective regression check](norm_charts.gp) in this directory.

~~~sh
gp -fq norm_charts.gp
~~~

The expected output is `Verified 36 projective reductions`. Each
case checks both redCon and redbal against the original form.

## Adapting the routine

Use towerStart with a vector of fields beginning with bnfinit(x)
for the rational base. For each further level supply the image of
the preceding generator and the chosen square root in the new
power basis. The fields must be totally real. The routine uses
bnfinit for every level at which common4 searches for units.
solve3(s,a,b) seeks a pair $X,Y$ with $X^2-aY^2=b$ in field
number $s$. Pass nonzero algebraic coefficients as GP polmods.
solve4(s,a,b,c) seeks the four coordinates of the quaternary
form at the start of this section.

The implementation is a search method. Insufficient auxiliary
primes, insufficient floating-point precision, or hard integer
factorizations can stop it. A failure says nothing about
solubility. For costly factorizations, vary the seed of the
preceding equation, flip local roots using the bits of
`towerRootMask`, or try the other sign in $b_0+s$. It helps to
feed individual rational prime factors to addprimes before
factoring products of their ideals. Always check the final point
over the original field by exact substitution.
