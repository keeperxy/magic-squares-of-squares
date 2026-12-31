# A two-square obstruction for the side case of unit exponent one

**2026-12-31. Proposed AI-generated proof, unrefereed.** This is an
unconditional rational-point calculation. Its application to a corner
requires the indicated reduction to the two square conditions.

**Theorem.** Let $a,b$ be coprime integers and put
$$
 g=2b^2-a^2,\qquad h=g+4ab,\qquad r=g-8ab.
$$
If both $g$ and $2h^2-r^2$ are squares in $\mathbb Q$, then
$a=b=\pm1$ with matching signs. Both squares are then 1.

Equivalently, the only finite rational $w$ for which both
$$
 2-w^2,\qquad w^4-32w^3-36w^2+64w+4
$$
are squares is $w=1$. Indeed, clearing denominators multiplies these
expressions by $b^2$ and $b^4$. The homogeneous statement also excludes
$b=0$ immediately.

Thus a reduction requiring $G^2=g$ with $G>1$ and the second square
above is impossible at every height. The sextic
$$
 4w^6-20w^5-63w^4+112w^3+124w^2-144w+36
$$
takes the square value $49$ at the surviving point. The proof does
not require a classification of rational points on the sextic alone.

## 1. Splitting the quartic

Write $s=\sqrt2$, $K=\mathbb Q(s)$, $u=1+s$, $A=u^2=3+2s$.
Use a bar for conjugation and $N$ for the norm to $\mathbb Q$.
The ring $\mathcal O_K=\mathbb Z[s]$ is Euclidean for the absolute
norm. Rounding both coefficients of an element of $K$ leaves an error
$e+fs$ with $|e|,|f|\le1/2$, hence $|e^2-2f^2|\le1/2$.
Every totally positive unit is a square. Indeed, multiplying by a power
of $A$ puts its first embedding $v$ in $[1,A)$. Its conjugate is
$1/v$, so the integer $(v+1/v)/2$ lies in $[1,3)$. The value 2 would
require $2n^2=3$ for an integer $n$, leaving only $v=1$.
Since $-1$ and $u$ realize all sign patterns by multiplication,
the unit square classes are represented by $1,-1,u,-u$.

We have $g>0$, since $g=0$ is impossible. Also $a,b$ are odd, since
a rational square that is integral is an integer square and either
choice of opposite parities gives $g\equiv2$ or $3\pmod4$. Put
$$
 C=\frac{r+sh}{u}=g+(16-12s)ab,\qquad
 C\bar C=2h^2-r^2.
$$
This product is nonzero, since otherwise $r=h=0$, forcing $ab=g=0$.
It is positive by hypothesis. One of $C,\bar C$ is at least $g$
because the coefficients $16\pm12s$ have opposite signs. Thus $C$
is totally positive.

In fact $C$ and $\bar C$ are coprime. Their difference is $-24sab$.
A common prime above an odd prime dividing $ab$ would divide $g$,
contrary to coprimality of $a,b$. The prime over 2 is excluded by
oddness of $g$. At 3, a common divisor would require
$g+ab\equiv0\pmod3$, with $a,b$ both units, hence $a\equiv-b\pmod3$.
Writing $a=-b+3k$ then gives
$$
 r=9(b^2-2bk-k^2),\qquad h=-3b^2+18bk-9k^2.
$$
Consequently $(2h^2-r^2)/9\equiv2\pmod3$, impossible for a square.
This finishes the coprimality proof. Unique factorization applied to
$C\bar C$, followed by the totally positive unit observation, gives
$C\in K^{\times 2}$.

Set
$$
 X=\frac{sb-a}{sb+a}=\frac{g}{(sb+a)^2}.
$$
Then $N(X)=1$ and
$$
 X^2+A X-1=\frac{A C}{(sb+a)^2},
$$
using $A(16-12s)=-4s$. Both $X$ and this last expression are squares
in $K$. We therefore have a point $P=(X,Y)$ on
$$
 E:\quad Y^2=X(X^2+A X-1).
$$

## 2. The rank is at most one

We use the standard two-isogeny descent formula over a number field
([T. Fisher, *Elliptic Curves*, notes by S. Pancratz, Lemmas 16.3–16.4](https://www.pancratz.org/notes/Elliptic.pdf#page=62)).
For a nonsingular curve $D:y^2=x(x^2+c x+d)$ with integral coefficients
let $I(D)$ consist of the square classes of nonzero $x$-coordinates
of $D(K)$, together with $1$ and $d$ from the identity and $(0,0)$.
For $D'$ with coefficients $-2c,c^2-4d$ one has
$$
 2^{\operatorname{rank}D(K)}=|I(D)|\,|I(D')|/4.
$$
Outside primes dividing $d$ every class has even valuation. Indeed
for negative valuation of $x$ the term $x^3$ dominates and for
positive valuation the term $dx$ dominates.

For $E$ the coefficient $d=-1$ is a unit. Thus $I(E)$ consists only
of unit classes. Let $\pi=7+4s$, of norm 17, so $s\equiv11\pmod\pi$.
We have
$$
 B=A^2+4=3\pi.
$$
All classes in $I(E)$ have square unit part modulo $\pi$. For a unit
$X$ this follows from
$$
 Y^2\equiv X(X+A/2)^2\pmod\pi
$$
unless $X\equiv-A/2$, which itself is a square since $A=u^2$ and
$-1/2\equiv 5^2\pmod{17}$. For $X$ of positive or negative valuation,
the leading term is $-X$ or $X^3$ respectively, and $-1$ is a square
modulo 17. These arguments use the unit part after removing the even
power of $\pi$. They also allow the exceptional classes $1,-1$.
But $u\equiv12\pmod\pi$ and $12^8\equiv-1\pmod{17}$. This excludes
both $u$ and $-u$, so $|I(E)|\le2$.

The companion curve is
$$
 E':\quad Y^2=X((X-A)^2+4).
$$
Its nonzero $X$-coordinates are totally positive, as is $B$.
Since 3 is inert and $\pi$ is prime, the only possible classes are
$1,3,\pi,3\pi$. Indeed, these are totally positive representatives
for all choices of valuation parity on the support of $B$, and any
remaining totally positive unit is a square. Hence $|I(E')|\le4$,
proving the rank bound.

## 3. A common direction in the kernel of reduction at 5

The prime 5 is inert and the discriminant $16B$ of $E$ is a unit
there. Work over the completion $K_5$ with ring $\mathcal O$,
residue field $\mathbb F_{25}$ and valuation $v(5)=1$. Write
$\Gamma$ for the subgroup of $E(K)$ reducing to the identity.
For a nonidentity point $D\in\Gamma$ put $t(D)=-X(D)/Y(D)$.
We claim that
$$
 \frac{t(D)}{5^{v(t(D))}}\bmod 5\ \in\ \mathbb F_5^\times u. \tag{1}
$$

We recall the elementary formal group facts used here
([A. Snowden, *Elliptic curves over DVRs*, “The kernel of reduction”](https://public.websites.umich.edu/asnowden/teaching/2013/679/L08.html)).
The parameter $t$ identifies the local kernel with $5\mathcal O$,
with the identity at zero and addition by an integral power series
whose linear part is the sum. To compare with the short Weierstrass
model in that reference, replace $X$ by $X'=X+A/3$. The parameter
$t=-X'/Y+(A/3)/Y$ differs from $-X'/Y$ by an integral series of
order at least three, since $1/Y$ has that order at the identity.
This change of parameter is invertible over $\mathcal O$.
Negation here sends $t$ to $-t$.
Thus multiplication by any integer $m$ has series
$mt+O(t^3)$, with integral coefficients and no quadratic term.
For $5\nmid m$ the first nonzero residue digit of $t$ is therefore
multiplied by $m\bmod5$. For $m=5$ the valuation goes up by one
and that digit stays unchanged, since $3v(t)>v(t)+1$.
In particular $\Gamma$ is torsion-free. By Mordell–Weil and the rank
bound, it is cyclic if nonzero. The leading residues of all its
nonzero elements then lie on one $\mathbb F_5$-line, by applying the
two multiplication rules to a generator.

To identify the line, take $Q=(2,-L)$ with $L=4+s$, since
$L^2=2(3+2A)$. Put $(x_2,y_2)=2Q$. The tangent slope is
$\lambda=-(23+8s)/(2L)$, so
$$
 x_2=\frac{25}{4L^2},\qquad
 y_2=L+\lambda(2-x_2)=-\frac{5}{L}-\lambda x_2.
$$
Thus $2Q$ reduces to $T=(0,0)$ and is different from $T$.
Adding $T$ sends $(x,y)$ to $(-1/x,y/x^2)$ by the chord formula.
Consequently $D_0=2Q+T$ is nonzero in $\Gamma$ and
$$
 \frac{t(D_0)}5=\frac{x_2}{5y_2}
 \equiv-\frac1{4L}\equiv\frac1{s-1}=u\pmod5.
$$
This proves (1) without needing a generator of $E(K)$.

## 4. Uniqueness in the two possible residue classes

When $5\nmid b$, the first square condition gives
$w=a/b\equiv\pm1\pmod5$, since $2-w^2$ is a nonsquare for
$w\equiv0,\pm2$. The quartic at $-1$ is $-63\equiv2\pmod5$,
leaving only $w\equiv1$. When $5\mid b$, we have $X\equiv-1$.
In either case $sb+a$ is a unit at 5. The reduction of $P$ must
match that of one of the following four points:
$$
 P_1=(u^{-2},\ \pm u^{-3}),\qquad
 P_\infty=(-1,\ \pm u).
$$
Indeed these points lie on $E$, their $X$-coordinates are the values
of $(sb-a)/(sb+a)$ for $a=b$ and $b=0$ respectively, and the two
$Y$-values in each pair are distinct modulo 5. Their $X$-coordinates
have norm one.

Choose the matching point $P_0=(X_0,Y_0)$ from this list. If
$D=P-P_0$ is nonzero, put $t=t(D)$ and $n=v(t)\ge1$.
Translation by $D$ gives
$$
 X(P)=X_0+2Y_0t+O(t^2).
$$
For clarity, the curve equation gives $X(D)=t^{-2}-A+O(t^2)$
and $Y(D)=-X(D)/t$. The line through $P_0,D$ has slope
$-t^{-1}-X_0t-Y_0t^2+O(t^3)$, which gives the displayed formula
by squaring and subtracting $A+X_0+X(D)$. All error coefficients
are integral at 5.

Since conjugation preserves the valuation and $N(X(P))=N(X_0)=1$,
taking the norm of $X(P)/X_0$ now gives
$$
 0\equiv\operatorname{Tr}_{K_5/\mathbb Q_5}
 \left(2\frac{Y_0}{X_0}\frac{t}{5^n}\right)\pmod5.
$$
The omitted terms before dividing by $5^n$ have valuation at least
$2n$. By (1), this congruence requires the trace of $2uY_0/X_0$
to vanish modulo 5. At $P_1$ that trace is $\pm4$, and at
$P_\infty$ it is $\pm12$. Neither vanishes.

Thus $P=P_0$. The value $X=-1$ forces $b=0$, already excluded.
The value $X=u^{-2}=(s-1)/(s+1)$ forces $a=b$. Coprimality gives
the stated conclusion, and substitution proves the converse.
