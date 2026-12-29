# Denominator five from the aligned pair

**2026-12-29. Proposed computer-assisted proof, AI-generated and
unrefereed.** This proof uses only the aligned pair at one vertex.
The [mixed determinant proof](README.md) uses a different projection.
The quadratic class calculation here is the $d=29$ part of
[Christian's two-class argument][classes], with the opposite sign
of the imaginary coordinate. We include the details for this sign.

**Theorem.** In a primitive magic square of nine distinct positive
squares, no signed product $U_s=\prod_{j=a,b,c,d} Z_j^{s_j}$
has least denominator five. This holds for arbitrary exponents
and any number of primes in the center root.

The finite checks use only the quartic field
$K=\mathbf Q(i,\sqrt{29})$. Run
`gp -fq -s 64M research/vertex-five/aligned.gp` with PARI/GP
2.17.3 or later. The [certificate](aligned.gp) checks a norm
identity and local square classes. It needs no rank table,
class number assumption or generators of a Mordell–Weil group.

## 1. Two quartics

Use the [signed phases and common divisor theorem](../hadamard/common-parts.md).
Write $e$ for the center root, $(a,b,c,d)=(a,b,a+b,a-b)$ for the
offsets and $W_j=Z_j^2=R_j+ij$ for the four squared phases, where
the last $j$ denotes the corresponding offset. If the denominator
is five, reversing $s$ if needed gives
$$
 U=(-3+4i)/5,\qquad K_s=-7,\qquad L=7.
$$
Indeed $U\equiv1\bmod4$, and $L\mid K_s$ with
$d_3(L)=d_3(K_s)=7$. Here $L$ is the product of the four gcds of
roots on the outer lines in coefficient order.

At $p^j\parallel e$ at least three of the four Gaussian pole
orders have magnitude $j$. Their signed dot product with $s$
is zero away from five, forcing all those rows to be full.
At $5^j\parallel e$ it is $\pm1$, forcing one magnitude $j-1$.
The corresponding offset after multiplying by $e^2$ vanishes
modulo five. The other three are nonzero squares there. The
exceptional slot cannot be $c$ or $d$, as the other three would
include a unit and twice that unit up to sign. Exchange $a,b$
and reverse $d$ if needed to make $b$ exceptional. In particular
$$
                v_5(a)=-2j<v_5(b).                             \tag{1}
$$

The three pole signs at five for $a,c,d$ are equal. To see this,
write $n_l$ for the sign making $Z_l^{n_l}$ have a pole at the
chosen place, for $l=a,c,d$. The ratios $Z_l^{n_l}/Z_a^{n_a}$
are **squares** on the rational circle, since all three slots
are full everywhere and their phase exponents agree modulo two.
The ratios are units at this place. Their squares therefore
reduce to one in $\mathbf F_5$ by Fermat's theorem. But
$Z_l^{2n_l}\sim 2i n_l l$ at the pole, and $c/a,d/a$ reduce to
one, so $n_l=n_a$.

The outer gcd equal to seven must be on the $a$ axis. Otherwise
the [axial identity](../free-support/full-labels.md#2-a-product-identity)
makes $R_a+(R_c-R_d)/2$ a square. At five it is asymptotic to
$Z_a^{2n_a}/2$, since $R_l\sim Z_l^{2n_l}/2$ and the leading
terms for $c,d$ cancel. This is impossible modulo five after
division by $Z_a^{2n_a}$. Thus at seven we have $a=\pm1,b=0$
modulo seven and $W_c=W_d=\pm i$ there.

Let $V$ be the vertex with both $c,d$ signs reversed and set
$$
 C+iD=Z_c^{-s_c}Z_d^{-s_d}=Z^2,\qquad
 Z=(m+il)/N,\qquad m^2+l^2=N^2,\quad \gcd(m,l)=1.
$$
The square root again follows by halving even exponents in the
phase factorization. Choose it with $m$ odd, so $4\mid l$.
We have $CD\ne0$, since $(C+iD)^2=V/U=\pm1$ would give equal
absolute offsets at $c,d$. The order calculation at five and the
values of $W_c,W_d$ at seven give
$$
\begin{array}{c|cc}
 &5&7\\ \hline
 s_c=s_d &5\mid N&7\mid m^2-l^2\\
 s_c=-s_d&5\nmid N&7\mid ml .
\end{array}
$$
In fact $7\nmid N$ and $(C+iD)^2$ is respectively $-1,1$
modulo seven. The [aligned classes](../free-support/vertex-norms.md#3-completing-squares)
give $\Re(UV)\pm\frac12\Im(U/V)\in-7\mathbf Q^{\times2}$, so
$$
          7\{7(C^2-D^2)-hCD\}\in\mathbf Q^{\times2},
          \qquad h=23,73.                                     \tag{2}
$$

## 2. Fixing the twist

Put $w=\sqrt{29}$ and $F=7(m^2-l^2)-(23+5w)ml$.
Its norm is a nonzero square by (2) with $h=23$.
We claim its class in $\mathbf Q(w)$ is
$$
        [F]=[-5]\quad(s_c=s_d),\qquad [F]=[7]\quad(s_c=-s_d).
                                                                    \tag{3}
$$
At a ramified prime the norm gives even order. Outside $2,5,7,29$
the conjugate factors are coprime by subtraction, hence have
even orders. Two is inert and $F\equiv-1\bmod4$.

The primes five and seven split. At seven the orders of
$23+5w$ are zero and two, since its norm is $-196$. In the
first case of the table $F$ is a unit at the former place,
so both orders are even. In the second case the order at the
latter place is one, so both are odd. At five,
$F\equiv2(m-2l)^2\bmod5$. This is a nonsquare unit unless
$m/l\equiv2\bmod5$. In that event $5\mid N$, so
$m/l\equiv7\bmod25$ by $m^2+l^2=N^2$. The two residues
of $F/l^2$ are $5,20\bmod25$, giving two orders one.

The field has class number one by the Minkowski bound
$\sqrt{29}/2$ and inertness of two. Divide out five and seven
when their orders are odd. The result is a unit times a square
with positive norm, so its class is $\pm1$ by the existence
of the norm $-1$ unit $(5+w)/2$ and the unit theorem. In the
first case the nonsquare unit alternative at five is impossible,
since both signs are squares there. This fixes the unsigned
classes. A square congruent to one modulo two must be one
modulo four by inertness, giving the signs in (3).

Set $t=l/m$, $x=C/D=(1-t^2)/(2t)$, and
$$
 \alpha=(23+5w)/14,\qquad b_* =73/7,\qquad
 k=\begin{cases}35&s_c=s_d,\\1&s_c=-s_d.\end{cases}
$$
Then $2ml(x-i)=(m-il)^2$ and $14ml(x-\alpha)=F$.
Since $-1$ is a square in $K$, we get
$[(x-i)(x-\alpha)]=[k]$. Equation (2) for $h=73$
makes $x^2-b_*x-1$ a square. Thus we have a point over $K$ on
$$
              y^2=k(x-i)(x-\alpha)(x^2-b_*x-1).                 \tag{4}
$$
The remaining argument determines $t$ using just (4) and
$t\in4\mathbf Z_2\cap\mathbf Q$.

## 3. Elliptic curve and descent data

Use constants
$$
 c_*=\alpha^2-b_*\alpha-1,\quad
 d_*=-2i\alpha+b_*(\alpha+i)+2,\quad e_*=-2-ib_*,
$$
$$
 B_0=c_*e_*,\quad D_0=d_*^2-4B_0=(\alpha-i)^2\,25\cdot221/49,
 \qquad A=kd_*,\quad B=k^2B_0,\quad D_*=k^2D_0 .
$$
The abscissa $X=kc_*(x-i)/(x-\alpha)$ and ordinate
$Y=kc_*(\alpha-i)y/(x-\alpha)^2$ give
$$
 E:\ Y^2=X(X^2+AX+B),\qquad
 E':\ Y^2=X(X^2-2AX+D_*).
$$
For the first equation substitute $S=(x-i)/(x-\alpha)$, so
$(S-1)^2(x^2-b_*x-1)=c_* S^2+d_* S+e_*$.
Denote by $\phi:E\to E'$ the isogeny with abscissa
$X+A+B/X$, by $\psi:E'\to E$ its dual, and by $T,T'$ the
respective points $(0,0)$.

We recall the elementary descent rules used below over any of
our fields of characteristic zero. The map $\delta$ on $E$
takes the class of $X$, with values $[1],[B]$ at $O,T$.
The corresponding map $\delta'$ on $E'$ uses $[D_*]$ at $T'$.
They are homomorphisms by intersecting with a line and taking
the product of the three abscissas. At a root $\rho$ of the
cubic one can likewise use $[X-\rho]$, with the derivative
of the cubic at the root and class one at infinity. These
conventions also follow by taking the leading term in a local
parameter, since all zeros and poles have even order.

The kernels of $\delta,\delta'$ are $\psi E',\phi E$,
respectively. In the latter case the isogeny has ordinate
$Y(1-B/X^2)$ up to sign. To lift a nonzero square abscissa
$X'$ solve $X^2+(A-X')X+B=0$. Its discriminant is
$Y'^2/X'$, and $Y=\pm X\sqrt{X'}$ gives the lifts. At $T'$
the condition is that $D_*$ be a square. The same argument
for $E'$ uses the final scaling by $4,8$ to give $\psi$.
The signs are chosen so $\psi\phi=[2]$.

Write $L_2$ for the **single** completion of $K$ over two,
a ramified quadratic extension of the unramified quadratic
field. Let
$$
 \nu=((3+29i)w-1-157i)/2,\qquad
 \eta=[1+4A]\in L_2^\times/L_2^{\times2}.
$$
The following data hold for each $k=1,35$.

1. Over $K$, the images of $\delta,\delta'$ lie in
   $\langle[c_*],[B]\rangle$ and $\langle[\nu],[D_*]\rangle$,
   respectively. Both pairs of classes are independent over $K$.
2. Locally at two, $B,D_*$ are squares. With $s_0^2=B_0$,
   $Q_T=(A+2ks_0,0)$ satisfies $\psi Q_T=T$ and
   $\delta'(Q_T)=[\nu]$. For a nonzero root $\rho$ of the
   cubic of $E$, $[\rho]=[\nu]\ne[1]$. Both choices of each
   root give the same indicated classes.
3. Suppose $Q\in E'(K)$ has $\delta'(Q)=[\nu]$. Locally
   $Q-Q_T=\phi R$ for some $R\in E(L_2)$, so
   $2R=\psi Q-T$. Then the four classes
   $[c_*],\delta(R),[\nu],\eta$ are independent in $L_2$.
   Even if no such $Q$ exists, $[c_*],[\nu],\eta$ are independent.

### First descent

Here and below local square classes are written additively when
using binary matrices. Let $\mathcal S$ be the 15 places of $K$
over $2,5,7,13,17,29$. Both abscissa classes have even orders
away from $\mathcal S$, since $A$ is integral there and $B,D_*$
are units. Negative orders are even by the cubic leading term,
and positive orders by the unit linear coefficient.

Use the generator $w+i$ with polynomial $y^4-56y^2+900$.
The field discriminant is 13456 and the Minkowski bound
$(4/\pi)^2(4!/4^4)\sqrt{13456}$ is less than 18.
For each prime ideal of norm below 18 the checker exhibits a
principal cube and verifies equality of ideals, so the class
group has odd order. It also exhibits principal cubes of the
primes in $\mathcal S$. Their generators, together with $i$ and
$(5+w)/2$, give 17 global classes. The unit theorem bounds the
unit contribution by two dimensions, and any class with all
orders even is represented by a unit by oddness of the class
number. The 17 columns have rank 17 on restriction to $\mathcal S$,
so this is a basis and restriction is injective.

For a finite place use the order modulo two and the unit part
modulo squares of units modulo $\mathfrak p^{2v_{\mathfrak p}(2)+1}$.
Hensel's lemma proves sufficiency. The routine `images` takes
actual local abscissas on both curves until the dimensions sum
to two at an odd place or six at two. This proves completeness.
Indeed, over a completion $M$,
$$
 \dim\delta E(M)+\dim\delta' E'(M)
   =\dim E(M)/2E(M)+2-\dim E[2](M).
$$
Apply $\psi$ to $E'(M)/\phi E(M)$, whose image in $E(M)/2E(M)$
has cokernel $\delta E(M)$. Its kernel is generated by $T'$,
which lies in $\phi E(M)$ precisely for full rational two-torsion.
The first dimension on the right is $\dim E[2](M)$ plus
$[M:\mathbf Q_2]$ at two, with no extra term at odd places.
This follows by computing the index of doubling on a small
formal subgroup isomorphic to the additive group of an open
ideal, then accounting for the finite quotient and kernel.

Intersect the inverse images of these local subspaces in the
17-dimensional space. The two resulting spaces have dimensions
two and two. Comparing columns gives item 1. At two the two
root classes in item 2 are checked using local square roots,
with the other choices following from the square products
$D_*,B$ respectively.

### An extra abscissa class

For item 3 put $s_0^2=B_0$ in the quadratic algebra over the
field under consideration. It is a field globally by item 1.
The explicit element
$$
 \begin{aligned}
 b_0&=((14443-33977i)w-78547+187329i)/4,\\
 b_1&=((-38696+11725i)w+209048-61971i)/20,\\
 \beta&=b_0+b_1s_0
 \end{aligned}
$$
has norm $\nu$. Use a bar for this relative conjugation.
For a global point $Q$ as in item 3, the class
$$
      [ (X(Q)-A+2ks_0)\bar\beta ]                               \tag{5}
$$
has square norm. Indeed the norm of the first factor is
$Y(Q)^2/X(Q)$, and $X(Q)$ has class $[\nu]$. The exceptional
values at $O,T'$ cannot occur by item 1, and $B$ is nonsquare.

Therefore (5) comes from a scalar class $g$ over $K$, defined
up to $[B_0]$. Explicitly if $f$ has norm $z^2$ then
$(f+z)^2=f(\operatorname{Tr} f+2z)$, and one can choose the sign
giving a nonzero trace expression. The kernel on scalar classes
is generated by $[B_0]$, by squaring a general quadratic element.
Away from $\mathcal S$ the extension is unramified or split,
$\beta$ is a unit and the two roots $A\pm 2ks_0$ are integral
units differing by a unit. A pole of $X(Q)$ has even order.
At an integral point, positive order in a root difference is
even by the cubic equation since the other two factors are
units. Hence $g$ has even orders outside $\mathcal S$.

Locally, choose any $Q_v$ with $\delta'(Q_v)=[\nu]$. For (5)
use the shifted abscissa homomorphism at $A-2ks_0$, including
the root and infinity conventions. In the split case use both
coordinates. The result times $\bar\beta$ again gives a scalar
class $g_v$, since the two shifted abscissas have product of
class $[\nu]$. This includes the case of a two-torsion point,
by the derivative convention. We have
$$
              g/g_v\in\delta E(K_v).                            \tag{6}
$$
In fact $Q-Q_v=\phi R_v$. The shifted abscissa of $\phi R_v$
has class $\delta(R_v)$, since
$$
       X(\phi R_v)-A+2ks_0=(X(R_v)+ks_0)^2/X(R_v).
$$
This holds at exceptional points by the same leading term rule
or by continuity. The scalar ambiguity $[B_0]=\delta(T)$
is already in the image. At the dyadic place the algebra is split,
so the scalar map is injective and $g/g_2=\delta(R)$ exactly
when using $Q_T$ there.

Here are the representatives used in `liftclass`. At two evaluate
the first component of (5) at $Q_T$, giving $[4ks_0(b_0-b_1s_0)]$.
At odd places with full first image there is no condition. For
the others take $g_v=[2(t_0+\sqrt{r})]$ using the trace rule,
where either nonzero choice is valid.

| Point used | $t_0$ | $r$ |
| --- | --- | --- |
| $O$ if $\nu$ is a square | $b_0$ | $\nu$ |
| $T'$ if $\nu D_*$ is a square | $-A b_0-2kB_0 b_1$ | $\nu D_*$ |
| $X=\nu h^2\ne0$, chosen with $r$ a nonzero square | $b_0(X-A)-2kB_0 b_1$ | $\nu(X^2-2AX+D_*)$ |

The routine `localroot` approximates a square root of the unit part
with residual order at least 16. Hensel's lemma gives error order
at least $16-v_{\mathfrak p}(2)$ before restoring the valuation.
The checker requires enough precision for each resulting class.

Append one binary coordinate $j$ to the 17 global coordinates
and impose $g/g_v^j\in\delta E(K_v)$ at each place. The kernel
has dimension three with $j$ surjective. At two its image under
$(g,j)\mapsto g/g_2^j$ is a plane. Its $j=0$ part has image
exactly the line generated by $[c_*]$ by item 1 and $[B]=1$
locally. Hence every $j=1$ vector gives a class independent of
$[c_*]$. Adding $[\nu]$ and then $\eta$ increases the dimension
to three and then four. This proves item 3, whether or not a
global point realizes the extra class.

## 4. Division at two

For $k=1$ use the point of (4) at $x=\infty$ with $y/x^2=1$,
corresponding to $t_0=0$. For $k=35$ use $t_0=4/3$, giving
$x=-7/24$. This is a $K$-point since $x^2-b_*x-1=(35/24)^2$
and $7(1-t_0^2)-(23+5w)t_0=-5(6+w)^2/9$.
In both cases the corresponding point $P_0$ of $E(K)$ has
$\delta(P_0)=[c_*]$, using (3)'s class at the base value.

We need to know which global points can be repeatedly divided
locally by two. Define $G\subset E(L_2)$ to be generated by
$E(K)$, all of $E[2](L_2)$, and, if $Q$ as in item 3 exists,
**one** corresponding local point $R$. We claim
$$
       G\cap 2E(L_2)=2G,\qquad \eta\notin\delta(G).              \tag{7}
$$
Indeed $E(K)/2E(K)$ is generated by $P_0,T$ and, when needed,
$\psi Q$. First subtract $P_0,T$ to kill $\delta$ using item 1.
In the remaining image of $\psi$ the class of $T'$ contributes
nothing and $\psi\phi$ is doubling. But $\psi Q=2R+T$.
Consequently $G/2G$ is generated by $P_0,T$, the point
$(\rho,0)$ and the optional $R$. The first abscissa classes of
all generators except $T$ are independent even after adjoining
$\eta$. The shifted class $[X-\rho]$ of $T$ is
$[-\rho]=[\nu]\ne[1]$. Thus no nontrivial binary combination is
locally divisible by two. This proves (7). In particular, if
$2^r P\in G$ for $P\in E(L_2)$, then $P\in G$, by induction
using $E[2](L_2)\subset G$.

Normalize the valuation on $L_2$ by $v(2)=1$. For any
$t\in4\mathbf Z_2$ giving a $K$-point of (4), choose the sign of
$y$ to agree locally with the base branch. More precisely set
$$
 \begin{aligned}
 F_j(t)&=1-2jt-t^2,\\
 q(t)&=(1-t^2)^2-2b_*t(1-t^2)-4t^2,\\
 h(t)&=4t^2y,\qquad h(t)^2=k F_i(t) F_\alpha(t) q(t).
 \end{aligned}
$$
Use the limiting value at zero. The odd $k$ is a square in
$L_2$ since $-1,29$ give the odd unit square classes of
$\mathbf Q_2$ together. All three polynomial factors are
one modulo eight. Take $h(t)$ congruent to a fixed $\sqrt k$
modulo four, using this choice at $t_0$ too. There is only
one dyadic place to consider. For $t\ne t_0$, set $\Delta=t-t_0$
and $m_0=v(\Delta)\ge2$. Each factor difference is divisible
by $2\Delta$, and $v(h(t)+h(t_0))=1$. Thus
$h(t)-h(t_0)\in\Delta\mathcal O_{L_2}$.

The point on $E$ has
$$
 X(t)=kc_* F_i(t)/F_\alpha(t),\qquad
 Y(t)=kc_*(\alpha-i)h(t)/F_\alpha(t)^2 .
$$
Here $v(c_*)=1$ and $\alpha-i$ is a unit since $\alpha$ reduces
to a root of $z^2+z+1$ in the residue field. Subtracting the
abscissas gives numerator $2kc_*(\alpha-i)\Delta(1+tt_0)$
over $F_\alpha(t)F_\alpha(t_0)$. Hence the secant slope
$$
              M=\frac{Y(t)+Y(t_0)}{X(t)-X(t_0)}
$$
satisfies $M\Delta\equiv\sqrt k\equiv1$ in the residue field.
The sum formula gives abscissa $M^2-A-X(t)-X(t_0)$ for
$P(t)-P_0$, with ordinate asymptotic to $-M^3$. Its formal
parameter $z=-X/Y$ thus has order $m_0$ and $z/2^{m_0}$
reduces to one, since $\Delta/2^{m_0}$ is an odd rational
2-adic unit.

In the integral model $[2]z=2z+O(z^3)$ with integral higher
coefficients, by the odd formal group law. On $2\mathcal O_{L_2}$
the map $[2]z/2$ is the identity plus a strict contraction,
so each division from order at least two lowers the order by
one and preserves this leading residue. Divide $m_0-1$ times.
The resulting point belongs to $G$ by (7), with parameter
$z=2u$ and $u$ reducing to one. The curve equation gives
$$
          Xz^2=1-Az^2+O(z^4).
$$
Its class is $[1+4A]=\eta$ since the difference has order
strictly greater than two. This contradicts (7), proving
$t=t_0$.

## 5. Returning to the grid

The value zero is excluded by $D\ne0$. At $t=4/3$ we have
$s_c=s_d$ and $C+iD=(-7+24i)/25=\bar U^2$, hence $V=U^{-3}$.
Put $H=-7/25$. Then $\Re(UV)=H$ and $\Re(U/V)=2H^2-1$.
The [two offset identities](../hadamard/common-parts.md#2-denominators-and-a-norm-identity)
now give
$$
 a^2+b^2+2s_as_b H ab=1-H^2,\qquad
 a^2+(1-H^2)b^2/H^2=1-H^2 .
$$
Since $b\ne0$, $a/b=(1-2H^2)/(2s_as_b H^3)$ has order
two at five, contradicting (1). This finishes the exclusion.

[classes]: https://github.com/keeperxy/magic-squares-of-squares/blob/845f6fb9901329c29c061295a4ca5f0a3b229b3e/research/hadamard/five-classes.md
