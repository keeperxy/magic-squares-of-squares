# Adjacent branch points for 13, 61 and 1409

**2026-12-29. Proposed computer-assisted proof, AI-generated and
unrefereed.** The least denominator of a signed product of the
four phases cannot be 13, 61 or 1409. There is no restriction
on the support of the center.

We use Christian's [adjacent factors at 25](../hadamard/twenty-five.md#3-two-adjacent-factors-over-a-cyclic-quartic)
and his comparison of formal parameters. The rank calculation
below uses two successive pairs of isogenies, first over the
rationals and then over a cyclic quartic. It needs no extension
of degree eight. At 13 this gives a second proof alongside
[Christian's earlier exclusion](../hadamard/thirteen-dyadic.md).

## 1. Inputs and reduction

Use [§§2–4 of the paired calculation](README.md#2-reduction-to-one-circle-variable)
unchanged. The reference argument in [§6](README.md#6-the-two-references)
will also be unchanged. We replace the step between them.
Run the [same verifier](verify.gp) from the repository root with
PARI/GP 2.17.3 or later. These rows call [adjacent.gp](adjacent.gp).

~~~sh
gp -fq -s 512M research/prime-vertices/verify.gp
~~~

| $p$ | $h$ | $\Delta$ | $f$ | List sizes | $k_0$ | $-B/A$ |
|---:|---:|---:|---:|:---:|---:|---:|
| 13 | -409 | 53 | 65 | 2 / 4 | -1547 | $-12/5$ |
| 61 | -1081 | 533 | 305 | 2 / 2 | -56303 | $60/11$ |
| 1409 | -1094881 | 8145605 | 1409 | 2 / 2 | -20022610076495 | $1400/159$ |

In each row, for coprime Pythagorean legs $m,l$ with $m$ odd and
$4\mid l$, the two simultaneous nonzero square norms force
$t=l/m$ to be one of the two indicated references. To prove this,
put
$$
 D_0=h^2+4J^2=f^2\Delta,\qquad W=J(1-t^2)+ht,\qquad
 F=\mathbf Q(w),\quad w^2=\Delta,\quad \alpha=(h+fw)/(2J).
$$
The selected norm divided by $m^4$ gives a rational point on
$$
                  \mathcal C:\quad Y^2=W^2-D_0t^2 .
$$
Matching the lists leaves two classes for $J(W+fwt)$ over $F$,
since this expression equals $JA_h/m^2$. The pairs of class and
reference parameter are
$$
                  (k,t_0)=(1,0),\quad(k_0,-B/A).
$$
The verifier checks that $k_0$ is nonsquare in $F$ and that
$1-t_0^2+2\alpha t_0$ represents it at the second reference.
In particular $t=0$ already gives $t=t_0$. We prove that no
$t\ne t_0$ can occur.

## 2. A doubling coset over the rationals

Recall the isogeny from a curve with coefficients $(A_2,B_2)$
in the form $y^2=x(x^2+A_2x+B_2)$ to the curve with coefficients
$(-2A_2,A_2^2-4B_2)$. It kills $(0,0)$ and has abscissa
$x+A_2+B_2/x$. The class of $x$, extended by $1$ at infinity
and $[B_2]$ at $(0,0)$, is a homomorphism with kernel the image
of the dual isogeny. Indeed the product of abscissas on a line
is a square by substitution, and solving the reverse abscissa
equation gives discriminant $16(x^2+A_2x+B_2)$, a square exactly
when $x$ is square away from the exceptional points. At nonzero
two-torsion with $x\ne0$, one uses the same equation at its
double root and checks the ordinate, which requires $x$ square.
A preimage of $(0,0)$ requires a root of the partner quadratic,
equivalently $B_2$ square.

When both curves have just one nonidentity point of order two,
the dimensions of the two images sum to
$1+\dim_{\mathbf F_2} E(H)/2E(H)$ over the field $H$.
Indeed the dual isogeny maps the quotient by the first isogeny
onto its image modulo doubling with kernel of order two.
Its kernel point cannot be in the first image as the only
nonidentity rational two-torsion point on $E$ maps to infinity.
Over number fields the sum is therefore rank plus two.

Take $(0,J)$ as origin on the smooth projective model of
$\mathcal C$. The following birational maps identify it with
$E_0:\ V^2=X(X^2-4J^2D_0)$.
$$
 X=2J(Y+W)/t^2,\qquad V=X(X+4J^2)t/(2J)-hX,\qquad
 t=2J(V+hX)/(X(X+4J^2)).
$$
For nonzero $t$, the identity
$(W+fwt+Y)^2=2(W+Y)(W+fwt)$ gives $[X]=[k]$ over $F$.
The two signs of $Y$ give abscissas with product
$4J^2D_0/t^2$. Their classes over $\mathbf Q$ thus differ by
$[\Delta]$, the generator of the kernel on passing to $F$.
Choose $Y$ to give $[X]=[k]$ over $\mathbf Q$. We can do the
same at the nonzero reference, and use the origin at zero.

The isogenous curve, after scaling, is $y^2=x(x^2+C_0)$ for
$C_0=J^2D_0>0$. Its abscissa image over $\mathbf Q$ consists
of $1$ and $[\Delta]$. Here are the tests in `dualclass`.

* Take the positive squarefree representative $c$. Away from
  $2C_0$ the order of $x$ is even by the dominant term. At two
  $C_0\equiv5\bmod8$. For a unit $x$ the right side has order
  one, impossible. Otherwise $[x]$ is $1$ or $[C_0]$ locally
  since the order of $x$ must first be even by dominance, then
  the smaller term divided by the larger is divisible by sixteen.
  In particular
  $c\equiv1\bmod4$.
* For odd $q\mid C_0$, put $v=v_q(C_0)$ and $c'=C_0/q^v$.
  If $2v_q(x)<v$ or $2v_q(x)>v$, the local class is respectively
  $1$ or $[C_0]$. At equality with $4\mid v$ allow any unit
  class. At equality with $v\equiv2\bmod4$ the order of $x$
  is odd, so cancellation is necessary. The unit part must
  reduce to a root of $z^2=-c'$ modulo $q$, whose character
  must be that of $c/q$.

Enumerating the divisors of the radical leaves exactly $1,\Delta$,
attained at infinity and $(0,0)$. These points form the kernel
of the reverse isogeny. Thus the image of the reverse isogeny
is $2E_0(\mathbf Q)$. Our points over $t,t_0$ differ by twice
a rational point.

## 3. A pair of adjacent factors

Write $K=F(r)$ with $r^2=1+\alpha^2$, and define
$$
             a=\alpha+r,\qquad b=(a+1)/(1-a).
$$
Here $a,b$ denote branch parameters, distinct from the original
offsets. The four roots of $W^2-D_0t^2$ are $a,b,-1/a,-1/b$
since $a-1/a=2\alpha$ and $b-1/b=2\bar\alpha$.
The element $a$ generates $K$ by the formulas for $\alpha,r$,
and the linear fractional transformation cycles the four roots.
Thus $K$ is cyclic quartic, totally real, with unique quadratic
subfield $F$.

On $\mathcal C$ the divisor of $(t-a)(t-b)$ is twice the sum
of the branch points over $a,b$ minus twice the sum of the two
points at infinity. Its half represents a point $T$ of order
dividing two on $E_0$ over $K$. Thus the function is a constant
times a square, multiplied by $X-X(T)$ when $T$ is nonzero.
The last factor is the abscissa map of §2 after translating
the coordinate to put $T$ at zero. Its square class is constant
on each coset modulo doubling. This also handles evaluation
at the origin by taking the leading coefficient, since $X$
has a double pole with square leading coefficient there.

The chosen coset therefore gives
$$
 j=\operatorname{den}(t_0)^2(t_0-a)(t_0-b),\qquad
             j(1+t^2)(t-a)(t-b)\in K^{\times2},
$$
using $1+t^2=N^2/m^2$. Put $\pi=a-1$ and $U=j(b-a)/\pi^2$.
Using $ab+1=b-a$ gives a point $P(t)$ on
$E:\ y^2=x(x^2-2Ux+2U^2)$ by direct substitution,
$$
 x(t)=\frac{j(a^2+1)(t-b)}{\pi^2(t-a)},\qquad
 y(t)=\frac{j(a^2+1)(b-a)\sqrt{j(1+t^2)(t-a)(t-b)}}{\pi^3(t-a)^2}.
$$
Write $P_0=P(t_0)$.

## 4. Bounding the rank without an octic field

The partner of $E$ is $E':\ y^2=x(x^2+4Ux-4U^2)$.
The extra two-torsion would require $\mathrm i$ and $\sqrt2$
respectively. Neither belongs to $K$ or to its completion at
the unique place above two. That completion is cyclic quartic
with unramified quadratic subfield, whereas both indicated
quadratic extensions of $\mathbf Q_2$ ramify.

We use the [verified bases of square classes](README.md#5-the-dyadic-calculation)
with even orders outside the places $S$ over $2Jf\Delta$.
Here are the ranks in the two Hilbert calculations, followed by
the dimensions of the bases. Each row serves both references.

| $p$ | Rank over $\mathbf Q$ | Rank over $F$ | Dimension for $F$ | Dimension for $K$ |
|---:|---:|---:|---:|---:|
| 13 | 2 | 4 | 11 | 17 |
| 61 | 3 | 5 | 12 | 18 |
| 1409 | 4 | 6 | 15 | 23 |

The verifier checks that $U$ is an $S$-unit. At all four real
embeddings $x$ on $E$ must be nonnegative because the quadratic
factor is $(x-U)^2+U^2$. We impose no sign restriction on $E'$.

**Odd places.** If the order of $x$ differs from that of $U$,
the dominant term gives class $1$ below that order and $[B_2]$
above it. In particular for even order of $U$ we need only
allow classes of even order, including at a tie. This accounts
for every place outside $S$. At a tie of odd order, cancellation
requires that $x/U$ reduce to $1\pm\mathrm i$ on $E$ or to
$-2\pm2\sqrt2$ on $E'$. The two roots have product $2$ or
$-4$ respectively, of class $[B_2]$. Thus `oddimages` takes
the span of $[B_2]$ and, when a root exists, the class of $U$
times one root lifted to a unit. In residue degree $g$ a root
in the prime field has character equal to its prime-field
character raised to $g$. If the roots are quadratic over the
prime field, they occur only for even $g$, with character that
of their product raised to $g/2$ by the residue field norm.

**At two.** Normalize $v(\pi)=1$, so $v(2)=2$. The local image
dimensions sum to six by §2. Indeed the quotient by doubling
has dimension five, since the local group has an open subgroup
isomorphic to $\mathbf Z_2^4$ and two points killed by two.
The routine `twoimages` gives a lower bound of five for $E$
and one for $E'$, hence the exact images. It uses $[B_2]$ on
both curves and the following abscissas on $E$, with
$\omega=(1+w)/2$.
$$
 x(t_0),\qquad z^{-2}-A_2-B_2 z^2\quad(z=\pi,\pi\omega).
$$
It also takes those of
$$
 \omega+\pi+\pi^2+\omega\pi^3,\quad
 \omega+\omega\pi^2,\quad
 \omega+(1+\omega)\pi+\omega\pi^2
$$
whose right hand sides are nonzero squares. The square tests
use order parity and unit classes modulo $\pi^5$, sufficient
by Hensel's lemma.

For each curve `isogenies` pulls back the local subspaces to
the basis over $K$ and intersects the resulting kernels.
For **each of the six** pairs $(p,t_0)$ the two dimensions are
$2,1$. The sum bounds the rank plus two by §2. Thus $E(K)$
has rank at most one.

## 5. The formal parameter

At the dyadic place $\alpha$ reduces to a root of $z^2+z+1$,
by its trace and norm. In particular $r$ is a unit. The verifier
checks $v(a-1)=1$. Thus $v(a^2+1)=2$ from $a^2+1=2ar$,
$v(b-a)=1$, and $b$ reduces to one. Both parameters belong
to $4\mathbf Z_2$, so $j$ is a unit, $v(U)=-1$ and the
equation of $E$ is integral. Both coordinates of $P(t)$
and $P_0$ are units by the displayed formulas.

For $x_0=x(t_0)$ the verifier checks that
$3x_0^2-4Ux_0+2U^2$ is a unit. The tangent at $P_0$ therefore
has slope of order $-2$. In general a slope of negative order
$s$ between integral points gives coordinates of orders
$2s,3s$ for their sum, by the addition formulas. Hence the
formal parameter $z=-x/y$ at $2P_0$ has order two.

If $t\ne t_0$, put $n=v_2(t-t_0)\ge2$. The difference of
the two abscissas has order $2n+1$ by the factor $b-a$ in
the fractional linear formula. The same holds for the difference
of the squared ordinates by the unit derivative at $x_0$.
Choose the signs so that the ordinate sum has order two and
the difference has order greater than two. This follows by
factoring the difference of squares and using $v(2y_0)=2$.
The slope for $P(t)-P_0$ then has order $1-2n$, so the formal
parameter of this difference has odd order $2n-1$.

On $v(z)\ge2$ the integral doubling series $2z+O(z^3)$ raises
the order by exactly two. There is no quadratic term because
negation sends $z$ to $-z$. Odd multiples preserve the order.
Consequently these two points have infinite order and no
common nonzero multiple, contrary to rank at most one after
clearing torsion. This proves $t=t_0$. Both references are
excluded for a grid by [§6](README.md#6-the-two-references),
including the final rational nonsquare test in `verify.gp`.
