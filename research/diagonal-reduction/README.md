# Two partial powers on one diagonal, with one bounded ratio

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

This note reduces the diagonal case of the
[double-support problem](../partial-double-support/) to finitely many
explicit monomial sections. It uses the surface and the extra midpoint
of [the two-prime series argument](../double-series/) and adapts the
[Laurent construction for a shared side](../double-reduction/).

On the diagonal each coefficient we cancel can cost two rational
linear conditions because the branches involve a square root of
$-1$. The extra midpoint supplies a quadratic extension of the
function field and doubles the available dimension. The proof works
for **every pair of reduction signs** of that midpoint at the two
primes.
Using both remaining midpoints gives an additional
[gap from the full exponents](slopes.md).

## 1. Result

At either of the two largest [coefficient corners](../progression-extension/)
of a primitive grid of nine distinct positive squares, write $x$ for
the corner root, $z_t$ for the opposite root and $z_i,z_j$ for the
neighbors. Suppose
$$
 \begin{gathered}
 x=PQ,\qquad P=p^k,\quad Q=q^\ell,\qquad p,q\text{ distinct primes},\\
 \gcd(x,z_t)=AB,\qquad A=p^g\ge B=q^h,\qquad
 0<g<k,\quad 0<h<\ell,\qquad k/g\le R .
 \end{gathered}
$$
Take $R\ge2$ integral, rounding up if needed. There is no upper
bound assumed on $\ell/h$. All logarithms in this note are base two.
Set
$$
 M=4R+4,\quad L=300M,\quad N=50L,\quad
 H_0=2^{10000L^3},\quad H=H_0^{16}.
$$

**Reduction theorem.** For the norm-one elements $X,u,v$ of §2,
take positive real roots in
$$
                v=U^b,\qquad u=V^d,\qquad X=\mu U^a V^c .       \tag{1}
$$
One can choose integers $a,b,c,d$ with
$$
 \begin{gathered}
 1\le a,b,d\le N,\quad 0\le c\le N,\qquad
 \gcd(a,b)=\gcd(c,d)=1,\\
 32a/15\le b\le 2Ra,\qquad 32c/15\le d,\qquad
 \begin{cases}
 c>0 & (B>H),\\
 (c,d)=(0,1) & (B\le H),
 \end{cases}\\
             p^{|bg-2ak|}\le H,\qquad q^{|dh-2c\ell|}\le H .
 \end{gathered}                                                  \tag{2}
$$
The coefficient $\mu>0$ belongs to the finite list (17) below.
With $m=\mu^2$, the plane curve is
$$
 \boxed{(1+U^{2b})(1+V^{2d})-m U^{2a}V^{2c}
 -m^{-1}U^{2(b-a)}V^{2(d-c)}-6U^bV^d=0.}                       \tag{3}
$$
It has bidegree $(2b,2d)$ and constant term one. The same list
covers the bounded range $A\le H$, where $x<12H^{3R+1}$.

All $U,V,\mu$ arising here lie in one effectively specified number
field depending only on $R$. At finite places $U$ is supported only
over $p$ and $V$ only over $q$. At every infinite place $U,V$ and
their inverses have absolute values below 16. When $c=0$, $\mu$ has
order $h$ at every extension of the chosen place over $q$, normalizing
the order of $q$ to one.

The bounds in (2) concern **listed slopes**, allowing bounded errors
in the orders. In particular $a/b,c/d\le15/32<1/2$. The reduction
through §6 uses only $r_i$ after orienting the two sides, and gives
the weaker $2a\le b$, $2c\le d$. Section 7 uses $r_j$ as well
to obtain the displayed gap.

## 2. The two orientations and a height comparison

We have
$$
 x^2+z_s^2=2y_s^2\ (s=i,j,t),\qquad z_i^2+z_j^2=x^2+z_t^2,
 \qquad z_t<x,\qquad 2r_i^2=z_i^2+z_t^2 .
$$
The last midpoint will be used after labeling the neighbors.
By the [corner facts](../progression-extension/README.md#2-a-signed-norm-at-a-corner),
the two sides are primitive, $x$ is odd and both primes split in
$K=\mathbf Q(\sqrt2)$. The corner identity makes $-1$ a square
modulo both primes, so $p,q\equiv1\pmod 8$ and $p,q\ge17$.

Put $w_s=(Z_s+\sqrt2 y_s)/x$ with $Z_s=\pm z_s$. Its norm is
$-1$ and reversing $Z_s$ inverts $w_s$. At the positive embedding
$w_s$ and its inverse are positive and below $\sqrt2+\sqrt3$
since $z_s<\sqrt2 x$. The two orders at $p$ are $\pm k$ on the
sides and $\pm(k-g)$ on the diagonal, with the corresponding
orders at $q$. Indeed, after removing the common power from the
numerator, at least one of the two conjugate factors is a unit and
their product is minus the square of the reduced denominator.

Choose places $\mathfrak p,\mathfrak q$ where $w_t$ has poles.
Orient both sides to have poles at $\mathfrak q$. Their orders
at $\mathfrak p$ are opposite. Otherwise $w_j/w_i$ would be a
totally positive unit of norm one and trace
$$
 \frac{2(2y_i y_j-Z_i Z_j)}{x^2}
 \le \frac{2(x^2+z_i^2+z_j^2)}{x^2}<6 .
$$
The only such unit in $\mathbf Z[\sqrt2]$ is one, since
$C^2-2D_0^2=1$ with $1\le C<3$ forces $C=1$. This would give
$z_i=z_j$. Label the side with the pole at $\mathfrak p$ by $i$.
Set
$$
 X=w_t/w_i,\qquad u=1/(w_iw_j),\qquad v=w_j/w_i,\qquad
 D=uv=w_i^{-2},\qquad T=\frac{2\sqrt2\,r_i}{xw_i}.
$$
Then
$$
 \begin{array}{c|rrr|rrr}
 &w_t&w_i&w_j&X&u&v\\ \hline
 \mathfrak p&g-k&-k&k&g&0&2k\\
 \mathfrak q&h-\ell&-\ell&-\ell&h&2\ell&0
 \end{array}                                                     \tag{4}
$$
and the orders are negated at the conjugate places. There is no
other finite support for these six elements. Both embeddings of
$X,u,v$ are in $(1/16,16)$, with conjugation acting by inversion.
Both absolute values of $T$ are below 16 since $r_i<\sqrt2 x$.

Using $w_s^2+w_s^{-2}=2+4z_s^2/x^2$ in the corner and midpoint
identities gives [equations (2) and (5) of the series argument](../double-series/)
in the form
$$
 \begin{aligned}
 E&=(1+u^2)(1+v^2)-X^2-D^2/X^2-6D=0,\\
 T^2&=G=(1+X^2)(1+D^2/X^2)-4D,\qquad \bar T=T/D .
 \end{aligned}                                                   \tag{5}
$$
In particular $T$ is integral away from $p,q$. At $\mathfrak p$,
$u^2+1$ and $T^2-1$ have order exactly $2g$, since $X^2$ gives
the unique leading term in both. At $\mathfrak q$ the corresponding
orders for $v^2+1$ and $T^2-1$ are $2h$. The two residues of $u$
over $p$ are **opposite** square roots of $-1$, identifying both
residue fields with $\mathbf F_p$, since $\bar u=1/u$. Likewise
for $v$ over $q$. Write $\tau_p,\tau_q\in\{1,-1\}$ for the residues
of $T$ at the chosen places. At the conjugate places it is $T/D$
that has those residues.

### One step of the biquadratic recurrence

For the height comparison we only need the constant coefficient
in the [recurrence starting with $v,u$](../double-series/README.md#1-the-common-variable-and-height-recurrence).
The other root with $v$ fixed has product with $u$ equal to
$C_1/A_1$, where
$$
 A_1u^2-6vu+C_1=0,\qquad
 A_1=1+(1-X^{-2})v^2,\qquad C_1=1+v^2-X^2 .
$$
At $\mathfrak q$, $A_1$ has order $-2h$, so in
$C_1=6vu-A_1u^2$ the two orders are $2\ell$ and $4\ell-2h$.
Thus $C_1\ne0$ and its order is $2\ell$. At the conjugate place
it has order $-2h$ by its explicit formula. Its orders over $p$
are $0,-4k$. At infinity use
$$
 C_1=D(w_i^2+w_j^2-w_t^2).
$$
At both embeddings the factor in parentheses has absolute value
below 12, since $w_i^2+w_i^{-2}+w_j^2+w_j^{-2}<12$ and
$w_t^2+w_t^{-2}<6$. As $D$ has norm one, this gives
$$
       \frac{Q^2}{P^4B^2}\le |\operatorname{Nm} C_1|<144,
       \qquad Q<12P^2B,\qquad x<12 A^{3R+1}.                  \tag{6}
$$
In particular, with
$$
 \alpha=2k/g-1,\qquad \beta=2\ell/h-1,
$$
we have
$$
 1<\alpha<M,\qquad \beta>1,\qquad
 \beta\log B=2\log Q-\log B<M\log A .                         \tag{7}
$$
Indeed $2\log Q-\log B$ is at most
$(4R+1)\log A+2\log12$ by (6), and $A\ge17$.

## 3. The quadratic extension and its expansions

Use Laurent coordinates
$$
                         X,\qquad Y=v/X,\qquad Z=u/X .
$$
In $X,Y,u$ the surface equation becomes
$$
 A_2u^2+2B_2u+C_2=0,\qquad
 A_2=1+(X^2-1)Y^2,\quad B_2=-3XY,\quad C_2=1-X^2+X^2Y^2 .     \tag{8}
$$
This equation is absolutely irreducible. The discriminant divided
by four specializes at $Y=0$ to $X^2-1$. A square in
$\overline{\mathbf Q}(X,Y)$ that is a polynomial must be a polynomial
square by unique factorization, which this specialization excludes.
The linear coefficient is a unit in the Laurent ring in $X,Y$,
so the quadratic is primitive there. The coordinate changes are
invertible on the torus.

**Independence of the midpoint.** The function $G$ in (5) is
nonsquare in the function field of $E=0$ even over
$\overline{\mathbf Q}$. To justify restriction to $u=0$, work over
$\overline{\mathbf Q}(X)$ and allow $u,v$ to vanish. The coordinate
ring modulo $E$ is a domain by the preceding paragraph, since $E$
has no $u$ or $v$ factor. The quotient by $u$ is the field
$$
              \overline{\mathbf Q}(X)[v]/(v^2-X^2+1).
$$
The local ring at $(u)$ is a discrete valuation ring, being
one-dimensional with principal maximal ideal. The element $G$ is
a unit there. If it were a square, its square root would also be a
unit and give a square root of $1+X^2$ in the residue field. But
on $v^2=X^2-1$ the points with $X^2=-1$ have $v^2=-2$, so $X-X_0$
is a local parameter at each such point $(X_0,v_0)$ and $1+X^2$
has order one. This proves the assertion. Thus any set of Laurent
monomials independent modulo $E$ remains independent when augmented
by its products with $T$.

At $\mathfrak p$ use $X,Y$ as expansion variables, of orders
$g,\alpha g$. With $\iota^2=-1$, the two roots for $u$ at the
origin are $\pm\iota$. On either branch take the root for $T$
with constant term $\tau_p$ in
$$
                  T^2=(1+X^2)(1+Y^2u^2)-4XYu .                 \tag{9}
$$
The series for $u,u^{-1},T$ lie in
$\mathbf Z[1/2,\iota][[X,Y]]$. The derivatives for solving
successively are $\pm2\iota$ and $2\tau_p$, and $u$ is a unit.
The series converge at the point, giving its actual values on
choosing the image of $\iota$ in $\mathbf Z_p$ and the matching
branch. Indeed the simple roots are unique for their given
residues. At $\mathfrak q$ use $X,Z$ of orders $h,\beta h$,
with $v$ in place of $u$ and $\tau_q$ in place of $\tau_p$.

Write $F$ as a rational linear combination of
$X^rY^sZ^t T^e$, $e=0,1$. Let $F^\vee$ invert $X,Y,Z$ and
replace $T$ by $T/D$, so its value is the conjugate of $F$.
In the two charts the monomial and its conjugate expand as
$$
 \begin{array}{c|cc}
 & F\text{ term}& F^\vee\text{ term}\\ \hline
 \mathfrak p &X^{r-t}Y^s u^t T^e&
             X^{-r+t-e}Y^{-s-e}u^{-t-e}T^e\\
 \mathfrak q &X^{r-s}Z^t v^s T^e&
             X^{-r+s-e}Z^{-t-e}v^{-s-e}T^e .
 \end{array}                                                     \tag{10}
$$
In particular each reflected index can shift down by one extra
step. The weight of that step in the second variable at $q$ is
$\beta$, which may be arbitrarily large.

## 4. Counting the conditions

At $\mathfrak p$ require each coefficient of $X^mY^n$ with
$m+\alpha n<L/3$ to vanish in **both** $F$ and $F^\vee$.
Set both rational coordinates of each coefficient in
$\mathbf Q(\iota)$ equal to zero. This handles the two branches
$\pm\iota$ simultaneously, since they are conjugate over
$\mathbf Q$ with the same rational $\tau_p$. It costs at most
two rational conditions per index per expansion. When we impose
conditions at $\mathfrak q$, use the analogous rule with
$Z,\beta,\tau_q$. No relation between the signs is used.

### When $\beta\le16M$

Put $I=\lceil L/\alpha\rceil$, $J=\lceil L/\beta\rceil$. In
$|r|\le L,|s|\le I,|t|\le J$ take a maximal independent subset
of the Laurent monomials modulo
$$
 E(X,XZ,XY)=1-X^2+X^2(Y^2+Z^2)-X^2Y^2 Z^2+X^4Y^2Z^2-6X^2YZ .
$$
Use the subset and its products with $T$. The dimension is
$$
 \begin{aligned}
 &2\big((2L+1)(2I+1)(2J+1)-(2L-3)(2I-1)(2J-1)\big)\\
 &\qquad=2\big((8L-4)(I+J)+16IJ+4\big)\\
 &\qquad>14L^2(1/\alpha+1/\beta+2/(\alpha\beta)).
 \end{aligned}                                                   \tag{11}
$$
Indeed the minimum powers of the equation are zero and the
maximum powers $4,2,2$. In a Laurent product the extremes in
each variable add, by viewing the other variables as coefficients
in a domain. Thus the subtracted box counts exactly the possible
multipliers of the equation with product in the original box.
The factor two follows from §3.

At $\mathfrak p$ both columns of (10) start at indices at least
$-L-J-1,-I-1$. Shift these two bounds to zero and cover each
counted lattice point by the unit square above and to the right.
The triangle area, multiplied by four for the two expressions
and the two rational coordinates, gives at most
$$
 \begin{aligned}
 \frac{2}{\alpha}
  \big(L/3+L+J+1+\alpha(I+1)+1+\alpha\big)^2
 &\le \frac{2L^2}{\alpha}(5/2+1/\beta)^2\\
 &<\frac{14L^2}{\alpha}(1+1/\beta)
 \end{aligned}                                                   \tag{12}
$$
conditions. Indeed $3+3\alpha\le L/6$ and
$(5/2+z)^2<7(1+z)$ for $0\le z\le1$. The transposed estimate
at $\mathfrak q$ holds since $3+3\beta\le3+48M\le L/6$.
Together the two costs are strictly below (11).

### When $\beta>16M$

Keep $I=\lceil L/\alpha\rceil$, take $t\in\{0,1\}$ and set
$J=1$ for upper bounds. The base monomials are independent since
the equation has width two in $Z$. Including the products with
$T$ gives $4(2L+1)(2I+1)>16L^2/\alpha$ columns. Impose conditions
only at $\mathfrak p$. The first expression of (12) with $J=1$
is at most $2(5/2)^2L^2/\alpha$, again leaving a nonzero solution.

### Lower bound on a nonzero value

Use an integral coefficient vector in the kernel. At the two
places over $p$ the orders of $F$ are each at least $gL/3$ by
termwise integrality in the convergent expansions. Away from
$p,q$ the value is integral. With conditions at $q$ the orders
there are each at least $hL/3$.

In the second case the orders at $\mathfrak q$ and its conjugate
are at least
$$
            -h(L+I),\qquad -h(L+I+1+2\beta)
$$
by (10). In particular we allow the cost of **both** $t=1$ and
$e=1$ in the reflected term. By (7), $I\le L$ and $\beta>16M$,
$$
 (2L+2I+1+2\beta)\log B
 \le\left(\frac{4L+1}{16}+2M\right)\log A
 <\frac L3\log A .
$$
Hence in either case a nonzero value satisfies
$$
                        |\operatorname{Nm} F|\ge A^{L/3}.        \tag{13}
$$

## 5. Uniform sizes and elimination

We show that if $A>H_0$ there are nonzero integer polynomials
$$
                   R_p(X,v),\qquad R_q(X,u)                     \tag{14}
$$
vanishing at the point, each of total degree at most $N$ and with
sum of absolute coefficients at most $H_0$. In particular the second
polynomial is available even when we imposed no conditions at $q$.

### Sizes of the series and kernel vector

Only total degrees through $4L$ of the power series parts of (10)
are needed. Indeed the shifted weight bound inside (12) is below
$4L$ in each chart used, and both weights are at least one.
In (8) write $W=A_2 C_2-B_2^2$ and use
$$
 u=\frac{-B_2\pm\iota\sqrt W}{A_2},\qquad
 u^{-1}=\frac{-B_2\mp\iota\sqrt W}{C_2},\qquad W(0,0)=1 .
$$
After $X,Y$ are replaced by $4X,4Y$, all three series
$u,u^{-1},T$ have Gaussian integer coefficients. Indeed the
radicand $W$ then has the form $1+4f$ with $f$ integral of
zero constant term. Its square root with constant one is $1+2s$,
where $s+s^2=f$ has an integral solution of zero constant term
by recursion. The denominators $A_2,C_2$ have constant one.
Apply the same argument to (9) after the substitution. Consequently
$4^{4L}$ clears all needed denominators even for products and
powers of these series.

For size estimates use the sum of absolute coefficients weighted
by $\delta^{\text{total degree}}$, $\delta=1/16$, denoted by
$\|\cdot\|_\delta$. It is submultiplicative. We have
$$
 \|W-1\|_\delta\le17\delta^2,\qquad
 \|A_2-1\|_\delta,\|C_2-1\|_\delta\le2\delta^2,
 \qquad \|B_2\|_\delta=3\delta^2 .
$$
For the first inequality the ordinary coefficient sum of $W$ is
at most $3\cdot3+3^2=18$ and all nonconstant terms start in
degree two. The binomial and geometric series give
$$
 \|u^{\pm1}\|_\delta
 \le \frac{3\delta^2+(1-17\delta^2)^{-1}}{1-2\delta^2}<2 .
$$
By (9), $\|G-1\|_\delta\le(13+4\delta^2)\delta^2<14\delta^2$,
so $\|T\|_\delta<2$ as well. The estimates in the other chart
are identical.

The power of $u$ or $v$ in (10) has absolute exponent at most
$L+1$. Thus after clearing denominators each rational coordinate
of each matrix entry has absolute value at most
$$
                    4^{4L}16^{4L}2^{L+2}<2^{26L}.
$$
There are at most $64L^2$ columns by the exact counts in §4.
For rank $r_0$ take a nonzero maximal minor and one more column.
The signed maximal minors on these columns give a nonzero integral
kernel vector, using a coordinate vector for rank zero. Each
entry is bounded by
$$
                  r_0!\,2^{26Lr_0}\le 2^{1800L^3},
$$
since $L\ge3600$ and $\log(64L^2)<L$. Put
$K_0=64L^2 2^{1800L^3}$. At either real place $|F|\le K_0 16^{5L+1}$
by the bounds for $X,u,v,T$ and the definitions of $Y,Z$.
Thus $|\operatorname{Nm} F|<H_0$, and (13) forces $F=0$ at the
point for $A>H_0$.

### Eliminating the midpoint first

Write $F=F_0+T F_1$ with $F_0,F_1$ Laurent polynomials in $X,Y,Z$.
Return to $X,u,v$ by setting
$$
 \begin{aligned}
 P_e&=X^{L+I+J}v^Iu^J F_e(X,v/X,u/X)\quad(e=0,1),\\
 E_0&=X^2 E,\qquad G_0=X^2 G,\qquad
 \Phi=X^2 P_0^2-G_0 P_1^2 .
 \end{aligned}                                                   \tag{15}
$$
The $P_e$ are polynomials of total degree at most $6L$, degree
at most $2L$ in either $u,v$, and coefficient sum at most $K_0$.
The polynomials $E_0,G_0$ have degree at most six, degree at most
two in $u$ or $v$, and coefficient sums at most 12 and 8.
The polynomial $E_0$ is irreducible by (8) and absence of
coordinate factors. The polynomial $\Phi$ vanishes at the point
and is nonzero modulo $E_0$. Indeed on the surface at least one
of $P_0,P_1$ is nonzero by the independence used in §4. If
$P_1\ne0$ there, vanishing identically would make $G$ a square,
contrary to §3.

Take the Sylvester resultants of $E_0,\Phi$ eliminating $u$ and
$v$ respectively. They are nonzero by coprimality and vanish at
the point by the common root. The degree of $\Phi$ is at most
$12L+6$ and its degree in either eliminated variable at most
$4L+2$. Each determinant has two rows from $\Phi$ and at most
$4L+2$ from $E_0$. Thus its total degree is at most
$$
              2(12L+6)+6(4L+2)=48L+24\le N ,
$$
and its coefficient sum is at most
$$
                 (4L+4)!\,(9K_0^2)^2\,12^{4L+2}<H_0 .
$$
This proves (14).

## 6. The list of sections and a single field

Suppose $A>H$. After collecting like terms in $R_p$, at least
two monomials tie for minimum order at $\mathfrak p$. Their
coefficient orders differ by at most $\log H_0/\log p$. If
either exponent difference were zero, or both had the same
sign, the difference in orders from the powers of $X,v$ would
have magnitude at least $g>\log H_0/\log p$. Hence the differences
are nonzero with opposite signs. Dividing by their gcd and
orienting them as $(b,-a)$ gives
$$
 1\le a,b\le N,\qquad \gcd(a,b)=1,\qquad
                     |bg-2ak|\log p\le\log H_0 .                \tag{16}
$$
Thus $|b-2ak/g|<1$, giving $2a\le b\le2Ra$ by integrality.
When $B>H$ apply the same argument to $R_q$ at $\mathfrak q$
to obtain $(d,-c)$ with $1\le c,d\le N$, $\gcd(c,d)=1$,
$d\ge2c$ and $|dh-2c\ell|\log q\le\log H_0$.

For $A\le H$ simply use $a=1$, $b=\lceil2k/g\rceil\le2R$.
Then $0\le bg-2k<g$, giving $p^{|bg-2k|}\le H$. Whenever $B\le H$,
including this entire range, set $(c,d)=(0,1)$. Its error bound
is exactly $B\le H$. This proves (2) up to the stronger lower
bounds on $b,d$.

Define $U,V$ by (1) and $\mu=XU^{-a}V^{-c}$. Then
$$
 \theta=\mu^{bd}=X^{bd}v^{-ad}u^{-bc}\in K
$$
is totally positive of norm one. Its orders at the chosen places are
$d(bg-2ak)$ and $b(dh-2c\ell)$, with opposite orders at the
conjugate places and zero elsewhere. Hence
$$
 e=p^{d|bg-2ak|}q^{b|dh-2c\ell|}\le H^{b+d}
$$
clears its denominator. Both real embeddings are bounded by
$16^{bd+ad+bc}\le16^{2bd}$. For each listed exponent tuple take
the positive $bd$-th roots of the totally positive norm-one elements
$$
 \boxed{\theta=\frac{m_0+n_0\sqrt2}{e},\qquad
 1\le e\le H^{b+d},\qquad |m_0|,|n_0|\le e\,16^{2bd},\qquad
                 m_0,n_0,e\in\mathbf Z .}                     \tag{17}
$$
For a lift actually obtained from the grid, its absolute
logarithmic Weil height in base two satisfies
$$
 h_2(\mu)\le\frac{\log e+8bd}{2bd}
          \le 4+\tfrac34\log H .
$$
For the denominator obtained from the orders, the finite contribution
to $h_2(\theta)$ is $(\log e)/2$, and at most one real embedding
exceeds one. For $c=0$, the order of
$\mu=XU^{-a}$ at any extension of $\mathfrak q$ is $h$.
Substitution in (5) gives (3). If the midpoint is retained, the
same point also satisfies
$$
 T^2=(1+mU^{2a}V^{2c})
       (1+m^{-1}U^{2(b-a)}V^{2(d-c)})-4U^b V^d .              \tag{18}
$$

### A fixed field for the lifts

The ring $\mathbf Z[\sqrt2]$ is norm Euclidean by rounding both
coordinates of a quotient. Its totally positive units are generated
by $\eta=3+2\sqrt2$. Indeed, after multiplication by a power of
$\eta$, such a unit lies in $[1,\eta)$, where it has trace below
six and equals one by §2. For each split prime and chosen place
$\mathfrak r$ take a generator $\pi$ of its prime ideal and choose
the sign of $\gamma_{\mathfrak r}=\pm\pi/\bar\pi$ making it positive.
It has norm one and orders $1,-1$ at the two places. Thus
$$
 v=\gamma_{\mathfrak p}^{2k}\eta^j,\qquad
 u=\gamma_{\mathfrak q}^{2\ell}\eta^{j'}
 \qquad (j,j'\in\mathbf Z).
$$
If $b\nmid2k$, coprimality forces $bg-2ak\ne0$, whence $p\le H$.
Likewise $d\nmid2\ell$ forces $q\le H$. It therefore suffices
to adjoin to $K$ the positive $n$-th roots, $1\le n\le N$, of
$\eta$ and of the $\gamma_{\mathfrak r}$ for both places of all
split primes at most $H$. This field contains all actual $U,V$
and hence $\mu$. One may adjoin all candidates from (17) as well.
The support and archimedean bounds in §1 follow by raising to the
powers $b,d$.

## 7. Strict slopes for a full grid

With $2r_j^2=z_j^2+z_t^2$ as well, the
[second midpoint argument](slopes.md) gives
$$
            A<2^{37}(P/A)^{15},\qquad B<2^{37}(Q/B)^{15}.
$$
If $A>H$, use $16\log A<15\log P+37$ and (16) to obtain
$$
     (32a-15b)\log A<74a+15\log H_0<16\log H_0=\log H ,
$$
since $74N<\log H_0$. Integrality gives $15b\ge32a$.
For $A\le H$ the chosen $a=1$, $b\ge3$ already suffice.
If $B>H$, the same calculation with $B,Q,c,d$ gives
$15d\ge32c$. Otherwise $c=0$. This finishes (2).

In particular, when $B>H$, (16) and its counterpart give
$2\ell/h\le N+1/16$ even though this ratio was unrestricted at
the start. When $B\le H$ it may remain unbounded and the second
exponent in $X=\mu U^aV^c$ is zero. Along a sequence with fixed
listed exponents and $A\to\infty$, $2k/g$ tends to $b/a$,
and if $B\to\infty$, $2\ell/h$ tends to $d/c$.

The output is a finite list of curves with support and residue
conditions. This does not bound the points on each component or
exclude individual grids. The list depends on the given bound
for $k/g$ at the larger gcd prime power.
