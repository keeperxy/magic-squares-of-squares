# Denominator seventeen via the reciprocal mixed projection

**2026-12-29. Proposed computer-assisted proof, AI-generated and
unrefereed.** The general magic square problem remains open.

**Theorem.** In a magic square of nine distinct positive rational
squares, normalize the center root to 1 and use the four phases
$Z_j$ below. No signed product $\prod_j Z_j^{s_j}$, $s_j=\pm1$,
has least positive denominator 17. There is no restriction on the
other primes or their exponents in the center.

This proof is independent of the [real quadratic descent](README.md)
at 17. It uses the [mixed square class](../free-support/vertex-norms.md#2-the-mixed-square-class)
and the [denominator-five descent](../vertex-five/README.md).
Here we take the reciprocal parameter. For one of its two base values
we also need a reciprocity equation and the precise local 2-torsion
terms of a global half. The [certificate](mixed.gp) uses PARI/GP
2.17.3 or later. Run from the repository root with

~~~sh
gp -fq -s 256M research/vertex-seventeen/mixed.gp
~~~

## 1. Normalization and the two base values

Use the [signed normalization](../hadamard/common-parts.md#2-denominators-and-a-norm-identity).
For offsets $(a,b,c,d)=(a,b,a+b,a-b)$ put
$$
 x_j^2=1+j,\qquad y_j^2=1-j,\qquad
 Z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2,\qquad W_j=Z_j^2.
$$
Choose roots $1\bmod4$ in $\mathbf Z_2$. Changing root signs
only inverts phases and multiplies them by units. Thus the existence
of a product of the given denominator is unchanged. We have
$\Im W_j=j$, and every phase is $1\bmod4$.
Up to reversing all four signs a product of denominator 17 is
$$
 U=\prod Z_j^{s_j}=(-15+8\mathrm i)/17,\qquad K_s=161=7\cdot23.
$$
Indeed $15^2+8^2=17^2$ gives all primitive choices up to units and
conjugation. The product $L$ of the four outer root gcds satisfies
$7\mid L\mid161$ by the [common divisor theorem](../hadamard/common-parts.md#1-statement).
In fact $L=161$ by the [vertex norm test](../free-support/vertex-norms.md#1-statement).
The only eligible column for $K_s/L$ is 23, and
$(-23/17)=-1$ in Legendre notation.

Write $e$ for the primitive integral center root. At $p^k\parallel e$
the absolute Gaussian orders of $Z_j$ are at most $k$, with at
least three equal to $k$. Indeed the corresponding integral offsets
$e^2j$ are units exactly at those full slots, and if two vanished
modulo $p$ all would vanish. The signed sum of the orders is zero
away from 17 and $\pm1$ there. Thus the rows are full away from 17
and precisely one slot at 17 has magnitude $k-1$. In particular
$5\nmid e$, since in a full row modulo 5 the two corner offsets
after clearing denominators would be nonzero squares, hence equal
up to sign, forcing a zero edge.

For any two everywhere full slots the ratio of their phases is a
square on the rational circle. This follows by halving the even
exponents in the signed normalization. Hence the ratio of their
$W$'s is a fourth power. At $q=7,23$ one corner offset vanishes
and the other is $\pm1$ modulo $q$, since $q\mid L$. Both edges
are $\pm1$. The squared phases at offsets 0 and $\pm1$ are
respectively $\pm1$ and $\pm\mathrm i$. Their ratio cannot be
a fourth power in the norm-one group of order $q+1=8,24$.
Consequently the exceptional slot is a corner, and it is the
vanishing corner at both primes.

Exchange $a,b$ and negate $d$ if necessary to make $b$ exceptional.
Negating $b$ exchanges $c,d$ and replaces the signs by
$(s_a,-s_b,s_d,s_c)$, preserving $U$. Use this to achieve
$s_as_bs_cs_d=-1$. Put
$$
 \epsilon=s_as_c=-s_bs_d,\quad
 V=Z_a^{s_a}Z_c^{s_c}Z_b^{-s_b}Z_d^{-s_d},\qquad
 T=-\epsilon/(UV).
$$
Since $a,c$ are full, $UV=(Z_a^{s_a}Z_c^{s_c})^2$ is a fourth
power on the rational circle. At 7 and 23 we have $W_a=W_c=\pm
\mathrm i$, so $T\equiv1$ at both primes. Define
$$
 T_0=1\quad(\epsilon=-1),\qquad
 T_0=-U^{-4}\quad(\epsilon=1).
$$
This gives $T/T_0$ a fourth power on the rational circle and
$$
                     T\equiv T_0\pmod{16,\ 3,\ 5,\ 7,\ 23}.       \tag{1}
$$
Indeed circle fourth powers are $1\bmod16$ since one coordinate
is divisible by 4 at two. At 3 and 5 the unit circle groups in
the residue algebras have order four, and $U^4=-1$ modulo 7 and 23.

Set $J=\mathbf Q(\mathrm i)$, $\beta=15/17$ and
$v=\epsilon\Re V=-\Re(TU)$. The mixed square class cited above,
with both arguments simultaneously negated if necessary (which
conjugates the Gaussian value), gives
$$
 G(v)=1-2\beta v+2\mathrm i(\beta-v)\in161 J^{\times2}.
$$
Since $G(\beta)=-161/289$ and $T$ is a square in $J$, both
$f(T)$ and $f^*(T)$ are squares there, where
$$
 f(T)=\frac{TG(v)}{G(\beta)}
 =\frac{(361+135\mathrm i)T^2-(289+510\mathrm i)T+89+375\mathrm i}{161},
 \qquad f^*(T)=T^2\bar f(1/T).
$$
Here the bar conjugates coefficients. The corresponding base values
are $f(1)=1$ and $f(-U^{-4})=((750+9937\mathrm i)/4913)^2$.

It suffices to show $T=T_0$. Indeed put $X=-\Re T$,
$Y=\Re(U^2T)$. Circle addition gives
$$
 a^2+2Xac+c^2=1-X^2,\qquad b^2+2Ybd+d^2=1-Y^2.                   \tag{2}
$$
At $T=1$ the first equation gives $a=c$. At $T=-U^{-4}$ one has
$(X,Y)=(-31679/83521,-161/289)$. Eliminating $a^2$ with $u=b/a$
gives $u(69178031u-123280276)=0$ up to a nonzero constant.
The nonzero root requires
$a^2=275650558446928953600/2134497390230703181681$,
of order $-1$ at 73. The other root gives $b=0$.

## 2. A square in a quartic field

Write $r,s$ for the roots of $f$, $t$ for a root of $f^*$ and
$$
 F=J(t),\qquad K=F(r),\qquad \sigma\in\operatorname{Gal}(K/F),
 \quad \sigma r=s.
$$
Both extensions are quadratic. Let
$S_0=\{2,3,5,7,13,17,23,37,97,257\}$, always taking all places
over the listed primes. For a field $B$ write $A(B,S)$ for the
square classes with even orders outside $S$.

We use the [quadratic tower bound](../vertex-five/README.md#3-separating-a-factor-over-a-quartic-field),
equation (5) there. For $B(\sqrt D)/B$ with $D$ an $S$-unit
and $2\in S$, the norm kernel on these classes is the image of
$A(B,S)$ by Hilbert 90, of dimension $\dim A(B,S)-1$.
The norm image satisfies the Hilbert symbol equations with $D$.
The two radicands here are the conjugate of
$\operatorname{disc}(161f)=-102595-294780\mathrm i$ and this
discriminant itself. The certificate gives

| Field | Places over $S_0$ | Hilbert rank for next step | Dimension bound |
|---|---:|---:|---:|
| $J$ | 16 | 5 | 17 |
| $F$ | 26 | 7 | 28 |
| $K$ | 44 | | 48 |

The initial dimension follows from Gaussian factorization. Each new
place increases the bound by at most one by valuation parity.
For every basis used, the script verifies support and independence
of as many classes as the bound, using local valuation parity and
units modulo the $(2v(2)+1)$-st power of the prime ideal modulo
squares. These determine square classes by Hensel's lemma. In the
octic field the script reduces exponents in factored candidates
modulo two and checks the outside orders by ideal factorization.
It certifies integral bases by `nfcertify` and uses `bnfinit` only
to obtain candidates. No class number or regulator is assumed.

**Claim.** There is $\rho\in F$ with
$$
                    \rho^2=(T-t)/(T_0-t).                        \tag{3}
$$
The norm of the ratio is $f^*(T)/f^*(T_0)$, a square. Away from
$2,7,17,23,257$ the leading and constant coefficients of $f^*$
are units and its discriminant has order zero or one. Indeed the
norms of the outer coefficients of $161f^*$ are $2\cdot17^2\cdot257$,
and the discriminant norm is $5^2\cdot13\cdot17^4\cdot37\cdot97$,
with order one at each Gaussian prime above 5. At a ramified place
the square norm gives even order of the ratio. At an unramified
place the two roots differ by a unit. A pole of either parameter
has order divisible by four. For integral parameters an inert
root cannot be approached in the residue field, and at a split
place only one factor can vanish, with even order by squareness
of $f^*$. At the prime over 257 with $\mathrm i\equiv16$ where both outer coefficients
have order one and the middle coefficient is a unit, any nonzero
parameter order, being a multiple of four, would give odd order
of $f^*$. Thus both parameters are units there. The roots have
orders $1,-1$, so the ratio is a unit. At the conjugate prime
the ordinary unit argument applies.

At 17 both places of $J$ split in $F$. Above one, both roots have
order 1, and above the other both have order $-1$, by the outer
coefficient orders $0,2$ in either order and middle order 1.
For each parameter its two Gaussian orders are opposite multiples
of four. Taking minima with the root orders shows that the two
parities of the differences are either $(0,1)$ or $(1,0)$ in this
ordering. Hence all four parities of the ratio are equal.

At 2, 3 and 5 the ratio is locally square by (1). The certificate
checks $v(1-t)\le0$ at 2 and $1-t^2$ a unit at 3 and 5. At 7
and 23 the prime of $J$ splits in $F$ with at least one branch
where $1-t$ is a unit. Use (1) there and the norm at the other
branch. The local squares at these five primes, equal parities
at 17 and even orders elsewhere in $S_0$ have joint rank 28 on
$A(F,S_0)$. This proves (3).

## 3. Elliptic curve and descent data

Set $w=(1-r)(1-s)(T_0-t)$ and $(e_1,e_2,e_3)=w(r,s,t)$.
On the curve over $F$
$$
 E:\qquad y^2=\prod_{j=1}^3(x-e_j)
$$
the value of the cubic at $wT$ is $w^4 f(T)(T-t)/(T_0-t)$.
We obtain $P=P(T)\in E(F)$ with either sign, and take
$P_0=(wT_0,w^2\sqrt{f(T_0)})$. Write $B=(e_3,0)$.
By [the first descent](../vertex-five/README.md#4-the-elliptic-curves-and-first-descent),
the Kummer injection is
$$
 \delta:E(F)/2E(F)\longrightarrow K^\times/K^{\times2},
 \qquad Q\longmapsto[x(Q)-e_1].
$$
The conjugate records the second coordinate and their product the
third. At a zero use the product of the two root differences.
The same formulas apply locally, with two components at split places.

Use $S=S_0$ enlarged as follows. In each row all root differences
are $S$-units, so the global image lies in $A(K,S)$. Write $D$
for the space there satisfying the local image conditions over $S$.
All dimensions below are over $\mathbf F_2$.

| $T_0$ | Extra primes | $\dim A(K,S)$ | $\dim D$ | Dimension seen at 2 |
|---|---|---:|---:|---:|
| $1$ | $41,3176956296037361$ | 64 | 3 | 2 |
| $-U^{-4}$ | $29,41,1007944544502867833293$ | 72 | 5 | 4 |

For a split place the local image has dimension two, plus the
local degree over $\mathbf Q_2$ at two. At odd split places with
all root differences of equal even order this is precisely the
two unit classes after translation and square scaling. Elsewhere
the script uses torsion and abscissas where the cubic is a square
until the dimension is attained. Nonsplit places here are odd and
the dimension is one by the unique nonzero rational 2-torsion
point locally. The script finds a nonzero class using $B$ or a
local abscissa in $F_v$, testing the cubic in $F_v$ itself.
These dimensions follow from the local group structure.

Write $\mathcal V=\prod_{v\mid2}E(F_v)/2E(F_v)$ and
$\mathcal T$ for the image of the local 2-torsion. Both dyadic
completions of $F$ are $\mathbf Q_2(\mathrm i)$ and split in $K$.
For both rows $\dim\mathcal T=4$, so there is no local point
of order four. Adjoining $P_0$ gives dimension five and adjoining
just one component of $P_0$ as well gives six. In particular $P_0$
is of infinite order. In each row $\delta B,\delta P_0,[h]$ with
$h=185$ are independent in $D$, and $[h]$ vanishes at both dyadic
places.

## 4. A second descent and a reciprocity equation

Use the [second descent and its divisor calculation](../vertex-five/README.md#5-a-second-descent-for-a-locally-trivial-class)
with this $h$. On $C_h$ the three quantities
$$
 hu_1^2+e_1W^2,\quad hu_2^2+e_2W^2,\quad u_3^2+e_3W^2
$$
are equal, with $u_1,u_2$ conjugate. On $W=1$ the common value
is $x$ and $y=-hu_1u_2u_3$ gives the projection $\psi:C_h\to E$.
Over an algebraic closure it is doubling after an isomorphism
$R:C_h\to E$. Write $d=e_2-e_3$. The script supplies and verifies
$A^2-hB'^2=d$ in $K$, with both coefficients integral outside $S$.
Put
$$
 \ell_1=A u_3-hB'u_2-dW,\quad \ell_2=\sigma(\ell_1),\quad
 \ell_3=(u_1-u_2)/(e_1-e_2),\qquad \lambda=[\ell_2\ell_3].
$$
The other component is $[\ell_1\ell_3]$. A common linear denominator
squared can be used to evaluate these classes. The cited calculation
shows that $\lambda$ at a global point has even orders outside $S$
and that, for a local reference point $D_v$,
$$
        \lambda(D')/\lambda(D_v)=\delta(R(D')-R(D_v)).          \tag{4}
$$
Only nonzero evaluations are used. Global lifts, if they exist,
can avoid finitely many exceptions by adding multiples of $2P_0$
to the projected point.

Over $S$ the script constructs $D_v$ as in
[the affine systems](../vertex-five/README.md#6-the-affine-systems),
checking the strict Hensel inequality and the precision of every
tangent evaluation. At two it uses $W=0$, $u_3=1$ and
$u_1=-u_2=1/\sqrt h$ in split coordinates, so $\psi(D_v)=O$.
Outside $S$ the reduction of $C_h$ is smooth of genus one by the
unit differences and odd characteristic. It has a point by the
finite-field Hasse bound, lifting by smoothness, and the same
even-order argument for $\lambda$ applies.

Let $M$ be the linear system defining $D$, formed by annihilating
each local image with the kernel of its transposed basis matrix.
Append a column obtained
by applying its local equations to the offsets $\lambda(D_v)$.
A global lift for $h$ requires a kernel vector with final coordinate
one by (4). In the second row the augmented kernel still has
dimension five, so **$[h]$ is impossible globally**. In the first
row it has dimension four. At two evaluate this kernel using the
local classes of its global variables plus the final coordinate
times the offset. By (4) this contains the possible local halves
of points in class $[h]$, up to local 2-torsion. Indeed
$2(R(D')-R(D_v))=\psi(D')$ at these places. Adding
$\mathcal T$ gives a space $\mathcal W$ of dimension six.

For the second row we need one more restriction. With additive
Hilbert symbol bits the equation for every $Q\in E(F)$ is
$$
 \sum_v\sum_{w'\mid v}
    (\lambda(D_v),\sigma\delta Q)_{K_{w'}}=0.                   \tag{5}
$$
Only places over $S$ contribute. Here $\sigma$ exchanges the two
components at a split place. At an odd nonsplit place it acts
trivially on square classes. Indeed it preserves unit classes
and a uniformizer can be taken from downstairs or, in the ramified
case, with conjugate its negative. The field contains $\mathrm i$.

For clarity, we prove the reciprocity formula. Adjoin the two square
roots of $\ell_2\ell_3/W^2$ and $\ell_1\ell_3/W^2$ on $C_h$ with
conjugate coordinates and take the smooth completion. This defines
a cover over $F$. By the tangent calculation for (4) the two
functions geometrically differ by squares from $x(R)-e_1,x(R)-e_2$.
Hence this cover is geometrically multiplication by 2 over $R$,
with the two square-root signs giving the usual coordinates on
$E[2]$. In fact the two classes are independent geometrically
since their half-divisors represent two distinct nonzero points of
$E[2]$, and the half formula in §6 realizes the resulting cover. Its composite to $E$ is a 4-cover. For a geometric
identification $j$ of its source with $E$ satisfying $[2]j=R$
after projection, the cocycle $j(\tau X)-\tau j(X)$ is constant
in $X$ and gives $\alpha\in H^1(F,E[4])$. At the dyadic
references $W=0$ we use $u_3^2$ in place of $W^2$ in both
radicands. This changes each by a square in the function field
and lets us evaluate them at the reference. Taking $X$ above
$D_v$ shows locally
$$
 \alpha_v=\iota\lambda(D_v)-\delta_4(\psi(D_v)),
$$
where $\iota$ is induced by $E[2]\subset E[4]$ and $\delta_4$
is the Kummer map for 4. Indeed $j(\tau X)-j(X)$ records the
two square-root signs and $[4]j(X)=\psi(D_v)$.

Pair $\alpha$ with $\delta_4 Q$ by cup product through the Weil
pairing. The local invariants sum to zero by Brauer reciprocity.
The two Kummer images pair to zero locally. One way to see this
last fact is to use the theta group of $\mathcal O_E(4O)$, the
central extension of $E[4]$ by scalars given by isomorphisms of
the line bundle with its translates. Its commutator is the Weil
pairing, so the connecting obstruction of a sum minus the two
obstructions is the cup product, by multiplying cocycle lifts.
For a Kummer cocycle of $4R'$ this obstruction vanishes since
the translated divisor $4(R')$ is linearly equivalent to the
rational divisor $3(O)+([4]R')$, giving descent of the translated
line bundle. Thus the remaining local pairing is that of
$\lambda(D_v)$ with $\delta Q$, by compatibility of the Weil
pairings under inclusion and doubling. In the two sign coordinates
the alternating form pairs each coordinate with the opposite one.
Equivalently this is the trace of the product with the conjugate
in the two-element permutation module. By Shapiro's lemma and
corestriction it gives exactly the sum of Hilbert symbols in (5).

The script implements (5) with the off-diagonal Hilbert matrix at
odd places since $-1$ is square, and computes the dyadic Hilbert
matrices on verified local bases. In the second row (5) cuts $D$
to dimension four. Its dyadic image $V'$ has dimension three.
The kernel is generated by $[h]$, which was excluded above.
For this row put $\mathcal W=V'+\mathcal T$, of dimension six.

## 5. Divisions in the dyadic group

Let $\mathcal M=\prod_{v\mid2}E(F_v)$ modulo its torsion. This is
a free $\mathbf Z_2$-module of rank four with reduction
$\mathcal V/\mathcal T$. In both rows, if a nonzero integer multiple
of a member of $\mathcal M$ comes from $E(F)$, its reduction lies
in $\mathcal W/\mathcal T$.

In the first row $\delta B,\delta P_0,[h]$ span $D$. If the last
class is unrealized, $P_0$ generates the global span modulo torsion
over $\mathbf Z_2$, and has nonzero reduction. Otherwise choose a
global $Q$ in that class. Then $P_0,Q$ generate that span, by
finite generation and reduction modulo doubling. The local half
of $Q$ in $\mathcal M$ and $P_0$ have independent reductions.
Indeed the homogeneous kernel of the affine calculation gives just
the span of $P_0$ modulo $\mathcal T$, and the extra column raises
the dimension by one. Thus $P_0,Q/2$ span a direct summand, as
does $P_0$ alone in the first alternative.

In the second row the global Kummer image injects into $V'$ since
$[h]$ is excluded. Its intersection there with $\mathcal T$ consists
of at most the line of $B$, since $3+4-6=1$. Hence a basis of
the global free part remains independent modulo doubling and local
torsion. It too spans a direct summand. This proves the assertion.

## 6. The local signs of a global half

Suppose $T\ne T_0$. Write $\pi=1+\mathrm i$, and normalize both
dyadic valuations by $v(\pi)=1$. By (1) we have $v(T-T_0)=2m$
with $m\ge4$. For evenness use the circle equation for $T/T_0$.
Its real part differs from 1 by the square of the imaginary part
divided by $1+\Re(T/T_0)$ up to sign, of strictly higher order
than the nonzero rational imaginary part.

Use the integral local coordinates
$$
 j=-v(w),\quad x'=\pi^{2j}(x-e_3),\quad y'=\pi^{3j}y,\qquad
 A'=\pi^{2j}(e_3-e_1),\quad B''=\pi^{2j}(e_3-e_2).
$$
The model is $y'^2=x'(x'+A')(x'+B'')$. The checked data, up to
interchanging the last two columns, are

| $j$ | $v(A')$ | $v(B'')$ |
|---:|---:|---:|
| 2 | 1 | 2 |
| 1 | 3 | 0 |

All $v(T_0-r_i)\le0$ for $(r_1,r_2,r_3)=(r,s,t)$, with sum
$-j$ since $f(T_0)$ is a dyadic unit. Thus $P_0$ is integral
in these coordinates with $v(y'_0)=j$. Its abscissa differs from
each scaled root by order between 0 and $j$.

Locally take $P_v$ with abscissa $wT$ and ordinate near that of
$P_0$. The squared ordinate ratio is the product of
$1+(T-T_0)/(T_0-r_i)$, so the ratio is $1\bmod\pi^{2m-2}$.
The slope for subtracting $P_0$ has order $2-2m$, hence
$P_v-P_0$ has formal parameter $z'=-x'/y'$ of order $2m-2$.
On $\pi^n\mathcal O$, $n\ge2$, doubling maps bijectively to
$\pi^{n+2}\mathcal O$ by the integral series $2z'+O(z'^3)$
and contraction. In particular there is a formal half $D_v'$ of
$P_v-P_0$ of order $2m-4\ge4$ in this parameter, itself divisible
by two.

We must relate these two local choices of ordinate to a single
global point. Choose $q_3=\rho$ from (3). Apply an embedding
$F\to K$ conjugating $J$ and taking $t$ to $1/r$. The resulting
square is $(T_0/T)(T-r)/(T_0-r)$. Multiply the image of $\rho$
by the square root of $T/T_0$ in $J$ near 1 at two and call the
result $q_1$. Put $q_2=\sigma q_1$. Thus
$$
 q_i^2=(T-r_i)/(T_0-r_i).
$$
Choose square roots $z_i^2=x(P_0)-e_i$ with product $-y(P_0)$.
The half formula
$$
 x(R)=x+z_1z_2+z_2z_3+z_3z_1,\qquad
 y(R)=-(z_1+z_2)(z_2+z_3)(z_3+z_1)
$$
gives a half $R_0$ of $P_0$. Using $q_i z_i$ gives a half $R_1$
of $P$ with ordinate of $P$ chosen by the product of the roots.
Then $Q=R_1-R_0$ is global over $F$. Indeed the $q_i$ are
permuted with their roots, so the same even sign changes occur
under Galois action in the two triples. Changing two signs
translates a half by the 2-torsion point indexed by the unchanged
root. This follows from
$x(R)-e_i=(z_i+z_j)(z_i+z_k)$ and the translation formula.
Changing all three signs negates the half.

Here is a precision detail for this comparison. With all three
local ratios chosen near $+1$, the difference of the halves is
exactly $D_v'$. To see this, vary a formal point $D$ near $O$
and write $M=P_0+D$. In the scaled model let $L_\pm(X)$ be the
line ordinates through $M$ and $\pm D$, and let $e'_i$ denote
the scaled roots. The chord identity gives square-root ratios for
$P_0+2D$ relative to $P_0$ as
$$
                 -L_+(e'_i)/L_-(e'_i).
$$
As rational functions of $D$ these tend to 1 at $O$. Thus they
give the half $R_0+D$ identically, since the sign of the projected
ordinate agrees at $O$ and the difference of two halves is constant
2-torsion. For $D=D_v'$ of parameter order $n\ge4$, addition of
a formal point preserves the integral coordinates of $P_0$ modulo
$\pi^n$. This also follows by expanding the chord formulas at
$O$ with $x'(D)=z'^{-2}-(A'+B'')+O(z'^2)$ and
$y'(D)=-x'(D)/z'$. The first terms, with integral coefficients,
are
$$
 x'(P_0+D)=x'_0+2y'_0z'+O(z'^2),\qquad
 y'(P_0+D)=y'_0+O(z').
$$
The slopes have
order $-n$, so $v(L_-(e'_i))\le j-n$. The sum $L_++L_-$ at
$e'_i$ equals $2y'(M)(x'(D)-e'_i)/(x'(D)-x'(M))$, of order at
least two. The ratios are therefore $1\bmod\pi^4$, selecting
precisely the near roots.

There are two local signs of $\rho$, one at each place of $F$
above two, distinguished by $v(t)=1,-1$. If they agree, choose
both positive. All $q_i$ then have positive local sign and $P=P_v$
at both places. Otherwise take $\rho$ positive at $v(t)=1$.
At either place, of $r,s$ one has order 1 and one order $-1$.
Call the former index $k\in\{1,2\}$. Since the embedding takes
$t$ to $1/r$, the negative sign among $q_1,q_2$ is at index $k$.
Writing $B_i=(e_i,0)$, we deduce in $\mathcal V$ that the
components of $Q$ are represented by
$$
 \begin{array}{c|c|c}
 &\text{negative signs}& Q\bmod 2E(F_v)\\ \hline
 v(t)=1 & k & B_k-P_0\\
 v(t)=-1 & k,3 & B_{3-k}
 \end{array}                                                     \tag{6}
$$
Indeed one sign change negates the half and translates it by the
corresponding 2-torsion point, while two only translate it. The
formal half $D_v'$ vanishes modulo doubling.

In the first row this vector projects modulo $\mathcal T$ to
one component of $P_0$, excluded by §3 since the global image
there is contained in the line of $P_0$. In the second row the
script's `mismatch` uses the full vector (6). Adjoining it to $V'$
raises the dimension from three to four, again impossible.
This proves that a single global sign works.

## 7. The formal direction

Divide $P-P_0$ formally $m-2$ times at both places. The resulting
local point has parameter order two and $v(x')=-4$. From
$z'^2(x'+A')=x'/(x'+B'')$ its first Kummer coordinate is the
class of $1+B''/x'$ and the second that of $1+A'/x'$. For a
positive-order coefficient this is trivial, and for a unit
coefficient it is the class of 5 since a unit times $\pi^4$
is $4\bmod\pi^5$. The certificate computes this vector in
`direction`. In each row adjoining it to $\mathcal W$ raises the
dimension from six to seven, contradicting §5. Hence $T=T_0$,
and (2) completes the proof.
