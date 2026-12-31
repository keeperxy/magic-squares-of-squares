# A partial side carrying both primes, with one bounded ratio

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

This is a first reduction in the [double-support setting](../partial-double-support/).
It adapts the [weighted Laurent construction](../asymmetric-sides/README.md#2-obtaining-a-fixed-curve)
and its [effective version](../asymmetric-sides/height.md) to a different
surface. The output is a finite list of plane curves with the two prime
supports separated. The [boundary theorem](../double-boundary/)
bounds the required points on all their components.

## 1. Statement and orientation

Let $x=PQ$, where $P=p^k$, $Q=q^\ell$ for distinct primes. At one of
the two largest coefficient corners of a primitive proper grid, suppose
a side $t$ has progression gcd $AB$ and the other two lines are
primitive, with
$$
 A=p^g\ge B=q^h,\qquad 0<g<k,\quad 0<h<\ell,\qquad k/g\le R .
$$
Here $R\ge2$ is any given integer upper bound, rounding up if needed.
There is no upper bound assumed on $\ell/h$. The argument also
applies to the [seven-root setting](../double-series/) with these
gcds, since only the displayed data in this section are needed.

Write $w_m=(\pm z_m+\sqrt2\,y_m)/x$ as in the double-support note.
Choose places $\mathfrak p,\mathfrak q$ over $p,q$ at which $w_t$ has
poles. The [different sign patterns of the primitive lines](../double-series/README.md#1-the-common-variable-and-height-recurrence)
allow us to label and orient them so that the orders are
$$
 \begin{array}{c|rrr|rrr}
  &w_t&w_i&w_j&X=w_t/w_i&u=1/(w_iw_j)&v=w_j/w_i\\ \hline
 \mathfrak p &g-k&-k&k&g&0&2k\\
 \mathfrak q &h-\ell&-\ell&-\ell&h&2\ell&0 .
 \end{array}                                                     \tag{1}
$$
Indeed, after making both primitive lines have poles at $\mathfrak q$,
exactly one has a pole at $\mathfrak p$. Let $\epsilon=1$ if $i$ is a
side and $-1$ otherwise. The corner identity gives
$$
 E(X,u,v)=u^2+v^2-(1+\epsilon X^2)(1+\epsilon(uv/X)^2)
                      +6\epsilon uv=0 .                         \tag{2}
$$
In fact $w_t^{-2}=uv/X^2$, $w_i^{-2}=uv$, $w_j^{-2}=u/v$ and the
trace of $w_t^{-2}+\epsilon(w_i^{-2}-w_j^{-2})$ is six.

From here on only the following data are needed. The primes are split
in $K=\mathbf Q(\sqrt2)$ and at least seven. The elements $X,u,v\in K$
have norm one, both real embeddings in $(1/16,16)$, orders as in (1)
with opposite orders at the conjugate places, and no other finite
support. They satisfy (2). In particular the argument also applies
when these data are supplied directly.

**Reduction.** Use the constants
$$
 D=300(4R+20),\qquad N=24D,\qquad H=2^{4D^5},\qquad
 T=H^{10N},\qquad A_0=T^{10N}.
$$
For $A>A_0$ take positive real roots and write
$$
           v=U^b,\qquad u=V^d,\qquad X=\mu U^a V^c .             \tag{3}
$$
Here $\gcd(a,b)=\gcd(c,d)=1$, $1\le a,b,d\le N$ and $0\le c\le N$.
The positive algebraic number $\mu$ comes from the effective finite
list (16). The plane curves are
$$
 U^{2b}+V^{2d}
  =(1+\epsilon\mu^2 U^{2a}V^{2c})
   (1+\epsilon\mu^{-2} U^{2(b-a)}V^{2(d-c)})
                  -6\epsilon U^bV^d .                           \tag{4}
$$
The following bounds hold for the slopes, which correspond to
$2k/g$ and $2\ell/h$, respectively.

* For $B>T$,
  $8/3\le b/a\le2R$, $d/c\ge4$ and $bd\ge16ac$.
  Also $bc\le2ad$ and $(4a-b)d\le8ac$.
* For $B\le T$, take $(c,d)=(0,1)$.
  Then $4\le b/a\le2R$ and $\mu$ has order $h$ above the chosen
  $\mathfrak q$, with the order normalized by $\operatorname{ord}q=1$.

In particular (4) is a polynomial equation with nonzero constant term
after moving the two sides together. All lifts can be taken in a single
effective number field. At finite places $U$ is supported only over $p$
and $V$ only over $q$. At all infinite places both absolute values and
their reciprocals are at most 16. The residue of $V^d$ at both places
over $p$ is a single sign, and likewise for $U^b$ over $q$. If
$A\le A_0$ then $x\le2^{20}A_0^{3R}$ by (6). Section 5 includes
this range in an enlarged finite list as well.

## 2. Two height comparisons

Put $L_p=P/A$ and $L_q=Q/B$. We prove
$$
 A^2\le3Q,\qquad B^2\le3P,\qquad
 Q\le2^{20} L_p^2 B^2,\qquad P\le2^{20} L_q^2 A^2 .             \tag{5}
$$
The factor $L_p^2$ in the third estimate comes from a difference
of squares, as in
[§7 for two partial sides](../asymmetric-sides/README.md#7-a-lower-bound-for-the-limiting-ratios).

At $\mathfrak p$, (2) gives $\operatorname{ord}(u^2-1)=2g$.
The term $\epsilon X^2$ has this order and all other terms on
solving for $u^2-1$ have larger order since $k>g$. This also proves
the residue assertion for $u$ at both places by $\bar u=1/u$.
The transposed argument applies to $v$ at $\mathfrak q$.

Write
$$
 Q^2u=C+D_0\sqrt2,\qquad C,D_0\in\mathbf Z,\qquad
 C^2-2D_0^2=Q^4 .
$$
The orders of $Q^2u$ above $q$ are $4\ell,0$, so $q\nmid CD_0$.
We have $Q^2<C<16Q^2$ by positivity, $u\ne1$ and the real bounds.
Also $C$ is odd and $D_0$ even by reduction modulo eight.
By $2\sqrt2 D_0=Q^2(u-1/u)$ the order of $D_0$ at $p$ is $2g$.
The positive integers $(C\pm Q^2)/2$ are coprime since a common
divisor divides both $C$ and $Q^2$. Their product is
$D_0^2/2=2(D_0/2)^2$. For a sign $\delta$ we therefore have
$$
 \frac{C+\delta Q^2}{2}=A^4 I,\qquad
 \frac{C-\delta Q^2}{2}=J,\qquad A^4 I-J=\delta Q^2 .
$$
One of $I,J$ is a square and the other twice a square, $p\nmid I$,
$q\nmid IJ$, and $\sqrt I\le3Q/A^2$, $\sqrt J\le3Q$. This gives
the first estimate of (5).

Now take
$$
       S=uv/X^2+\epsilon(uv-u/v),\qquad S+\bar S=6 .
$$
The trace follows from (2) by division by $uv$. At $\mathfrak q$
the three orders are $2(\ell-h),2\ell,2\ell$, and at
$\mathfrak p$ they are $2(k-g),2k,-2k$. The unique minima and
the trace give orders $2(\ell-h),0$ over $q$ and $-2k,-2k$ over
$p$. In particular
$$
 P^2 S=3P^2+\sqrt2 W,\qquad W\in\mathbf Z,\quad p\nmid W,\qquad
 L_q^2\mid 9P^4-2W^2 .
$$
Here $|W|\le2^{17}P^2$ since $|S|\le16^4+2\cdot16^2$.
As $L_q^2\mid Q^2$, we get
$$
 L_q^2\mid 2I W^2-9L_p^4 J
     = I(2W^2-9P^4)+9\delta L_p^4 Q^2 .
$$
The difference on the left is a $p$-unit since $p\mid L_p$.
For $(I,J)=(i_0^2,2j_0^2)$ it is
$2((i_0W)^2-(3L_p^2j_0)^2)$, and for $(I,J)=(2i_0^2,j_0^2)$
it is $(2i_0W)^2-(3L_p^2j_0)^2$. Since $q\nmid6L_pJ$, one
nonzero linear factor absorbs all of $L_q^2$. Hence
$$
 L_q^2\le2\sqrt I\,|W|+3L_p^2\sqrt J<2^{20} L_p^2 Q .
$$
This proves the third estimate. Interchanging $(p,g,k,v)$ and
$(q,h,\ell,u)$ proves the other two, using the transposed $S$.

In particular, $A^2\le3\cdot2^{20}L_p^2B^2\le9\cdot2^{20}L_p^3 A$.
Thus
$$
 A\le2^{24}L_p^3,\qquad Q\le2^{20}A^{2R},\qquad
 x\le2^{20} A^{3R}.                                             \tag{6}
$$
For the last two inequalities we used $B\le A$ and $P\le A^R$.
Use base-two logarithms below. With
$$
 \alpha=2k/g-1,\qquad \beta=2\ell/h-1,\qquad M=4R+20 ,
$$
we have $1<\alpha< M$, $\beta>1$ and
$$
                    \beta\log B\le M\log A                      \tag{7}
$$
by (6) and $A\ge7$.

## 3. Laurent cancellation in two charts

Use the Laurent variables
$$
                        X,\qquad Y=v/X,\qquad Z=u/X .
$$
At $\mathfrak p$ the local parameters for the expansion are $X,Y$
of orders $g,\alpha g$. At $\mathfrak q$ use $X,Z$ of orders
$h,\beta h$. This choice handles the negative power of $X$ in (2)
and works uniformly down to weights arbitrarily close to one.

In $X,Y,u$ the equation is
$$
  A_1u^2+2B_1u+C_1=0,\qquad
  A_1=1-(X^2+\epsilon)Y^2,\quad B_1=3\epsilon XY,\quad
  C_1=X^2Y^2-1-\epsilon X^2 .                                  \tag{8}
$$
The Laurent polynomial is absolutely irreducible. Indeed
$B_1^2-A_1C_1$ specializes at $Y=0$ to $1+\epsilon X^2$,
which has simple roots. A polynomial square in the rational function
field over $\overline{\mathbf Q}$ would already be a polynomial
square by unique factorization. The linear coefficient is a unit in
the Laurent ring in $X,Y$, so the quadratic is primitive there.
The changes to $X,Y,Z$ and to $X,u,v$ are invertible on the torus.

At $(X,Y)=(0,0)$ the two roots are $\pm1$, with derivative $\pm2$.
For the sign specified by $u$ modulo $\mathfrak p$, both $u$ and
$1/u$ are series in $X,Y$ over $\mathbf Z[1/2]$. Recursion divides
only by signed twos. The series converge at the given point and give
the actual values by uniqueness of the root with that residue.
At $\mathfrak q$ expand $v$ and $1/v$ in $X,Z$ in the same way.

Use a Laurent polynomial $F$ with rational coefficients in $X,Y,Z$.
Let $F^\vee$ negate all three exponents. The values of $F,F^\vee$
are conjugate, so expanding both at $\mathfrak p$ controls both places
over $p$, and similarly for $q$. In particular an individual monomial
is expanded as
$$
 X^rY^s Z^t =
 \begin{cases}
   X^{r-t}Y^s u^t &\text{at }\mathfrak p,\\
   X^{r-s}Z^t v^s &\text{at }\mathfrak q .
 \end{cases}                                                     \tag{9}
$$
The shift by the exponent of the other variable is included in all
the counts below.

Put
$$
                 D=300M,\qquad I_1=\lceil D/\alpha\rceil .
$$
For $p$ require **each** coefficient of $X^mY^n$ with
$m+\alpha n<D/3$ to vanish in both expansions. Whenever we impose
conditions at $q$ they are the same with $Z,\beta$ replacing
$Y,\alpha$. These are rational linear conditions, even when several
monomials have the same weight. They use the actual weights.

### Both weights at most $24M$

For $\beta\le24M$ put $J_1=\lceil D/\beta\rceil$. Use all monomials
with $|r|\le D$, $|s|\le I_1$, $|t|\le J_1$, taking a maximal
independent subset modulo
$$
 E(X,XZ,XY)=X^2(Y^2+Z^2)-1-\epsilon X^2
    -\epsilon X^2Y^2Z^2-X^4Y^2Z^2+6\epsilon X^2YZ .
$$
The dimension is
$$
 \begin{aligned}
 &(2D+1)(2I_1+1)(2J_1+1)-(2D-3)(2I_1-1)(2J_1-1)\\
 &\qquad=(8D-4)(I_1+J_1)+16I_1J_1+4\\
 &\qquad>7D^2(1/\alpha+1/\beta+2/(\alpha\beta)).
 \end{aligned}                                                    \tag{10}
$$
Indeed the minimum powers in the equation are zero and the maxima
are $4,2,2$. Extrema in any one variable add under multiplication
since the coefficients are in a domain. Thus the subtracted box counts
exactly the multipliers whose products stay in the original box.

At $\mathfrak p$ the starting indices in (9) are at least
$-D-J_1,-I_1$. Shift these bounds to zero and cover each counted
lattice point by its unit square above and to the right. For the two
expansions together the resulting triangle areas give at most
$$
 \frac{(D/3+D+J_1+\alpha I_1+1+\alpha)^2}{\alpha}
     \le\frac{D^2}{\alpha}(5/2+1/\beta)^2
     <\frac{7D^2}{\alpha}(1+1/\beta)                             \tag{11}
$$
conditions. Here $2+2\alpha\le D/6$ and
$(5/2+z)^2<7(1+z)$ for $0\le z\le1$. At $\mathfrak q$ the
same estimate holds with $\alpha,\beta$ exchanged, since
$2+2\beta\le D/6$. The total cost is less than (10).

### Second weight above $24M$

For $\beta>24M$ take $|r|\le D$, $|s|\le I_1$, $t\in\{0,1\}$.
These monomials are independent since the equation has width two
in $Z$. Their number is $2(2D+1)(2I_1+1)>8D^2/\alpha$.
Impose conditions only at $p$. The first bound of (11) with
$J_1=1$ is at most $(5/2)^2D^2/\alpha$. Thus there is again a
nonzero solution supported on independent monomials.

### From orders to a vanishing equation

In both cases take integral coefficients by clearing denominators.
The orders of $F$ at the two places over $p$ are at least $gD/3$.
This follows termwise since the convergent expansions have coefficients
integral at $p$. Off $p,q$ the value is integral. In the first box
the orders over $q$ are at least $hD/3$ each, so a nonzero value
has absolute norm at least $(AB)^{2D/3}$.

In the second box the two orders over $q$ are at least
$-h(D+I_1)$ and $-h(D+I_1+\beta)$ by (9). By $I_1\le D$ and (7),
$$
 (2D+2I_1+\beta)\log B
    \le (1+4D/(24M)) M\log A < (D/4)\log A .
$$
Thus in either box a nonzero value satisfies
$$
                   |\operatorname{Nm} F|\ge A^{D/3}.             \tag{12}
$$
We next bound the coefficients independently of the point.

## 4. Uniform sizes and two resultants

Use the bounds
$$
                  N=24D,\qquad H=2^{4D^5} .
$$
We show that for $A>H$ there are two nonzero integer polynomials
$$
                         R_p(X,v),\qquad R_q(X,u)                \tag{13}
$$
vanishing at the point, of total degree at most $N$ and coefficient
sum in absolute value at most $H$. These give effective lists even
though the two weights and the residue signs can vary.

The series needed in (9) have to be computed only through total
degree $n_0=4D$. Indeed the shift in (11) bounds the required
nonnegative weight by less than $4D$, and the weights are at least
one. In (8) use
$$
 u=\frac{-B_1\pm\sqrt{B_1^2-A_1C_1}}{A_1},\qquad
 u^{-1}=\frac{-B_1\mp\sqrt{B_1^2-A_1C_1}}{C_1}.
$$
The discriminant inside the radical has constant term one and
coefficient sum in absolute value at most 18. The geometric series
for the denominators use nonconstant parts of coefficient sum two.
Thus either truncated series has coefficient sum at most
$(18^{n_0}+3)3^{n_0}\le256^{n_0}$ and common denominator $4^{n_0}$.
Indeed $|\binom{1/2}{j}|\le1$ and its denominator divides $4^j$,
as follows for $j\ge1$ from
$$
 \binom{1/2}{j}
   =\frac{(-1)^{j-1}}{2^{2j-1}}
       \left(\binom{2j-2}{j-1}-\binom{2j-2}{j}\right).
$$
The same estimates apply at $q$. The series powers $u^t,v^s$ in (9)
have absolute exponent at most $D$. Multiplying the system by $4^{n_0D}$ makes
all entries integers of absolute value at most $2^{40D^2}$.

There are at most $32D^2$ columns by the exact counts in §3. For
rank $r_0$ use a nonzero maximal minor and one additional column
to obtain a kernel vector by signed minors. For rank zero use a
coordinate vector. Since $D\ge8400$,
$$
          r_0!\,2^{40D^2r_0}\le2^{D^5}.
$$
Take this vector for $F$. At each real embedding $Y,Z$ and their
inverses are bounded by $16^2$. Thus $|F|\le32D^2 2^{D^5}16^{5D}$
and $|\operatorname{Nm} F|<H$. By (12), $F$ must vanish for $A>H$.

Return to $X,u,v$ and put $J_1=1$ in the second box. Clear the
monomials by setting
$$
 F_0=X^{D+I_1+J_1}v^{I_1}u^{J_1} F(X,v/X,u/X),\qquad E_0=X^2 E .
$$
These polynomials have degrees at most $6D,6$ respectively.
The polynomial $E_0$ has no coordinate factor and is irreducible
by (8). The independence in §3 shows that $E_0$ does not divide
$F_0$. Eliminating $u$ and $v$ in turn by the Sylvester resultant
therefore gives (13). Each resultant is nonzero by coprimality and
vanishes at the point by the common root. Each determinant has two
rows from $F_0$ and at most $2D$ from $E_0$, so its degree is at most
$2\cdot6D+2D\cdot6=N$. Its coefficient sum is at most
$$
                 (2D+2)!\,(32D^2 2^{D^5})^2\,12^{2D}<H .
$$

## 5. Slopes, coefficients and the field of the lifts

Set
$$
                        T=H^{10N},\qquad A_0=T^{10N}.
$$
First assume $A>A_0$. At $\mathfrak p$ two distinct monomials of
$R_p(X,v)$ must tie at minimum order, with like terms collected.
The difference of the coefficient orders times $\log p$ has
absolute value at most $\log H$. Since $A>H$ and $2k>g$, the
two exponent differences are nonzero with opposite signs.
Divide by their gcd and choose the sign to obtain
$$
    1\le a,b\le N,\qquad \gcd(a,b)=1,\qquad
                  |bg-2ak|\log p\le\log H .                    \tag{14}
$$
For $B>T$ the same argument at $\mathfrak q$ with $R_q(X,u)$ gives
$$
    1\le c,d\le N,\qquad \gcd(c,d)=1,\qquad
                  |dh-2c\ell|\log q\le\log H .                 \tag{15}
$$
This uses the second resultant even when no cancellation was imposed
at $q$. In particular $B>T$ forces $\beta\le d/c-1+1/(10N)<N$.
For $B\le T$ put $(c,d)=(0,1)$ and do not require (15).

### Converting the error bounds into slope inequalities

Write $s=\log A$, $t_0=\log B$, $C_0=\log H$. By (14) and $k/g\le R$,
$(b-2Ra)s\le C_0$, so $b\le2Ra$ by integrality. By (6),
$4s\le3\log P+24$, whence
$$
                         (8a-3b)s\le48a+3C_0 .
$$
Therefore $3b\ge8a$. If $B\le T$, (5) gives
$4s\le2\log P+2t_0+22$. Consequently
$$
                (4a-b)s\le a(2\log T+22)+C_0<s ,
$$
so $b\ge4a$ in this case.

For $B>T$, the first two estimates of (5) and (14)–(15) give
$$
        4c s\le d t_0+C_0+4c,\qquad
        4a t_0\le b s+C_0+4a .
$$
As $s\ge t_0>10N C_0$, the first implies $d\ge4c$.
Combining gives
$$
         (16ac-bd)s\le 4a(C_0+4c)+d(C_0+4a)<s ,
$$
so $bd\ge16ac$.

Two more joint restrictions follow from the last two estimates
of (5). Substituting (14)–(15) into their logarithms gives
$$
 \begin{aligned}
 a(d-4c)t_0&\le 2c(b-2a)s+E_1, & E_1&=(a+2c)C_0+40ac,\\
 c(b-4a)s&\le 2a(d-2c)t_0+E_2, & E_2&=(c+2a)C_0+40ac .
 \end{aligned}
$$
Both errors are below $4NC_0$. In the second inequality use
$t_0\le s$ and $d\ge4c$ to get $(bc-2ad)s\le E_2<s$.
In the first use $dt_0\ge4cs-C_0-4c$ and $d-4c\ge0$ to get
$$
 2c\big((4a-b)d-8ac\big)s
       \le dE_1+a(d-4c)(C_0+4c)<s .
$$
Integrality gives $bc\le2ad$ and $(4a-b)d\le8ac$.

All these inequalities concern the **listed slopes**. The actual
orders may have the bounded offsets in (14)–(15). Explicitly, for
$\Delta_p=bg-2ak$ and $g=aj+g_0$ with $0\le g_0<a$, we have
$$
       (g,2k)=j(a,b)+\left(g_0,\frac{bg_0-\Delta_p}{a}\right).
$$
Here $|\Delta_p|\le C_0/\log 7$, and $\Delta_p=0$ if $p>H$.
The same description holds for $(h,2\ell)$ when $B>T$.
Along any sequence with $A\to\infty$
and the same pair $(a,b)$, (14) gives $2k/g\to b/a$. Similarly
(15) gives $2\ell/h\to d/c$ for a fixed pair with $B\to\infty$.

### An explicit coefficient list

Take $U=v^{1/b}$, $V=u^{1/d}$ positive, and set $\mu=XU^{-a}V^{-c}$.
Then
$$
       \theta=\mu^{bd}=X^{bd}v^{-ad}u^{-bc}\in K
$$
has norm one. Its orders at $\mathfrak p,\mathfrak q$ are
$d(bg-2ak)$ and $b(dh-2c\ell)$. The latter is $bh$ when $c=0$,
giving the asserted order of $\mu$ there. The integer
$$
                e=p^{d|bg-2ak|}q^{b|dh-2c\ell|}\le H^d T^b
$$
clears the denominator of $\theta$ by (14)–(15) or $B\le T$.
Both real embeddings of $\theta$ are bounded by
$16^{bd+ad+bc}\le16^{2bd}$. Thus a finite
list consists of the positive $bd$-th roots of the totally positive
norm-one elements
$$
 \theta=\frac{m+n\sqrt2}{e},\qquad
 1\le e\le H^dT^b,\qquad |m|,|n|\le e\,16^{2bd},
                  \qquad m,n,e\in\mathbf Z .                  \tag{16}
$$
Substitution of (3) in (2) now gives (4).

### Keeping a single number field

For completeness the field of $U,V$ can also be fixed, even as the
primes vary. Write $2k=bj+r$ with $0\le r<b$. If $r\ne0$ then
$bg-2ak\ne0$ by coprimality, hence $p\le H$ by (14).
Choose a positive norm-one element of $K$ of orders $j,-j$ over
$p$ and zero elsewhere. One can raise the quotient of a generator
of $\mathfrak p$ by its conjugate to the $j$-th power, adjusting
the sign. The ring $\mathbf Z[\sqrt2]$ is norm Euclidean by rounding
both coordinates. Multiply by a power of the norm-one unit
$3+2\sqrt2$ to put this element $U_0$ in $[1,3+2\sqrt2)$.

Now $v/U_0^b$ has denominator at most $H^b$ and both real embeddings
bounded by $16(3+2\sqrt2)^b$. The same integer-coordinate argument
as in (16) gives a finite list. Adjoin its positive $b$-th roots
to obtain $U$ in a fixed field. Use (15) in the same way for $V$
if $c>0$, and simply $V=u$ otherwise. The compositum over all
listed pairs is effective. The support and absolute value assertions
follow directly by taking powers in (3).

### The bounded range

If $A\le A_0$ then $x\le2^{20}A_0^{3R}$ by (6). To cover this
range by curves as well, use the exact reduced ratio $b/a=2k/g$
and, for $B>T$, $d/c=2\ell/h$. For $B\le T$ keep $(c,d)=(0,1)$.
All four original exponents are at most $\log(2^{20}A_0^{3R})$.
The errors in the applicable comparisons (14)–(15) are zero,
so the same coefficient and field constructions work with these
enlarged exponent lists. Only $b/a>2$ and, when $c>0$, $d/c>2$
are needed here. No enumeration of grids is involved.

An externally specified bound for $B$ can be included by increasing
$T$ to at least that bound and retaining $A_0=T^{10N}$. The argument
ends at the curves (4). It assumes both shares are partial and a
given bound on $k/g$ for the larger gcd prime power.
