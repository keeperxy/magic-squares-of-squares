# Boundary signs for a side carrying both primes

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

This supplies the component argument for the [fixed curves](../double-reduction/)
in the [double-support problem](../partial-double-support/).
It uses the two expansions of a logarithm from the
[Runge argument for two sides](../asymmetric-sides/runge.md#3-comparing-the-two-axes).
If one sign is missing, the two expansions at degree $(2a,d+2c)$
give a term of absolute value three on one side and an average of
signs on the other. The proof controls the remaining terms, including
the coincidence at $d=4c$.

## 1. Statement

Let $a,b,d>0$, $c\ge0$ be integers, with
$$
 \gcd(a,b)=\gcd(c,d)=1,\qquad
 0<a/b\le1/2,\qquad 0\le c/d\le1/2 .
$$
Put $m=\mu^2$ for a fixed nonzero real algebraic $\mu$ and fix
$\epsilon=\pm1$. Substituting
$$
 v=U^b,\qquad u=V^d,\qquad X=\mu U^aV^c
$$
in $u^2+v^2=(1+\epsilon X^2)(1+\epsilon(uv/X)^2)-6\epsilon uv$
gives the curve
$$
\begin{aligned}
 F_m(U,V)={}&(1-U^{2b})(1-V^{2d})\\
 &+\epsilon\big(m U^{2a}V^{2c}
      +m^{-1}U^{2(b-a)}V^{2(d-c)}-6U^bV^d\big)=0 .
\end{aligned}                                                   \tag{1}
$$
Work on geometrically irreducible components, closed in
$\mathbf P^1\times\mathbf P^1$.

**Boundary theorem.** If $c>0$, both statements below hold on
**each** component with both coordinates nonconstant.

* $u$ takes both values $1,-1$ on the union of $U=0$ and $U=\infty$.
* $v$ takes both values $1,-1$ on the union of $V=0$ and $V=\infty$.

The points in this statement are smooth, so they also give places on
the normalization. There is no real-point hypothesis. Constant-coordinate
components have $u^2=1$ or $v^2=1$ and are classified below.
If $c=0$ then $d=1$, and both signs of $u$ occur already at $U=0$
on the unique component, apart from one factored case excluded by the
finite orders in the problem (§4).

**Consequence.** For each fixed choice of the above data the points
with the two prescribed prime supports are effectively bounded (§5).
The primes and orders can vary. With the real bounds of the grid,
for absolute logarithmic height $H$ we get
$$
             \log(p^kq^\ell)\le400(4bd)^9(1+H(\mu)).
$$
The [height calculation](height.md#4-substitution-of-the-reduction-bounds)
also gives the result after inserting the bounds from the fixed-curve
reduction. This does not exclude individual grids or control unbounded
slopes and coefficients independently of that reduction.

## 2. Both slopes strictly between zero and one half

All four corner coefficients of the bidegree $(2b,2d)$ box of (1)
are nonzero. The same holds for each factor in its own box, by
multiplication at the four corners. On the two edges $U=0,\infty$
the roots satisfy $V^{2d}=1$, and on $V=0,\infty$ they satisfy
$U^{2b}=1$. These roots are simple on each edge, so each belongs
to a unique component and the vanishing coordinate (or its inverse)
is a local parameter there. These boundary facts hold also at the
half-slopes when $c>0$.

Let $C$ be an irreducible factor with both coordinates nonconstant,
and put
$$
 S=\{\zeta:C(0,\zeta)=0\},\qquad T=\{\xi:C(\xi,0)=0\}.
$$
Then $|S|=\deg_V C>0$ and $|T|=\deg_U C>0$. Write
$\langle\ \rangle_S,\langle\ \rangle_T$ for averages over these
sets. For $i,j>0$ set
$$
 L_{ij}=[U^i V^j]\log(C(U,V)/C(0,0)).
$$
The formal roots $V_\zeta(U)$ and $U_\xi(V)$ through the edge
points give
$$
 L_{ij}=-\frac1j[U^i]\sum_{\zeta\in S}V_\zeta(U)^{-j}
       =-\frac1i[V^j]\sum_{\xi\in T}U_\xi(V)^{-i}.              \tag{2}
$$
Indeed $C(U,V)/C(U,0)$ is the product of $1-V/V_\zeta(U)$,
and the omitted factor contributes no mixed terms. The other
factorization gives the second equality.

By (1) the first change in $V_\zeta$ is
$$
 V_\zeta(U)=\zeta\left(1+\frac{\epsilon m\zeta^{2c}}{2d}U^{2a}
                    +O(U^{2a+1})\right).
$$
Consequently
$$
 L_{2a,j}=\frac{\epsilon m}{2d}\sum_{\zeta\in S}\zeta^{2c-j},
 \qquad \frac{|S|}{d}=\frac{|T|}{b}.                            \tag{3}
$$
The second identity uses the transposed expansion at $j=2c$.

### The mixed coefficient at $j=d+2c$

Write $\alpha=a/b$, $D=d/(2c)>1$ and $J=d+2c<2d$.
We claim that
$$
\begin{aligned}
 \langle\zeta^d\rangle_S={}&3\epsilon\langle\xi^b\rangle_T
    +\mathbf 1_{D=2}\,m^{-2}\langle\xi^{-4a}\rangle_T+E,\\
 E={}&\begin{cases}
 \displaystyle\frac{(\epsilon m)^D}{D+1}
  \binom{\alpha D-1}{D}\langle\xi^{2aD}\rangle_T,
                              &D\in\mathbf Z,\\
 0,&D\notin\mathbf Z.
 \end{cases}
\end{aligned}                                                   \tag{4}
$$

For the calculation at $\xi$, put $z=(U_\xi(V)/\xi)^{2b}-1$. Modulo
$V^{2d}$ its equation is
$$
 z=P(1+z)^\alpha+Q(1+z)^{1/2}+R(1+z)^{1-\alpha},
$$
where
$$
 P=\epsilon m\xi^{2a}V^{2c},\qquad
 Q=-6\epsilon\xi^bV^d,\qquad
 R=\epsilon m^{-1}\xi^{-2a}V^{2d-2c}.
$$
One may first solve formally in the independent variables $P,Q,R$,
then substitute. In $(1+z)^{-\alpha}$ the only monomials that can
reach degree $J$ in $V$ are
$$
 PQ,\qquad R\ \ (D=2),\qquad P^{D+1}\ \ (D\in\mathbf Z).
$$
Indeed $Q^2,PR$ already have degree $2d$ and $R$ has degree above
$d$. The coefficient of $PQ$ is
$-\alpha(\alpha+1/2)+\alpha(\alpha+1)=\alpha/2$, and that of $R$
is $-\alpha$. With $Q=R=0$, Lagrange inversion for
$z=P(1+z)^\alpha$ gives
$$
 [P^n](1+z)^{-\alpha}
   =-\frac{\alpha}{n}[t^{n-1}](1+t)^{\alpha(n-1)-1},\qquad n\ge1 .
$$
Indeed $n$ times the left side is the formal residue of
$P^{-n}\,d(1+z)^{-\alpha}$, in which one substitutes
$z=t$, $P=t/(1+t)^\alpha$.
Thus the $PQ$ contribution to $-\xi^{-2a}[V^J](1+z)^{-\alpha}/(2a)$
is $3m\xi^b/(2b)$. Including the other two terms in (2), then
dividing by $\epsilon m|T|/(2b)$ and using (3), gives (4).

For integral $D$ the binomial coefficient in (4) has absolute value
at most one. In fact for $y=\alpha D$ and $r=\lfloor y\rfloor$,
the product of $|y-k|$ for $1\le k\le r$ is at most $r!$, and the
rest through $D$ has product at most $(D-r)!$. In particular if
$m\le1$ then $|E|\le1/(D+1)$, also valid when $E=0$.

### Excluding a single sign on two opposite edges

Suppose $v=\tau$ for one sign $\tau$ at all points of $C$ over
$V=0,\infty$. Simultaneous inversion replaces $m$ by $m^{-1}$,
since
$$
 U^{2b}V^{2d}F_m(U^{-1},V^{-1})=F_{m^{-1}}(U,V).
$$
It preserves the sign hypothesis. Choose the orientation with
$m\le1$. Now $\langle\xi^b\rangle_T=\tau$ and
$|\langle\zeta^d\rangle_S|\le1$. In (4) the difference of the
first terms has absolute value at least two. This forces $D=2$,
so $(c,d)=(1,4)$.

Here (1) is even in $V$. The reflection $V\mapsto -V$ preserves
$C$ because it fixes a point $(\xi,0)$ on $C$ and that point is
smooth on (1). Thus $S$ is a union of pairs $\{\zeta,-\zeta\}$.
Since $|T|\le b$, (3) gives $|S|=2$ or $4$.

* If $|S|=2$, both elements have the same fourth power. Apply
  (4) with $U,V$ exchanged, still with $m\le1$. The same estimate
  forces $b/(2a)=2$. This estimate needs the single sign only
  on the edge at zero in the chosen orientation.
* If $|S|=4$, then $T$ consists of all $b$ roots of $\xi^b=\tau$.
  Both averages of $\xi^{\pm4a}$ vanish unless $b\mid4a$.
  Vanishing contradicts (4), so $b=4,a=1$ by coprimality and
  $0<a/b<1/2$.

Thus both slopes are $1/4$. In (4) the two powers
$\xi^{\pm4a}$ both equal $\tau$, and the binomial coefficient
divided by $D+1$ is $1/8$. It follows that
$$
 \left|3\epsilon+m^{-2}+m^2/8\right|\le1 .
$$
Apply (4) again to the inverted component, now using the sign on
$V=\infty$. This gives $|3\epsilon+m^2+m^{-2}/8|\le1$.
For $\epsilon=1$ this is impossible. For $\epsilon=-1$ the first
inequality gives $m^{-2}\le4$, while the second requires
$m^2+m^{-2}/8\ge2$, contradicting $m\le1$.

This proves the assertion for $V=0,\infty$. Interchanging the two
coordinates proves it for $U=0,\infty$.

## 3. Half-slopes and constant components

For $c>0$ a component $V=\zeta$ occurs exactly when
$$
 2a=b,\qquad \zeta^{2d}=1,\qquad
 \zeta^{d-2c}=1,\qquad m+m^{-1}=6.                              \tag{5}
$$
Indeed set $U=0$ first, then compare the three remaining powers
of $U$ in (1). When they agree, the condition is
$w+w^{-1}=6$ for $w=m\zeta^{2c-d}$. The roots $3\pm2\sqrt2$
are positive, giving (5). The criterion for $U=\xi$ is the
transpose. In the positive quadrant only the constant $1$ is
possible, and both sorts of lines are excluded by the nonzero
orders of $u,v$.

Suppose $2a=b$. Write $y=U^b$ and
$$
 H=mV^{2c}-6V^d+m^{-1}V^{2d-2c}.
$$
Equation (1) becomes
$$
              (1-y^2)(1-V^{2d})+\epsilon y H=0 .                \tag{6}
$$
If also $2c=d$, then $H=(m+m^{-1}-6)V^d$. A zero coefficient
leaves just the constant-coordinate lines. Otherwise at each
$V^d=\pm1$ one must have $U=0$ or $\infty$, and vice versa.
Both projections of a component with nonconstant coordinates
are surjective onto $\mathbf P^1$, which proves both assertions.

Let $0<2c<d$. For either prescribed sign of $V^d$ some root
$\zeta$ of that sign has $H(\zeta)\ne0$. In fact a zero would
require $\zeta^{d-2c}=1$ as in (5), with $d-2c<d$. Above that
$\zeta$ equation (6) forces $U=0$ or $\infty$. This gives both
signs on the $U$ edges of every component under consideration.

For the other edges we show that (6) is irreducible over
$\mathbf C(V)$ as a quadratic in $y$. Its discriminant divided
by four is
$$
                  B=(1-V^{2d})^2+H^2/4 .
$$
Inverting both coordinates as before, take $m\le1$. A rational
square root would be a polynomial with constant term chosen as
one, degree $2d$ and leading coefficient $\pm1$. But modulo
$V^{2d+1}$ its expansion is
$$
               -V^{2d}+\sum_{n\ge0}\binom{1/2}{n}H^{2n}/4^n.
$$
At $V^{2d}$ the first terms give $-1+(36+2)/8=15/4$. For
$n\ge2$ the only possible further contributions are
$m^{2n}$ in $H^{2n}$ when $2nc=d$, and
$-12n m^{2n-1}$ when $2c(2n-1)=d$. Indeed the largest power in
$H$ together with even one smallest power already reaches $2d$,
as do two middle powers. Each possibility occurs at most once.
After including the binomial factors their combined absolute
value is at most $1/16+12\cdot2/4^2<2$, using
$|\binom{1/2}{n}|\le1$ and the decrease of $n/4^n$.
This is incompatible with the leading coefficient $\pm1$.

Thus after removing any constant-$V$ factors there is only one
component in $(y,V)$ dominating the $V$-line. It contains both
$(1,0)$ and $(-1,0)$, since the coefficient $1-V^{2d}$ is a
unit at zero. Under the finite map $(U,V)\mapsto(U^b,V)$ each
projective component with nonconstant $V$ maps onto this curve.
Hence each has both signs of $v$ already at $V=0$. This finishes
the case $2a=b$. The case $2c=d$ follows by exchange.

## 4. Zero second slope

Here $d=1$. Equation (1) is a primitive quadratic in $V$ over
$\mathbf C[U]$, since its linear coefficient is $-6\epsilon U^b$
and its constant coefficient is one at $U=0$. The discriminant
divided by four is
$$
 B_0=1+6U^{2b}+U^{4b}
       +\epsilon(1-U^{2b})(mU^{2a}-m^{-1}U^{2b-2a}).           \tag{7}
$$

In the arithmetic application $\mu=X/U^a$ has positive order $h$
at any extension of the chosen place over $q$, because $U^b=v$
is a unit there. The reduction of $mB_0$ at this place is
$-\epsilon U^{2b-2a}(1-U^{2b})$. Its nonzero roots have odd
multiplicity $q^{\operatorname{ord}_q(2b)}$. A polynomial square
over $\overline{\mathbf Q}$ would have a square root integral at
the place by multiplicativity of the coefficient maximum, and
would reduce to a square. Thus (7) is nonsquare and (1) is
geometrically irreducible. At $U=0$ both $V=\pm1$ are smooth.

For completeness one can classify (7) even without the order
hypothesis. As in §3 a square root would be a polynomial with
constant one, degree $2b$ and leading coefficient $\pm1$.
Assume $m\le1$ by inversion. For $2a<b$ the coefficient at
$U^{2b}$ in the formal square root is
$$
 \frac{13}{4}
  +\begin{cases}
   \displaystyle\binom{1/2}{b/a}(\epsilon m)^{b/a},&a\mid b,\\
   0,&a\nmid b.
   \end{cases}
$$
Indeed $6U^{2b}$ gives three and the cross term of the two
lower powers gives $1/4$. The remaining term has magnitude at
most one. For $2a=b$ the square root would have to be
$1+rU^b+sU^{2b}$ with $s=\pm1$. Comparing coefficients gives
$2r=\epsilon(m-m^{-1})$, $2rs=-2r$, $r^2+2s=6$, so $s=-1$
and $m+m^{-1}=6$. In this case (1) factors as
$$
 (1-V)\big((1-U^{2b})(1+V)+\epsilon U^b(m-m^{-1}V)\big).
$$
The second factor is primitive linear in $V$, since the difference
of its two coefficients is $6\epsilon U^b$. Both possible $m$
are algebraic units, excluding this case when $h>0$.

## 5. Using the places

Take $K=\mathbf Q(\sqrt2)$ and positive norm-one $X,u,v\in K$
with no finite support away from the distinct split primes $p,q$.
At chosen places suppose their respective orders are
$$
 \begin{array}{c|ccc}
        & X & u & v \\ \hline
 p      & g & 0 & 2k \\
 q      & h & 2\ell & 0
 \end{array}
 \qquad 0<g<2k,\qquad 0<h<2\ell ,
$$
with the opposite orders at the conjugate places. In the grid one
has $g\le k$ and $h\le\ell$. Both primes are odd.
Since $X$ and $uv/X$ have positive orders at the chosen
places, the original equation gives
$$
 u\equiv\sigma\pmod p,\qquad v\equiv\tau\pmod q
$$
for signs $\sigma,\tau$. Each congruence holds at **both** places
over its prime, by conjugation and norm one. Fix the two signs.

On any component through such a point choose a place over
$U=0$ or $\infty$ with $u=-\sigma$. This is possible by §§2–4.
At this place the two functions
$$
 z=U^{\pm2a},\qquad w=\frac1{u+\sigma},                         \tag{8}
$$
have a common pole of order $2a$. Use the negative exponent at
zero and the positive exponent at infinity. At $U=0$ the expansion
in §2 gives the order for $2a<b$, also when $c=0$. For $2a=b$
the coefficient at $U^b$ is proportional to $H(\zeta)$ in (6).
If it vanished then $V=\zeta$ would be a whole component, the
unique one through that smooth point. At infinity use simultaneous
inversion, which preserves the sign and the order of $u+\sigma$.

Both functions are finite at the arithmetic point. At every finite
place at least one value is integral. In fact if $z$ is nonintegral
the place lies over $p$, where $u+\sigma$ reduces to $2\sigma$.
For $c>0$ the theorem also gives the transposed choice
$$
 z=V^{\pm2c},\qquad w=\frac1{v+\tau},                          \tag{9}
$$
with common pole order $2c$ and the same integrality property.

Put $T_U=\max(|U|,|U|^{-1})$ and likewise $T_V$ at the given
real embedding. These maxima do not change under any embedding,
since $U^b,V^d$ belong to $K$ and are taken to themselves or their
reciprocals. Put $T=T_U$ for (8) and $T=T_V$ for (9).
For $L=4bd$ and absolute logarithmic Weil height $H$, the
[plane-curve calculation](height.md) gives
$$
 \log(p^kq^\ell)\le H(u)+H(v)
      \le 100 L^9\big(1+H(\mu)+\log T\big).                    \tag{10}
$$
In the [fixed-curve reduction](../double-reduction/) one has
$T_U,T_V\le16$, so (8) alone suffices. In particular
$$
         \boxed{\log(p^kq^\ell)\le 400(4bd)^9(1+H(\mu)).}       \tag{11}
$$
The height estimate applies even at singular arithmetic points.
Bounding $H(u),H(v)$ bounds $u,v$ effectively in the quadratic
field, and their roots and $X$ then have only finitely many choices.

### Without a real bound from the grid

For $c>0$ use the smaller of $T_U,T_V$. Divide (1) by the corner
monomial obtained by choosing the larger of $1,|U|^{2b}$ and the
larger of $1,|V|^{2d}$ in absolute value. Every other monomial
loses a factor of at least $T$, since its exponent differs in at
least one coordinate. Thus $T\le9+m+m^{-1}$. Also
$\mu^{bd}=X^{bd}v^{-ad}u^{-bc}$ is norm one in $K$, so
$|\log m|\le4H(\mu)$. Consequently (10) gives the bound (11)
with $500$ in place of $400$.

For $c=0$, $\mu^b=X^b/v^a\in K$ has order $bh>0$ over $q$.
Thus only finitely many $q$ and orientations are possible for fixed
$\mu$. For $T=T_U\ge2$, rearranging (1) and dividing by
$|1-U^{2b}|(1+u^2)$ gives
$$
       \frac{|1-u^2|}{1+u^2}\ll_{m}T^{-2a}.
$$
Indeed the three powers $2a,b,2b-2a$ all lie in $[2a,2b-2a]$.
For sufficiently large $T$ this gives $1/2<u<2$ and
$0<|\log u|\ll_m T^{-2a}$. Write
$$
             u=\gamma^{2\ell}(3+2\sqrt2)^n
$$
where $\gamma>0$ has norm one and orders $1,-1$ at the two
places over $q$, and is a unit elsewhere. Take a generator of
the chosen prime in $\mathbf Z[\sqrt2]$ divided by its conjugate,
adjusting the sign. The remaining totally positive unit is a
power of $3+2\sqrt2$. Then $|n|\ll_\gamma 1+\ell$.
The [Baker–Wüstholz theorem](https://doi.org/10.1515/crll.1993.442.19),
in the [form stated by Wüstholz, §5, pp. 5–6](https://assets.cambridge.org/97805218/07999/excerpt/9780521807999_excerpt.pdf#page=5),
applied to the nonzero linear form
$2\ell\log\gamma+n\log(3+2\sqrt2)$ gives
$\log|\log u|\ge-C_\gamma\log(2+\ell)$ effectively.
Hence $\log T\ll_{m,a,\gamma} \log(2+\ell)$, including bounded
$T$ after increasing the constant. Now (10) bounds
$\ell\log q$ by an effective constant times $\log(2+\ell)$,
first bounding $\ell$ and then both heights. This last use of
logarithmic forms is unnecessary for the grid.
