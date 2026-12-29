# An effective bound from one fixed vertex and an axial square

**2026-12-29. Proposed AI-generated proof, unrefereed.** The
bound is polynomial with an effectively computable absolute exponent.
It requires an axial square and measures the distribution of its
local signs. No assertion of emptiness is made.

## 1. Statement

Use the [signed phases](vertex-norms.md#1-statement) of a proper
primitive grid. Put $R_j=\Re W_j$ for $W_j=Z_j^2$. At
$p^k\parallel e$ write $m_p=(v_{\pi_p}(Z_j))_j$, with either
choice of Gaussian prime above $p$. Each entry has magnitude at
most $k$, and at least three have magnitude $k$. For a sign
vector $t$ write $Z^t=\prod Z_j^{t_j}$.

Fix a sign vector $s$ with $U=Z^s$ not a root of unity and
least positive denominator $N$. Choose **one** of the three
orthogonal directions, represented by $n$. Put
$$
 j=\begin{cases}b&n_c=n_d,\\a&n_c=-n_d,\end{cases}
 \quad \delta=n_j n_c,\qquad
 f=R_j+\delta(R_c-R_d)/2 .
$$
Suppose $f=h^2$ for a nonzero rational $h$. For each $p\mid e$ put
$$
     k_p=|m_p\cdot n|,\qquad r_p=|m_p\cdot s|=v_p(N).
$$
When $k_p>r_p$, choose the Gaussian prime at which $Z^n$ has
a pole. At this prime $h/Z_j^{n_j}$ reduces to a sign $\eta_p$
by (2) and the index observation in §2. Put
$$
            P_\pm=\prod_{k_p>r_p,\ \eta_p=\pm1}p^{k_p-r_p}.
$$

**Theorem.** For an effectively computable absolute constant $c_0$,
$$
               e\le \big(2N\min(P_+,P_-)\big)^{c_0}.              \tag{1}
$$
In particular **the denominator of one vertex bounds the
whole center polynomially** if the local signs agree. This
agreement is automatic when at most one prime has $k_p>r_p$.
The theorem permits all Gaussian ranks and arbitrary intermediate
indices. For full rows the primes with $k_p>r_p$ are exactly those
in direction $n$. In general the weight on disagreement is the
difference of the two pole orders, and no whole-prime-power
replacement of the denominator $N$ is needed.

**Application to the four Hadamard directions.** Suppose all
center primes are full with four distinct directions of the same
parity and exactly one prime per direction, to any positive exponent.
If either axis has square product of its two outer root gcds,
**fixing any one block bounds the entire center effectively**.
In fact take $s$ to be the direction of a smallest block $M$.
Then $N=M^4$ by orthogonality and (1) gives $e\le(2M^4)^{c_0}$.
The other three directions are orthogonal. Among the four, two
have $n_c=n_d$ and two have $n_c=-n_d$, so either choice of $j$
is still available. Use $j=a$ for a square product on the
progressions with midpoints $1\pm a$, and $j=b$ for $1\pm b$.
The two possible $f$ for that $j$ are nonzero squares by
[the axial factorization](../full-parity-split/axial.md#1-a-two-class-lemma),
interchanging the axes if needed. The same application holds for
composite blocks whenever the selected direction satisfies the
common sign hypothesis. The same proof works with any fixed block
in place of the smallest.

This gives an effective version, under the stated extra assumptions,
of [one-block finiteness](../four-prime-endpoints/count.md#1-candidates-and-result).
The [earlier bound from unequal poles](../four-prime-endpoints/effective.md#scope)
does not apply to the four Hadamard directions. Here the extra
square root distinguishes two branches with the same pole orders.
The proof gives a finite algorithm with no practical search
limit claimed. It requires no effective version of Faltings's theorem.

## 2. A double cover that separates two signs

Write
$$
 X=Z^n,\qquad
 B=\frac{X}{Z_j^{2n_j} Z_c^{2n_c}},\qquad
 C=\frac{X}{Z_j^{2n_j} Z_d^{2n_d}},\qquad
 T=\frac{h}{Z_j^{n_j}} .
$$
The products $B,C$ belong to two other directions of the same
parity as $n$. Either may be the fixed product $U$ up to inversion.
The elementary identity
$$
                T^2=1+\frac{\delta}{2X}(B-C)                    \tag{2}
$$
is the key to both the local condition and the height bound.
Indeed $R_j=Z_j^{2n_j}-\mathrm i n_j D_j$ and
$R_k=Z_k^{-2n_k}+\mathrm i n_kD_k$ for $k=c,d$.
The imaginary contributions in $f$ cancel by the choice of $j$.

For clarity, in a fixed parity of four directions the four absolute
indices at a center prime are one large value and three equal
smaller values, allowing equality throughout. Indeed for
$p^a\parallel e$ write the exceptional magnitude as $a-b$ with
$0\le b\le a$, using $b=0$ at a full row. The lists in the two
parities are $(4a-b,b,b,b)$ and $(2a+b,2a-b,2a-b,2a-b)$,
by changing the signs of one or two slots. In particular at
$k_p>r_p$ all three other values are $r_p$. Thus (2) gives
$T^2\equiv1$ to order at least $k_p-r_p$ there.

Use the curve with $U$ fixed and its genus-one quotient $E$
from [the geometric argument](fixed-vertex.md#1-a-genus-one-quotient).
All functions here are taken over $k_0=\mathbf Q(\mathrm i)$.
The sign normalization in that proof just multiplies the other
products by units and changes their sign vectors entrywise by $s$.
Thus the three nonfixed products are, up to inversion and constant
multiples, the three degree-two projections $R,V,W$ of that proof.
In particular $X$ has two simple poles on $E$ and the other
projections have no zeros or poles there. Take $Y$ to be any one
of the other two nonfixed projections, using a vertex product
itself. Then $k_0(E)=k_0(X,Y)$ has degree two over $k_0(X)$.

The right side of (2) is **not a square** even on the full
geometric signed curve. At a boundary point of oriented type $n$,
each $Z_k^{n_k}$ has a simple pole. Equation (2) before extraction
of the square root gives $f/Z_j^{2n_j}=1$ at that point. At
the opposite orientation use the same formula with $-n$, which
leaves $f$ unchanged. Hence $f$ has a pole of order two at both
orientations. The inertia generator
$g:Z_k\mapsto\mathrm i^{n_k} Z_k$ from
[the boundary calculation](fixed-vertex.md#2-boundary-points-and-inertia)
negates every $R_k$. If a square root of $f$ were in the function
field, it would be an eigenfunction for $g$ with eigenvalue
$\mathrm i$ or $-\mathrm i$. Its ratio to $Z_j^{n_j}$ at a point
of type $n$ is a unit with nonzero residue, forcing eigenvalue
$\mathrm i$. Its ratio to $Z_j^{-n_j}$ at the opposite type
forces $-\mathrm i$. This contradiction proves the assertion.
Consequently
$$
                          1,Y,T,YT                              \tag{3}
$$
are a basis of a degree-four field over $k_0(X)$.

## 3. Uniform coefficient bounds

The following construction uses only fixed-size polynomial
arithmetic and linear algebra. Call a polynomial controlled if
its degree is absolutely bounded and its coefficients are Gaussian
rationals of numerator and denominator at most $(2N)^{O(1)}$ in
absolute value. All constants are effective. The same convention
for a rational function applies to a numerator and a nonzero
denominator. Fixed-size sums, products and divisions by nonzero
quantities preserve this property, as does solving a bounded
linear system with free variables by minors. Clearing denominators
in a bounded list also preserves it. This convention is used
after specializing $U$, so a degree drop merely changes the
pivot or the leading coefficient actually used.

The numerator coordinates of $U$
are at most $N$ in absolute value. For each of $B,C,Y$ that is
nonconstant, its bidegree $(2,2)$ relation with $X$ is controlled
by [the explicit eliminations](fixed-vertex.md#3-distinguishing-the-three-pole-classes),
including the possible coordinate rescalings and inversions.
Use integral Gaussian coefficients after clearing denominators.
Write $d_B,d_C,d_Y$ for the respective nonzero leading polynomials
in $X$ (coefficients of the square of the other variable).
Use $d_B=N$ or $d_C=N$ for a constant product. Each $d$ has
degree at most two.

We can reduce expressions in $B,C,Y$ to the basis $1,Y$ with
controlled rational functions of $X$ as coefficients. Indeed
the third projection is given by the linear equations (1) of
the geometric proof, and one inverts elements of the quadratic
field using their conjugates. At any exception where a nonzero
denominator polynomial in $X$ used below vanishes at the point,
$X$ already has controlled height by the polynomial root bound.
Section 5 explains why this suffices.

Put
$$
                       d(X)=2X d_B d_C d_Y .
$$
Its degree is at most seven. At any Gaussian prime where $X$
is integral, $d_B B,d_C C,d_Y Y$ are integral by their quadratic
relations. By (2), $(2X d_B d_C)T$ is integral there too, as
is seen by squaring. Thus $d$ times each element of (3) is
integral at these places.

## 4. A function regular at the chosen sign

Seek a function
$$
 F=d(X)\big(A_0(X)+A_1(X)Y+T(A_2(X)+A_3(X)Y)\big)
$$
with Gaussian integer polynomials $A_i$ of degree at most eight.
Put $w=\delta(B-C)/(2X)$ and replace $T$ in the expression by
$$
                        S=\sum_{k=0}^{15}\binom{1/2}{k} w^k .
$$
Reduce the resulting expression to $J_0(X)+J_1(X)Y$ as in §3.
Require both $J_i$ to be regular at $X=\infty$.

These conditions cost at most 30 homogeneous linear equations.
Indeed $w$ vanishes at both points over infinity, so the expression
before reduction has poles of order at most 15 at each. The two
values of $Y$ there are finite and distinct. The bidegree $(2,2)$
image has arithmetic and geometric genus one, so it is smooth,
and its two projections together separate the two points. Thus
the matrix with rows $(1,Y)$ on the two branches is invertible
over the local power series ring in $1/X$. Both rational
coefficients have poles of order at most 15, and we kill just
their positive powers of $X$. All these equations are controlled
by §3, using polynomial division for the polynomial parts.

There are 36 unknowns. By (3) distinct vectors give distinct
functions. Choose a controlled integral vector giving a nonconstant
$F$, for example by taking any two independent small solutions
from minors and discarding a constant if present. Both resulting
$J_i$ are controlled rational functions with numerator degree
at most denominator degree.

## 5. Evaluating at the grid

Choose the global sign of $h$ so that $P_-\le P_+$. Write
$H_0=2NP_-$. Use Gaussian valuations $v$ normalized by $v(p)=1$
over the odd split primes. The archimedean value of $F$ at the
grid has size $(2N)^{O(1)}$, using the unit-circle coordinates
and $|h|\le\sqrt2$. We bound its denominator as well. At places
with $X$ integral this is §3.

At a pole $v(X)=-k<0$ over $p$, first note the direct estimate
$v(F)\ge-15k$. In fact $v(d_Y Y)\ge-2k$ by the quadratic
relation $d_Y Y^2+bY+c=0$, since the monic equation for $d_Y Y$
has coefficients $b,d_Yc$ of degrees at most two and four.
The same applies to $B,C$. By squaring and using (2) we obtain
$v(2X d_B d_C T)\ge-5k$. Combining these bounds with the degrees
of the $A_i$ gives the estimate. This handles $k\le r_p$ and
also $k>r_p$ with $\eta_p=-1$, since then $k\le v_p(NP_-)$.

It remains to consider $k=k_p>r_p$ with $\eta_p=1$. Here
$v(w)\ge k-r_p$, $v(Y)\ge-r_p$ and $T\equiv1$.
The binomial coefficients of the square root are integral at odd
primes, so $v(T-S)\ge16(k-r_p)$ by factoring $T^2-S^2$.
Therefore
$$
             v(F-J_0-J_1Y)\ge16(k-r_p)-15k-r_p=k-17r_p .
$$
Clear denominators in each $J_i$ to write it as $P_i(X)/Q_i(X)$
with controlled Gaussian integer coefficients and let $q_i$
be the leading coefficient of $Q_i$. A zero $J_i$ can use
$Q_i=1$. If $k>v(q_i)$ for both indices, the leading term
dominates in each denominator and $v(J_i)\ge-v(q_i)$.
Otherwise use $v(F)\ge-15k$ directly. Thus in either case the
negative part of $v(F)$ is at most $17r_p+15v(q_0q_1)$.
Consequently the Gaussian denominator and numerator of
$F(\text{grid})$ have size $H_0^{O(1)}$.

Finally take the field norm of $F-F(\text{grid})$ down to
$k_0(X)$ using the basis (3). It is nonzero since $F$ is
nonconstant. Its numerator and denominator are controlled by
the same fixed arithmetic with $H_0$ in place of $2N$.
At the grid its numerator vanishes,
unless a denominator in the multiplication matrix vanishes
there, which already gives a controlled equation for $X$.
Indeed evaluation gives a nonzero left null vector of that
matrix, with first component one. Any nonzero controlled
polynomial having the Gaussian rational $X$ as a root bounds
its reduced denominator by its leading coefficient and its
numerator by the same size since $|X|=1$.

The irreducible bidegree relations now bound the heights of
both other vertex products by $H_0^{O(1)}$ in the same way.
Their coefficients cannot vanish simultaneously at a value of
$X$, since that would give a vertical component. By
the index lists of §2 some vertex has pole order at least
$2v_p(e)$ over every prime of $e$. The four denominator bounds
give (1).

Every operation above can also be performed for a given $H_0$
without assigning a numerical value to the absolute exponent.
Enumerate the possible $U$ of denominator dividing $H_0$ and
the signs. For each choice, §4 gives the function and §5 gives
a denominator bound and a disk containing its values. Enumerate
the resulting finite list of Gaussian rationals, take the norms
and include the exceptional polynomials of §3. Recover the other
products from their bidegree equations, then the four phases up
to finitely many fourth roots by orthogonality. Finally check
the grid equations and clear denominators primitively.

## 6. Why adjoining a nonsquare axial twist does not give the same sign

Assume now that all center primes are full and fix the rational
vertex $U$ coming from the grid. For the chosen axis $j$, let
$L_j$ denote the product of the outer root gcds at the two
midpoints $1\pm D_j$. By
[the axial factorization](../four-prime-endpoints/quartic.md#3-the-sign-calculation)
the signed square class of $f$ is represented by $d=\pm L_j$.
If $L_j$ is nonsquare, replacing $f$ by $f/d$ makes the root
rational at the grid. However, **at each of the signed boundary
points in direction $n$ the two normalized roots are then
conjugate over the residue field of that point**, even after
adjoining $\mathrm i$. Thus one prime in this direction does not
by itself give a missing sign on the twisted cover.

Indeed take $q$ of odd order in $L_j$. It lies outside $2e$
and is different from three. The [common divisor theorem](../hadamard/common-parts.md)
gives $U^4=-1$ modulo every prime over $q$. The same holds for
the all-positive normalization $U'$ of the geometric argument.
The parameter at a signed boundary point is obtained by setting
one of [the three degree-two functions or their inverses](fixed-vertex.md#2-boundary-points-and-inertia)
equal to $(U')^2$. The quadratic discriminants, writing $z=(U')^2$
or its reciprocal, are $1+4z^2$ and $z^2\pm6z+1$.
These are units at $q$ since $z^2=-1$ there. The leading
coefficients are units as well, and the roots avoid $0,1,-1$
modulo $q$, since the numerator and denominator of each displayed
function have disjoint zeros in odd characteristic. Thus the
boundary field obtained by further extracting square roots of
$t,1+t,1-t$ is unramified at $q$ over $\mathbf Q(\mathrm i)$.
It cannot contain $\sqrt d$.

At the orientation $n$ the square of the normalized root on
the twisted cover has value $1/d$ by (2). For $-n$ use
$Z_j^{-n_j}$ to normalize it instead. The two values are
therefore conjugate in either orientation. This argument concerns
the particular sign separation in §4 and makes no claim about
other ways of obtaining an effective bound.
