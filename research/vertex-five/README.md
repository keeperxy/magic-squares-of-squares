# Excluding a vertex of denominator five

**Proposed computer-assisted proof, 2026-12-29. AI-generated,
unrefereed.** The unrestricted magic square problem remains open.

**Theorem.** In a magic square of nine distinct positive rational
squares, normalize the center root to 1. For the four opposite pairs
write $x_j^2=1+D_j,\ y_j^2=1-D_j$ where
$(D_a,D_b,D_c,D_d)=(a,b,a+b,a-b)$, and put
$$
 Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2.
$$
No product $\prod_j Z_j^{s_j}$, $s_j=\pm1$, has least positive
denominator 5. This includes every unit multiple of
$(\pm3\pm4\mathrm i)/5$.

There are two proofs here. The [aligned proof](aligned.md)
uses $\mathbb Q(\mathrm i,\sqrt{29})$ and a local division at two.
[Christian's independent dyadic argument](https://github.com/keeperxy/magic-squares-of-squares/blob/f962a5cda21033ac26a2580e4badeb2b2cebd196/research/hadamard/five-dyadic.md)
treats the two aligned quartics over a real biquadratic field.
The [exceptional triple](../free-support/vertex-17.md) for the
signed rank count therefore cannot occur in a grid.

The proof below uses the mixed projection of the
[fixed-vertex curve](../free-support/fixed-vertex.md#1-a-genus-one-quotient).
The vertex determines a quadratic polynomial over the Gaussian
rationals. Separating one factor of its reciprocal conjugate gives
an elliptic curve over a quartic field. We use two descents to bound
which local points can be divisions of global points at 2. This
isolates the projection of a degenerate grid on each of two curves.

## 1. Choosing the mixed pair

Clear denominators primitively and write $e$ for the integral
center root. Thus all $ex_j,ey_j$ are integers of joint gcd 1
with $e$. Each opposite pair has sum of squares $2e^2$, so $e$
is odd and its prime divisors are $1\bmod4$, since otherwise a
prime divides all the roots. All roots are odd. As in the
[Gaussian normalization](../hadamard/common-parts.md#2-denominators-and-a-norm-identity),
choose normalized roots $1\bmod4$ in $\mathbb Z_2$. Changing root
signs only inverts phases and multiplies them by units, so the
denominator question is unchanged. Assume that some product
$U=\prod_j Z_j^{s_j}$ has denominator 5. We have
$8\mid x_j-y_j$ by $x_j^2+y_j^2=2$ and the chosen signs, so
$Z_j\equiv U\equiv1\bmod4$ and $\Re U=-3/5$.

Write $W_j=Z_j^2$ so that $\Im W_j=D_j$. For $p^{k_p}\parallel e$
write $p=\pi_p\bar\pi_p$ with $\pi_p$ of odd real part. Since
$eZ_j$ is a Gaussian integer of norm $e^2$, we have
$$
 Z_j=\prod_{p\mid e}(\pi_p/\bar\pi_p)^{m_{pj}},\qquad
 |m_{pj}|\le k_p.
$$
The unit factor is 1 by reduction modulo 4. Fix a prime $p$ and
write $k=k_p$. The integral offset $e^2D_j$ is a unit at $p$
exactly when $|m_{pj}|=k$, by
$W_j-W_j^{-1}=2\mathrm i D_j$. Call this a full slot at $p$.
At least three slots are full, since any two vanishing integral
offsets modulo $p$ would make all four vanish, violating
primitivity. The signed sum of the four orders is zero at
$p\ne5$, forcing all four magnitudes to be $k$. The denominator
forces $5\mid e$. At 5 the signed sum has magnitude 1, forcing
the fourth magnitude to be $k-1$.
This includes the possibility of a zero order. The exceptional
slot is a corner. Indeed, the exceptional integral offset $e^2D_j$
vanishes modulo 5 and the others are units. If an edge vanished,
the other edge would be twice a corner up to sign, impossible
since all three units are squares modulo 5.

Interchanging $a,b$ and inverting the phase at $d$ if necessary,
take $b$ exceptional. Replacing $b$ by $-b$ inverts $Z_b$ and
exchanges $Z_c,Z_d$. The accompanying sign change
$(s_a,s_b,s_c,s_d)\mapsto(s_a,-s_b,s_d,s_c)$ preserves $U$.
Use it if needed to give the sign vector odd parity. Now the two
possibilities are
$$
\begin{array}{c|c|c}
 &s_b&\epsilon=s_as_c\\ \hline
 s_c=s_d & -s_a & s_as_d\\
 s_c=-s_d&  s_a &-s_as_d
\end{array}
$$
In both cases $s_bs_d=-\epsilon$. Reverse all four signs if needed
so that
$$
 U=(-3+4\mathrm i)/5=\mathrm i q,\qquad q=(4+3\mathrm i)/5.
$$
Set
$$
 V=Z_a^{s_a} Z_c^{s_c} Z_b^{-s_b} Z_d^{-s_d}.
$$
The orders of $Z_a^{s_a}Z_c^{s_c}$ are even everywhere, since
both slots are full. Hence $UV=H^4$ for a rational circle point $H$
by the phase factorization. Define
$$
 T=-\epsilon H^4,\qquad X=\epsilon\Re(UV)=-\Re T,\qquad
 Y=-\epsilon\Re(U/V)=\Re(U^2/T).
 \tag{1}
$$
This treats both choices of the relative edge signs. The sign of
$T/H^4$ is set by the pair $a,c$ in the new orientation.

Also $17\nmid e$. Otherwise all four slots are full there, so
$b/a,1+b/a,1-b/a$ are nonzero squares modulo 17. This is
impossible by the list $\{1,2,4,8,9,13,15,16\}$.

## 2. The two base values

Let $\beta=3/5$ and
$$
 v=\epsilon\Re V=\Im\big((-4+3\mathrm i)T/5\big),\qquad
 G(v)=1-2\beta v+2\mathrm i(\beta-v).
$$
We give the [mixed square-class argument](../free-support/vertex-norms.md#2-the-mixed-square-class)
in this specialization. Circle addition gives
$$
 a^2+2Xac+c^2=1-X^2,\qquad b^2+2Ybd+d^2=1-Y^2.
 \tag{2}
$$
Neither right side vanishes since the absolute offsets are distinct.
Divide the quadratic forms by their respective right sides, express
them in $a,b$ and subtract. The difference has a nonzero rational
isotropic vector, so its negative determinant is a square.
Multiplying by the square $(1-X^2)(1-Y^2)$ gives
[Long's mixed determinant](../four-prime-endpoints/README.md#2-a-square-from-the-two-mixed-pairs)
$$
 (1+X-Y)^2+4(1+X)(1-Y)=G(v)\overline{G(v)},
$$
using $X-Y=-2\beta v$ and $XY=1-\beta^2-v^2$.

Modulo 7 the norm is $6(\beta-v)^2$ since $2\beta^2=1$
there. All circle points are integral at 7 and 6 is a nonsquare,
so $v\equiv\beta$. Now $T=\pm1$ in the norm-one group of order
eight since it is a signed fourth power. Thus $T\equiv1\bmod7$.

We claim $G(v)/(-7)$ is a square in $J=\mathbb Q(\mathrm i)$.
The order of $G(v)$ at the inert prime 7 is exactly one, by
$v\equiv\beta$ there and $1-2\beta^2=7/25$. At an odd prime
other than 5 and 7 where $v$ is integral, $G(v)$ and its conjugate
cannot vanish together, again by $1-2\beta^2=7/25$. At a pole
of $v$ away from 5 its pole order is a multiple of four, since
$V=H^4/U$ has opposite Gaussian orders with that magnitude.
The smaller order of $G(v)$ and its conjugate then equals
the order of $v$. At 5 the pole order of $v$ is odd for the
same reason with $U$ of order $\pm1$, and the term $2\beta v$
dominates, giving even order. The square norm now gives even
orders for $G(v)/(-7)$ everywhere away from 2. At 2 it has odd
real part and even imaginary part. Gaussian factorization leaves
only a unit times a square, and a square of a dyadic Gaussian
unit also has odd real part and even imaginary part. This rules
out the unit class of $\mathrm i$ and proves the claim.

Since $G(\beta)=7/25$ and both $-1$ and $T$ are squares in
$J$, so is
$$
 f(T)=\frac{T G(v)}{G(\beta)}
     =\frac{(11-27\mathrm i)T^2+(25+30\mathrm i)T-29-3\mathrm i}{7}.
 \tag{3}
$$
Here we used $\bar T=1/T$. Hence $f^*(T)=T^2\bar f(1/T)$ is also
a square, where the bar on the polynomial conjugates its coefficients.

Use the following base values, both of which give nonzero squares
in (3). For $T_0=1$ the value is 1. For $T_0=-q^4$ one has
$v=117/125$ and $G(v)/G(\beta)=(5-6\mathrm i)^2/25$.
$$
\begin{array}{c|c|c|c}
 \epsilon&T&T_0&T_0\bmod 3\\\hline
 -1&H^4&1&1\\
 +1&-H^4&-q^4&-1
\end{array}
$$
Every rational circle point has an odd denominator and one
coordinate divisible by 4 in $\mathbb Z_2$. Its fourth power
is $1\bmod16$. At 3 its fourth power is 1 in the norm-one
group of order four. Also $q^4=-1\bmod7$. Consequently
$$
 T\equiv T_0\pmod{16},\qquad T\equiv T_0\pmod3,\qquad
 T\equiv T_0\equiv1\pmod7.
 \tag{4}
$$

We will prove $T=T_0$. Here is why that suffices. For $T=1$,
$X=-1$ forces $a=c$ by (2). For $T=-q^4$ we have
$(X,Y)=(-527/625,7/25)$. Substituting $c=a+b,d=a-b$ and
eliminating $a^2$ with $u=b/a$ gives
$u(8569u+11956)=0$ up to a nonzero constant. The nonzero
root requires
$$
 a^2=\frac{42294390336}{266749560625},
$$
of order $-1$ at 17. The zero root gives $b=0$,
$a^2=576/625$. Neither value gives a proper grid.

## 3. Separating a factor over a quartic field

Write $r,s$ for the roots of $f$, and let $t$ be a root of $f^*$.
Use the fields
$$
 J\subset F=J(t)\subset K=F(r)=F(r,s).
$$
Both steps have degree two. Write $\sigma$ for the involution of
$K/F$ and $S_0=\{2,3,5,7,13,17,29\}$. Throughout, a list of
rational primes specifies all places above them in the field in use.

The finite square-class computations are given here and in §§4–7.
The exact [PARI/GP certificate](verify.gp) checks all the dimensions
and local data. Run from the repository root with PARI/GP 2.17.3
or later.

~~~sh
gp -fq -s 256M research/vertex-five/verify.gp
~~~

For a number field $B$ put
$$
 A(B,S)=\{a\in B^\times/B^{\times2}: v(a)\text{ even outside }S\}.
$$
All dimensions are over $\mathbf F_2$. For a quadratic extension
$B'=B(\sqrt D)$, with $2$ in $S$ and $D$ an $S$-unit, the norm
maps $A(B',S)$ into $A(B,S)$. Its kernel consists of the image
of $A(B,S)$ in $B'$. Indeed if $N(y)=c^2$ then $y/c=z/\bar z$
by Hilbert 90 for this extension, so $[y]=[c/N(z)]$ in $B'$.
The latter representative has even orders downstairs outside $S$
because the extension is unramified there. The kernel of restriction
on $A(B,S)$ is generated by $D$. Norms must have trivial local
Hilbert symbol with $D$. For $d=\dim A(B,S)$ this gives
$$
 \dim A(B',S)\le 2d-1-
 \operatorname{rank}\big((a,D)_v\big)_{v\mid S,\ a\in\text{basis of }A(B,S)},
 \tag{5}
$$
interpreting the signs as bits.

The Gaussian integers give the initial basis consisting of
$\mathrm i,1+\mathrm i,3,7$ and both conjugate factors of
$5,13,17,29$. Put
$$
 D=\frac{(25+30\mathrm i)^2}{(11-27\mathrm i)^2}
       +4\frac{29+3\mathrm i}{11-27\mathrm i}.
$$
The respective extensions use $\bar D,D$. Indeed, these are the
discriminants of the monic polynomials for $1/t$ and $r$.

| Field | Places over $S_0$ | Hilbert rank for next step | Dimension of $A$ |
|---|---:|---:|---:|
| $J$ | 11 | 6 | 12 |
| $F$ | 15 | 5 | 17 |
| $K$ | 24 | | 28 |

Enlarging $S_0$ increases the bound by at most one per new place
in that field, by taking valuation parities. The script constructs
as many candidate $S$-units as the upper bound in each use of
$F,K$. It verifies directly that both each element and its inverse
are integral away from $S$, and that the local images over $S$
are independent. This proves completeness. In particular no class
group or regulator returned by `bnfinit` is assumed correct. The script
checks the integral bases by `nfcertify`. Local square classes are computed
by valuation parity and the unit group modulo the $(2v(2)+1)$-st
power of the prime ideal, modulo squares. This suffices by Hensel's
lemma.

**Claim.** $(T-t)/(T_0-t)$ is a square in $F$.

Its norm to $J$ is $f^*(T)/f^*(T_0)$, a square. Outside $2,5,7,17$
the ratio has even valuation. Indeed, the leading and constant
coefficients of $7f^*$ have norm $850=2\cdot5^2\cdot17$.
Its discriminant is $1325+1500\mathrm i$, of norm
$5^4\cdot13\cdot17\cdot29$. Thus outside $2,5,7,17$ the
root $t$ is a unit and the discriminant has order zero or one.

* At a ramified place the residue degree is one, so the square
  norm gives even order of the ratio directly.
* At an inert place the monic polynomial has unit discriminant
  and irreducible reduction. Thus $T-t$ is a unit for integral
  $T$. Otherwise its order is the order of $T$, a multiple of
  four. The same applies to $T_0$.
* At a split place the roots differ by a unit. A pole of $T$
  has order a multiple of four. For integral $T$ at most one
  factor of $f^*(T)$ vanishes in the residue field. Its order
  is even since $f^*(T)$ is a square and the leading coefficient
  is a unit. Apply this also to $T_0$.

At 17 both parameters are units because $17\nmid e$. At the
prime with $\mathrm i\equiv4\bmod17$, the leading and constant
coefficients of $7f^*$ have order one, and the middle coefficient
is a unit. The two roots have orders $-1,1$, so the ratio is a
unit. At the other prime the discriminant has order one and we
again use ramification and the square norm.

At 5 there are two places of $F$, each inert over $J$, and $t$
has orders $1,-1$. For either parameter the orders at the two
places are opposite multiples of four. Thus the parity of the
two orders of $T-t$ is either $(0,1)$ or $(1,0)$ in the indicated
order. The same holds for $T_0-t$, so the two ratio parities agree.

At 2 and 3 the ratio is locally square by (4), since
$v(T_0-t)\le0$ at 2 and $T_0-t$ is a unit at 3. At 7 at least one
of the two split places has $1-t$ a unit, so (4) gives squareness
there, and the norm gives it at the other. The matrix in
`ratio` imposes these local squares, equal parities at 5 and even
orders at the remaining places over $S_0$. It has rank 17 on
$A(F,S_0)$, proving the claim.

## 4. The elliptic curves and first descent

Put
$$
 w=(1-r)(1-s)(T_0-t),\qquad (e_1,e_2,e_3)=w(r,s,t).
$$
Consider the curve over $F$
$$
 E:\quad y^2=(x-e_1)(x-e_2)(x-e_3).
$$
At $x=wT$ the right side is
$w^4 f(T)(T-t)/(T_0-t)$ since $f(1)=1$. By §3 this gives
$P(T)\in E(F)$. In particular fix
$P_0=(wT_0,w^2\sqrt{f(T_0)})$. Write $B=(e_3,0)$.

We recall the 2-descent used below. Over $F$ the map
$$
 \delta:E(F)/2E(F)\hookrightarrow K^\times/K^{\times2},
 \qquad P\longmapsto [x(P)-e_1]
 \tag{6}
$$
is injective. Locally one uses $K\otimes_F F_v$, hence two components
at split places. Infinity maps to 1. At a root where the displayed
factor vanishes, use the product of its differences from the other
two roots. Indeed over the splitting field the three square roots
of $x-e_i$, with product $-y$, specify a half by the formula in §5.
Their Galois signs give the Kummer class for multiplication by 2.
Equivalently the Weil pairings with $(e_i,0)$ are represented by
$x-e_i$, whose divisor is twice $(e_i,0)-O$. The first two signs
determine the third by their product. In (6) these first two
components are conjugate, so one square class over $K$ records
both. More formally the Galois module $E[2]$ identifies with the
sign triples of product 1, which project isomorphically to the
first two signs. This gives (6) by the Kummer sequence and
restriction of scalars. The rule at a zero also follows by using a
local parameter and the curve equation.

In each calculation $S$ contains $S_0$ and the extra primes in §6.
All root differences are $S$-units. Then the image in (6) is in
$A(K,S)$. Outside $S$ a pole of $x-e_1$ is a common pole of the
three factors of equal order, and a zero affects just one factor.
Their product is a square in either case.

Here are the local spaces used in the certificate. Every order at
a prime ideal is normalized to have value group $\mathbb Z$.

* At a split place take the two classes $x-e_1,x-e_2$ in $F_v$.
  The image has dimension $2$ away from 2 and
  $2+[F_v:\mathbb Q_2]$ at 2, by the local group structure
  (an open formal subgroup and the full local 2-torsion).
  For odd places where all root differences have the same even
  order, translation and scaling by a square give unit differences.
  The two valuations must be even, and these unit classes have
  total dimension two. Elsewhere the script uses torsion and
  searches for local abscissas where the cubic is a square,
  until the proven dimension is reached. The random choices are
  seeded and every image used is checked.
* At a nonsplit place over $S$ the certificate only needs even
  valuation. All these places are odd. Put
  $a'=v(e_1-e_3)=v(e_2-e_3)$, $b'=v(e_1-e_2)$ in $K$.
  The script checks $a'$ even and $b'\ge a'$. For an abscissa in
  the base field $v(x-e_1)=v(x-e_2)=l$. For $l<a'$ all three
  orders coincide, forcing even $l$. If $l>a'$, then $b'>a'$.
  In every such case the extension is ramified and $4\mid a'$,
  as checked in the script. Now $2l+a'$ is the order of a
  base-field square, a multiple of four. This proves even $l$.
  The point $B$ has $l=a'$.

The linear system imposes these subspaces on $A(K,S)$ by taking
the kernel of the transpose of each local basis to get equations.
The resulting dimensions and spanning classes are as follows.
Here a **locally trivial class** means trivial at both places over 2.
We do not assume that any such nonidentity class comes from a
global point.

| $T_0$ | Dimension | Classes visible at 2 | Basis of locally trivial classes |
|---|---:|---|---|
| $1$ | 3 | $\delta(B),\delta(P_0)$ | $-1+8\mathrm i$ |
| $-q^4$ | 4 | $\delta(B),\delta(P_0)$ | $1+8\mathrm i,\ 17$ |

The product of the last two classes is represented in $K$ by
$49-8\mathrm i$. These assertions are checked by the ranks and
relations of the local images over $S$, where §3 proves injectivity
for global square classes in use. In particular the script checks
the two displayed visible classes are independent at 2.

There are two dyadic completions $F_v=\mathbb Q_2(\mathrm i)$
and both split in $K$. Write
$$
 \mathcal V=\prod_{v\mid2}E(F_v)/2E(F_v),\qquad
 \mathcal T=\text{image of }\prod_{v\mid2}E[2](F_v).
$$
The certificate works in the local square-class coordinates (6).
It checks $\dim\mathcal T=4$ and that adjoining $P_0$ raises this
to 5. Thus no local 2-torsion point other than zero is twice a
local point, so the 2-primary torsion at either place has exponent
two. The reduction of any local torsion point lies in
$\mathcal T$, and $P_0$ has infinite order. Adjoining just one component of
$P_0$ to the span of $\mathcal T$ and the diagonal $P_0$ raises
the dimension again to 6. This is equivalent to each component
of $P_0$ being nonzero modulo doubling and torsion at its place.

## 5. A second descent for a locally trivial class

Take one of the proposed nonidentity locally trivial representatives
$h\in F$ in §4, including the product in the second row. Suppose
$Q\in E(F)$ has $\delta(Q)=[h]$. We may take a generic such $Q$
by adding multiples of $2P_0$ and thus avoid finitely many zeros and
poles of functions used below.

Use the curve $C_h$ in projective coordinates $(u_1,u_2,u_3,W)$
on which the three expressions
$$
 hu_1^2+e_1W^2,\qquad hu_2^2+e_2W^2,\qquad u_3^2+e_3W^2
 \tag{7}
$$
are equal. The first two coordinates are exchanged by $\sigma$.
Thus $F$-rational coordinates mean $u_1\in K$, $u_2=\sigma u_1$,
$u_3,W\in F$. To lift $Q$, take $W=1$,
choose the first square root using (6) and its conjugate for
the second. The equation for $y$ supplies $u_3$ with
$y=-h u_1u_2u_3$. In homogeneous form the projection $\psi$ to
$E$ divides the common expression by $W^2$ and the ordinate
by $W^3$.

We give the local comparison behind the second descent. For each
place of $F$, and each reference point $D_0\in C_h(F_v)$, there
is an isomorphism
$$
 D\longmapsto R(D)-R(D_0)\quad\text{from }C_h\text{ to }E
 \quad\text{over }F_v,
 \qquad [2]R(D)=\psi(D).
 \tag{8}
$$
Indeed, geometrically put $z_1=\sqrt h\,u_1,z_2=\sqrt h\,u_2,z_3=u_3$
on $W=1$. The three square roots of $x-e_i$ are independent over
the geometric rational function field in $x$, by their simple
zeros. The intersection (7) is smooth by distinctness of the
$e_i$ (at infinity all $u_i$ are nonzero). It is irreducible
by this degree-eight description, and $\psi$ has degree four.
Direct doubling gives a half $R$ by
$$
 x(R)=x+z_1z_2+z_2z_3+z_3z_1,\qquad
 y(R)=-(z_1+z_2)(z_2+z_3)(z_3+z_1).
$$
This map has degree one. Its Galois conjugates differ by
translations by 2-torsion, proving (8).

For $d=e_2-e_3$ the script supplies $A,B'\in K$ satisfying
$A^2-h(B')^2=d$. Use the tangent forms
$$
 \ell_1=A u_3-hB'u_2-dW,\qquad
 \ell_2=\sigma(\ell_1),\qquad
 \ell_3=(u_1-u_2)/(e_1-e_2).
$$
Here $\sigma$ acts also on the coordinates. Each $\ell_i$ is
tangent to the conic obtained by omitting $u_i$. For $\ell_1$
this is the tangent at $(u_3,u_2,W)=(A,B',1)$, and for
$\ell_3$ use $(u_1,u_2,W)=(1,1,0)$. Put
$$
 \lambda(D)=[\ell_2(D)\ell_3(D)].
$$
This is independent of projective scaling and gives a class in
the same algebra as (6), with second component $\ell_1\ell_3$.

For points with nonzero evaluations,
$$
 \lambda(D)/\lambda(D_0)=\delta\big(R(D)-R(D_0)\big).
 \tag{9}
$$
Here is a divisor proof, component by component. Over an algebraic
closure two tangents on the same smooth conic have ratio a square,
since the divisor of the ratio is twice a difference of points on
a projective line. Compare $\ell_2,\ell_3$ with the tangents
$z_1+z_3,z_1+z_2$ at infinity, using their homogeneous forms.
It follows that $\ell_2\ell_3/W^2$ differs from
$x(R)-e_1=(z_1+z_2)(z_1+z_3)$ by a geometric square. Translating
$R$ by $-R(D_0)$ preserves that geometric square class because the
half-divisors of the two functions differ by a principal divisor
since the translated point differences have the same class in
$\operatorname{Pic}^0(E)$. The resulting ratio is therefore
a constant times a square over the component field. Indeed its
half-divisor is rational and geometrically principal, hence principal
over that field by descent of the one-dimensional space of functions
with that divisor. Using any common linear denominator nonzero at
$D,D_0$ in place of $W$ changes nothing. At $D_0$ the translated
abscissa has a double pole with square leading coefficient, so
the constant has class $\lambda(D_0)$. This proves (9).

If $D$ is global then $\lambda(D)\in A(K,S)$ when the extra
primes in §6 are included. To see this, work locally outside $S$
with primitive integral coordinates. The root differences and $h$
are units, and $A,B'$ and their conjugates are integral. The three
coordinates on each conic cannot all vanish in the residue field
by (7). If $\ell_1$ vanishes modulo the prime, its tangent meets
the smooth reduced conic only at the indicated point, so $W$ is a
unit. The identity
$$
 (A u_3-hB'u_2-dW)(A u_3-hB'u_2+dW)
     =h(B'u_3-Au_2)^2
$$
gives even order. The same applies to $\ell_2$. For $\ell_3$ use
$h(u_1-u_2)(u_1+u_2)=(e_2-e_1)W^2$ and the fact that $u_1,u_2$
cannot both vanish modulo the prime. This proves the support claim.

## 6. The affine systems

For each $h$, choose a local $D_0$ at every place over $S$.
By (9) a global candidate $\lambda$ must satisfy the same local
linear equations as in §4 **after adding the local bits of**
$\lambda(D_0)$, using additive notation for square classes.
At 2 take $W=0,u_3=1,u_1=1/\sqrt h,u_2=-u_1$ in the two split
coordinates. Thus $\psi(D_0)=O$ and (8)–(9) give the classes
of local halves of $Q$, up to local 2-torsion.

The script verifies the tangent norm identity by substitution.
The data in each row are four quartic-field coefficients $a,b,c,l$
listed in ascending powers of the root of
$z^4-2z^3-23z^2-36z+452$. The formula is
$$
 A+B'\sqrt h=(d+a+b\sqrt h)/(c+l\sqrt h).
$$
Only the checked identity and support are needed. For the other
local lifts the script either uses the same point at infinity at
a split place, or takes $W=1$ and searches for $u_3$ making
$(u_3^2+e_3-e_i)/h$ squares for $i=1,2$. At nonsplit places
$u_3$ is invariant and the lifts are conjugate. For an approximate
root $y$ of $x$ it checks $v(y^2-x)>2v(2y)$, giving error order
at least $v(y^2-x)-v(2y)$ by Hensel's lemma. Each evaluated
linear form has error order strictly greater than its own order
plus $2v(2)$, which certifies its square class.

In the following table the augmented kernel uses one extra variable
multiplying the column of local bits of $\lambda(D_0)$. Its slice at
zero is exactly the first descent space. A solution of the affine
system needs last coordinate one.

| Base $T_0$ | $h$ | Primes added to $S_0$ | First dimension | Augmented dimension |
|---|---|---|---:|---:|
| $1$ | $-1+8\mathrm i$ | 397 | 3 | 4 |
| $-q^4$ | $1+8\mathrm i$ | 61, 397, 711757 | 4 | 4 |
| $-q^4$ | $17$ | 61, 257, 1742413 | 4 | 4 |
| $-q^4$ | $49-8\mathrm i$ | 61, 33773, 19771126573614029 | 4 | 4 |

For the negative base there are no affine solutions in any row.
This excludes every nonidentity locally trivial class from $E(F)$.
For the positive base the system permits the extra class. We only
need the resulting restriction on its halves at 2.

## 7. Saturation and the formal direction

Let $\mathcal M=\prod_{v\mid2} E(F_v)$ modulo its torsion,
a free $\mathbb Z_2$-module of rank four by the local group
structure. Its reduction modulo two is $\mathcal V/\mathcal T$.
For each row of §6 let $\mathcal W\subset\mathcal V$ be the image
of the augmented kernel at the two dyadic places, **including**
the extra column in this evaluation, with $\mathcal T$ added.
The certificate computes
$$
 \dim\mathcal W=6\quad(T_0=1),\qquad
 \dim\mathcal W=5\quad(T_0=-q^4).
 \tag{10}
$$

Suppose $R\in\mathcal M$ and a nonzero integer multiple of $R$
comes from $E(F)$. We claim that $R$ reduces into
$\mathcal W/\mathcal T$.
Indeed $B,P_0$ generate the image of the global group modulo
doubling unless the extra class in the positive case is realized.
This follows by subtracting their classes in §4 and applying §6.
If there is no such class, $P_0$ alone generates the image
modulo torsion over $\mathbb Z_2$ and its reduction is nonzero. Here and below
one may take the $\mathbb Z_2$-span, using finite generation
of $E(F)$ and Nakayama's lemma.

If the extra class occurs, take $Q$ as in §5. Now $P_0,Q$
generate over $\mathbb Z_2$ modulo torsion. The local half of $Q$
in $\mathcal M$ has reduction in the affine part of (10) by (9).
This reduction and that of $P_0$ are independent. Indeed the
homogeneous kernel gives just the span of $P_0$ modulo
$\mathcal T$, and the extra column raises its dimension by one.
Thus $P_0,Q/2$ span a direct summand by independence modulo
two. The same direct summand argument applies to $P_0$ alone
when there is no extra class. This proves the assertion about
division, without any requirement that a global lift of the
extra class exist.

Suppose now $T\ne T_0$. Write $\pi=1+\mathrm i$ and normalize
both dyadic orders by $v(\pi)=1$. Then $v(T-T_0)=2m$ for the
same integer $m\ge4$ at both places. Indeed (4) gives the bound.
Then $\Im(T/T_0)$ is nonzero and the circle equation
gives $1-\Re(T/T_0)=\Im(T/T_0)^2/(1+\Re(T/T_0))$, of strictly
larger order than the imaginary part. The latter is rational,
of even order in this normalization.

There is one more consequence of §3. Apply an extension of complex
conjugation on $J$ to the square $(T-t)/(T_0-t)$ over $F$,
sending $t$ to $1/r$. This gives
$$
 \frac{T_0}{T}\frac{T-r}{T_0-r}\in K^{\times2}.
$$
The first factor is already a square in $J$. Hence (6) gives
$$
                P(T)-P_0\in 2E(F)
 \tag{11}
$$
for either global sign of $P(T)$.

At each dyadic place set $j=-v(w)$, $c_0=\pi^j$ and use
$$
 x'=c_0^2(x-e_3),\quad y'=c_0^3 y,\qquad
 A'=c_0^2(e_3-e_1),\quad B''=c_0^2(e_3-e_2).
$$
The equation is $y'^2=x'(x'+A')(x'+B'')$. The checked data
for the two places, up to interchanging the last two columns, are

| $j$ | $v(A')$ | $v(B'')$ |
|---:|---:|---:|
| 2 | 1 | 2 |
| 1 | 3 | 0 |

All $v(T_0-r),v(T_0-s),v(T_0-t)$ are nonpositive. Their sum
is $-j$ since $f(T_0)$ is a dyadic unit. Thus the base coordinates
are integral and $v(y'_0)=j$. Choose the sign of $P(T)$ so that
$y'/y'_0$ is near 1. The square of this ratio is a product of
three factors $1+(T-T_0)/(T_0-r_i)$ for $r_i=r,s,t$, hence
$y'/y'_0\equiv1\bmod\pi^{2m-2}$. For now, make this choice
locally and call the point $P_v$.

The line for subtracting $P_0$ has slope of order
$(j+2)-(j+2m)=2-2m$. Thus $P_v-P_0$ has formal parameter
$z'=-x'/y'$ of order $2m-2$, by the addition law. On
$\pi^n\mathcal O$, $n\ge2$, multiplication by 2 on this formal
group is bijective onto $\pi^{n+2}\mathcal O$. Indeed its integral
power series is $2z'+O(z'^3)$ by the odd inverse, so after
dividing by 2 the higher terms give a strict contraction in solving
for a preimage. Dividing $m-2$ times gives a point of parameter
order 2 at each place.

We must justify using a common sign at both places. If the local
choices were opposite for a global $P(T)$, take a global half of
$P(T)-P_0$ by (11). Its local reductions modulo doubling and
torsion would be zero at one place and the class of $P_0$ at the
other. Indeed $P_v-P_0$ is locally divisible by at least 4, while
$-P_v-P_0=-(P_v-P_0)-2P_0$. This contradicts §4, since the
global image modulo doubling and local torsion is contained in the
span of the diagonal $P_0$ and each of its components is nonzero.
Thus we can choose a global sign with $P(T)=P_v$ at both places.

The divided point of parameter order 2 satisfies $v(x')=-4$. From
$z'^2(x'+A')=x'/(x'+B'')$ the first Kummer coordinate is
the class of $1+B''/x'$, and the second is the class of
$1+A'/x'$. Each is trivial for a positive-order coefficient
and is the class of 5 for a unit coefficient, since a unit times
$\pi^4$ is congruent to 4 modulo $\pi^5$. This is precisely
the vector computed in the certificate. It raises the dimensions
in (10) to 7 and 6 respectively, contradicting the division
assertion. Consequently $T=T_0$ and the final calculation in §2
proves the theorem.
