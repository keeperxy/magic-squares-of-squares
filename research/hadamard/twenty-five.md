# The aligned case at a vertex of denominator twenty-five

**Proposed computer-assisted proof, 2026-12-29. AI-generated research, unrefereed.**

**Theorem.** Let $J=527=17\cdot31$. Suppose $m,l$ are coprime
integers with $m$ odd and $m^2+l^2=N^2$ for an integer $N$. Suppose the two integers
$$
      J^2(m^2-l^2)^2+2hJml(m^2-l^2)-4J^2m^2l^2,
      \qquad h=47,1297,                                        \tag{1}
$$
are nonzero squares. If $m/l\equiv7\bmod25$ then
$l/m=-24/7$.

**Grid consequence.** At a [vertex](common-parts.md#1-statement) of
least denominator twenty-five the two edge signs must be opposite
after putting the deficient slot at $b$. The [mixed case](mixed-twenty-five.md)
is excluded by a separate argument.

The proof first determines a square class over a real quadratic
field. A rational isogeny descent then determines the square class
of the product of two adjacent linear factors over a cyclic quartic
field. This leads to a rank-one curve.

## 1. The quadratic factors

Put $d_{47}=1781=13\cdot137$, $d_{1297}=4469=41\cdot109$ and
$$
 A_h=J(m^2-l^2)+(h+25\sqrt{d_h})ml .
$$
Each has square norm by (1), since $h^2+4J^2=625d_h$.
We need
$$
        [A_{1297}]=[-41]\quad\text{in }\mathbf Q(\sqrt{4469}). \tag{2}
$$

The following observation applies to any quadratic factor of
rational square norm. For $A\bar A=z^2$, $z\in\mathbf Q$,
$$
                (A+z)^2=(A+\bar A+2z)A .
$$
Choose the sign so that $A+z\ne0$. Thus $[A]$ has a rational
representative, without any requirement on the class group or
fundamental unit. At every unramified prime its rational exponent
parity is the parity of the order of $A$ above it. This leaves
only the ramified factors to be determined separately.

Here $4\mid l$, so $A_h\equiv-1\bmod4$. At unramified primes
outside $2,5,17,31$ the conjugate factors are coprime by their
difference $50\sqrt{d_h}\,ml$, hence have even orders.
At five both fields split. Substitution at $m/l=7$ suffices
modulo 125, since $14J+h$ is divisible by 25. For the two
values of $h$ respectively,
$$
         A_h/l^2\equiv25\cdot7\sqrt{d_h}\pmod{125}.
$$
Indeed $48J+7h$ equals $25625$ or $34375$. Both orders are
two. For $h=1297$ the unit part is a square modulo five since
$\sqrt{4469}\equiv\pm2$.

At $r=17,31$, reduction of (1) modulo $r^2$ gives
$r\mid ml(m^2-l^2)$. In each field $r$ splits and the two
orders of $h+25\sqrt{d_h}$ are two and zero, by its norm
$-4J^2$ and trace $2h$. If $r\mid ml$, the order of $A_h$
at the first prime is one. Otherwise $A_h$ is a unit at the
second prime. Thus the parities at these two rational primes
are common to both fields. Write them as $e,f$ respectively.
Absorbing $d_h$ into a square gives
$$
 [A_{47}]=[\pm13^b17^e31^f],\qquad
 [A_{1297}]=[\pm41^a17^e31^f],\qquad a,b,e,f\in\{0,1\}.
$$
The square unit part of $A_{1297}$ at five forces $e=0$.
Hence $m/l\equiv\pm1\bmod17$. At the prime over seventeen
where the coefficient of $ml$ is a unit, we have
$A_h\equiv\pm2h l^2\bmod17$. This is a square for $h=47$
and a nonsquare for $h=1297$. The first character gives $f=0$
since thirteen is square and thirty-one nonsquare. The second
gives $a=1$. The sign in (2) follows from the congruence modulo
four, since two is inert and $41\equiv1\bmod4$.

## 2. A rational descent

Use $h=1297$, $D=h^2+4J^2=625\cdot4469$, $r=l/m$ and
$$
 W=J(1-r^2)+hr,\qquad
 \mathcal C:\quad Y^2=W^2-Dr^2.
$$
This curve has a rational point for our $r$ by (1). The reference
value $r_0=-24/7$ also qualifies. For $(m,l)=(-7,24)$ the two
numbers in (1) are $(25\cdot17^2\cdot31)^2$ and
$(25\cdot17\cdot31^2)^2$.

The smooth projective curve $\mathcal C$ is isomorphic over
$\mathbf Q$ to
$$
       E:\quad V^2=X(X^2-4J^2D).
$$
Indeed use the birational formulas
$$
 X=\frac{2J(Y+W)}{r^2},\qquad
 V=\frac{X(X+4J^2)r}{2J}-hX,\qquad
 r=\frac{2J(V+hX)}{X(X+4J^2)} .
$$
For $r\ne0$ we have $X\ne0$. Over $\mathbf Q(\sqrt{4469})$
the identity
$$
 (W+\sqrt D r+Y)^2=2(W+Y)(W+\sqrt D r)
$$
gives $[X]=[-41J]$ by (2). The two choices of sign for $Y$
give abscissas of product $4J^2D/r^2$, so we may choose $Y$
to give $[X]=[-41J]$ **over the rationals**, both at $r$
and at $r_0$.

In fact the abscissa class injects $E(\mathbf Q)/2E(\mathbf Q)$
into $\mathbf Q^\times/\mathbf Q^{\times2}$. To see this,
use the [two-isogeny calculation](twenty-nine.md#2-two-curves-of-rank-at-most-one).
The isogenous curve scaled by four on abscissas is
$$
       E':\quad y^2=x(x^2+J^2D).
$$
Its abscissa image consists of $1$ and $4469$ modulo squares.
Here is a short check. Abscissas are nonnegative, and the order
at two is even. At five the coefficient $J^2D$ has order four
so the abscissa order is even. At thirty-one it has order two
and unit part $2\bmod31$, so abscissa order one is impossible
since $-2$ is a nonsquare. Outside the support, orders are even.
This leaves the classes $17^i41^j109^k$.

At seventeen the coefficient has order two and unit part four.
The unit part of $x$ is always square there. At a tie it must
reduce to $\pm8$, both squares, and otherwise the assertion
follows by the dominant term in the curve equation. Thus $j=k$.
At forty-one the coefficient has order one and unit part three,
a nonsquare. The unit character of $x$ is then $(-1)^j$ by
the two possible dominant terms. Both seventeen and 109 are
nonsquares here, so $i+k=j\bmod2$. This gives $i=0$ and proves
the claim, including the assigned classes at zero and infinity.
Since the nontrivial image class is represented by the kernel
point $(0,0)$ of the reverse isogeny, the image of the reverse
isogeny is exactly $2E(\mathbf Q)$, proving injectivity.

Consequently, for the chosen signs, the points of $\mathcal C$
above $r,r_0$ differ by twice a rational point in the elliptic
group.

## 3. Two adjacent factors over a cyclic quartic

Let $a$ be a root of
$$
 f(z)=(1-z^2)^2+(2h/J)z(1-z^2)-4z^2
$$
and set $b=(a+1)/(1-a)$. The roots are $a,b,-1/a,-1/b$
by substitution. The polynomial is irreducible, checked in the
[certificate](twenty_five.gp). Thus $F=\mathbf Q(a)$ is cyclic
quartic since the displayed transformation, of order four, cycles
the roots. It contains $\sqrt{4469}$ by
$J(a-1/a)=h+25\sqrt{4469}$ after choosing the sign of the root.

On $\mathcal C$, the rational function $(r-a)(r-b)$ has divisor
twice the sum of the two indicated branch points minus twice
the sum of the two points at infinity. Its square class is thus
constant on cosets modulo doubling wherever the function is
finite and nonzero. Explicitly, on $E$ the half-divisor is
linearly equivalent over $F$ to $(T)-(O)$ for some $T\in E[2](F)$
by the chord law. If $T=O$ the function is constant times a
square. Otherwise it is constant times $X-X(T)$ times a square,
and the claim follows from the abscissa Kummer map. Our rational
points have finite nonzero $X$, so avoid all two-torsion since $D$ is nonsquare.

By §2, putting $j_0=(-24-7a)(-24-7b)$, we have
$$
         [ (r-a)(r-b) ]=[j_0]\quad\text{in }F.
$$
As $1+r^2$ is a rational square, the product
$j_0(1+r^2)(r-a)(r-b)$ is a square over $F$.

Put $\pi=a-1$ and $U=j_0(b-a)/\pi^2$. The curve
$$
 \mathcal E:\quad y^2=x(x^2-2Ux+2U^2)
$$
has an $F$-point $P(r)$ given by
$$
 x=\frac{j_0(a^2+1)(r-b)}{\pi^2(r-a)},\qquad
 y=\frac{j_0(a^2+1)(b-a)\sqrt{j_0(1+r^2)(r-a)(r-b)}}
          {\pi^3(r-a)^2}.                                       \tag{3}
$$
Use $ab+1=b-a$ to check this by substitution. Let $P_0=P(r_0)$.

## 4. Rank over the cyclic quartic

We show $\operatorname{rank}\mathcal E(F)\le1$ by descent on
the two-isogenous curve
$$
 \mathcal E':\quad y^2=x(x^2+4Ux-4U^2)
              =x(x-R)(x-R'),\qquad R=2U(-1+\sqrt2).
$$
Here $H=F(\sqrt2)$ has degree eight and the prime denotes the
nontrivial automorphism over $F$. The isogeny is
$(x,y)\mapsto(x-2U+2U^2/x,y(1-2U^2/x^2))$.

Run the [certificate](twenty_five.gp) with
`gp -fq -s 64M research/hadamard/twenty_five.gp`
in a fresh PARI/GP session. The calculation works with
PARI/GP 2.17.3 and 2.19.1. The script constructs candidates
from seven supplied elements and their Galois conjugates.
No class group calculation is required.

Take $\mathcal S$ to consist of the 24 primes of $H$ above
$2,5,17,31,41,109$ and its eight real places.
The field is Galois of degree eight with discriminant
$2^{16}41^6 109^6$. It has a unique prime over two of
ramification degree four and residue degree two, and seventeen
splits completely. The script checks these field data.

**Global dimension bound.** Consider the square classes of $H$
with even orders at all finite places outside $\mathcal S$.
Localization at $\mathcal S$ is injective on these classes.
Otherwise the kernel, stable under the Galois group, contains a
nonzero invariant class. Indeed the orbit of any nonzero vector
spans a finite nonzero binary space on which a group of order
eight acts, so orbit counting gives a nonzero fixed vector.

The corresponding quadratic extension of $H$ is Galois over
$\mathbf Q$, with central kernel of order two. Its decomposition
group at two maps isomorphically to $\operatorname{Gal}(H/\mathbf Q)$
since the dyadic prime of $H$ is unique and splits in the
extension. Thus the group is a direct product and the extension
arises by adjoining the square root of a rational number.
This number can be taken positive because the class is locally
trivial at the real places. Its squarefree support lies among
$2,41,109$, since any other prime is unramified in $H$ and must
have even order. As $\sqrt2$ and $\sqrt{41\cdot109}$ belong
to $H$, only the class of 41 remains. This is nonsquare at
seventeen, giving the contradiction.

The local square-class spaces have total dimension
$8+10+23\cdot2=64$ over $\mathbf F_2$.
The sum of their local Hilbert pairings is nondegenerate.
The global image is totally isotropic by Hilbert reciprocity,
as pairs of units at odd places outside $\mathcal S$ have
trivial symbol. Hence the global dimension is at most 32.
The script factors the principal ideals of 32 candidate elements,
checks even orders outside the support and verifies that their
localizations have rank 32. Thus they form a basis.

**Kummer test.** Use the [descent by two conjugate roots](five-dyadic.md#2-a-finite-divisibility-test)
with class $x-R$. The support contains all primes of
$RR'(R-R')$, so all necessary classes are covered by this basis.
At the real embeddings with $R<0$ the difference $x-R$ is
positive for rational points off the roots, because $R'>0$.
This also gives the correct sign at $x=0$ and at infinity.
At finite places impose the sampled local images as in
[the split and nonsplit tests](thirteen-dyadic.md#3-the-finite-calculation).

There are thirteen finite places of $F$ to consider.
Only the places above two and 109 are nonsplit in $H$.
At 109 the extension is unramified quadratic and the base
residue field has 109 elements. At two the extension is
ramified quadratic. The script checks ordinate squares by
removing the valuation and testing unit squares modulo $\pi^5$
in $F$, and computes Kummer classes modulo the ninth power
of the maximal ideal in $H$. These precisions suffice by
Hensel's lemma. It uses $1,\pi,\omega,\omega\pi$ with
$\omega=(1+\sqrt{4469})/2$ for the dyadic base ring, where
$\pi$ is uniformizing and $\omega$ generates the residue field.
The samples reach local image dimensions five at two, one at
109 and two at each split place. These are the full dimensions
by the local group formula. The common binary kernel has dimension
two. Since $\mathcal E'(F)$ has exactly one nonidentity point of
order two, its rank and hence the rank of $\mathcal E(F)$ are
at most one.

## 5. The dyadic comparison

Normalize the order $v$ at two in $F$ by $v(\pi)=1$, so $v(2)=2$.
Indeed $\sqrt{4469}$ generates the unramified quadratic subfield,
and $\pi^2/2=a(h+25\sqrt{4469})/(2J)-\pi$ is a unit with
residue $\omega$. Here $a\equiv1$ by reducing $f$ in the
residue field. Thus $v(a^2+1)=2$, $v(b-a)=1$, $b\equiv1$
and $v(U)=-1$. The coefficients $-2U,2U^2$ of $\mathcal E$
are integral.

The input coordinates in (3) are units since $r,r_0\in4\mathbf Z_2$.
Writing $P_0=(x_0,y_0)$, we have
$x_0/(-U\pi)=(r_0-b)/(r_0-a)\equiv1\bmod\pi$.
Hence the doubling slope
$$
                  \frac{3x_0^2-4Ux_0+2U^2}{2y_0}
$$
has order $-2$, since $2U^2/x_0^2$ has residue $1/\omega\ne1$.
Thus $z(2P_0)$ has order two for the formal parameter $z=-x/y$.

Suppose $r\ne r_0$ and set $n=v_2(r-r_0)\ge2$ in $\mathbf Q$.
The abscissa difference in (3) has order $2n+1$ by subtraction.
The squared ordinates then agree modulo $\pi^5$.
Choose their signs so their difference has order greater than
two and their sum has order two, possible by factoring the
difference of squares. The chord slope for $P(r)-P_0$ has order
$1-2n$, so $z(P(r)-P_0)$ has odd order $2n-1$.

On $v(z)\ge2$ the integral doubling series $2z+O(z^3)$
increases the order by two and odd multiples preserve it.
Thus every nonzero point there has infinite order, and every
nonzero integer multiple preserves the parity of this order.
The rank bound would give equal nonzero multiples of $2P_0$
and $P(r)-P_0$ after clearing torsion. This contradicts the
different parities. Therefore $r=-24/7$.

## 6. The grid consequence

Choose $U_s=(-7+24\mathrm i)/25$ up to overall reversal of the
signs. Here $K_s=-527$ and three is a nonsquare at both
seventeen and thirty-one. Thus the [common divisor theorem](common-parts.md#1-statement)
gives outer gcd product 527.

Write $5^k\parallel e$. All rows outside five are full.
At five at most one slot is deficient. A deficient edge would
give a nonzero square and twice that square modulo five, impossible.
All four slots cannot be full since both nonzero corner offsets
after clearing denominators are then $\pm1\bmod5$, forcing
one edge to vanish modulo five. Put the deficient slot at $b$
by exchanging the corner axes and reversing $d$ if needed.
The absolute signed sum of the indices is two, so the deficient
magnitude is $k-2$. The orders of $Z_c,Z_d$ at five have the
same sign. Indeed put $W_j=Z_j^2$ and use
$$
     2(W_a-W_a^{-1})=W_c-W_c^{-1}+W_d-W_d^{-1}.
$$
If the orders are opposite, take a pole of $Z_a$, with $Z_c$
also having a pole and $Z_d$ a zero, interchanging $c,d$ in
this identity if necessary. Divide by $W_a$. The surviving
ratios $W_c/W_a$ and $1/(W_a W_d)$ are fourth powers of
local units since the orders of the three phases have equal
magnitudes at every center prime in the
[phase factorization](common-parts.md#2-denominators-and-a-norm-identity).
They both reduce to one, giving $2=1-1$ modulo five.

Suppose $s_c=s_d$. The edge product $C+\mathrm iD=Z_c^{s_c}Z_d^{s_d}$
has even Gaussian orders. Halving them gives a product of the
same Gaussian ratios, hence a circle point congruent to one
modulo four at two. Use its reduced
parametrization $C+\mathrm iD=((m+\mathrm il)/N)^2$ with $m$ odd
and $4\mid l$. At the Gaussian pole of $U_s$ this
edge product has a pole of order $2k$, since the corner product
has absolute order at most $2k-2$. Consequently $m-\mathrm il$
vanishes there to order $2k$. The choice of pole of $U_s$ gives
$\mathrm i\equiv-7/24\equiv7\bmod25$ there, hence $m/l\equiv7\bmod25$.

For the vertex $V$ reversing both edge signs, the
[aligned square classes](../aligned-curve/areas.md#1-removing-the-denominators)
give
$$
    \Re(U_s V)\pm\tfrac12\Im(U_s/V)
    =\frac{-527(C^2-D^2)-(672\mp625)CD}{625}
    \in-527\mathbf Q^{\times2}.
$$
These are exactly (1) after clearing denominators. The theorem
gives $C+\mathrm iD=U_s^2$, so $X=\Re(U_s V)=-527/625$
and $Y=\Re(U_s/V)=2X^2-1$. As in
[the exclusion at twenty-nine](twenty-nine.md#4-the-vertex),
the two conics force $1-4X^2(1-X^2)^2$ to be a square.
But $X\equiv5\bmod11$ gives the nonsquare eight. This proves
the grid consequence.
