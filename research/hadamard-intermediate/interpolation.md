# Interpolation with constant subspaces on the splitting curve

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the notation of [the uniform argument](uniform.md), especially
the curve $\mathcal Y$, its two split fibers $Z_0,Z_\infty$, and
the jets of the $n=96$ basis functions on the genus-one curve
**at the fixed value $m$**. We work over $\mathbf C$ in the
dimension argument.

## 1. Freezing the marked points

Fix any lift $P$ of $m$ to $\mathcal Y$. For $x\in Z_0$ take
the three points in orientations $H_i$ whose radical formulas
on $\mathcal Y$ give the prescribed expansions at $x$ from
[§3](uniform.md#3-which-points-occur-at-the-center-primes).
Evaluate the formulas at $P$ to define the marked points.
For $x\in Z_\infty$ use the opposite orientations, again with
the prescribed expansions. The points selected for $\sigma x$
are the other three choices in the same pairs. This rule uses
only sign changes in the quadratic formulas. Denote the selected
jet columns by $J_{xij}(P)$. They stay constant when varying
the interpolation variable $M$.

Use the positive weights $a_{ij}=\lceil q-j l_i\rceil$ only.
At $x$ and level $1\le k\le q$ let
$$
 K_{x,k}=\{h\in\mathbf C^n:J_{xij}(P)^{\mathsf T}h=0
                   \text{ whenever }a_{ij}\ge k\},
 \qquad A_{x,k}=K_{x,k}^\perp\subset(\mathbf C^n)^*.              \tag{1}
$$
Consider vector functions $F$ with $n$ components on $\mathcal Y$
and poles bounded by $T Z_\infty$. At each $x$ take their regular
Taylor expansion in $M$ or $1/M$, first multiplying by $M^{-T}$
at infinity. For $d=0,\ldots,q-1$ require that the coefficient of
degree $d$ belong to $K_{x,d+1}$. Call the space $\mathcal V_P$.
Thus every specified functional of weight $a_{ij}$ vanishes to that
order. Applying $M\,d/dM$ preserves the local order conditions.

**Lemma.** For $q\ge2^{16}$ and any nonzero constant functional
$c\in(\mathbf C^n)^*$ the first $r$ Taylor coefficients of $c(F)$
at $P$ range over all of $\mathbf C^r$ as $F$ ranges over
$\mathcal V_P$. Here $r=\lfloor q/128\rfloor$ and
$T=\lfloor0.79q\rfloor$.

## 2. Disjoint families

At any level $k$ the number of initial jets at label $i$ is
$\lceil(q-k+1)/l_i\rceil$, since $a_{ij}\ge k$ is equivalent
to $jl_i<q-k+1$. The sum over all three labels is strictly below
$(q-k+1)S+3$. At each end group the branches in pairs $x,\sigma x$.
Ordinarily use one such pair at a time. Their combined jets have
length strictly below
$$
                       2(qS+3)\le96.
$$
For the highest $\lfloor7q/15\rfloor$ levels combine one pair
at zero and one pair at infinity. Here $q-k+1\le7q/15$. The four
lists together have length strictly below
$$
                       4(7qS/15+3)\le96.
$$
In each family all the points are distinct, including the two
orientations of a partition. The combined lists are independent
by the jet calculation on the genus-one curve at $m$. Therefore
for any $W\subset(\mathbf C^n)^*$ of dimension $w$,
$$
              \sum_{x\ {\rm in\ family}}\dim(W\cap A_{x,k})
                  \le w.                                      \tag{2}
$$

## 3. The dual differential

Suppose the asserted jet map fails. A nonzero linear combination
of the $r$ scalar coefficients at $P$ then vanishes on $\mathcal V_P$.
On the whole space with poles bounded by $T Z_\infty$ this
combination is a linear combination of the defining coefficient
conditions at the $x$'s. This produces a meromorphic differential
$\omega$ valued in $(\mathbf C^n)^*$ as follows.

* At $P$ it has a nonzero prescribed principal part through pole
  order $r$, all coefficients multiples of $c$.
* At $x$ over zero the coefficient of $u^{-k}du$ belongs to
  $A_{x,k}$ for $1\le k\le q$, and there are no higher poles.
  Here $u=M$. At $x$ over infinity use $u=1/M$ and apply the same
  condition to $u^{-T}\omega$.
* There are no other poles.

For details, prescribe the indicated parts using the coefficients
of the linear relation, with the opposite sign on its right side.
Testing residues against any allowed scalar function times a
constant vector gives zero by that relation. The required
differential exists by the principal-parts pairing. This last
statement follows directly from Riemann–Roch. For
$D_1=T Z_\infty$ and $D_2=q(Z_0+Z_\infty)+rP$ take differentials
with divisor at least $D_1-D_2$ modulo those with divisor at
least $D_1$. Their local parts inject into a space of dimension
$\deg D_2$. By Riemann–Roch their dimension is
$\deg D_2-\ell(D_1)+\ell(D_1-D_2)$, where $\ell$ denotes the
dimension of the space of functions with the indicated pole bound.
By the residue theorem they annihilate the function jets, whose
dimension is exactly $\ell(D_1)-\ell(D_1-D_2)$. This proves
sufficiency coordinate by coordinate.

## 4. Counting orders with a Wronskian

Let $W$ be the smallest constant subspace containing the differential,
equivalently the span of its values after division by any fixed
nonzero differential. Write $w=\dim W$. Every coefficient of every
Laurent expansion lies in $W$. Use coordinates in a basis of $W$.
Their differentials are linearly independent over the constants by
minimality of $W$. Take their Wronskian in a local parameter, using
derivative orders $0,\ldots,w-1$ on the coefficient functions of the
differentials. It is nonzero in characteristic zero. For example
at an ordinary point one can choose a constant basis adapted to
distinct initial orders by elimination, and the leading determinant
is a Vandermonde. The chain rule gives a section of the
$w(w+1)/2$ power of the canonical bundle by triangular change
of derivatives. Its total order is thus $(g-1)w(w+1)$ for
$g$ the genus of $\mathcal Y$.

At each $x$ choose a constant basis of $W$ adapted to the nested
subspaces $W\cap A_{x,k}$. Such a basis change multiplies the
Wronskian by a nonzero constant. The sum of the allowed pole orders
of the coordinates, after the regularization in §3, is at most
$\sum_k\dim(W\cap A_{x,k})$. At infinity undoing that
regularization adds $Tw$ to the lower bound for the order of the
Wronskian. At $P$ the total cost is at most $rw$. Differentiation
costs at most $w(w-1)/2$ at each of these $2b_0+1$ points. At
other points the Wronskian is regular. It follows that
$$
 b_0Tw\le rw+\sum_{x,k}\dim(W\cap A_{x,k})
       +(2b_0+1)w(w-1)/2+(g-1)w(w+1).                         \tag{3}
$$
Here $b_0=16$ and $g=17$ by Riemann–Hurwitz since each of the
eight branch values contributes eight.

For each lower level (2) bounds the sum over $x$ by
$b_0 w$ using the $b_0$ pairs. For each upper level it gives
$b_0 w/2$ using $b_0/2$ families of four. Thus division
by $b_0w$, using $w\le96$, gives
$$
             T\le q-\tfrac12\lfloor7q/15\rfloor+r/16+196.
$$
This contradicts $T=\lfloor0.79q\rfloor$ for $q\ge2^{16}$,
proving the lemma.
