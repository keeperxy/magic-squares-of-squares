# Denominator 89 via three tangent pairings

**Proposed computer-assisted proof, 2026-12-30. AI-generated research, unrefereed.**

**Theorem.** No vertex of a proper primitive grid has denominator 89.
The argument applies without a bound on the center or its prime
multiplicities.

## 1. The two classes

Use the [prime denominator notation](../prime-vertices/README.md#2-reduction-to-one-circle-variable)
with $p=89$, $A=-39$, $B=80$, $J=-4879=-7\cdot17\cdot41$.
There are no columns in the four-norm matrix, so $[J]=[\ell]$
as there. All three primes divide $L$. Here 2 is a fourth power
modulo 89, so we give the required argument about the deficient
slot separately.

There is only one deficiency, of order one at 89. At each
$q=7,41$, the deficient slot cannot be one of the three slots
on the vanishing outer progression. Indeed the three central
gcds there must have the same character by the
[local character rule](edge-denominator.md#1-local-character-rules),
whereas $(89/q)=-1$. Both edge slots belong to every such
progression, so the deficiency is a corner. Label it $b$ as in
the prime denominator reduction. Both primes then occur on the
$a$ axis. In particular at both primes $Z_c^2=Z_d^2=\pm\mathrm i$
with equal signs.

Take $C+\mathrm iD=Z_c^{-s_c}Z_d^{-s_d}=(m+\mathrm i l)^2/N^2$
as in that reduction and put $t=l/m$. We use only
$$
 h=-4AB+p^2=20401,\qquad h^2+4J^2=89^2\Delta,
 \qquad \Delta=64565=5\cdot37\cdot349.
$$
Write $F=\mathbf Q(\sqrt\Delta)$ and
$\alpha=(h+89\sqrt\Delta)/(2J)$. The element $C+\alpha D$
has a rational class $[k]$ over $F$ by the
[quartic class calculation](../prime-vertices/README.md#3-rational-square-classes-of-the-quartics).
Omit the factor 349 using $[\Delta]=1$. Represent $k$ by
a product of the columns shown below, with binary exponents.
Four of the local tests give these rows, in additive notation.
$$
\begin{array}{c|rrrrrr}
 &-7&17&41&89&5&37\\\hline
349&1&0&0&1&0&0\\
89 &1&0&1&1&0&1\\
17 &1&0&1&0&1&1\\
41 &1&1&1&1&0&0
\end{array}
$$
Each row must pair to zero with the exponent vector. The
first and third exponents agree. Indeed, at either 7 or 41,
$(C+\mathrm iD)^2$ is $-1$ for equal exponents $s_c,s_d$
and $1$ otherwise. Thus the test at $J$ gives
$q\mid k$ exactly for equal signs, since $q\nmid N$ and
$q\mid k$ is equivalent to $q\nmid ml$. All six exponents
are therefore equal, leaving
$$
              (k,t_0)=(1,0),\quad(-80332735,80/39).
$$
The second is called aligned.

## 2. Passing to adjacent factors

By the [rational descent at 89](eighty-nine-rational.md)
the abscissa image on $y^2=x(x^2+J^2\cdot89^2\Delta)$ consists
of $1,\Delta$. We can therefore use the
[adjacent factors argument](../prime-vertices/adjacent.md#2-a-doubling-coset-over-the-rationals)
for either class. Here are all the parameters, with $a,b$
now denoting branch points and $U$ a twist parameter.
$$
 \begin{aligned}
 K&=F(r),\quad r^2=1+\alpha^2,\quad a=\alpha+r,\quad b=(1+a)/(1-a),\\
 j&=\operatorname{den}(t_0)^2(t_0-a)(t_0-b),\qquad U=j(b-a)/(a-1)^2 .
 \end{aligned}
$$
In particular $j(1+t^2)(t-a)(t-b)$ is square in $K$, since
$1+t^2=N^2/m^2$. The reference class check at $80/39$
is that $k(1-t_0^2+2\alpha t_0)$ is a square in $F$.
The resulting point belongs to the first of the isogenous pair
$$
 E:y^2=x(x^2-2Ux+2U^2),\qquad
 E':y^2=x(x^2+4Ux-4U^2).
$$

For each reference we prove $\operatorname{rank}E(K)\le1$ in the cyclic quartic
itself using the [base-field pairing](pure-isogeny.md).
It then follows that $t=t_0$ by the
[formal parameter comparison](../prime-vertices/adjacent.md#5-the-formal-parameter).
The [reference exclusions](../prime-vertices/README.md#6-the-two-references)
apply because the first gives $D=0$ in the circle reduction
and the second has $s_c=s_d$ by §1. Indeed, with $X=J/89^2$,
the required value $(1-2X^2)/(2X^3)$ of $\pm a/b$ has order
two at 89, whereas $v_{89}(b/a)>0$.

## 3. Abscissa bounds

Run the [checker](eighty_nine.gp) from the repository root.
It loads the two shared descent files and uses explicit points
on four conics. It passes with PARI/GP 2.17.3 and 2.19.1.

~~~sh
gp -fq -s256M research/hadamard/eighty_nine.gp
~~~

Use the [local isogeny calculation](../prime-vertices/adjacent.md#4-bounding-the-rank-without-an-octic-field)
with $S$ over $2,5,7,17,37,41,89,349$. The two Hilbert matrix
ranks are $3,5$, giving verified square class dimensions
$14,22$ over $F,K$ for even orders off $S$.
At two include one more candidate abscissa
$1+\omega+(1+\omega)\pi+\pi^2+\pi^4$ in that calculation,
where $\omega=(1+\sqrt\Delta)/2$ and $\pi=a-1$.
This gives local dimensions $5,1$. At odd places the two
local bounds sum to two and hence are exact by the
[dimension formula](pure-isogeny.md#3-application-to-an-isogeny-pair).
Away from $S$ these images consist of all classes with even order.
At real places the first curve admits precisely positive classes
and the second both signs. The resulting bounds on the abscissa
dimensions over $K$ are $4,3$ for $t_0=80/39$ and $3,2$ for $t_0=0$.

## 4. Two pairings in the aligned class

For $t_0=80/39$ the script takes the following roots $A+B\sqrt D$ and tests.
All coefficients use the basis $1,\sqrt\Delta,r,r\sqrt\Delta$.
Here $c,d$ denote the two test elements, not the edge offsets.
The checker verifies their membership in the local abscissa
images of the **opposite** curve, so that they define pure
Selmer classes on the indicated curve.

| Curve | $A$ | $B$ | $D$ | $t_*=A/B$ | $n=t_*^2-D$ | Tests |
|---|---:|---:|---:|---:|---:|---|
| $E$ | $U$ | $U$ | $-1$ | $1$ | $2$ | $c_1,d_1$ |
| $E'$ | $-2U$ | $2U$ | $2$ | $-1$ | $-1$ | $c_2,d_2$ |

For the two tests on each curve the script verifies a point
$(a_*,b_*)$ satisfying $a_*^2-c b_*^2=n$. With coordinates
$(z,u,v,w)$ of [the lemma](pure-isogeny.md#1-statement),
the factor at $P$ is
$$
      (d,(2c v-Bu+2Bw)(a_*u-(t_*a_*+n)v-c b_* z))_P .
$$
At two $d$ is locally square. For $E'$ it is totally positive.
For $E$ the element $c$ is totally negative. At a real place
take $z=\pm1/c,u=w=0,v=1/\sqrt{-c}$ with sign chosen
so that $c b_* z\ge0$. Both factors are negative
since $|a_*|<\sqrt2$.

At odd places of nonunit $U$ skip square $d$. When $c$ or
$Dc$ is square take $z=1/c,w=0$ and respectively
$(u,v)=(1/\sqrt c,0)$ or $(0,1/\sqrt{Dc})$. In every
remaining case one can take $z=0,w=1$,
$$
          s=t_*\pm\sqrt n,\qquad v^2=-B/(2cs),\qquad u=sv .
$$
Both choices of $s$ are units since $D$ is a unit.
Square roots are lifted with eight relative digits, verified
by the order of the squared residual after removing the
valuation. The script checks that cancellation in either tangent
costs fewer than eight digits. The sign of the Hilbert symbol
is therefore determined.

At all other odd places $c,d$ have even order. Put
$e=v_P(c)/2$ and let $g$ have order $e$. Replace $c$ by
$c/g^2$ and $(z,u,v)$ by $(g^2 z,gu,gv)$. Both conics
are now unimodular, and a primitive local solution on the
covering projects to primitive points on them by (1) of the
lemma. Thus each tangent value has valuation parity equal
to that of its coefficient ideal, by the
[unimodular conic calculation](sixty-five.md#4-a-tangent-pairing-for-the-second-row).
In the new coordinates the first content order is
$\min(e,-e,0)$ and the second is
$$
 \min\{v_P(a_*)-e,v_P(t_*a_*+n)-e,v_P(b_*)\}.
$$
Their sum has the same parity as
$\min\{v_P(a_*),v_P(t_*a_*+n),v_P(b_*)+e\}$.
At odd values of this minimum only the character of the unit
part of $d$ is needed.

On $E$ the products at odd places of nonunit and unit $U$
are $+1,-1$. On $E'$ they are $-1,+1$. Thus each pairing
is nontrivial. By §3 of the lemma the abscissa bounds
drop from $4,3$ to $2,1$. Since their sum bounds the rank
plus two, this proves the required rank bound.

## 5. The mixed class

Take $t_0=0$ and use the extension to one pure class in
[§2 of the lemma](pure-isogeny.md#2-why-both-conics-suffice).
The abscissa bounds $3,2$ give two-Selmer dimension at most
$3+2-1=4$ on $E$. One nontrivial value of the alternating
pairing therefore suffices to prove rank at most one.

In this section write $\beta=C+\mathrm i E_1$ with $C,E_1\in K$,
$N=C^2+E_1^2$. The script labels these elements Cm, Em and
uses the second class $d$ labelled dm, a pure Selmer class by
the opposite abscissa test. The covering for $\beta$ is
$$
      Nz^2=\beta(u+\mathrm i v)^2+U(1+\mathrm i)w^2 .
$$
We check everywhere local solubility below. The projected conics
omitting $z,w$ are
$$
 \begin{aligned}
   (E_1u+Cv)^2-Nv^2&=-E_1U w^2,\\
   ((C-E_1)u-(C+E_1)v)^2-2Nv^2&=(C-E_1)N z^2.
 \end{aligned}
$$
Call the triples on the two diagonal conics $(X,Y,Z)$, with
$X$ the first squared expression's base, $Y=v$ and $Z=w$ or $z$.
For the respective data Qm0 and Qmw the script verifies the
equations and uses the tangents divided by $E_1$ and $C-E_1$,
respectively. This gives
$$
 \begin{aligned}
 L_0 &= Xu + (CX-NY)v/E_1 + UZw,\\
 L_w &= Xu - ((C+E_1)X+2NY)v/(C-E_1) - NZz.
 \end{aligned}
$$
The required product is $(d,L_0L_w)$ over the places of $K$.

At real places $d$ is positive and the quadratic algebra is
complex, so $\beta$ is locally square. At two $d$ is also a
square. To check $\beta$ at two, use the local point with
abscissa $x_*=1/\pi^2+2U-2U^2\pi^2$ from §3.
Put
$$
 R=U(1+\mathrm i),\quad
 h=(1+\omega)(1+\pi)+(1+\pi^2)(\mathrm i-1-\pi\omega)/\pi^2,
 \quad T=\pi^2(x_*-R)/\beta .
$$
The script checks that $-1$ is nonsquare locally, the norms of
$h,T$ are units and $v_\pi(\mathrm N(T-h^2))>8$.
The valuation extended to the quadratic field with
$v(\pi)=1$ therefore gives $v(T-h^2)>4=2v(2)$.
By Hensel's lemma $T$ is square, as required.

At odd places $P$ where any of $U,C,E_1,N$ has nonzero order,
the script finds the following local lifts.

* Above 37 and 349 the quadratic algebra splits. The component
  classes of $\beta$ belong to the span of
  $(-R,-\bar R)$ and $(R(R-\bar R),R-\bar R)$,
  coming from $(0,0)$ and $(R,0)$. Here $d$ is locally square.
* Elsewhere choose $z,w$ and write
  $A_0+\mathrm i B_0=(Nz^2-R w^2)/\beta$.
  Take $s^2=A_0^2+B_0^2$ with the sign giving the smaller
  valuation of $A_0\pm s$. Then $h_0=(A_0+s)/2$ has eight
  correct relative digits when $s$ does. If necessary use
  $-B_0^2/(4h_0)$ for the other choice to retain precision.
  The script requires a nonzero square $h_0$ and takes
  $u^2=h_0$, $v=B_0/(2u)$. As in §4 the precision of the odd
  Hilbert symbols is verified on each tangent sum.

At all remaining odd places $\beta$ is a unit over a place
of good reduction, so its class is locally Kummer by the
unramified local condition. Equivalently, unit classes are
unramified and the unramified subgroup equals the Kummer
image at good odd places by reduction to the finite field
and Lang's theorem. The two projected conics in their
original $(u,v,w)$ and $(u,v,z)$ coordinates are unimodular,
with binary determinants $-N,-2N$. Primitive solutions again
project to primitive points by the covering equations.
The script therefore uses the parities of the two tangent
contents as in §4. The test element $d$ has even order here by
the opposite abscissa condition.

The product over the finite set of exceptional odd places
is $-1$ and the remaining product is $+1$. This proves the
mixed rank bound and finishes the exclusion.
