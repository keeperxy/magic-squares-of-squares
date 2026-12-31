# Interpolation on a conic with fixed linear conditions

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

This is the degree-two version of the
[constant-subspace argument](../hadamard-intermediate/interpolation.md).
Its input consists of 16 lists of linear forms. In the
[diagonal application](README.md) these are coefficient lists at
different points of a genus-five curve. They are held constant
on the conic throughout this argument.

## 1. The interpolation problem

Let $\mathcal Y$ be the smooth projective conic
$E^2=1+M^2$ over $\mathbf C$. The two points of $Z_0$ above zero
are labelled by $E=\delta$, with $\delta=\pm1$. Those of $Z_\infty$
above infinity are labelled by $E/M=\delta$. We also use $Z_0$
and $Z_\infty$ for the reduced divisors. Put
$$
 \begin{gathered}
 L=64,\qquad \omega_p=\rho,\quad\omega_q=\sigma,\qquad
 \min(\rho,\sigma)\ge9\cdot10^{11},\qquad S=1/\rho+1/\sigma,\\
 N=\lfloor 19L/(5S)\rfloor,\qquad T=\lfloor0.79N\rfloor,\qquad
 r=\lfloor N/64\rfloor .
 \end{gathered}                                                   \tag{1}
$$
In particular $N>10^{14}$. For each $x\in Z_0\cup Z_\infty$ and
$i\in\{p,q\}$ take two lists
$$
              J_{xi\eta j}\in(\mathbf C^d)^*,\qquad
              \eta\in\{1,2\},\quad j\ge0,\qquad 1\le d\le1100 .
$$
Assume that any union of initial segments of these 16 lists
of total length at most 984 is linearly independent. It is
enough to require this for indices $j\le244$.

Use the positive weights $a_{ij}=\lceil N-j\omega_i\rceil$.
For each $x$, let $t=M$ at zero and $t=1/M$ at infinity.
Consider vectors $F$ of $d$ functions with poles bounded by
$T Z_\infty$. At $x$ form the regular vector
$F_x=F$ at zero and $F_x=M^{-T}F$ at infinity. Require
$$
           \operatorname{ord}_x J_{xi\eta j}(F_x)\ge a_{ij}
                     \qquad (a_{ij}>0).                         \tag{2}
$$
Only the variable $M$ and the function $E$ vary in these
conditions. In particular the coefficients of the $J$'s do
not depend on the local parameter.

**Lemma.** At any $P\in\mathcal Y$ with $M(P)\ne0,\infty$
and $E(P)\ne0$, and for any nonzero constant linear form $c$,
the first $r$ Taylor coefficients of $c(F)$ at $P$ range over
$\mathbf C^r$ as $F$ ranges over the solutions of (2).

## 2. Counting the conditions at each level

For $1\le k\le N$ let $A_{x,k}$ be the span of the rows with
$a_{ij}\ge k$. These are initial segments of length
$\lceil (N-k+1)/\omega_i\rceil$ in each list. All indices used
are below $NS\le243.2$. At either end the two points together
use fewer than
$$
                  4(NS+2)\le980.8
$$
rows. For the highest $m=\lfloor0.49N\rfloor$ levels,
$N-k+1\le m$, and the four points together use fewer than
$$
                  8(0.49NS+2)<970
$$
rows. By independence the spans in each such group form a direct
sum. Thus for any $w$-dimensional subspace $W\subset(\mathbf C^d)^*$
we have
$$
             \sum_{x,k}\dim(W\cap A_{x,k})\le(2N-m)w .           \tag{3}
$$

## 3. A dual differential and its Wronskian

If the map in the lemma is not onto, a nonzero linear
combination of the $r$ target coefficients is a combination of
the defining linear equations on the whole vector space with
pole bound $T Z_\infty$. By the residue pairing this gives a
meromorphic differential $\Omega$ with values in $(\mathbf C^d)^*$.

* Its principal part at $P$ is nonzero, with pole order at most
  $r$ and coefficients in the line spanned by $c$.
* At each $x$ the coefficient of $t^{-k}dt$ lies in $A_{x,k}$
  for $1\le k\le N$, with no higher pole. At infinity apply this
  statement to $t^{-T}\Omega$.
* There are no other poles.

Indeed the prescribed parts are exactly the coefficients of
the linear relation, using the opposite sign for the defining
equations. For $D_1=T Z_\infty$ and
$D_2=N(Z_0+Z_\infty)+rP$, the image of the differentials of
divisor at least $D_1-D_2$ in these local parts has dimension
$\deg D_2-\ell(D_1)+\ell(D_1-D_2)$ by Riemann–Roch.
Here $\ell$ denotes the dimension of the space of functions
with the given pole bound. The image annihilates the jets of
functions with divisor at least $-D_1$ by the residue theorem.
Those jets have dimension $\ell(D_1)-\ell(D_1-D_2)$, proving
sufficiency coordinate by coordinate.

Let $W$ be the smallest constant subspace containing $\Omega$,
and $w=\dim W\ge1$. The $w$ coordinate differentials in a basis
of $W$ are linearly independent over the constants. Take the
Wronskian of their coefficient functions in any local parameter
using derivative orders $0,\ldots,w-1$. It is nonzero in
characteristic zero, as seen by choosing a constant basis with
distinct initial orders and taking the leading Vandermonde
determinant. The chain rule gives a section of the
$w(w+1)/2$ power of the canonical bundle, of total order
$-w(w+1)$ since the conic has genus zero.

At each $x$ take a constant basis of $W$ adapted to the nested
subspaces $W\cap A_{x,k}$. The sum of the coordinate pole
bounds in the indicated regularization is at most
$\sum_k\dim(W\cap A_{x,k})$. Undoing the regularization contributes
$Tw$ to the order lower bound at each infinity point. At $P$
the total pole cost is at most $rw$. Differentiation costs at
most $w(w-1)/2$ at each of these five points. Elsewhere the
Wronskian is regular. Comparing with its total order and using (3)
gives
$$
         2Tw\le rw+(2N-m)w+5w(w-1)/2-w(w+1).
$$
In particular $T\le N-m/2+r/2+5(d-1)/4$, contrary to (1).
This proves the lemma.
