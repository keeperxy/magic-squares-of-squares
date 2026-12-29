# Interpolation with the factor $1+t^4$

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
This is the remaining moving-factor case of the
[uniform equality proof](equality-uniform.md). Use its §§1–2,
including the notation
$$
      x=t^s,\qquad y=t^b,\qquad 0<s\le b,\qquad n=s+b,\qquad
                   D=1+t^4 .
$$
Here $t$ is a rational Gaussian circle point with denominator $L$.
There are four varying primes, one per base mark. The fixed
$r=16$ functions $\Phi$ in §2 of that proof use a choice of
$\sqrt D$. Their expansions at $x=y=0$ have an invertible matrix
of constant terms over the $r$ branches. Their cost at the pole
of $t$ is at most $Cn$ in units of $-v(t)$.

**Claim.** For sufficiently large $L$, one cannot have both $s$
and $b/s$ sufficiently large. On any fixed bounded interval of
$b/s$ one cannot have $n$ sufficiently large either. All thresholds
are effective.

The key is to vary $t$ on the fixed smooth projective curve
$$
                   \mathcal T:\quad w^2=1+t^4 .
$$
At its two points over zero the allowed lists of branches of
$\Phi$ are **complementary**. Indeed, for each of the four base
marks record the extra Gaussian sign selected by its unique prime.
The sign is read from $S$ or $S/Q$ divided by $w$, using the
leading value of $w$ at that prime. Each of the $r$ branches
reduces to one base mark and fits exactly one of the two choices
$w(0)=\pm1$ for the recorded sign. This works over every extension
of the oriented Gaussian place. In using this observation we may
fix any choice of the four recorded signs.

## 1. Two spaces of coefficients

Let $J$ be a large fixed integer, $B=J^2$, and put
$$
       q=Bn,\quad d_0=\lfloor q/(4J)\rfloor,\quad
       e_0=\lfloor d_0/8\rfloor,\quad T=q-e_0 .
$$
We will contract an $N$-vector of functions on $\mathcal T$
with a column of actual values. The coordinates have integer
weights $0\le h_i\le q$. A coefficient of weight $h_i$ has
pole bound $(T-h_i)$ times the infinity fiber, with no other
poles. For negative bound it is zero.

### Comparable exponents

For $b/s$ in a fixed bounded interval use as column entries
$$
                 x^l y^j \Phi_i,\qquad h=ls+jb\le q,\quad l,j\ge0 .
$$
Here and below the index on $\Phi_i$ runs over all $r$ entries.
Now $N$ is bounded independently of $n$. At each point of
$\mathcal T$ over zero use the allowed expansions of this column
in two independent variables $x,y$. For each monomial $x^l y^j$
of weight $h<q$ and each allowed branch, require the contraction
of the coefficient vector with this constant Taylor column to
vanish to order $q-h$ at the point. In this case only $t$ will
be differentiated. Put $r_x=1$.

### A large ratio

Here $s$ and $b/s$ are both large. Take the fixed splitting cover
$\mathcal X$ of the $x$-line for the $r$ points at $y=0$ of
[the fixed functions](equality-uniform.md#2-a-fixed-set-of-algebraic-functions).
There is no $w$ in this splitting cover. It is split and unramified
over zero after a fixed extension of constants, by the simple
expansions at the origin. Write $a$ for its degree. Take an
integral basis over the rational function field in the following
sense. Choose $a$ functions $E_\nu$ integral over the polynomial
ring in $x$ with algebraic integer coefficients, with invertible
evaluation matrix at the $a$ points above zero. Include $1$.
Indeed the distinct points are separated by functions regular
away from the infinity fiber by Riemann–Roch. Interpolate a
basis of their value space including $1$, then clear constant
denominators in the monic equations. The evaluation determinant
implies independence over the rational function field by taking
the lowest order at zero in a proposed dependence.

Use column entries
$$
          x^l E_\nu(x)y^j\Phi_i,\qquad h=ls+jb\le q,\quad l,j\ge0.
                                                                  \tag{1}
$$
Now $N\le ra(1+q/b)(1+q/s)$. Choose an actual lift of $x$
to $\mathcal X$. Freeze the expansions of $\Phi$ in $y$ at
this actual $x$ for every one of the $r$ points. Their Taylor
coefficients through index $q/b\le2B$ are a fixed finite list
of algebraic formulas on $\mathcal X$ evaluated at that lift.
All are defined and their matrix of constant terms stays
invertible after excluding a fixed finite set of $x$, possible
by the lower bound on $L$. In (1) the displayed powers of $x$
and the $E_\nu$ are still independent functions on $\mathcal X$.

For each point of $\mathcal X$ over zero, the formulas for the
$r$ points at $y=0$ specialize in a definite order to the $r$
branches at the origin. Use this order to label the **frozen**
expansions as allowed or excluded at the two points over $t=0$.
This ordering may depend on the point over $x=0$. Expand (1)
using the frozen series in $y$ and the ordinary Taylor series
in $x$ of $x^l E_\nu$ at that point. At each point over $t=0$
impose order $q-h$ on the contraction with each column of
weight $h<q$ from these allowed expansions, for every point
over $x=0$. This time we will also differentiate in the independent
$x$ variable of (1), **keeping all frozen coefficients fixed**.
Set $r_x=\lfloor\gamma q/s\rfloor$, where $\gamma=c/J$ for a
small fixed $c>0$. We assume $b/s$ sufficiently large that
$r_x\ge1$ and $r_x\ge\gamma q/(2s)$.

### The two flags

In either construction include all the constant Taylor columns,
even from excluded branches, through weight $q$. They form a
basis of the constant dual space. In fact the column of monomial
$x^l y^j$ involves entries indexed by $l'\le l,j'\le j$.
In the comparable case the diagonal block is the invertible
matrix of leading values of $\Phi$. In the large-ratio case
the diagonal block is, up to row or column permutations, its
frozen counterpart tensored with the evaluation matrix of the
$E_\nu$. This proves the assertion even at equal weights.

At pole level $k$ of the dual interpolation problem above zero
use the span $A_{\pm,k}$ of the allowed columns with $h\le q-k$,
the sign indexing the two points. Their direct sum $U_k$ is
the coordinate space supported on weights at most $q-k$ by
triangularity and complementarity. At infinity the space
$F_{k'}$ is supported on weights $\ge k'$ at both points,
by the coefficient pole bounds. In particular
$$
                   U_k\cap F_{q+1-k}=0 .                       \tag{2}
$$

## 2. Rank of the mixed Taylor coefficients

Choose the actual point of $\mathcal T$ with the value of $w$
used in $\Phi$. Set $r_t=\lfloor\gamma q\rfloor$. On the
constrained space the scalar contraction has rank at least
$r_t r_x/2$ in the rectangle of Taylor indices
$$
                         i<r_t,\qquad j<r_x ,
$$
at the actual lift or lifts. The Taylor variables are $t$ in
the coefficient vector and, in the large-ratio case, $x$ in
$x^l E_\nu(x)$ alone. All other actual values are constants.
Take $L$ large enough to avoid the finitely many branch values.

Suppose the rank is smaller. There is a relation among the
Taylor coefficients with matrix rank at least $r_x/4$.
Indeed the space of relations has dimension greater than
$r_t r_x/2$, and $r_t\ge r_x$. If its largest rank is $m$,
put a matrix of that rank into the standard block form with
leading identity. Every other matrix in the space has zero
complementary bottom-right block by taking linear terms of
the $(m+1)$-minors in a pencil. The dimension is at most
$m(r_t+r_x)$, proving the assertion.

Take the [dual differential](../hadamard-intermediate/interpolation.md#3-the-dual-differential)
on $\mathcal T$ with common bound $T$ at infinity. Its principal
part at the actual point is given by the rows of this matrix
applied to the $r_x$ Taylor columns in $x$ of the actual
evaluation vector. This is the same residue pairing with an
independent specified vector for each negative power. Those
$r_x$ columns remain independent modulo every coordinate
space supported on weights $>q/2$. In (1) use $j=0,E_\nu=1$,
a nonzero actual entry of $\Phi$, and $0\le l<r_x$.
The resulting Taylor matrix of the powers is invertible. In
the comparable case one nonzero entry of weight zero suffices.
Thus the principal part has span of dimension at least $r_x/4$
after each such projection.

Project the differential off $F_{q-a_0 d_0+1}$ for
$a_0=0,\ldots,J$. For some $a_0<J$ the dimension of its constant
span falls by at most a quarter at the next projection. Indeed
$(3/4)^J N<r_x/4$ for large $J$. In the large-ratio case $N/r_x$
is $O(B/\gamma)$ with a constant depending only on the fixed
covers. In the comparable case it is $O(B^2)$ with a constant
depending on the chosen interval. We choose $J$ separately
in the two cases. Denote the current span by $W$ and put
$w_*=\dim W$. In this quotient the flags $F_{k'}$ vanish for
$k'>q-a_0 d_0$. On the next $d_0$ levels their intersections
with $W$ have dimension at most $w_*/4$.

Pair $k$ with $k'=q+1-k$ for $1\le k\le q$. When $k'$ is above
the cutoff use the trivial bound $w_*$ for the sum of intersection
dimensions averaged over each fiber. Otherwise $F_{k'}$ contains
the removed space before projection. Thus (2) and the direct
sum of the two $A_{\pm,k}$ still hold in the quotient. Writing
$f=\dim(W\cap F_{k'})$, the sum of the two fiber averages is
at most
$$
                       \tfrac12(w_*-f)+f .
$$
In particular on the $d_0$ indicated levels this is at most
$5w_*/8$. By the [Wronskian inequality](../hadamard-intermediate/interpolation.md#4-counting-orders-with-a-wronskian)
divided by $2w_*$ we obtain
$$
                    T\le q-3d_0/8+r_t+O(N).
$$
For small $c$ this contradicts $T=q-e_0$ when $n$ is large
in the comparable case. In the large-ratio case $N/q=O(B/s)$,
so it suffices to take $s$ large after fixing $J$. This proves
the rank assertion. The use of a rectangle here ensures that
the lower bound for the surviving dimension grows with $q/s$.

## 3. Arithmetic of the two parameters

Use $H=\log L$. In the comparable case the end conditions have
coefficients of logarithmic size and common denominator cost
$O(q)$ in a fixed number field. In the large-ratio case the
corresponding bound is $O(q+sH)$. Indeed the frozen entries
have height $O(1+sH)$ and belong to an extension of bounded
degree. All other coefficients come from the expansions of
the fixed $E_\nu$ and the fixed curve $\mathcal T$. Through
index $q$ their conjugate sizes and common denominators are
at most exponential in $q$, by simple series expansion at zero.
For the $E_\nu$, one can use rational expressions in the
generating simple series of the splitting cover, cancelling
any fixed initial powers of $x$ in denominators. For the
comparable case the bivariate indices in $\Phi$ are bounded
in terms of $B$ and the interval.

Restrict each component on $\mathcal T$ to monomials in $t$
times a fixed integral function-field basis, reducing its
degree allowance $T-h_i$ by the fixed pole cost of that basis.
This loses $O(N)$ dimensions by Riemann–Roch. The rank remains
$\gg r_t r_x$, which is $\gg Nq$ in either case with constants
depending on the fixed choices. The number of unknowns is
$O(Nq)$. Thus the [integral small-vector argument](../paired-wide/near-equal.md#4-arithmetic-on-a-fixed-cover)
gives coefficients integral in the field of the conditions,
of logarithmic sizes $O(q)$ or $O(q+sH)$ respectively, and
a nonzero contraction after divided derivatives in the indicated
rectangle. In detail the trace-basis conversion there costs
$O(1+sH)$ in the large-ratio case, using just the bounded list
of frozen entries. The extended kernel maps onto the chosen
complex kernel. The codimension to avoid is $\gg Nq$ by §2,
so the pigeonhole exponent stays bounded even for increasing
$N$. The entries of the actual evaluation need not occur in
the field of the conditions.

Use divided derivatives $[v^i]f(t(1+v))$ and
$[v^j]g(x(1+v))$, the latter only on the independent factors
of (1). These multiply ordinary Taylor coefficients at the
actual points by nonzero scalars. At the ends over zero they
act diagonally by integral binomial multipliers in the two
variables. Thus both preserve the end conditions, including
the ones formed using the frozen jets. Clear by fixed nonzero
polynomials $\Pi_t(t)^i$ and $\Pi_x(x)^j$ as in the
[divided derivative calculation](../paired-wide/near-equal.md#4-arithmetic-on-a-fixed-cover).
Here $i<r_t$, $j<r_x$, and in the comparable case the second
factor is absent. The logarithmic sizes at infinity in the
archimedean embeddings stay $O(q)$ or $O(q+sH)$ respectively.
The fixed basis functions are bounded by their monic equations
on the unit circle. Use $L$ large enough to avoid the finitely
many zeros of the clearing polynomials.

At every pole of $t$ the loss in units of $-v(t)$ is at most
$$
              T+Cn+C_1 i + C_2 s(j+1)+O(1) ,                 \tag{3}
$$
omitting the $C_2$ term in the comparable case. Indeed the
weight $ls+jb$ in the column construction is paid for by
the matching reduction of the coefficient's pole allowance,
and $Cn$ pays for $\Phi$. Here the $j$ in (3) is the derivative
index. The extra fixed degrees come only from the two fixed
bases and their cleared derivatives. In particular $C,C_1,C_2$
are independent of $J$. At places where $t$ is a unit we have
integrality by construction.

At an extension of a Gaussian place with $v(t)>0$, the actual
$w$ selects a point over zero. In the large-ratio case the lift
of $x$ selects a point of $\mathcal X$ over zero as well.
The actual value of $\Phi$ uses an allowed branch, by the sign
rule and the simple expansions at the origin. In the large-ratio
case one can first evaluate the $y$-series coefficients at the
actual $x$ using exactly this point of $\mathcal X$. They
are the frozen coefficients, since the functions labelling the
points at $y=0$ are all taken at the chosen lift. Thus in
either construction the term indexed by $x^l y^j$ of weight
$h<q$ has order at least
$$
                         ((q-h)+h)v(t)=qv(t).
$$
This bound holds also on the tail by integrality. As in the
[one-parameter argument](equality-uniform.md#arithmetic), at
a fixed finite set of bad places we allow $O_v(q+1)$ loss.
Indeed at sufficiently large $v(t)$ the bivariate expansions
of $\Phi$ and the one-variable expansions of the bases converge
with at most linear denominator loss in the index. The frozen
coefficient of index $j$ in $y$ then costs at most $O_v(j+1)$
by summing its $x$ expansion. The linear costs are absorbed
by replacing $v(t)$ by $v(t)-O_v(1)$ in the order estimate.
For smaller $v(t)$ use integrality of the cleared evaluation.

The product formula applied to this nonzero value yields
$$
       (e_0-Cn-C_1 i-C_2 s(j+1)-O(1))H
                       \le O(q+sH),                            \tag{4}
$$
where in the comparable case the $C_2$ term is absent and the
right hand side is $O(q)$. Choose $c$ sufficiently small in
terms of the fixed derivative costs and then $J$ sufficiently
large. Since $e_0\sim q/(32J)$ and $q=J^2 n$, the coefficient
on the left is $\gg q$ in the comparable case. In the large-ratio
case take $b/s$ sufficiently large also to absorb the fixed
$s$ cost on each side. All implied constants have been fixed
before this increase, and $s$ is sufficiently large for §2.
Thus (4) bounds $L$ effectively in both ranges. This proves
the claim.
