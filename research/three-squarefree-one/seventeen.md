# Excluding the remaining side quotient at 17

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

At a large coefficient corner $x=c$ or $d$ of a primitive proper grid
use the [notation of the eight gcds](characters.md#1-five-divisors-of-four-integers).
The sides are $s,t$ and the opposite corner is indexed by $d$.
Assume $G_s=G_d=1$ and $G_t=17$.

**Theorem.** For either choice of signs,
$$
                  w_d/w_s\ne (387\pm182\sqrt2)/289 .
$$
This eliminates the [remaining quotient](characters.md#5-the-remaining-side-quotient-at-17)
in the right sign table at 17. There is no size or factorization
restriction on $x/17$.

The method uses the midpoint on the opposite side to split a quartic
into two rational quadratics. Changing one of their linear factors
to its conjugate gives an elliptic curve over $\mathbf Q(\sqrt2)$
of rank one. Its two formal logarithms at seven separate the
rational parameter from the repeated-square solution.

## 1. Two rational quadratics

Write $j=\sqrt2$ and $K=\mathbf Q(j)$. By simultaneous inversion
take the plus sign. The [calculation for the numerator 387](characters.md#5-the-remaining-side-quotient-at-17)
uses just the gcds and this quotient. It gives $V=1$, $X=13$,
$M=7$, and, for $Q=x/17$,
$$
 \begin{aligned}
 Z_d&=7R+26H,&Z_s&=-7R+26H,\\
 e&=13R+7H,&y_s&=13R-7H,\\
 Q^2&=R^2-2H^2,&182&\mid H.
 \end{aligned}
$$
Here $R,H$ are coprime integers since a common prime would divide
$Z_s,y_s,x$. Also $R>0$ and $H\ne0$.

The remaining corner and its midpoint with $z_d$ give
$$
 \begin{aligned}
 z_t^2 &=289R^2+728RH-578H^2,\\
 r_t^2 &=169R^2+546RH+49H^2=(13R+21H)^2-2(14H)^2.
 \end{aligned}                                                     \tag{1}
$$
The element $R+(21+14j)H/13$ is integral with odd square norm
$(r_t/13)^2$. Its two coordinates are coprime, since the second
has prime support in $H$ and any prime in $14$ already divides
$H/13$. The element is totally positive. Indeed (1) gives
$R+728H/289>0$, which implies $R+21H/13>0$.
The conjugate ideals are therefore coprime and each is a square.
Use that $\mathbf Z[j]$ is norm Euclidean and every totally positive
unit is a square. Write
$$
   R+(21+14j)H/13=(m+nj)^2,\qquad
   R=(m-n)(m-2n),\qquad 7H=13mn .
$$
Thus $m,n$ are coprime, $m$ is odd, $n$ even and $98\mid mn$.

We claim that
$$
                 Z=R+(364+387j)H/289
$$
is a square in $K$. Its norm is $z_t^2/289$ by (1), and it is
totally positive by the same inequality as before. The numerator
of $Z$ and its conjugate can only have common primes over
$2,3,43,17$, by subtraction and $(R,H)=1$. The norm of the
numerator is odd. Neither 3 nor 43 divides $z_t$, since 2 is
a nonsquare at both and $G_t=17$.
At 17 we have $17^2\mid RH$ by (1). If $17\nmid H$ the
numerators have no common prime above 17. Otherwise $17^2\mid H$
and $Z$ is integral there. At one place above 17,
$364+387j\equiv0$, so $Z\equiv R$ is a unit. In all cases the
orders of $Z$ are even, proving the claim by the same unit argument.

Also $R+jH$ is a square by its positive embeddings, odd square
norm and coprime coordinates.

**The last outer gcd.** We claim $L=(z_t,z_d)=1$. First we
show $41\mid H$. Reduce projectively in $[R:H]$ at 41. In
addition to $Q^2,z_t^2,r_t^2$ we have the two squares
$$
              y_t^2=289Q^2+364RH,\qquad r_s^2=49R^2+676H^2 .
$$
Checking these five forms for $(R,H)=(1,h)$ with
$h=0,\ldots,40$ and $(0,1)$ against the squares of $0,\ldots,20$
modulo 41 leaves the first column below. The remaining columns
give the quadratic characters at $j=17\bmod41$ of the three
squares in $K$ just proved, evaluated at the chosen representative.

| $[R:H]$ | $R+jH$ | $R+(21+14j)H/13$ | $Z$ |
|---|---|---|---|
| $[1:0]$ | $+$ | $+$ | $+$ |
| $[1:4]$ | $-$ | $+$ | $-$ |
| $[1:11]$ | $-$ | $-$ | $+$ |
| $[1:18]$ | $+$ | $-$ | $+$ |
| $[0:1]$ | $-$ | $+$ | $-$ |

A common change of scale affects all three characters alike.
Thus $41\mid H$, and $R$ is a nonzero square modulo 41.
The roots $z_t,z_d,r_t$ reduce to $17R,7R,13R$ up to signs.
Consequently the signed progression expressions
$2r_t\pm(z_t+z_d)$ are, up to sign, $R$ times one of
$2,16,36,50$, all squares modulo 41. By the
[local character rule](characters.md#3-local-characters-away-from-the-denominator)
we have $(L/41)=1$, as $-1$ is also a square there.

The [divisor table](characters.md#1-five-divisors-of-four-integers)
gives $L\mid23\cdot751$ and $Y=(e,y_t)\mid5\cdot41\cdot569$.
Now $(23/41)=1$ and $(751/41)=-1$, so $751\nmid L$.
If $L=23$, the [reciprocity conditions](characters.md#2-reciprocity-and-two-unrestricted-consequences)
give $(2/Y)=\eta(23)=-1$ and $(Y/17)=1$. The first forces
$5\mid Y$. Since 5 and 41 are nonsquares modulo 17 while 569
is a square, the second forces $41\mid Y$. This contradicts
$e\equiv13R\not\equiv0\bmod41$, proving $L=1$.

**The two factors.** Substitution gives
$$
 \begin{aligned}
 F_1&=49m^2-98mn-289n^2,&
 F_2&=289m^2+196mn-196n^2,\\
 F_1F_2&=49z_t^2,&2F_1+F_2&=387(m^2-2n^2).
 \end{aligned}
$$
Both factors are $1\bmod4$. A common prime cannot be 7 by
coprimality of $m,n$. It would divide $z_t$, so cannot be 3 or 43.
Hence it would divide $m^2-2n^2$, thus $r_t$, and then $z_d$,
contrary to $L=1$. Both factors are consequently squares.
Modulo 7, $F_1\equiv-17^2 n^2$, forcing $7\mid n$ and then
$49\mid n$.

## 2. The elliptic projection

Set
$$
    w=\frac n{7m}\in7\mathbf Z_7,\qquad
    a=-7-13j,\quad b=(686+1274j)/289,\quad k=-21+13j.
$$
Then $Z/m^2=(1+\bar a w)(1+bw)$ and
$F_1/(49m^2)=(1+aw)(1+\bar a w)$. Hence $(1+aw)(1+bw)$ is
a square in $K$. It follows that
$$
         G(w)=(1+aw)(1+bw)(1+kw+98w^2)\in K^{*2},                \tag{2}
$$
since the last factor is $(R+jH)/m^2$.

Put $z=w/(1+aw)$ and
$$
 f(z)=(1+(b-a)z)((1-az)^2+kz(1-az)+98z^2)
      =G(w)/(1+aw)^4 .
$$
Write $d_0=(1831284+3400956j)/289$ for its leading coefficient.
With $\xi=676+d_0 z,\ \upsilon=d_0\sqrt{f(z)}$ the equation is
$$
 \begin{aligned}
 E:\quad \upsilon^2&=\xi(\xi^2+A\xi+B),\\
 A&=(70434j-17273)/289,\\
 B&=(4388797504+4666111632j)/83521 .
 \end{aligned}                                                     \tag{3}
$$
Call the resulting point $P$ and put $P_0=(676,d_0)$, one of
the points at $w=0$.

## 3. Isogeny descent

Write $D=A^2-4B$ and $E'$ for the curve with coefficients
$-2A,D$ in place of $A,B$. Use the
[two-isogeny calculation](../hadamard/pure-isogeny.md#3-application-to-an-isogeny-pair).
For each curve take the space of square classes in $K^\times$
belonging to the abscissa image at every place. The identity
maps to 1, the point $(0,0)$ to $B$ or $D$. The two local image
dimensions sum to two at odd places and four at the dyadic place.
The sum of the two **global point** image dimensions is the
rank plus two by the isogeny exact sequence there.

The table gives all finite places needed. A pair $(p,h)$ specifies
$j\equiv h\bmod p$ and the unmarked odd primes are inert. The
columns of witnesses list actual abscissas, with $*$ denoting the
class at $(0,0)$. Empty columns denote trivial images.
Use $\pi=1+3j$ and $C=2-A/2$.

| Place | $v(B)$ | $v(D)$ | $E$ | $E'$ |
|---|---:|---:|---|---|
| 2 | 9 | 0 | $*, C,-4j,2(1+j)$ | |
| 3 | 0 | 5 | | $*,A+2$ |
| $(7,3),(7,4)$ | 3 | 0 | $*,C$ | |
| 13 | 3 | 0 | $*,13$ | |
| $(17,11)$ | $-4$ | $-4$ | $1/(2\pi^2)-A/2$ | $3/(2\pi^2)$ |
| 43 | 0 | 2 | | $43,1+j$ |
| $(113,51)$ | 0 | 1 | | $*,A+2+j$ |
| $(439,418)$ | 0 | 1 | | $*,21+j$ |

For the support and orders in the table use
$$
 \begin{aligned}
    \pi^2 A&=1789+4272j,\\
    \pi^4 B&=j^9\cdot 7^3\cdot13^3(1+j)^2,\\
    \pi^4 D&=-3^5\cdot43^2(11+2j)(21+j)(1+j).
 \end{aligned}
$$
Outside the table both local images consist of all classes of
even order. Indeed the equations force even order, and each
such space has dimension one. For the odd rows the orders of
the cubic values at the listed nonzero abscissas, in row order,
are $4,0,0,2,-6,-6,2,0,0,2$. Removing these powers of the
rational prime leaves square residues in every case. For
independence, each pair with a star except at 13 and 439 has
one odd order and one nonsquare unit class. In those two exceptions
both classes have odd order and the unit part of their quotient
has nonsquare residue. For example, at 13 the quotient $B/13$
has order two and $B/13^3\equiv8j$ has nonsquare norm $2$.
Both witnesses at 17 have the nonsquare unit class.
At 43 the two classes have odd order and nonsquare unit class,
respectively. For inert primes a residue is square exactly when
its norm is square in the prime field.

At 2 represent an element by $(v,u_0,u_1)$ where the order $v$
is normalized by $v(j)=1$, and the unit part modulo $j^5$ is
$u_0+ju_1$ with coordinates taken modulo $8,4$. A square has
even order and unit residue $(1,0)$ or $(3,2)$, and these
conditions suffice by Hensel lifting. The four classes in the
table give
$$
                 (9,1,2),\quad(-2,5,2),\quad(5,7,0),\quad(2,1,1).
$$
They are independent by multiplication modulo $j^5$.
The three nonzero abscissas give cubic values with orders
$-6,10,4$ and unit residue $(3,2)$ in each case. The local
dimension sums now prove the table.

For $E$, the trivial images at $3,43,113,439$ and the even-order
image at 17 leave only the generators
$$
                    -1,\ 1+j,\ j,\ 1+2j,\ -1+2j,\ 13
$$
by principality. At 43 only $1+j$ has nonsquare unit residue,
by taking norms. At 3 the exponents of $1+2j,-1+2j$ must
then agree. The positive real embedding requires a positive
abscissa since $D<0$ there. This leaves $7,13,j$.
In particular 7 and 13 actually belong to the everywhere local
space. They are squares at the four trivial images, as checked
by reduction, and the table and positivity handle the other places.

For $E'$ the order restrictions leave
$$
                  3,\ 43,\ 11+2j,\ 21+j,\ 1+j,\ -1.
$$
The two trivial images above 7 and positivity at the negative
real embedding of $j$ give the independent binary rows
$$
               (101101),\qquad (101011),\qquad (000011).
$$
Indeed $B$ is negative at the latter embedding.
Triviality at 2 adds at least one more constraint since 43
satisfies these rows but fails the dyadic square test.
The everywhere local dimensions are thus at most three and two.

## 4. A nonzero pairing

Apply the [pure pairing on the dual curve](../hadamard/pure-isogeny.md#1-statement)
to the two locally allowed classes $7,13$ on $E$. The nonzero
roots on $E'$ are $A\pm2\sqrt B$, with $B$ nonsquare by the
table. Put $t=A/2$ and $N=t^2-B$. The conics for the first class are
$$
                7uv+w_0^2=0,\qquad (u-tv)^2-Nv^2=7z_0^2.
$$
A point for the second conic is given by
$$
   \alpha=231179-97741j,\quad\beta=61805j-52039,\quad
   \gamma=14j-52,\qquad \alpha^2-7\beta^2=N\gamma^2.
$$
These coefficients generate the unit ideal since the absolute norms
of $\alpha,\beta$ are $34337123879,4931658529$ and are coprime.
The pairing is the product of
$(13,TJ)_{\mathfrak p}$ with
$$
         T=7v-u+2w_0,\qquad
         J=\alpha(u-tv)-\gamma Nv-7\beta z_0 .
$$
Relative to the cited formula the first tangent is divided by
two and the second multiplied by $\gamma$. Both changes preserve
the product by reciprocity. At real places 13 is positive, and at the places
over $3,17,43,113,439$ in the table it is a square.
At all odd places outside the table the conics are unimodular
and the tangents primitive. Each projection of a primitive local
point is primitive by the two equations. Thus both tangent
orders are even by the [unimodular conic argument](../hadamard/sixty-five.md#4-a-tangent-pairing-for-the-second-row),
choosing points off the tangent zeros.

At the remaining four places use the following values. In this
table $z_*$ approximates $z_0$, and $v_{\mathfrak p}$ of the
residual $z_*^2-((u-tv)^2-Nv^2)/7$ is in the column headed $h$.

| Place | $(u,v,w_0)$ | $z_*$ | $h$ | $v_{\mathfrak p}(T)$ | $v_{\mathfrak p}(J)$ |
|---|---|---|---:|---:|---:|
| 2 | $(-4/7,1,2)$ | $2-2j$ | 14 | 0 | $-2$ |
| $(7,3)$ | $(0,1,0)$ | $14$ | 3 | 1 | 1 |
| $(7,4)$ | $(-343,1,49)$ | $-7$ | 4 | 1 | 3 |
| 13 | $(1,0,0)$ | $j$ | 1 | 0 | 0 |

Hensel's lemma gives an exact root with error of order at least
$h-v_{\mathfrak p}(2z_*)$. Multiplication by $7\beta$ adds
orders $0,1,2,0$ respectively, so substitution of $z_*$ determines
the displayed orders and leading residues. At two and the two
places over seven, adjoining $\sqrt{13}$ gives the unramified
quadratic extension. At two use the irreducible reduction of
$X^2-X-3$. Thus the first three symbols are positive by parity.
At 13, $TJ\equiv3+7j$ has norm $2\bmod13$, a nonsquare, so
the last symbol is negative.

The pairing is therefore nontrivial. By
[the radical bound](../hadamard/pure-isogeny.md#3-application-to-an-isogeny-pair)
the actual abscissa image on $E$ has dimension at most one.
Keeping the bound two for its dual shows that $E(K)$ has rank
at most one.

## 5. The two places above seven

At $j=6\bmod17$ and $j=24\bmod41$ the reductions have
$(A,B)=(0,9),(28,3)$ and orders $20,42$, respectively,
by counting the square values of the cubic. Both have good
reduction. Injectivity on prime-to-residue-characteristic
torsion gives $E(K)_{\rm tors}=\{O,(0,0)\}$.

At both places over 7 the model is minimal since
$16(A^2-3B)$ is a unit. Equation (3) reduces to
$\upsilon^2=\xi^2(\xi+5)$. The point $P_0$ reduces to
$(4,\pm2)$ of order four on the smooth locus, with double
$(2,0)$. Since $w\in7\mathbf Z_7$, $P$ reduces to $P_0$
or $-P_0$ at each place. The signs must agree. Indeed the
rank bound gives relatively prime integers $m_1,n_1$ with
$m_1P-n_1P_0$ torsion. This difference has smooth reduction,
so it cannot be $(0,0)$ and is the identity. Thus
$n_1\equiv\pm m_1\bmod4$ at both places with the indicated
signs, forcing both integers odd and the signs identical.
Negate $P$ if necessary. Now $P-P_0$ and $4P_0$ are formal at
both places.

Use the parameter $T=-\xi/\upsilon$ and the formal logarithm
$\mathcal L$ for $d\xi/(2\upsilon)$. In the product of the two
completions use the basis $1,j$ over $\mathbf Q_7$. It is an
integral basis there since the two residues $3,4$ are distinct.
Two doublings give
$$
                    T(4P_0)/7\equiv303+147j\pmod{343}.
$$
For a check using only unit divisions, first double by the slope
$(3\xi^2+2A\xi+B)/(2\upsilon)$ in (3). This gives
$(U,V)=2P_0\equiv(289+2219j,1988+1764j)\bmod2401$.
For the second doubling put
$M_0=3U^2+2AU+B,\ h=2V,\ W=M_0^2-(A+2U)h^2$. Then
$$
 T(4P_0)=\frac{-h W}{M_0(Uh^2-W)-Vh^3}
            \equiv2121+1029j\pmod{2401}.
$$
The expansion $\mathcal L=T+AT^3/3+\cdots$ follows by integrating
the invariant differential. All further terms have order at least
five at $T\in7\mathbf Z_7$, since the differential is even and
integral. As the coefficient of $j$ in $A$ is divisible by seven,
the two coordinates of $\mathcal L(4P_0)/7$ have orders zero and
**exactly two**.

In contrast, translation invariance and (2) give
$$
        \frac{\mathcal L(P-P_0)}w
          =\frac1{2w}\int_0^w G(v)^{-1/2}\,dv
$$
on the branch with constant term 1 for the square root.
Here $w\ne0$ by distinctness. The coefficient of $j$ in the
linear coefficient of $G$ is $1274/289$, divisible by 49, and
in its quadratic coefficient it is divisible by seven. The
same divisibilities hold for $G^{-1/2}$. Its series is integral,
and for every $i\ge3$ one has $i-v_7(i+1)\ge3$. The displayed
vector therefore has first coordinate a unit and second coordinate
divisible by **at least three** powers of seven.

The two vectors cannot be proportional over $\mathbf Q_7$,
whereas the relation after aligning signs, with $n_1\equiv m_1\bmod4$,
implies
$$
 m_1\mathcal L(P-P_0)=\frac{n_1-m_1}{4}\mathcal L(4P_0).
$$
Here $m_1$ is odd and $w\ne0$. This contradiction proves the theorem.
