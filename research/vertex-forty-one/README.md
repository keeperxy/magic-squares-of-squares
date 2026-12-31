# No signed phase product of denominator 41

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $m,l$ be coprime integers with $m$ odd, $4\mid l$ and
$m^2+l^2=N^2$. Set $J=-1519$. Suppose that for both
$h=241,-3121$ the numbers
$$
 J^2(m^2-l^2)^2+2Jhml(m^2-l^2)-4J^2m^2l^2
$$
are nonzero squares. **Then $(m:l)$ is either $(1:0)$ or $(9:-40)$.**
Both possibilities work. Neither comes from a proper grid. This
excludes denominator 41 for the signed phase product, with no
height or support restriction.

The two rational reference classes lead to different arguments.
For the first, a nonzero Cassels pairing gives a rank bound. For
the second, the [aligned calculation](aligned.md) uses two tests
on the dual curve. A [lift of the non-pure class](intermediate.md)
lets us apply the second test to two possible classes at once.
Christian contributed to the conic calculations for this descent.
The verification below checks the supplied points directly.

Run the [certificate](verify.gp) from the repository root in a fresh
PARI/GP session. The [constants](data.gp) include conic points
and tangent planes. Verification requires no norm solver.

~~~sh
gp -fq -s 320M research/vertex-forty-one/verify.gp
~~~

## 1. The two possible classes

Use the [prime denominator reduction](../prime-vertices/README.md#2-reduction-to-one-circle-variable)
with $p=41=5^2+4^2$, $A=9$, $B=40$ and $J=A^2-B^2=-7^2\cdot31$.
There are no columns in the four-norm matrix. Since
$2^{10}\equiv-1\bmod41$, we may label the deficient slot $b$.
The two full edge phases give
$$
 Z_c^{-s_c}Z_d^{-s_d}=(m+\mathrm i l)^2/N^2 .
$$
In particular the two displayed square conditions above follow from
§3 of that reduction.

The [class calculation and matching](../prime-vertices/README.md#3-rational-square-classes-of-the-quartics)
apply directly to the square conditions, independently of the grid.
Writing $h^2+4J^2=f^2\Delta$ and $t=l/m$, take the rational class of
$$
 1-t^2+2\alpha t,\qquad
 \alpha=(h+f\sqrt\Delta)/(2J)
$$
over $\mathbb Q(\sqrt\Delta)$. The two lists before matching are

| $h$ | $\Delta$ | $f$ | Representatives |
|---:|---:|---:|:---|
| $241$ | $221$ | $205$ | $1,-1271$ |
| $-3121$ | $11285$ | $41$ | $1,41,-5735,-235135$ |

The compatible pairs are $(1,1)$ and $(-1271,-235135)$.
In the second, $41\mid k$ for the first class $k$. The test at
$41\mid f$ requires $2Jm+hl\equiv0\bmod41$, hence
$41\mid m^2+l^2$ because $h^2\equiv-4J^2\bmod41$.
Consequently $41\nmid N$ forces the first pair.

## 2. Descent to a cyclic quartic

Use $h=241$ and $F=\mathbb Q(w)$ with $w^2=221$.
The [rational descent and adjacent factors](../prime-vertices/adjacent.md#2-a-doubling-coset-over-the-rationals)
apply because the abscissa tests on
$y^2=x(x^2+J^2 f^2\Delta)$ leave just $1,221$. Take
$$
 K=F(r),\quad r^2=1+\alpha^2,\quad a=\alpha+r,\quad
 b=(1+a)/(1-a),\quad \pi=a-1,\quad \omega=(1+w)/2.
$$
For $k=1$ take $t_0=0$ and for $k=-1271$ take $t_0=-40/9$.
The script checks the second class directly. In the notation
$$
 j=\operatorname{den}(t_0)^2(t_0-a)(t_0-b),\qquad U=j(b-a)/\pi^2
$$
the descent gives a point on the first of the isogenous pair
$$
 E:\ y^2=x(x^2-2Ux+2U^2),\qquad
 E':\ y^2=x(x^2+4Ux-4U^2)
$$
of abscissa $x(t)=j(a^2+1)(t-b)/(\pi^2(t-a))$.
By the [formal parameter comparison](../prime-vertices/adjacent.md#5-the-formal-parameter)
$t\ne t_0$ forces rank at least two on $E(K)$.

For both references run the [local abscissa calculation](../prime-vertices/adjacent.md#4-bounding-the-rank-without-an-octic-field)
with $S$ above $2,5,7,13,17,31,41$. The two Hilbert matrix ranks
are $2,6$, giving verified square-class dimensions $13,19$ over
$F,K$ for even orders off $S$. At the unique dyadic place the
script takes the abscissa classes of $(0,0)$ on each curve, and
on $E$ also $x(t_0)$ and the elements with coefficient vectors
$$
 (3,1,0,1),\qquad (0,0,1,1),\qquad(3,1,1,2)
$$
in the basis $1,\pi,\omega,\pi\omega$. It verifies local
ordinates and dimensions $5,1$. At each odd place the two
bounds have dimension sum two and hence are exact by the
[local dimension formula](../hadamard/pure-isogeny.md#3-application-to-an-isogeny-pair).
The real test requires positive classes on $E$ and permits either
sign on $E'$. The resulting abscissa bounds over $K$ are $3,2$.
Thus the two-Selmer dimension on $E$ is at most four.

## 3. A nontrivial pairing when $t_0=0$

In this section take the first reference. Use the
[base-field pairing with pure second class](../hadamard/pure-isogeny.md#2-why-both-conics-suffice)
and the [two conics at 89](../hadamard/eighty-nine.md#5-the-mixed-class).
In $K(\mathrm i)$ the two classes are represented by
$$
 \begin{aligned}
 d&=-1804+r(2911+45w),\\
 g&=(-12075+1225w)/2+r(-7063+266w),\\
 \beta&=C+\mathrm i E_1=g(7+\mathrm i(5+w)/2),\qquad
 M=C^2+E_1^2.
 \end{aligned}
$$
Here $\beta$ is first and $d$ second. The abscissa tests verify
$d$ in the local images on $E'$ everywhere, giving a pure Selmer
class on $E$. For $\beta$ we verify local points on the covering
$$
 M z^2=\beta(u+\mathrm i v)^2+U(1+\mathrm i)s^2.
$$
The certificate supplies and verifies points $(X,Y,Z)$ on
$X^2-MY^2=-E_1 U Z^2$ and $(X',Y',Z')$ on
$X'^2-2MY'^2=(C-E_1)M Z'^2$. As at 89 take the tangents
$$
 L=Xu+(CX-MY)v/E_1+UZs,\qquad
 T=X'u-((C+E_1)X'+2MY')v/(C-E_1)-MZ'z .
$$
The pairing is the product of $(d,LT)$ over $K$.

* At every real place take $s=0$, $z=\pm1$,
  $(u+\mathrm i v)^2=C-\mathrm i E_1$ with $u>0$.
  Then $v/u=-E_1/(C+\sqrt M)$. Choose the sign of $z$
  so that the last term of $T$ reinforces the sum of the first two.
  For the linear part $a u+b v$ of each tangent the sign is that of
  $q+a\sqrt M$ with $q=aC-bE_1$. The code compares $q^2$ to $a^2 M$
  by rational root isolation. The real product is $+1$.
* At two, $d$ is square. To check $\beta$, take $s=0,z=1$.
  The script certifies a square root of $M$ by Hensel's lemma
  with approximation $h_0$. In the normalization $v(\pi)=1$
  the root differs from $h_0$ by order at least
  $v(h_0^2-M)-v(2h_0)$. This exceeds both orders of
  $C\pm h_0$ by more than four. Hence the local square test on
  $(C\pm h_0)/2$ works also with the exact root. One sign gives
  $u^2=(C\pm\sqrt M)/2$ with $v=-E_1/(2u)$, proving solubility.
* At each odd place where any of $U,C,E_1,M$ has nonzero order,
  the script takes local lifts by the square-root procedure of
  [§5 at 89](../hadamard/eighty-nine.md#5-the-mixed-class), even
  when $d$ is square. Eight relative digits suffice. The script
  checks that cancellation in either tangent loses fewer than
  eight. The product over these places is $+1$.
* Elsewhere at odd places $\beta$ is a unit at good reduction,
  hence locally Kummer by the unramified condition. The two
  projected conics are unimodular in their original coordinates
  and primitive solutions project to primitive points. As at 89,
  the parity of each tangent value is the parity of its coefficient
  ideal's order. The element $d$ has even order here. Factoring
  the two coefficient ideals gives product $-1$.

The pairing is $-1$. Its radical therefore has dimension at most
two, and contains $E(K)/2E(K)$. Since $E$ has exactly one nonzero
$K$-rational point of order two, its rank is at most one.
It follows that $t=0$ in this class.

## 4. The remaining class and return to the grid

For $k=-1271$ the [aligned calculation](aligned.md) gives $t=-40/9$.
The two references yield squares for both $h=-4AB+\epsilon p^2$.
They are $J^2$ and $J^2p^2(A-\epsilon B)^2$ respectively.

The [return to the grid](../prime-vertices/README.md#6-the-two-references)
rules out both references. The first gives equal absolute edge
offsets. For the second put $X=J/41^2$ and
$\rho=(1-2X^2)/(2X^3)$. Equal edge signs would force the ratio
of the corner offsets to have 41-adic order two, impossible by
the slot reduction. Opposite signs would require
$(1-X^2)/(1+2X\rho+\rho^2)$ to be a rational square. The script
checks both the order and the nonsquare.
