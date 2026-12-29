# A quadratic bound for the logarithmic height

**Proposed proof, 2026-12-29. AI-generated and unrefereed.** This uses
the [three-group hypotheses](README.md) and the
[gap comparison](../near-full/). The only new finite input is the
same [two-coefficient check](corners.py) as in the
[one-width proof](height.md).

**Theorem.** Write $P^k Q^\ell R=e$ for the center root and
$k-n,\ell-r$ for the two intermediate magnitudes. With
$s=\min(k/n,\ell/r)$,
$$
             \log_2 e=O(s^2),\qquad \log_2(P^n Q^r)=O(s).
$$
The constants are absolute and effective. A generous explicit bound
is $\log_2 e<2^{3420}s^2$ (Section 7). Thus either intermediate
ratio bounded away from 1 gives **effective finiteness**, without
any width bound. This does not rule out simultaneous approach to 1.

The proof uses two large powers $U,V$ and a third coordinate $t$
carrying both gaps. A first integral expression cuts the phase
surface down to curves of **bounded degree over** $t$. On a curve
we seek a second expression with four different representations,
one integral at each type of place. This strategy is related to
[the three-intermediate analysis](../hadamard-intermediate/quantitative.md).
Here the degree over $t$ lets us keep the large-power exponents
bounded in both steps.

The obstruction to constructing the second expression would be
that all branches at $t=0,\infty$ have the expected leading terms,
and a nearly balanced monomial $G$ has very small degree. We
descend a logarithmic differential by a norm to the curve of
$(t,G)$. Its genus is then small enough for a local expansion to
force an identity. Two incompatible Taylor coefficients exclude it.

## 1. Three coordinates

Use [Section 1 of the height proof](height.md#1-parameters-and-projection),
including the inversion of $Y$ for the last three patterns.
Let $M=2k,N=2\ell$. In the order of the four patterns put
$$
 (i,j)=(1,1),(0,1),(1,0),(0,0),\qquad
 U=X^{M-in},\quad V=Y^{N-jr},\quad t=X^{-n}Y^{-r}.
$$
Thus the two lengths used at the positive ends in
[the corner calculation](height.md#2-a-factor-cannot-have-a-rectangular-newton-polygon)
are $N-jr,M-in$. Put
$$
 h_x=M/n-i,\quad h_y=N/r-j,\quad h=\min(h_x,h_y).
$$
By the [sign-pair](../two-wide-full/) and [gap](../near-full/) bounds, $7\le 2s-1\le h\le2s$
and $\max(h_x,h_y)< 40 h$.

Write $P+$ for the poles of $X$ over $P$, $P-$ for its zeros,
and similarly for $Q$. In units of the absolute order of $t$,
the orders of $(U,V,t)$ are
$$
           P+:\ (-h_x,0,1),\qquad Q+:\ (0,-h_y,1)
$$
and their negatives. There are no other places with nonzero
orders. All three numbers have complex absolute value one. For a
nonzero Gaussian integer polynomial $A$ in one variable with $A(t)=0$
we have
$$
        n\log_2 P+r\log_2 Q\le\log_2\|A\|_1,                 \tag{1}
$$
where the norm is the sum of absolute coefficients. Divide by the
highest power at each pole. Above $p^u\parallel P$ the leading
coefficient has order at least $2un$, and similarly for $Q$.
Take its Gaussian norm. By
[the full-group estimate](height.md#7-recovering-the-center),
$$
      \log_2 e\le (40h+1)(n\log_2 P+r\log_2 Q)+1.
$$
Our aim is a polynomial as in (1) with logarithmic size $O(h)$.

### The phase surface and its two unit roots

The projection $H=\sum_{a\ne b}d_{ab} L_a/L_b$ is a Laurent
polynomial in $U,V,t$. Indeed in each difference of formal marker
vectors $(a,b,c,d)$ for $(X^M,X^n,Y^N,Y^r)$, substitution of the
four pairs above gives
$$
                  b+ia=d+jc,\qquad
                  U^a V^c t^{-b-ia}.
$$
All three exponents are in $\{-1,0,1\}$. Each of the four corners
$(a,c)=(\pm1,\pm1)$ occurs once. These statements also follow by
taking the differences of the four marker points, whose first and
third coordinates run through a unit square up to reflection and
whose second coordinate has just one nonzero entry.

The three ratios to the first marker are Laurent coordinates on
this torus. Before passing to three variables the rows consisting
of 1 and the first, third and second marker coordinates have
determinant of magnitude one, by expanding at the exceptional
entry. Adding $i$ times the first coordinate to the second does
not change this. Reorder into physical order and absorb the signs.
With signed marker ratios $1,u,v,w$, the projection multiplied by
a unit is
$$
 f w^2+g w-f^*,\qquad f=1+u^{-1}-v^{-1},\quad f^*=1+u-v,
 \qquad g=-2(u^{-1}-u)+(v^{-1}-v)-(u/v-v/u).
$$
The extreme coefficients are coprime by setting $v=u/(1+u)$.
At $u=1$ the discriminant becomes $4(2-v^{-1})(2-v)$, a nonsquare.
A rational square would specialize to a square by taking residue
at $u=1$, since the displayed specialization is nonzero. This
proves irreducibility over $\mathbf C$ by Gauss's lemma.

At the $U$ end divide by a constant and a monomial $U t^{-i} V^c$
with $c=0$ or $-1$. By
[the two levels in the corner calculation](height.md#2-a-factor-cannot-have-a-rectangular-newton-polygon)
the entire part of $U$ degree zero is, with $z=V/\lambda$,
$$
                    z-1+t z^u(Az+B),\quad u=\pm1.            \tag{2}
$$
Here $u$ is a sign, unrelated to the preceding coordinate.
The remaining terms have $U$ degrees $-1,-2$, $t$ degree at
least $-1$, and $V$ exponents of magnitude at most two.
The same applies at the $V$ end interchanging $U,V$ and $i,j$.
The constants $\lambda,A,B$ are nonzero signed powers of two.
Let $v_0(t)$ be the unit solution for $V$ in (2) at $t=0$,
and $u_0(t)$ the corresponding solution for $U$ at the other end.

For $J=A+B$, $K=(1-2u)J-2A$, the check gives $J\ne0$ at each
end and $K_x\ne K_y$. For each unit root, after division by
$\lambda$, we have
$$
                   \log z=-Jt-JK t^2/2+O(t^3).              \tag{3}
$$
The roots are quadratic over $\mathbf C(t)$. For $u=1$ the
discriminant is $(1+Bt)^2+4At$. For $u=-1$ multiply (2) by
$z$ to get $z^2-(1-At)z+Bt=0$, with discriminant
$(1-At)^2-4Bt$. These polynomials in $t$ have discriminants
$16A(A+B)$ and $16B(A+B)$ respectively. Both have simple
roots since $ABJ\ne0$.
In either case the product of the two roots is a constant times
$t^{\pm1}$. In particular **no nonzero constant linear combination**
of $d\log u_0,d\log v_0$ belongs to $\mathbf C(t)\,dt$.
Indeed a conjugation changing either root negates its logarithmic
differential modulo multiples of $d\log t$. The two differentials
are independent modulo constant multiples of $d\log t$ by (3),
including the residue at zero. Apply a conjugation changing a
root with nonzero coefficient, even if it changes both.

## 2. First integral expression

Use $K_0=\mathbf Q(\mathrm i)$ for the coefficient field. We use
the following elementary box argument. For $n_0=O(h)$ columns
of a linear system with Gaussian integer coefficients of logarithmic
size $O(h)$, suppose the kernel modulo a specified subspace has
image dimension at least $c n_0$ with $c>0$ absolute. There is a
Gaussian integer kernel vector outside that subspace with logarithmic
size $O(h)$. Keep $j$ independent rows and use inputs with real and
imaginary parts in $[0,Z)\cap\mathbf Z$. With entries bounded by $B$
there are at most $(5n_0 BZ)^{2j}$ images. If all within-fiber
differences belonged to the subspace, a fiber would contain at most
$Z^{2(n_0-j-cn_0)}$ inputs by projecting to independent coordinates.
Take $Z=\lceil(8n_0 B)^{1/c}\rceil$ and subtract two inputs.
A common denominator cleared first is included in the size.

Take $L=128\lceil\max(h_x,h_y)\rceil$, $a=\lceil L/h_x\rceil$,
$b=\lceil L/h_y\rceil$. Use a Laurent box
$$
            U^p V^q t^l,\quad |p|\le a,\quad |q|\le b,\quad |l|\le L
$$
restricted to $p\le-a+1$ **or** $q\le-b+1$.
These $4(a+b)(2L+1)$ monomials are independent modulo $H$.
Indeed the leading term of a nonzero multiple in lexicographic
order $U,V$ over $K_0(t)$ must have $p\ge-a+2,q\ge-b+2$ if the
product is in the box. This uses additivity of both minimum
exponents and the leading corner $(1,1)$ of $H$.

At $P+$ put $w=1/(Ut^2)$ of order $h_x-2$. In the normalized
equation (2) with the remaining terms restored, substituting
$U^{-1}=wt^2$ leaves only nonnegative exponents of $w,t$.
The simple unit root gives $V$ and its inverse as power series
in $w,t$ with dyadic coefficients. At the actual point they
converge to the indicated values. Indeed reduction gives the
unique unit residue $\lambda$, and two unit solutions with that
residue would have difference times a unit equal to zero, by
the derivative. This also proves
$$
               \operatorname{ord}(V-v_0(t))\ge h_x-1          \tag{4}
$$
in the same units, by subtracting (2) at the unit root.

Cancel all negative-weight terms in the expansion, weight
$(h_x-2)j+l$ for $w^j t^l$. The starting exponents are at least
$-a,-L-2a$. Thus at most
$$
          \frac{(L+a h_x+h_x)^2}{2(h_x-2)}
$$
conditions suffice, by covering lattice points in the translated
triangle by unit squares. At $P-$ invert all three variables
($H$ changes sign), and do the same at both $Q$ places with
the parameters exchanged. The total is less than $6(a+b)L$,
using $L\ge128h_x,128h_y$, $h_x,h_y\ge7$.
All expansions used have total degree $O(h)$ and after a common
power of two is cleared the equations have logarithmic size $O(h)$.

For the last assertion one may multiply out negative powers of
$V$ and translate $V$ by $\lambda$. Solving for the translated
variable gives a polynomial recursion with no constant term at
$w=t=0$ and no unweighted linear term. In its tree expansion
each node with fewer than two children costs at least one unit of
degree, and there are fewer branching nodes than leaves. Thus
through degree $m$ the trees have at most $2m$ nodes. The choices
of ordered trees and labels grow at most exponentially, and the
dyadic denominators divide a common power $2^{O(m)}$. Inverse
powers can equivalently be obtained by the geometric series.
Products of a bounded number of series preserve these bounds.

The box argument, excluding the at most one-dimensional subspace
of constant functions, gives a nonconstant expression with
logarithmic coefficient sum $O(h)$. At the point it is a Gaussian
integer, since the four expansions give integrality and the original
expression handles all other places, including 2. Its absolute
value is bounded by the coefficient sum. Subtract that integer.
We obtain a Laurent polynomial $E$ vanishing at the point, nonzero
modulo $H$, of bounded $U,V$ degrees, $t$ span $O(h)$ and
logarithmic coefficient sum $O(h)$.

## 3. A curve of bounded degree over t

We keep rational functions in $t$ as quotients of Gaussian integer
polynomials. Their degrees and logarithmic coefficient sums are
$O(h)$, with one common denominator for each matrix. This property is preserved by a
bounded number of field operations in $K_0(t)$, using a common
polynomial denominator, and by determinants of bounded order.
Every exceptional specialization where a nonzero such polynomial
vanishes proves the desired bound by (1).

Eliminate $V$ and then separately $U$ between $H$ and $E$ by
Sylvester determinants after clearing the lowest powers in each
variable. This gives nonzero equations for $U$ and $V$ over
$K_0(t)$ of bounded degrees with the size just stated, by
irreducibility and nondivisibility. A degree-zero equation already
suffices. Otherwise take the primitive squarefree parts. Remove any monomial factors in the
remaining power first, since the point is in the torus. For a Gaussian integer polynomial of
degrees $d_1,d_2$ a primitive factor has coefficient sum at most
$$
     (d_1+1)(d_2+1)\,2^{d_1+d_2}
                  \ \text{times the original coefficient sum}.
$$
Indeed in one variable each coefficient is bounded by $2^d$ times
the Mahler measure, by factoring and averaging $\log|z-a|$ on
the unit circle. Apply this bound in one variable, integrate its
logarithm in the other, then apply the bound again. The measure
is multiplicative, at most the coefficient sum and at least one
for a nonzero Gaussian integer polynomial by successive leading
coefficients. Use Gauss's lemma. Exclude zeros of contents, leading
coefficients, constant coefficients and squarefree discriminants.

Take the tensor product of the two monic quotient algebras over
$K_0(t)$, so generically we have all pairs of roots. The order is bounded, and multiplication by $U,V$ is given by
companion matrices on the two factors. Choose $z=U+cV$ separating
these pairs with integer $0\le c\le\binom{d}{2}$ for order $d$,
by avoiding at most one value per pair of pairs. Its characteristic
polynomial is squarefree. The powers $1,z,\ldots,z^{d-1}$ are a
basis, by the Vandermonde determinant over a splitting field.
The change of basis and its inverse have the stated sizes.

Take a primitive irreducible factor of this characteristic polynomial
containing the actual point. Exclude zeros of all denominators,
leading coefficients and the discriminant of the entire cleared
polynomial. This factor is geometrically irreducible. Otherwise its
distinct absolute factors are permuted transitively and must all
vanish at the $K_0$-point, contradicting the nonzero discriminant.
In the resulting field use the power basis for the selected factor
and reduce $U,V$ into this basis. Their multiplication matrices and
inverses again have the stated sizes. A nonzero field element
represented by such a matrix and vanishing at the point gives (1)
by taking its determinant. In fact the specialized algebra maps to
$K_0$ at the point, so the specialized multiplication cannot be
invertible. In particular we may take $H=0$ identically in the field.

Write $C$ for the smooth projective curve over $\mathbf C$ of this
field after extension of constants. We have
$$
       \deg_C t=D=O(1),\qquad \deg_C U,\deg_C V=O(h),          \tag{5}
$$
where degree means total pole order and a constant has degree zero.
For example the equation for $U$ bounds the degree of $U$ on
the $(t,U)$ curve by its degree in $t$ and the extension degree
to $C$ is at most $D$. Importantly, any family of expressions
with **bounded** $U,V$ exponents, $t$ exponents of size $O(h)$,
and dyadic coefficients of logarithmic size $O(h)$ with a common
denominator of that size gives matrices with one common polynomial
denominator and the same bounds. Only boundedly many powers of
the two multiplication matrices are involved, and powers of $t$
act as scalars.

## 4. A nearly balanced monomial

Take $\eta=D_0^{-3}$ and $\delta=D_0^{-5}$ with $D_0=2^{30}$,
an upper bound for $D$ by Section 2 and the two resultants.
Choose bounded positive integers $\alpha,\beta$ and an integer $m$
with
$$
        |m-\alpha h_x|,\ |m-\beta h_y|\le\delta h,\qquad
                  G=U^\alpha V^\beta t^m .
$$
For instance partition the two fractional parts of
$j h_x/h_y,j h_x$ into intervals of length at most $\delta/100$
using $\lceil100/\delta\rceil$ equal intervals on each axis.
Subtract two indices in the same box among one more than the
number of boxes. This gives $\alpha$, with $\beta,m$ the nearest
integers. Positivity uses $h_x/h_y>1/40$ and $h_x\ge7$.
In particular $m=O(h)$. At the point $G$ has absolute order
at most $\delta h$ in each of the four normalized valuations.

We claim that one of the following must hold.

1. $\deg_C G\ge\eta h$.
2. There is a place over $t=0$ where one of $U,V$ has pole order
   at least $h/2$ and the other has **nonzero** order of
   magnitude at most two, in units of the order of $t$.
   The same alternative is allowed after inverting $t,U,V$.

Suppose $\deg_C G<\eta h$. At any place over $t=0$ use orders
divided by the order of $t$. At least one of $U,V$ has order of
magnitude at most two. Otherwise the corner term of $H$ preferred
by both signs has strictly lowest order, since the $t$ exponents
differ by at most two. Also at least one is a pole of order
greater than two, since
$$
 \alpha\operatorname{ord}U+\beta\operatorname{ord}V=-m+O(\eta h),
 \qquad 2(\alpha+\beta)\le4(m+\delta h)/7.
$$
Here the error has magnitude less than $\eta h$. If the large pole
is $U$, write $H_U=-\operatorname{ord}U$. Then
$$
      H_U\ge (m-2\beta-\eta h)/\alpha
                 \ge 7h_x/10 .
$$
If the second alternative fails, $V$ is therefore a unit.
Then $H_U\ge 99h_x/100$ and
$$
                V=v_0(t)+O(t^{h/2}).                         \tag{6}
$$
Here and below the notation denotes a bound on normalized order,
valid with ramification. The error in (2) has order at least
$H_U-1$ and the unit root is simple. The same analysis applies
at the other end and after inversion.

### Why unit branches alone are impossible

Suppose now that at both ends every branch is of unit type.
At $t=0$ call the branches with a pole of $U$ type $P$ and those
with a pole of $V$ type $Q$. At any place away from $0,\infty$
at most one of $U,V$ has nonzero order, by the unique corner
argument with $t$ a unit. Thus the number of such places supporting
a zero or pole of $U$ is at most $2\deg_C G$.

Let $C_0$ have field $\mathbf C(t,G)$ and put $d=[C:C_0]$,
$F=\operatorname{Norm}_{C/C_0}(U^\alpha)$. At a place $B$ of
$C_0$ over zero count the $d$ local sheets above $B$ with
ramification, $p$ of type $P$ and $q=d-p$ of type $Q$.
Taking the product over the sheets and using (6) gives
$$
 d\log F =
 p(d\log G-m\,d\log t)
       -\beta p\,d\log v_0+\alpha q\,d\log u_0
       + O(t^{h/2})\,d\log t .                               \tag{7}
$$
Indeed on type $P$ use $U^\alpha=G t^{-m}V^{-\beta}$
and on type $Q$ use the unit expansion of $U$. The relative
errors have normalized order at least $h/2$. Differentiation
with respect to $\log t$ preserves that bound on Puiseux series.

If $G$ is constant, $C_0$ is the $t$ line and $F$ has no
zeros or poles outside $0,\infty$. Thus the left side and the
first term on the right are constant multiples of $d\log t$.
Already (3) contradicts (7), since $h/2>2$ and $p+q>0$.

Otherwise $\eta h>1$. On the curve $C_1$ with field
$\mathbf C(t,G,u_0,v_0)$ the difference of the displayed
differentials in (7), omitting the error, must vanish identically.
Here are the degree details. We have $[C_1:C_0]\le4$ and
$\deg_{C_1} t\le4D$. The functions $u_0,v_0$ on their quadratic
curves have degree one by (2), which is linear in $t$.
A generic constant linear combination of $G,u_0,v_0$ separates
the sheets over $t$ and has degree at most $4\eta h+8D$ on $C_1$.
Thus the genus is at most $4D(4\eta h+8D)$ by the genus bound for
a curve of bidegree $(a,b)$ in $\mathbf P^1\times\mathbf P^1$.
Recall that its arithmetic genus is $(a-1)(b-1)$ by the divisor
exact sequence and $\chi(\mathcal O(i,j))=(i+1)(j+1)$.
Normalization only decreases this genus by the length of the
quotient of the two structure sheaves.

All these logarithmic differentials have at worst simple poles.
The unit roots have zeros and poles only above $0,\infty$ by their
quadratics, whose leading and constant terms are monomials in $t$.
Over $0,\infty$ there are at most $8D$ places. Elsewhere only
the support of $G$ on $C_0$ and images of the above support of $U$
can contribute, at most $16\eta h$ places after pullback.
Consequently a nonzero difference has at most
$$
       8D(4\eta h+8D)+8D+16\eta h < h/2-1
$$
zeros counted with multiplicity by the degree of a canonical
divisor. But at the place defined by $B$ and the two unit expansions
the order in (7) is at least $h/2-1$, a contradiction.

Take the resulting exact identity for every $B$, each time
embedding the field of $C_0$ into Puiseux series at zero and using
the same two unit roots for the approximation. The integer $p$
is independent of this choice. Indeed take the identity for one
choice and embed its field at another place over zero, allowing
the roots to go to either conjugate. Compare with (7) for this
second choice. The normalized residue of $d\log G-m\,d\log t$
has magnitude at least $m-\eta h$. Each root or conjugate has
order of magnitude at most one, so a change of $p$ by even one
would be impossible for $h>1/\eta$ since
$2D(\alpha+\beta)\le4D(m+\delta h)/h<m-\eta h$.

It follows that the differential
$d\log F-p(d\log G-m\,d\log t)$ on $C_0$ has the same expansion
under every embedding over $\mathbf C(t)$, namely
$-\beta p\,d\log v_0+\alpha q\,d\log u_0$. Dividing by $dt$
shows that it belongs to $\mathbf C(t)\,dt$ by separability.
This contradicts (3) and proves the alternatives.

## 5. Four representations on the curve

For each of $P+,P-,Q+,Q-$ choose a finite list $\mathcal B_v$
of Laurent polynomials including 1, each integral at the indicated
places at the actual point. A list has a pole divisor on $C$ formed
by taking the maximum pole order pointwise, with degree $d_v$.
Let $d_*$ be the corresponding degree for the union. We construct
the lists so that
$$
             d_*=O(h),\qquad \sum_v d_v-3d_*\ge h/8.          \tag{8}
$$

Start each list with 1 and those of $U^{\pm1},U^{\pm2},V^{\pm1},
V^{\pm2}$ integral in the indicated direction. Include $t^j$ for
$1\le j\le b_0=\lfloor h/4\rfloor$ at both positive directions
and their inverses at the negative ones. We have $b_0\ge h/8$.
Write $T_A=|\operatorname{ord}_A t|$ and
$B_A=2\max(|\operatorname{ord}_A U|,|\operatorname{ord}_A V|)$
at a place $A$ of $C$, now with ordinary integral orders.
At least three lists attain at least $B_A$, since each signed
power of $U,V$ is missing from just one list.

**Large degree of $G$.** Suppose $\deg_C G\ge\eta h$. Use
$L_0=16D_0^4$, $b_1=\lceil L_0\delta h\rceil\le h$.
Add both $G^{\pm L_0}t^{b_1}$ in each positive direction
and both $G^{\pm L_0}t^{-b_1}$ in each negative one. These are
integral by the choice of $G$. At $A$ write
$g_A=L_0|\operatorname{ord}_A G|$. The maximum for the union
is at most $\max(B_A,g_A)+h T_A$. Three lists reach at least
$\max(B_A,g_A)-hT_A$ and the fourth reaches at least
$g_A-hT_A$. Their total excess over three times the union
therefore sums to at least
$$
               2L_0\deg_C G-14Dh\ge h/8.
$$
The degree upper bound in (8) follows from (5).

**Small degree of $G$.** Now by Section 4 every point above
$0,\infty$ has $B_A\ge h T_A$. We have a place as in alternative
2, say over zero with $U$ a large pole and $V$ a nonunit.
For any of the other possibilities interchange the roles or
invert all three variables. To the $P+$ list add
$$
               t^{-b_0}\left(V-[v_0(t)]_{<b_0}\right),         \tag{9}
$$
where the bracket truncates before degree $b_0$. This is integral
at the required places by (4) and has dyadic coefficients of
logarithmic size $O(h)$. Its poles are bounded at every $A$ by
$B_A/2+b_0 T_A\le B_A$, including when $t$ is a unit.
Thus the union has pointwise maximum exactly $B_A$. At the
selected place the other three lists attain $B_A$ from $U^2$,
and (9) contributes at least $b_0 T_A$ since the truncated series
has nonzero constant term and $V$ is a nonunit. This proves (8).

### A dimension estimate using the t powers

From here $N$ counts factors in a product, independently of the
second width. For a fixed list let $W_v(N)$ be the span of products of $N$
members, allowing 1, as functions on $C$. There is an absolute
effective $C_*$ such that for $N\ge C_*$
$$
                       \dim W_v(N)\ge (N-C_*)d_v.             \tag{10}
$$
Indeed a generic linear combination $f$ of the list has the full
pole divisor, hence a generic fiber of $d_v$ distinct points.
Choose a fiber $f=c$ avoiding the poles and zeros of $t,U,V$,
the branch values of $t$ pulled back to $C$, and any exceptional
points where the three coordinates do not separate the points
in a fiber of $t$. There are finitely many such exceptions, since
$t,U,V$ generate the field and the map is separable.

On the selected points, polynomials of degree at most $d_v-1$
in $t$ or $t^{-1}$ as appropriate separate the distinct $t$ values
by interpolation. These cost at most $\lceil d_v/b_0\rceil$
factors from the list. At a fixed $t$ value there are at most
$D$ points, separated by a generic linear combination of one
available sign each of $U,V$. Another $D$ factors suffice to
interpolate on these points. Thus with
$C_*=D+\lceil d_*/b_0\rceil$ (or a uniform upper bound)
we can choose $d_v$ functions in $W_v(C_*)$ restricting to a
basis on that fiber. Multiplying each by $(f-c)^j$ for
$0\le j\le N-C_*$ gives independent functions. Divide a putative
relation by the lowest power and restrict to the fiber. This
proves (10). The dimension argument can be made over $\mathbf C$,
since the ranks of the lists defined over $K_0$ are unchanged
by extension of constants.

## 6. A second integral expression

All four spaces lie in the functions with poles bounded by $N$
times the union divisor, of dimension at most $Nd_*+1$ by the
degree of a zero divisor. Hence the intersection has dimension
at least
$$
                  Nh/8-4C_* d_*-3 .
$$
Choose a sufficiently large absolute integer $N$, so this
dimension exceeds $h+1$. The crucial point is that $N$ is
independent of $h$. Each product expands with bounded exponents
of $U,V$ and $t$ exponents of size $O(h)$, with coefficient
bounds as in Section 3. Thus there are only $O(h)$ monomials,
even when the list of products is much longer. Retain a basis
of products for each space, and impose equality of the four
representations by equating their multiplication matrices in
Section 3. After clearing a common denominator and comparing
coefficients of $t$, this is a linear system with $O(h)$ columns
and logarithmic entry size $O(h)$.

Excluding constants, Section 2's box argument now gives a
nonconstant common function with Gaussian integer multipliers of
logarithmic size $O(h)$. Clear the common dyadic denominator in
all four expansions. The representations still agree at the
point, since the polynomial matrix identities specialize there.
Each indicated direction gives integrality from its own list,
and there are no other possible denominators. Thus the value
is a Gaussian integer of logarithmic size $O(h)$ by complex
absolute values. Subtract it in the multiplication matrix.
The determinant is generically nonzero by nonconstancy, and
zero at the point. Clearing its denominator gives (1) with
logarithmic size $O(h)$, proving the theorem.

## 7. Tracking one explicit constant

The following overestimates specify the effectivity in the proof.
Write $B=2^{30}=D_0$. A bound $B^j h$ for a polynomial matrix
covers the degrees in $t$ and the base-two logarithms of the
coefficient sums of the entries after clearing one common polynomial
denominator, including that denominator. Use the same convention
for scalars. A product of $l$ matrices of order at most $B$ with
bound $S$ costs at most $l(S+\log_2 B)$, with the same bound for
a determinant of order $l\le B$ or its minors. An inverse can
use the determinant and adjugate of the cleared matrix with one
extra copy of the denominator in the numerator.

* In Section 2, $L\le5200h$, $a,b\le5200$ and $\min(a,b)\le147$
  since the larger slope is at least seven. Thus there are fewer
  than $Bh$ columns. In a negative-weight term the total degree
  required from the unit series is at most $L+a h_x$ or $L+b h_y$,
  both below $2^{14}h$. To make the tree bound explicit, multiply
  the normalized equation by a power at most two of $V$ to clear
  negative powers. The resulting degree in $V$ is at most four.
  Shift by $\lambda$ and divide by the linear coefficient at the
  origin. That coefficient is a signed power of two of exponent
  of magnitude at most eight, by the leading binomial. From the
  twelve original terms, each of magnitude one or two, the
  recursion has fewer than 128 terms with coefficients of magnitude
  and dyadic denominator below $2^{32}$. One may use the same
  recursion argument for $V^{-1}$ by reversing the polynomial
  before shifting. Ordered trees on $j$ nodes number at most
  $4^j$ by the parenthesis encoding. For degree $m$ and a power
  of magnitude $b'$ the expansions of the $b'$ factors therefore
  cost at most $2^{10}(m+b'+1)$ bits including a common dyadic
  denominator. For example, encode the forest by one new root
  with $b'$ children, allowing a constant leaf in place of each
  shifted series. There are at most $2m+b'+1$ nodes.
  Thus $Bh$ bounds the equation sizes. The box argument with
  $c=1/8$ gives $B^2 h$ for the first expression, including the
  level subtraction.
* Either resultant has remaining power degree at most $4(a+b)$,
  so their product of degrees is at most $(4\cdot5347)^2<B$.
  Each Sylvester order
  is at most $2+2\max(a,b)$, so after shifting powers the
  $t$ degrees are below $B^2 h$ and the sizes below $B^4 h$.
  Hence $\deg_C U,\deg_C V\le B^3 h$. For clarity the following
  bounds on the matrices of Section 3 leave room for common
  denominators. Use $B^6 h$ for the primitive squarefree parts,
  $B^8 h$ for the two companion matrices with common denominator
  and their separating linear combination, $B^{11}h$ for its
  cleared characteristic polynomial and the powers up to $d$,
  and $B^{14}h$ for a primitive factor and the inverse of the
  change of basis. Here powers through $d$ use the same $d$-th
  power of the input denominator. Reducing into the selected
  factor amounts to evaluating polynomials in the companion
  matrix of that factor through degree $d$ with the coefficients
  from the inverse change of basis. Allow $B^{18}h$ and then
  $B^{22}h$ for both matrices and inverses together. All exceptional
  determinants, including discriminants of order at most $2B$
  and the test for $H$, fit in $B^{26}h$ by the same estimates.
* Section 4 gives $\alpha,\beta\le B^{11}$, $m\le B^{11}h$.
  Indeed $\alpha\le\lceil100B^5\rceil^2$ and both $h_x/h_y$
  and $h_x/h$ are below 40. Thus $\deg_C G\le B^{15}h$.
  By the pointwise bounds of Section 5 with $L_0=16B^4$,
  $$
     d_*\le4(\deg_C U+\deg_C V)+2L_0\deg_C G+2Dh\le B^{20}h.
  $$
  Take $C_*=B^{21}$ and $N=B^{42}$. The dimension in Section 6
  **after excluding constants** is at least
  $Nh/8-4C_*d_*-4>Nh/16$.
* Each product in Section 6 has absolute $U,V$ exponents at most
  $B^{58}$ and absolute $t$ exponents at most $B^{58}h$.
  The only generators with a dyadic denominator are of the form
  (9), covered by the same series bound as Section 2. Thus the
  expanded products have logarithmic coefficient sums including
  a common denominator below $B^{44}h$. In their multiplication
  matrices a common denominator uses at most $2B^{58}$ copies
  of the simultaneous matrix denominator and a power of $t$
  at most $B^{58}h$, in addition to the dyadic factor. Their
  degrees and sizes are below $B^{82}h$. For each of the four
  spaces a basis has at most $Nd_*+1$ elements. The second system
  therefore has at most $4(NB^{20}h+1)$ columns. Since at least
  $Nh/16$ dimensions survive, we may use $c=B^{-21}$.
  Allowing $B^{83}h$ for its entries after subtraction, the box
  argument costs less than $B^{106}h$ bits. The second expression,
  its level and its multiplication matrix after the level
  subtraction fit in $B^{109}h$. The final determinant is
  bounded by $B^{112}h$.

Thus (1) gives $n\log_2 P+r\log_2 Q\le B^{112}h$, and in
particular $\log_2 e<B^{114}s^2$ as stated. These constants
are much too large for practical enumeration. For reproduction
of the signed coefficient check and the prior inputs see
[the one-width proof](height.md#reproduction).

## 8. Consequence for enumeration

Put $H_0=\log_2 e$ and $g=n\log_2 P+r\log_2 Q$. We have
$sg\le H_0$ and $g\le 2 B^{112}s$. Hence
$$
      \log_2(PQ)\le g\le \sqrt{2B^{112} H_0}.
$$
For centers with $e\le T$, $T\ge2$, this gives a list of at most
$2^{O(\sqrt{\log_2 T})}$ candidates, without enumerating the
possibly much larger full group. Indeed enumerate pairs of nonzero
Gaussian integers of norm product at most
$Y_*=2^{\sqrt{2B^{112}\log_2 T}}$. There are $O(Y_*(1+\log Y_*))$
pairs by dyadic subdivision and the elementary $O(L)$ lattice
point bound for norm at most $L\ge1$. Their norms and conjugate
ratios give $P,Q,X,Y$ in the original coordinates.
The four indices $k,\ell,n,r$ are at most $\log_2 T$, and there
are only boundedly many placements and signs. The three-term sum
$S$ in [the full-group estimate](height.md#7-recovering-the-center)
is nonzero and $ZS$ is real, so $Z^2=\bar S/S$. There are at most
two choices, checked in the rational Gaussian field. The phases
and signs determine the normalized square, and clearing
denominators of its rational roots and dividing by their gcd
recovers its only possible primitive scale.
