# Effective finiteness for two intermediate rows and one full row

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
This uses the [fixed-jet interpolation lemma](../hadamard-intermediate/interpolation.md)
from the [three-intermediate argument](../hadamard-intermediate/uniform.md).
Here the curve, the eight marked points and the local orders come
directly from the projection eliminating the full group. Only the
two intermediate groups enter the interpolation.

**Theorem.** Under the [three-group hypotheses](README.md) there is
an absolute effective upper bound for
$$
          G=g_P+g_Q,\qquad g_P=n\log_2 P,\qquad g_Q=r\log_2 Q .
$$
There are only finitely many primitive squares in this case, and
they are effectively determinable. Neither slope is restricted.
This does **not** show that the finite set is empty. The
[explicit gap estimate](gap-bound.md) gives $G<2^{3391}$ overall,
and $G<2^{31}$ for $s=\min(k/n,\ell/r)\ge2^{30}$.

## 1. Parameters

Use $U,V,t,h_x,h_y,h$ and $H$ from
[Section 1 of the quadratic proof](slopes.md#1-three-coordinates).
Denote the actual value of $t$ by $m$. Put
$$
      S=1/h_x+1/h_y,\qquad z_P=h_xg_P,\quad z_Q=h_yg_Q .
$$
It suffices to take $h$ sufficiently large. Every bounded range is
covered effectively by [the quadratic bound](slopes.md#7-tracking-one-explicit-constant).

By the [Vieta estimate](../near-full/vieta.md),
$$
                 z_P,\ z_Q=(1+O(\sqrt S))\,G/S .             \tag{1}
$$
Indeed, for $x=k\log_2 P,y=\ell\log_2 Q$ it gives
$|2x-2y-g_P+g_Q|\le\sqrt{2(x+y)(G+\log_2 5)}$.
Both $2x-z_P$ and $2y-z_Q$ are between 0 and $G$.
Writing $Z=\max(z_P,z_Q)$ gives
$Z-G/S\le |z_P-z_Q|=O(\sqrt{ZG}+G)$ since $G/S$ is a
weighted mean. Solving this inequality first gives $Z=O(G/S)$,
then (1).

Set
$$
   L=12,\quad N=8L=96,\quad q=\lfloor45/S\rfloor,\quad
   T=\lfloor0.79q\rfloor,\quad R_0=\lfloor q/128\rfloor .
$$
All implicit constants will be absolute and effective.

## 2. A genus-one curve with eight marked points

Work at the **actual** parameter $t=m$ over $\mathbf C$. Clear $H$
by $tUV$ and take its bidegree $(2,2)$ model in
$\mathbf P^1\times\mathbf P^1$. By [corners.py](corners.py),
$$
 \operatorname{disc}_U\big(\operatorname{disc}_V(tUVH)\big)
             =4096 t^6(1+t^2)^4(4+t^2)(1+4t^2).
$$
This is an identity in $t$. The quadratic coefficients have
degree at most two, their discriminant has degree at most four
in each of $U,t$, and the outer binary quartic discriminant
is homogeneous of degree six. Thus the 25 integer substitutions
in the script suffice. For the formula in terms of quartic
coefficients see Section 5.

Since $m$ has modulus one and nonzero valuations, the displayed
discriminant does not vanish. This proves smoothness. Indeed at
a singular point move the two coordinates separately to zero.
For an equation $a(U)V^2+b(U)V+c(U)=0$ singular there, we have
$c(0)=c'(0)=b(0)=0$, giving a repeated root of $b^2-4ac$. This
also handles fibers on which all three coefficients vanish.
The argument applies in every chart by the binary discriminant
transformation law.

There are four boundary pairs over $U=\infty,0$ and $V=\infty,0$.
By [the unit-root equations](slopes.md#the-phase-surface-and-its-two-unit-roots)
and the radicands (2) below each consists of two distinct simple
points. In fact (2) has no roots of modulus one. The four corner
coefficients are nonzero monomials in $t$, so the constant and
highest coefficients of each boundary quadratic are nonzero
and the corners of the coordinate square are absent. At each
point one of $U^{-1},U,V^{-1},V$ respectively is a local parameter.

A smooth bidegree $(2,2)$ divisor is geometrically irreducible
here, since any decomposition into components of nonnegative
bidegrees adding to $(2,2)$ has two intersecting components by
the intersection formula. Its genus is one by adjunction.

Take the divisor $D$ with multiplicity $L$ at all eight boundary
points. Use the evaluation column $\mathcal B$ of the monomials
$$
       U^a V^b,\qquad |a|,|b|\le L,\qquad
                   a\le-L+1\ \text{or}\ b\le-L+1 .
$$
They have poles bounded by $D$ and are independent by
[the leading-corner argument](slopes.md#2-first-integral-expression).
Their count $N$ is the dimension by Riemann–Roch. Multiply by
the $L$th power of the indicated local parameter to get a regular
frame at each boundary point. The jets are the coefficient
columns of this regularized expansion, starting at index zero.
Initial jets at distinct points of total length less than $N$
are independent, since subtracting their multiplicities from
$D$ leaves positive degree and the dimension drops by exactly
the total length.

### Splitting cover and actual branches

By [corners.py](corners.py) the discriminants in the two unit-root
equations are among
$$
          1+4t^2,\quad 1+t^2/4,\quad 1-6t+t^2,\quad 1+6t+t^2.
$$
The opposite ends follow by inverting $t,U,V$. Thus the splitting
cover $\mathcal Y$ obtained by adjoining the four radicals with
radicands
$$
         1+4t^2,\quad 4+t^2,\quad 1-6t+t^2,\quad 1+6t+t^2     \tag{2}
$$
suffices, even if some radicals are unused. This is the degree-16
cover in [the interpolation lemma](../hadamard-intermediate/interpolation.md).
The disjoint simple roots give independence of the square classes.
Both end fibers split rationally and the simultaneous sign change
$\sigma$ exchanges both members of every boundary pair. We need
no ability to exchange all four pairs independently.

At a zero of $m$ over $P$, normalize orders by $|\operatorname{ord}m|$.
The order of $U^{-1}$ is $h_x$ and $V$ is a unit. The branch over
$U=\infty$ is the one with $V=v_0(t)$ at $U^{-1}=0$. This choice
is uniform by [the unit-root expansion](slopes.md#2-first-integral-expression).
More explicitly the expansion there uses $w=U^{-1}t^{-2}$ and
$t$, with dyadic coefficients and constant term $\lambda$ a
signed power of two. In the regularized basis each monomial
involves a nonnegative power of $U^{-1}$ times an integral power
of $V$. Thus the jet of index $j$ in $U^{-1}$ has a Laurent
expansion in $t$ of order at least $-2j$, with dyadic coefficients.
It contributes order at least $j(h_x-2)$ after evaluation.
At the conjugate place use simultaneous inversion. For $Q$ exchange
$U,V$ and use $h_y$. All expansions converge at the indicated
odd primes by these estimates. In particular for each of the
two orientations at each end we have **one prescribed branch**
of the indicated pair, as a series at zero or infinity.

## 3. Interpolation with fixed jets

Use the [interpolation lemma](../hadamard-intermediate/interpolation.md)
on the cover with variable $M$ in place of $t$. Fix a lift $P_*$
of $m$. Use two labels $P,Q$, with $l_P=h_x,l_Q=h_y$ and weights
$$
                     a_{ij}=\lceil q-j l_i\rceil>0 .
$$
For each $x$ of the fiber over zero use the two boundary pairs with
$U=\infty$ and $V=\infty$ respectively. For each pair choose
the radical formula whose expansion at $x$ gives the prescribed
series in Section 2. Evaluate this formula **at $P_*$** to select a
point of the genus-one curve at $m$. At infinity use $U=0,V=0$ in
the same way. These choices select the other members of the pairs
at $\sigma x$. The selected jet columns $J_{xij}(P_*)$ are held
constant throughout the interpolation.

Write $Z_\infty$ for the fiber of the cover at infinity. Take
$N$-vectors $F$ of functions with poles bounded by $T Z_\infty$.
At each $x$ take their expansions in $M$ or $1/M$, multiplying
by $M^{-T}$ first at infinity. For every $i,j$ of positive weight
require zero contraction with $J_{xij}(P_*)$ for all coefficient
vectors of indices below $a_{ij}$. Denote the space of such $F$
by $\mathcal V_{P_*}$.

Here is the independence check for the lemma. At level $b$ with
$1\le b\le q$ the number of jets of label $i$ with $a_{ij}\ge b$
is $\lceil(q-b+1)/l_i\rceil$. At every level a pair $x,\sigma x$
therefore has total length strictly below $2(qS+2)\le94$.
At the highest $\lfloor7q/15\rfloor$ levels one such pair from
each end has combined length strictly below $4(7qS/15+2)\le92$.
The points in each family are distinct. Section 2 gives the
required independence since $N=96$. This proves inequality (2)
of the lemma in our setting. Its dual differential and Wronskian
arguments now apply unchanged, with the same cover, dimension and
integers $q,T,R_0$.

Consequently, for $q\ge2^{16}$ the first $R_0$ Taylor coefficients
of
$$
             \mathcal B(U,V)^{\mathsf T} F(M)
$$
at $P_*$ range over all of $\mathbf C^{R_0}$ as $F$ varies in
$\mathcal V_{P_*}$. Here $U,V$ are the actual values and the
functional is nonzero since all the monomials are units in the torus.

## 4. Small coefficients and evaluation

We give details of the descent as in
[Sections 4–5 of the three-intermediate proof](../hadamard-intermediate/uniform.md#4-small-sections-and-a-nonzero-value).
Write $m=A_*/B_*$ in lowest terms over $\mathbf Z[\mathrm i]$.
Its two absolute values $|A_*|,|B_*|$ equal $2^G$ by the
valuations of $X,Y$. Label (2) by $\Delta_\nu$ and let $\Delta$
be their product. Use the algebra
$$
 \mathcal A=\mathbf Q(\mathrm i)[\beta_1,\ldots,\beta_4]/
         (\beta_\nu^2-B_*^2\Delta_\nu(m):1\le\nu\le4).
$$
The 16 squarefree products $\beta_I$ form a basis. Over $\mathbf C$
this is a product of 16 copies of $\mathbf C$, one for each lift
$P_*$ with $\beta_\nu=B_*\sqrt{\Delta_\nu(m)}$ using that lift.
Each $\beta_\nu$ is integral at all finite places in each component.

Write $E_I(M)$ for the corresponding radical products on the cover.
A scalar basis with the pole bound $T Z_\infty$ is
$$
                   M^a E_I(M),\qquad 0\le a\le T-|I|.
$$
Indeed sign projections preserve the divisor. A rational multiplier
of $E_I$ cannot have a finite pole, since even at its simple radical
zeros the pole would have order at least two. The degrees now follow
at infinity.

Use this basis with coefficients in $\mathcal A$ for each entry of
$F$. Impose the contractions in Section 3 in $\mathcal A$, using
$\beta_\nu/B_*$ in the frozen columns. After clearing denominators
this is a Gaussian integer matrix with $D_0\le16^2 N(T+1)$ columns
and maximum absolute entry bounded by $A_0\ge1$ with
$\log_2 A_0=O(q+G)$. Indeed all jet indices are below $45$,
so the columns use fixed rational formulas with denominators
invertible in $\mathcal A$. The scalar expansions through order
$q$ at the two ends are products of at most four dyadic binomial
series with common denominator and coefficient sums bounded by
$\exp(O(q))$. See [the explicit calculation](gap-bound.md).

Over $\mathbf C$ the kernel is the direct sum of the 16 spaces
$\mathcal V_{P_*}$. For each component let $F_{P_*}$ be the
corresponding vector. By Section 3 simultaneous vanishing of the
first $R_0$ scalar Taylor coefficients at **all** lifts imposes
codimension $16R_0$ on this kernel.

Let $d$ be the nullity and retain $D_0-d$ independent rows.
On Gaussian integer inputs with both coordinates in $[0,Z_0]$,
some fiber has at least
$$
         (Z_0+1)^{2D_0}/(6D_0 A_0 Z_0)^{2(D_0-d)}
$$
points. Take $Z_0=\lceil(6D_0 A_0)^{D_0/(16R_0)}\rceil+1$
so this exceeds $(Z_0+1)^{2(d-16R_0)}$. The differences from a
fixed point of that fiber cannot all be in the excluded subspace
since projection onto a suitable set of $d-16R_0$ coordinates is
injective on it. Some difference $F$ thus has a nonzero scalar
jet of index $b<R_0$ in some component $P_*$. Its Gaussian integer
coefficients have logarithmic size $O(q+G)$.

For $\partial_b f=[z^b] f(M(1+z))$ this gives a nonzero algebraic
number
$$
  J=4^b\Delta(m)^b\,
       \mathcal B(U,V)^{\mathsf T}(\partial_b F_{P_*})(P_*).
$$
The operator multiplies the indicated Taylor coefficient by
$m^b$ and leaves all $\beta_\nu$ fixed.

For a scalar basis element, $4^b\Delta(M)^b\partial_b$ gives
$E_I(M)$ times an integral polynomial of degree at most $a+8b$,
with coefficient sum $\exp(O(q))$. Expand the radical ratios
at $M(1+z)$ using the binomial series, whose coefficients at
index $c$ have denominator dividing $4^c$. At most $b$ powers
in total of the individual quadratic denominators are needed,
and all input polynomials are fixed. The factor $(1+z)^a$ has
coefficient sum at most $2^T$. Thus $J$ is integral outside $P,Q$,
including at primes over the full group. Every archimedean
absolute value is bounded by $\exp(O(q+G))$, since
$|U|=|V|=|m|=1$ and $|\beta_\nu|\le4\cdot2^G$.

At every place above a prime of $P$ or $Q$ use the normalized
orders of Section 2. There is a definite branch $x$ at the
relevant end giving the radical values at $P_*$, since the
radical expansions have distinct leading signs at all these
odd primes. By the choice of formulas in Section 3 the frozen
jets for this $x$ are exactly the jets on the actual local
branch of the projected curve. This is valid separately for
each extension of the place.

The operator $\partial_b$ preserves the constant subspace
conditions, multiplying each Laurent coefficient of $M^a$ by
$\binom{a}{b}$, also for negative $a$. The vector series has
integral coefficients at this place because the $\beta_\nu$
are integral and the scalar expansions are dyadic. For a jet
of positive weight the contraction starts at order at least
$a_{ij}$, after regularization at infinity. Its coefficients
have order at least $-2j$ by Section 2. Including the local
parameter to power $j$ thus gives order at least
$a_{ij}+(l_i-2)j\ge q-2j$. The remaining tail starts at
$j_0=\lceil q/l_i\rceil\le45$ and has order at least
$j_0(l_i-2)\ge q-90$.

Undoing the frame costs $L l_i$ at each place, and the factors
at infinity cost $T+8b$. Thus in units of $|\operatorname{ord}m|$
we have
$$
 \begin{aligned}
   \operatorname{ord}_{m\ {\rm zero}} J &\ge q-Ll_i-90,\\
   \operatorname{ord}_{m\ {\rm pole}} J &\ge q-Ll_i-T-8b-90 .
 \end{aligned}
$$
Above $p^u\parallel P$ these units are $2un$ when the ordinary
order of $p$ is one, with weights $1/2$ each for the two places
of $\mathbf Q(\mathrm i)$, and similarly for $Q$. The product
formula gives
$$
        (2q-T-8b-180)G-24(z_P+z_Q)\le O(q+G).               \tag{3}
$$
By (1) the coefficient of $G$ on the left is at least
$$
           (2-0.79-8/128-48/45)q-O(\sqrt q+1).
$$
The leading coefficient exceeds $0.08$. Absorbing the $O(G)$
term for sufficiently large $q$ proves the absolute effective
bound on $G$. The [explicit estimate](gap-bound.md) gives the
threshold and constants, using the quadratic bound for small $s$.

## 5. From bounded gaps to a finite search

The bound on $G$ gives finitely many $P,Q,n,r$ and Gaussian
generators $X,Y$, all effectively enumerable. We use the
[paired determinant at the second group](../near-full/README.md#2-a-square-root-with-a-specified-expansion)
to finish without assuming anything about the primes of the full
group. In that notation $s=\pm X^{\pm n}Y^{-r}$ is now in a
finite set. It has modulus one and is not a root of unity by its
valuations. The large pair product $v=\Xi$ is
$\pm X^aY^{2\ell}$ with $a\in\{0,n,-n\}$. Both $v$ and the
determinant root $W$ are integral outside the primes over $2PQ$.

In both cases the exact equation is
$$
                        F(v)=y^2,\qquad y=s v W .
$$
Thus the right-hand coefficient is 1 and $y$ is integral outside
the primes over $2PQ$. The following are the coefficients of $F$
in descending order.

* For aligned pairs put $u=s^2$. Multiplying $W^2$ by $uv^2$
  gives
  $$
           \big(u(1+4u),0,6u,0,u+4\big)
           \quad\text{or}\quad
           \big(u(4+u),0,6u,0,4u+1\big).
  $$
* For mixed pairs multiply $W^2$ by $s^2 v^2$ to obtain
  $$
    \big(s^2(1-6s+s^2),\,12s^2(1-s),\,
     24s^2-6(s^3+s),\,12(s^2-s),\,s^2-6s+1\big).
  $$

Their leading coefficients are nonzero. The discriminants are,
respectively,
$$
 2^{12}u^3(4u+1)(u+4)(u+1)^4,\qquad
 2^{12}s^6(4s^2+1)(s^2+4)(s^2+1)^4 .
$$
For direct verification use $(4I^3-J^2)/27$ for coefficients
$(a,b,c,d,e)$, with $I=12ae-3bd+c^2$ and
$J=72ace+9bcd-27ad^2-27b^2e-2c^3$. Thus all roots are simple.

Apply [the quartic reduction to the effective two-variable
unit equation](../hadamard-intermediate/uniform.md#6-the-bounded-gap-case)
to these quartics. For clarity, over a splitting field enlarge
the set of places to include all nonunits of the leading and
scaling constants and the pairwise root differences. Away from
that set each nonzero $v-\beta_i$ for a root $\beta_i$ has even
valuation by pairwise coprimality. After enlarging the set to
make the localized ring principal and adjoining square roots of
representatives for its units modulo squares, write
$v-\beta_i=y_i^2$ with integral $y_i$ outside the set. A zero
factor already gives $v$. Then all $y_i\pm y_j$ for distinct
indices are units there. The effective unit equation applied to
$$
      \frac{y_1-y_2}{y_1-y_3}+\frac{y_2-y_3}{y_1-y_3}=1
$$
gives finitely many choices for the first quotient $w$.
For $d=y_1-y_3$ we have
$$
        2y_1=d+(\beta_3-\beta_1)/d
            =wd+(\beta_2-\beta_1)/(wd).
$$
Since $w\ne0,1$, this recovers finitely many $d$ and hence $v$.

Above $p^u\parallel Q$, $v$ has absolute order $4u\ell$.
This bounds $\ell$ and [the one-width bound](height.md) now
bounds the entire center. Alternatively apply the quartic step
also with the groups exchanged and then use just the
[full-group estimate](height.md#7-recovering-the-center).

## Reproduction and scope

The only new finite computation for this argument is the addition
of the signed discriminants to [corners.py](corners.py). Run from
the repository root using the Python 3.11 standard library.

~~~sh
python3 -B research/two-intermediate-full/corners.py
~~~

The result relies on the earlier sign-pair and range computations,
the quadratic bound for bounded slopes, the fixed-jet interpolation
lemma and the standard effective unit equation over number fields.
The large finite search in Section 5 has not been run.
