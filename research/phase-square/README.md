# No two offset phases are in a square relation

**Proposed theorem, 2026-12-27.** AI-generated mathematics, unrefereed.
The proof has no height, rank or prime-support bound. All field and
congruence calculations are given below.

Use the [four normalized offsets](../laurent-certificates/proof.md#1-from-offsets-to-phases)
$a,b,a+b,a-b$ of a magic square of nine distinct positive squares.
Write each as the imaginary part of a square on the rational unit
circle with real part $1\bmod 32$ and imaginary part $0\bmod 8$.
We call the first two labels corners and the last two edges.

**Theorem.** No one phase is the square or inverse square of another.
Equivalently, two columns of Gaussian indices cannot be proportional
with absolute ratio $2:1$. Indeed the corresponding quotient has all
valuations zero, hence is a Gaussian unit, and is $1\bmod8$.

[Christopher D. Long][long] excluded this ratio for the two corners by
an elliptic quotient. Section 1 covers any placement involving a corner
by a single factorization. For two edges we use a quartic field and
a descent related to [the unequal-coefficient argument](../unequal-character/).
In that case the proof uses the square condition $1-r^2$ for the
particular corner $r$ selected in Section 2.

## 1. A pair containing a corner

Write the two offsets up to signs as $y,2xy$, where $x+iy$ is the
first phase. Thus $x^2+y^2=1$, $xy\ne0$, and $x$ has odd numerator
and **square** denominator in lowest terms. Indeed the phase is the
square of a rational point $(A+iB)/C$ in lowest terms, so its real
part is $(A^2-B^2)/C^2$. No odd prime dividing $C$ divides $A^2-B^2$,
and $C$ is odd.

If one label is a corner, some third offset is, up to sign,
$y(2x+\epsilon)$ with $\epsilon=\pm1$. For two corners use an
edge. For a corner and an edge use the other corner. Consequently
$$
  1-y^2(2x+\epsilon)^2
   = x(4x^3+4\epsilon x^2-3x-4\epsilon)
$$
is a rational square. At any odd prime dividing the numerator of $x$
the second factor is a unit. Thus $|x|$ is itself a rational square.
This contradicts [Fermat's descent](../prime-support/two-block-exponent-one.md#2-a-fermat-descent-lemma)
for a nonzero square leg in a rational right triangle of hypotenuse one.

## 2. A pair of edges

For two edges the corner magnitudes are $|y(2x\pm1)/2|$, in some
order. Take $r=y(2x+1)/2$ and set $t=y/(1+x)\ne0$. Then
$$
 x=\frac{1-t^2}{1+t^2},\qquad y=\frac{2t}{1+t^2},\qquad
 r=\frac{t(3-t^2)}{(1+t^2)^2}.
$$
We have $v_2(t)\ge2$ by the choice of phase. Also $1+t^2$ is a square
since $t=B/A$ in the notation above. The requirement that $1-r^2$
be a square gives
$$
 (1+t^2)^4-t^2(3-t^2)^2=F(t)F(-t)\in\mathbb Q^{\times2},
 \qquad F(T)=T^4-T^3+2T^2+3T+1 .
$$
We prove that these conditions on $t$ are incompatible.

### The quartic field

Take $\alpha$ a root of $F$, $K=\mathbb Q(\alpha)$ and
$\beta=-1/\alpha^2$. We use the following elementary field facts.

* $F$ is irreducible modulo 5. For instance $T^{25}-T$ and $F$ are
  coprime there, ruling out linear and quadratic factors. There are
  no real roots. For $T\ge0$ use
  $T^2(T^2-T+2)+3T+1>0$. For $T=-s<0$ the expression is
  $s^4+s^3+2s^2-3s+1$. The last three terms are nonnegative
  outside $1/2<s<1$, and in that interval they are at least $-1/8$
  while $s^3>1/8$.
* $\operatorname{disc}(F)=4\cdot223$. Thus the order
  $\mathbb Z[\alpha]$ is maximal at every odd prime. Modulo 2 the
  factorization is $(T+1)^2(T^2+T+1)$, giving two local factors by
  Hensel lifting. The first is Eisenstein after translation by one
  since $F(-1)=2$ and the other factor is a unit at $-1$. The other
  gives an unramified quadratic extension. These orders are maximal,
  hence $\mathcal O_K=\mathbb Z[\alpha]$. Write $P$ for the ramified
  place of residue field $\mathbb F_2$ and $Q$ for the unramified one
  of residue field $\mathbb F_4$.
* The [Minkowski bound][minkowski] is
  $(4/\pi)^2(4!/4^4)\sqrt{892}<5$. The primes of norms 2 and 4 are
  principal since $N(\alpha+1)=2$ and $(2)=P^2 Q$. There is one prime
  of norm 3 by
  $F(T)\equiv(T-1)(T^3+2T+2)\bmod3$. It too is principal since
  $N(\alpha-1)=6$. This proves class number one.
* $\alpha$ and $\beta$ are units. By direct multiplication,
  $$
     1-\beta=-\left(\frac{(\alpha+1)^2}{\alpha^3}\right)^2 .
                                                               \tag{1}
  $$
  In particular $0,-1,-\beta$ are distinct modulo every odd prime.
  The minimal polynomial of $-\beta$ is
  $G(X)=X^4-5X^3+12X^2+3X+1$.
  Indeed $\alpha^{-2}$ satisfies this polynomial by $F(T)F(-T)$,
  and $F(\alpha)=0$ expresses $\alpha$ in terms of $\alpha^2$.
  Its discriminant is $2^{10}\cdot223$, so $\mathbb Z[\beta]$ is
  also maximal at every odd prime.

### Two local tests

We use valuations normalized by $v(2)=1$ at the two places, and
write congruences modulo $2^h$ for differences of valuation at least
$h$. Even valuation will always mean even prime-ideal order, which
at $P$ is the condition $2v(z)\in2\mathbb Z$. An element $1+c$
with $v(c)>2$ is a square by Hensel's lemma.

At $Q$, $-1$ is a nonsquare. In fact any square congruent to 1
modulo 2 is 1 modulo 4 since a square root must reduce to 1 in the
residue field. At $P$ we have $\alpha^2+5\equiv0\bmod8$, since
$$
 F(T)\equiv(T^2+5)(T^2-T+5)\pmod8
$$
and the second factor is a unit at $P$. Thus $-5$ is a square in
$K_P$. If $-1$ were a square there, so would be 5. But
$(1+\sqrt5)/2$ would give an integral root of $X^2-X-1$ over
$\mathbb F_2$ after reduction, an impossibility.

We will use the implication
$$
 \left.
 \begin{array}{l}
  z\in K^\times\text{ has even valuations at every finite prime},\\
  z\text{ is a square in }K_P
 \end{array}\right\}
 \quad\Longrightarrow\quad z\in K^{\times2}.                 \tag{2}
$$
Indeed, by class number one its class is represented by a unit.
The [unit theorem][units] gives dimension two for units modulo squares,
since $K$ has signature $(0,2)$. The classes $-1,\alpha$ are already
independent at $P$. Modulo 2 there, the local order is
$\mathbb F_2[T]/(T+1)^2$. The image of $\alpha$ is $T$,
which is not a square, and neither is the image of $-\alpha$.
Use also the preceding nonsquare test for $-1$ in $K_P$.

### Starting the descent

Put $X=t^{-2}$. Then $X$ and $X+1$ are nonzero squares and
$$
 N_{K/\mathbb Q}(X+\beta)=G(X)=X^4 F(t)F(-t)
$$
is a nonzero square. At an odd prime where $X$ has negative valuation
this gives no difficulty since $X$ has even valuation and $\beta$ is
a unit. At all other odd primes, at most one prime of $K$ above a given
rational prime can divide $X+\beta$, and it has residue degree one.
Indeed reduction prescribes the value $-X$ of the local generator
$\beta$ of the maximal order. The square norm therefore forces every
odd valuation to be even. At $P,Q$, $1+\beta/X\equiv1\bmod16$, so
$X+\beta$ is locally a square. By (2) it is a global square.

### One step, including the independent local signs

We have found $X\in K^\times$ with all three of $X,X+1,X+\beta$
nonzero squares in $K$, and at **both** $P,Q$ we have
$$
      z=1/X=4^j u,\qquad j\ge2,\qquad u\equiv1\bmod8 .        \tag{3}
$$
Initially $j=v_2(t)$ and $u$ is a rational 2-adic unit square.
At later steps only the two local congruences are needed.

Choose $r_0,r_1,r_2$ with squares $X,X+1,X+\beta$ respectively.
In the completion at $P$ choose their signs so that
$$
 R=r_1/r_0\equiv1\bmod4,\qquad S=r_2/r_0\equiv1\bmod4.
$$
This is possible since $R^2=1+z$, $S^2=1+\beta z$ and both are
$1\bmod16$. At $Q$ the two signs are as yet unknown. Form
$$
 H=(r_0+r_1)(r_0+r_2),\qquad
 H+1=(r_1+r_0)(r_1+r_2),\qquad
 H+\beta=(r_2+r_0)(r_2+r_1).
$$
All three expressions are nonzero and their product is a square.
Each has even valuation at every odd prime. Indeed a negative
valuation would be common to all three and a positive valuation
could occur in at most one by (1).

At either place denote by $R_+,S_+$ the square roots congruent to
1 modulo 4 and put $H_+=X(1+R_+)(1+S_+)$. The normalized values are
$$
 \begin{aligned}
 4^{j-1}H_+     &\equiv1+4^{j-1}(1+\beta)\pmod8,\\
 4^{j-1}(H_++1) &\equiv1+4^{j-1}\beta\pmod8.                 \tag{4}
 \end{aligned}
$$
In fact for $v(c)\ge4$ and the positive choice in this local sense,
$(1+\sqrt{1+c})/2\equiv1+c/4\bmod8$. This follows by rationalizing
the difference of the root and 1, using $v(\sqrt{1+c}-1)\ge3$.
Apply the formula to $c=z,\beta z$ and use (3).

If $R=(-1)^a R_+$ and $S=(-1)^b S_+$, in local square classes we have
$$
 [H]=[(-1)^a H_+],\qquad [H+1]=[(-1)^{a+b}(H_++1)].             \tag{5}
$$
To check the first equality, changing $R$ multiplies the class by
$[1-R^2]=[-z]=[-1]$, and changing $S$ multiplies it by
$[1-S^2]=[-\beta z]=[1]$. For the second, write
$H+1=X(1+R)(R+S)$. Changing $R$ multiplies the class of
$R+S$ by $[S^2-R^2]=[1]$, while changing $S$ multiplies it by
$[R^2-S^2]=[-1]$, since $R^2-S^2=(1-\beta)z$
and $\beta-1$ is a square by (1).

Equations (4) and (5) imply that $H,H+1$ have even valuation at
both places, for every sign choice.

**If $j>2$**, the right sides of (4) are 1 modulo 8, hence
$H,H+1$ are squares at $P$ by the choice of signs there. By (2)
they are global squares. The square product gives the same for
$H+\beta$. At $Q$ the nonsquareness of $-1$ and (5) now force
$a=b=0$. Thus $H=H_+$ at both places. By (4), $H$ satisfies (3)
with $j$ decreased by one. Repeat until $j=2$.

**At $j=2$** the first right side of (4) at $P$ is a square,
because $\beta\equiv1\bmod P$, so $v(4(1+\beta))>2$. Again
$H$ must be a global square by (2). But at $Q$ the same displayed
unit is neither a square nor the negative of a square. Indeed
$\bar\alpha$ has order three in $\mathbb F_4^\times$, hence
$1+\bar\beta=1+\bar\alpha$ has trace one to $\mathbb F_2$.
A square root of $1+4(1+\beta)\bmod8$ would have the form $1+2w$.
It would require $\bar w^2+\bar w=1+\bar\beta$, whose left side has
trace zero. The negative is $-1\bmod4$, also impossible for a square.
This contradicts (5) whatever the signs at $Q$.

The two placements exhaust the square relation. The proof for edges
also shows that for nonzero rational $t$ with $v_2(t)\ge2$, the two
numbers $1+t^2$ and $F(t)F(-t)$ cannot both be squares.

[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-geometry.md#4-two-small-ratios-with-no-solutions
[minkowski]: https://math.berkeley.edu/~apaulin/NumberTheoryNotes.pdf#page=25
[units]: https://kconrad.math.uconn.edu/blurbs/gradnumthy/unittheorem.pdf
