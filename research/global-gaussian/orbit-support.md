# A lower bound on marked support, independent of prime count

**AI-generated working proof, 2026-12-27.** The argument is
unrefereed. This strengthens the [balanced exceptions result](midpoint.md)
by allowing any number of primes in one marked orbit. The single-kind
argument is elementary apart from a standard two-isogeny descent,
given explicitly below. In particular it uses no computed rank as
a hypothesis.

Assume that every prime of the primitive center root is balanced,
in the sense of [the four-prime theorem](midpoint.md). Fix signs of
the eight physical roots so that in center-one units they are all
$1\bmod 4$. Group the primes by their **marked midpoint orbits**,
as in [the signed boundary description](interior.md#1-statement).
Thus a group fixes the omitted slot, the three ordinary Gaussian
signs up to simultaneous reversal, and the relative leading signs of
the roots at the unit-magnitude multipliers. There are four choices
of these relative signs at a corner and two at an edge.

**Theorem.** A primitive proper grid has at least five such orbits,
regardless of rank, exponents and number of prime divisors. When all
exceptions have the same kind, a coarser label already takes at
least five values.

## 1. Grouping primes

For the common notation of [the linear comparison](midpoint.md#a-linear-factor-with-an-integer-quotient)
use a product $B_i$ of all prime powers with the given label and the
corresponding product $\alpha_i$ of Gaussian prime powers. Choose
the Gaussian primes consistently with the oriented rows. Every
comparison of ordinary slots $j,l$ with equal absolute multipliers
has the **same** fourth root $\mathrm i^t$ in the comparison at
each of these primes.

Here are details. In center-one units put
$z_j=(x_j+y_j+\mathrm i(x_j-y_j))/2$. By the unit calculation in
[the half-angle proof](two-edges.md#1-the-lift-and-a-congruence),
$z_j$ is a product of the Gaussian ratios with their physical exponents.
For a row sign $r_j$, using physical signs before column switches,
the leading term of $z_j^{-r_j}$ is
$$
     (1-\mathrm i r_j)b_j\sqrt{L_j}/T
$$
in the [local expansion](one-full.md#3-integral-functions-from-specified-signed-roots).
The unit-magnitude multipliers have $\sqrt{L_j}=1$ or $\mathrm i$.
Taking the ratio of two such terms cancels $T$ and the common sign.
The ratio of the two $1-\mathrm i r_j$ factors is a fourth root of
unity, so the resulting fourth root is specified exactly by the
marking. The other terms change this by a relative multiple of
$T^2$. Switching columns in the phase comparison can invert the
ratio and does this uniformly on the whole group.

It follows that $B_i^2$ divides the **one** corresponding integer
linear factor $L_t$ from the comparison, with no loss from multiplying
the distinct prime powers. The corner second-difference bound also
multiplies since its integral expression is the same at all the
primes in the group. In particular the entire
[mixed-kind proof](midpoint.md#3-mixed-exceptions) applies to these
groups. The argument at seven only needs coprime odd norms whose
prime factors split over the Gaussian integers. We address the
remaining single-kind case separately, since factoring a coordinate
of a square into two factors need not put a composite block into
just one factor.

## 2. A comparison seen at every prime

For all corner exceptions use the common ordinary pair $a+b,a-b$.
For all edge exceptions use $a,b$. Let $\sigma$ be the product
of their two physical Gaussian signs. Both signs of $\sigma$
occur by distinctness of the columns up to sign. Write $H,J$ for
the products of the center prime powers in the two groups according
to $\sigma$. Within each group retain just the fourth-root label
$t$ for this comparison. Assume for contradiction that there are at
most four distinct pairs $(\sigma,t)$.

In the $H$ group the comparison uses a fixed $\gamma=w^2=x+\mathrm i y$
with $N(w)=J$, and conversely in the other group with $H,J$
interchanged. The signs in $w$ only depend on the comparison.
For a block $B$ of one label in $H$,
$$
            k B^2=|L_t|<\sqrt2\, J,\qquad k\in\mathbf Z_{>0}.
$$
Each group needs at least two labels even without the assumption
on the total. If $H$ has just one, $H^2<\sqrt2 J$. On the other
hand each of the at most four labels of $J$ puts the square of its
block into one of $x',y',x'+y',x'-y'$, with $x'^2+y'^2=H^2$.
All are nonzero and the blocks are coprime. Thus
$$
      J^2\le |x'y'(x'^2-y'^2)|\le H^4/4,
$$
where the last bound uses
$(2x'y')^2+(x'^2-y'^2)^2=H^4$. This contradicts $H^2<\sqrt2 J$.
There are therefore exactly two labels in each group under our
assumption on the total.

Multiplying the four strict inequalities shows $\prod k<4$.
The odd real part of $w$ and its even imaginary part imply
$x\equiv1$ and $y\equiv0\pmod4$. Thus $t=0$ would require
$4\mid k$. Every remaining $L_t$ is one of $x,x-y,x+y$.
If any $k=3$, its group and the other group would each have to use
both factors $x-y,x+y$ to avoid the stronger product bound
$\prod k<(\sqrt2)^3<3$ when a factor $x$ occurs.
But when both groups use $x-y,x+y$,
$H^2\le |x^2-y^2|<J^2$ and conversely. Since the remaining
quotients are odd, they are all one. Moreover all three candidate
factors are $1\bmod4$, so each selected factor is a **positive**
odd square.

A group cannot use $x-y,x+y$. If these are $L^2,M^2$, then
$L^4+M^4=2J^2$. Put $X=2L^2/M^2$, $Y=4LJ/M^3$.
Then $Y^2=X(X^2+4)$, and
$$
 (u,v)=\left(X+4/X, Y(1-4/X^2)\right)
 \quad\text{satisfies}\quad v^2=u^3-16u .
$$
Here $X\ne2$ by $y\ne0$, so $v\ne0$. The three lengths given
by the absolute values of $(u^2-16)/v,8u/v,(u^2+16)/v$ make a
rational right triangle of area four. Clearing denominators
contradicts [Fermat's right triangle theorem](midpoint.md#3-mixed-exceptions).

Both groups must therefore use $x$ and one of $x\pm y$. Write
$H=PQ$, $J=RS$ with $P^2,R^2$ the two real coordinates.
The norm identities give
$$
 P^4+(Q^2-P^2)^2=R^2 S^2,\qquad
 R^4+(S^2-R^2)^2=P^2 Q^2. \tag{1}
$$
In particular $X=(Q/P)^2$, $Y=(S/R)^2$ satisfy
$$
 (1+(X-1)^2)(1+(Y-1)^2)=XY . \tag{2}
$$

## 3. Rational points of the last comparison

The only rational points of (2) are the four pairs in
$\{1,2\}^2$. This contradicts coprimality and the fact that
$P,Q,R,S$ are all greater than one.

To prove the assertion put $u=X-1,v=Y-1,s=u+v,t=uv$.
Then $s^2-s+t^2-3t=0$. If $s=0$, then $t\le0$ and $u=v=0$.
Otherwise put $l=t/s$. One has
$$
 s=\frac{1+3l}{1+l^2},\qquad
 (u-v)^2(1+l^2)^2=(1+3l)(1-2l)(2l^2+l+1).
$$
Hence $T=(1-2l)/(1+3l)$ gives a point
$$
 x=8T,\qquad y=8(u-v)(1+l^2)(3T+2)^2/5,\qquad
 E:\quad y^2=x(x^2+9x+64).
$$
We now show that $E(\mathbf Q)$ consists of infinity, $(0,0)$ and
$(8,\pm40)$. Thus $T=0,1$ giving $l=1/2,0$ and precisely the
other three pairs claimed.

For the descent use the two-isogenous curve
$$
 E':\quad y^2=x(x^2-18x-175).
$$
Recall the [two-isogeny formulas][descent] for $E_{a,b}:y^2=x(x^2+ax+b)$.
The descent map to square classes sends infinity to $1$, $(0,0)$
to $b$ and other points to $x$. This is a homomorphism, since the
three abscissae of intersections with a line have square product
from the constant term of the cubic. Through $(0,0)$ the two other
abscissae have product $b$, and vertical lines are immediate.
The map to parameters $(-2a,a^2-4b)$ is
$$
   (x,y)\longmapsto(x+a+b/x,\ y(1-b/x^2)),
$$
with infinity and $(0,0)$ mapping to infinity. Its image is precisely
the kernel of the descent map on the target. For a nonzero square
abscissa $X$ on the target, solve $x^2+(a-X)x+b=0$, whose
discriminant is $Y^2/X$. Take $y=\pm x\sqrt X$ to match $Y$.
At $X=0$ use the same quadratic when $a^2-4b$ is square.
Conversely all images have the asserted class. Iterating this map
and then dividing coordinates by $4,8$ gives duplication by the
tangent formula. The reverse map after this scaling is the dual
isogeny. It is unchanged on adding $(0,0)$ to its source, since
that replaces $(x,y)$ by $(b/x,-by/x^2)$ in the displayed formula.

Each abscissa class has a squarefree integer representative
$d\mid b$, since at a prime outside $b$ the valuation of $x$ must
be even by the equation. For $E$ the quadratic factor is positive,
so only $1,2$ occur. Both are attained, and $(8,40)$ has order four
by duplication. On $E'$ the class $-7$ occurs at $(0,0)$.
Modulo multiplication by it the only further candidates are
$-1,5,-5$. Writing $x=d U^2/V^2$ with coprime integers $U,V$
forces
$$
    N^2=dU^4-18U^2V^2-(175/d)V^4,\qquad N\in\mathbf Z .
$$
For $d=-1$, opposite parities give $7$ or $15$ modulo 16 and
both odd give $12$ modulo 16. For $d=\pm5$, reducing modulo five
forces $5\mid UV$ since $-18\equiv2$ is a nonsquare. The right
side then has valuation one at five. This proves that the two
descent images are $\{1,2\}$ and $\{1,-7\}$.

Consequently any rational point of $E$, after subtracting zero or
$(8,40)$, comes from $E'$ under the dual map. The preimage can be
adjusted by $(0,0)$ to have trivial class, so itself comes from $E$.
Thus $E(\mathbf Q)=\langle(8,40)\rangle+2E(\mathbf Q)$.
By the [Mordell–Weil theorem][mw] this implies rank zero. Finally $E$ has good reduction at 3 and 11,
where counting infinity and the solutions of the displayed cubic
gives respectively 4 and 8 points. [Injectivity on prime-to-residue-characteristic torsion][mw]
bounds the whole torsion group by four. This completes the proof.


[descent]: https://math.bu.edu/people/drhast/Notes/Math844-elliptic-curves-notes.pdf#page=112
[mw]: https://www.math.canterbury.ac.nz/~j.booher/expos/mordellweil.pdf#page=1
