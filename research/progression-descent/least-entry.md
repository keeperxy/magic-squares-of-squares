# A polynomial bound from the least entry

**2026-12-29. Proposed AI-generated proof, unrefereed.**
The argument uses elementary norms and seven squares. It has no
support, exponent, rank or height hypotheses. It is independent of
the [six-entry estimate](corner-height.md), the Pell sieve and any
general finiteness statement.

## 1. Statement

In coefficient order $E+iA+jB$ take the least entry $x^2$ of
a proper grid. The four corner roots, in increasing order, are
$x,z_2,z_1,z_3$. The least and greatest corners are opposite.
Use only these four roots and the three midpoints $y_1,y_2,y_3=e$
of the progressions from the least corner. Thus all that is needed
is seven positive integers with
$$
 x<z_2<z_1<z_3,\qquad
 x^2+z_j^2=2y_j^2\ (1\le j\le3),\qquad
 z_1^2+z_2^2=x^2+z_3^2.                                      \tag{1}
$$
In a full grid $e$ is the center root. The second corner $z_2^2$
need not be the second entry in increasing order.

**Theorem.** Under (1),
$$
                 z_2^2<3x^6,\qquad z_3^2<x^7.                 \tag{2}
$$
In particular for a proper magic square with least entry $M$
and greatest entry $N$ we have $N<M^{7/2}$.
The [least-root scan](least-scan.md) uses (2) to stop each Pell
sequence and gives $M>10^{20}$.

There is a stronger version with certain primes removed completely
from the right sides. Divide the seven roots by their common gcd
and now use (1) for the primitive roots. For each $p^k\parallel x$
keep $p^k$ in a product $G$ precisely if all $y_j$ are units at
$p$ and
$$
            z_1/y_1=z_2/y_2=z_3/y_3\pmod p.                  \tag{3}
$$
These are the signs for the **positive** roots, with no individual
reversals. Put $T=x/G$. Then
$$
               \boxed{T\ge7,\qquad z_2^2<3T^6,\qquad z_3^2<T^7.} \tag{4}
$$
No primes are required in $G$. For the full primitive grid the
seven roots here are automatically primitive, since any common
prime divides all four corner roots and hence all other roots
by the midpoint equations. The only possible issue at 2 disappears
since (1) forces all seven roots to have the same parity.

## 2. A small positive conjugate

Use $v_j=z_j+\sqrt2 y_j=z_j+\sqrt{x^2+z_j^2}$ with
$v_j\bar v_j=-x^2$. The positive numbers $|\bar v_j|=x^2/v_j$
are strictly decreasing with $z_j$. Thus
$$
 0<F=\bar v_1^2+\bar v_2^2-\bar v_3^2<
                 2\bar v_2^2<\frac{x^4}{2z_2^2}.
$$
By the corner relation (1), the rational coordinate of $F$ is
$3x^2$. Its conjugate is positive since $F< x^2/2$. Consequently
$$
 0<F\bar F=9x^4-8(z_1 y_1+z_2 y_2-z_3 e)^2
                  <3x^6/z_2^2 .                             \tag{5}
$$
In particular this is a positive integer.

Suppose $p^k$ occurs in $G$. The prime is odd by primitivity, and
the common value in (3) is a square root of 2. At one of the two
places over $p$ all three $v_j$ vanish modulo the prime and their
conjugates are units. Thus all $v_j$ have order $2k$ there and
$\bar F$ has order at least $4k$. Since $F+\bar F=6x^2$,
$F$ has order at least $2k$. Hence $G^6$ divides $F\bar F$.
These calculations also follow by lifting the common square root
of 2 modulo successive powers of $p$ using its invertible derivative.
Equation (5) now gives $z_2^2<3T^6$.

## 3. Comparing the large corners

Put $r=z_1/z_3$ and $\beta=v_1/v_3$. From (1) we have
$1/\sqrt2<r<\beta<1$. Indeed $2z_1^2>x^2+z_3^2$
and $y_1/y_3>r$. The integer
$$
 D=(z_3-z_1)^2-2(e-y_1)^2
            =x^2\frac{(1-\beta)^2}{\beta}
$$
is positive. It is divisible by four by parity and by $G^2$
using the orders of $v_3-v_1$ at the same places as in §2.
Therefore
$$
 \frac{2\sqrt\beta}{T}\le1-\beta<1-r
        =\frac{z_2^2-x^2}{(1+r)z_3^2}.                       \tag{6}
$$
Since $2\cdot 2^{-1/4}/(1-2^{-1/2})>5$ and $T$ is odd,
this implies $T\ge7$.

Suppose $z_3^2\ge T^7$. Then
$1-r^2=(z_2^2-x^2)/z_3^2<3/T\le3/7$, so $r>3/4$.
Now $2\sqrt\beta(1+r)>2\sqrt{3/4}\cdot7/4>3$.
Equation (6) gives $z_3^2<T z_2^2/3<T^7$, a contradiction.
This proves (4). Scaling the primitive roots by a positive
integer preserves (2), proving the claim without primitivity.

## 4. Transfer to any corner

Take the same seven equations at a corner $x$ of arbitrary rank
in the ordering, requiring four distinct corner squares. Order
the neighbors $z_1>z_2$. If $x$ is not the least corner, then
**all seven squares are below $x^3$**. Indeed $x\ge3$ in this
case and for $x\ge e$ every square is below $2e^2\le2x^2$.
Otherwise $z_2<x<e<z_3<z_1$. With primitive roots, use
$r=z_3/z_1$, $\beta=v_3/v_1$, so again $1/\sqrt2<r<\beta<1$.
The same integer $D$ in §3 satisfies $D\ge4G^2$ with $G,T$
from §1. Reversing the ratio in (6) gives
$$
       z_1^2<\frac{T(x^2-z_2^2)}{2\sqrt\beta(1+r)}<x^3/2 .
$$
Scaling preserves the asserted $x^3$ bound.

## 5. Enumeration from the least corner

For each admissible $x$ put $q=3+2\sqrt2$. All positive Pell
elements $z+\sqrt2 y$ of norm $-x^2$ with $z,y>0$ and $z<x^{7/2}$ have
the form $q^n v$ with $x\le v<qx$, $n\ge0$ and $n=O(\log x)$.
There are at most $d_2(x^2)$ possible $v$, where $d_2$ is the
usual divisor function. Indeed a principal ideal of norm $x^2$
in $\mathbb Z[\sqrt2]$ has at most that many choices by ideal
factorization, and positive generators of the same norm differ
by powers of $q$. Hence for a prescribed $x$ there are only
$x^{o(1)}$ candidate triples. They can be checked directly by
(1) and the two remaining midpoint tests.

For all $x\le X$ together this gives an enumeration using
$X^{1+o(1)}$ bit operations. For clarity, one can produce the
seeds without factoring in the quadratic field. For each solution
of $x^2+z^2=2y^2$ with $x\le z+\sqrt2 y<qx$ we have
$|z|,|y|\ll X$. The two integers $(x+z)/2,(x-z)/2$ are
legs of a right triangle of hypotenuse $|y|$. Generate the
primitive legs $m^2-n^2,2mn$ for coprime $m>n>0$ of opposite
parity and $m^2+n^2\ll X$, both orders, all signs and all
positive multiples through that limit. Include a zero leg
separately. Recover $x,z$ by sum and difference, take $y>0$,
and filter by the stated range. The seed enumeration costs
$O(X\log X)$ visits by summing $O(X/m^2)$ over at most $m$
choices of $n$ per $m$. Sorting, unit multiplications and all
square checks have only polynomial logarithmic overhead. One
may use $|y|\le 4X$ from the range of $v$ and its conjugate.

This is a search by **least root**. The unrestricted problem
remains open because that root has no upper bound from this argument.
