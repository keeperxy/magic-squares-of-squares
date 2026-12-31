# Seven rational directions and two more from a reciprocal pair

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [reciprocal model](../third-pair/README.md#3-two-points-on-one-curve)
for exponent seven. Put $D=X^2-2$, $Z=[1]((1+\sqrt2)(X+\sqrt2)^{14})$
where $[1]$ takes the rational coefficient, and
$$
 C:\ Y^2=f(X)=S_7(X)=\frac{Z^2+D^{13}(3X^2-2)}{4(X^2+2)} .
$$
For the genus-twelve Jacobian $J$ we prove
$$
 \operatorname{rank}J(\mathbf Q)\ge7,\qquad
 f(t),f(2/t)\in\mathbf Q^2,\quad t\in\mathbf Q^\times
 \quad\Longrightarrow\quad \operatorname{rank}J(\mathbf Q)\ge9 .
$$
Here $\mathbf Q^2$ denotes the set of rational squares. These are
lower bounds only. [Christian (keeperxy)](https://github.com/keeperxy)
supplied the original reduction and suggested the divisor over
$3X^2=-2$ for the analogous fifth pair.

Run the [exact PARI/GP calculation](verify.gp) from the repository root.

~~~sh
gp -fq -s 160M research/seventh-directions/verify.gp
~~~

## Directions at three with singular reduction

Use the proper flat double cover of $\mathbf P^1_{\mathbf Z_3}$ given
by the affine equation and its chart $T=1/X$, $H=Y/X^{13}$. Its
special fiber is geometrically integral since the monic reduction
of $f$ is not square. Use only divisors in the smooth locus.

As in [the calculation for exponent three](../third-pair/rational-pair.md#3-leading-directions-at-three),
a degree-zero line bundle with frame ratios
$1+3^e A_P\bmod 3^{e+1}$ on punctured disks, $e\ge1$, gives the vector
$$
 \left(\sum_P\operatorname{Res}_P(A_P\omega_j)\right)_{j=0}^{11},
 \qquad \omega_j=X^j\,dX/Y .
$$
Split the smooth residue points over a finite unramified extension
and sum over all conjugates. Independent vectors imply independent
classes on the generic fiber. Here are details covering bad reduction.

* A generically trivial bundle of degree zero on both fibers is
  trivial on the model. Take a section generating on the generic
  fiber and scale it to a global section nonzero on reduction.
  This is possible by finiteness and flat localization of global
  sections and the exact sequence for multiplication by three.
  A nonzero section of degree zero on the integral proper special
  fiber has no zeros, so it generates.
* Raising the ratios to a nonzero integer power $m$ increases depth
  by $v_3(m)$ and scales the leading term by the unit part of $m$.
  Expand a cube to see this. In any relation the terms of least
  resulting depth must sum to a zero vector. Indeed a global frame
  can be scaled to agree with the local ones through that depth,
  since global functions on every thickening are constant by induction.
  The next digit of each ratio is then a difference of a regular
  local series and a common function regular off the chosen points.
* For this common function the residue theorem on the normalization
  still gives zero sum at the chosen points. At a singularity the
  function is locally $a(X)+Y b(X)$ with $a,b$ regular at the base
  point, since there is only one point above that abscissa. The
  $b$ term times $\omega_j$ is regular. The $a$ term is odd under
  the involution, so the residues of all branches above the
  singularity sum to zero. Everywhere smooth the forms are regular.

## The seven known classes

Let $P_0=(0,64)$, $P,Q$ be the infinities with $H=1,-1$ respectively,
and take the sums $D_2,D_4$ of points with the following coordinates.
$$
\begin{array}{c|c|c}
 &\text{equation in }X&Y\\ \hline
 D_2& X^2-2=0&262144(1+X)\\
 D_4& X^4+12X^2+4=0&D^6(X-1)
\end{array}
$$
For $(a,b,c,d)$ in
$$
 (60,0,0,0),\quad(48,72,0,0),\quad(20,56,16,0),\quad(1,5,8,1)
$$
take $aP_0+bP+cD_2+dD_4-nQ$ with $n=a+b+2c+4d$.
These divisors are principal on reduction. To verify this let
$h(T)^2=T^{26}f(1/T)$, $h(0)=1$, and linearly combine $1$ and
$$
 G_i=X^iY-\sum_{k=0}^{13+i}h_k X^{13+i-k},\quad 0\le i\le n-13,
 \qquad h_k=[T^k]h .
$$
Their only possible pole is at $Q$. Set the last coefficient to one,
giving pole order $n$. Impose the indicated vanishing orders modulo
three by linear algebra on the local expansions. Their supports
are disjoint smooth disks. These zeros exhaust the degree, even
on the normalization.

Lift the scalars to $0,1,2$, obtaining $F$. At a point of multiplicity
$L$ use $T=X-\rho$ for finite abscissa $\rho$ and $T=1/X$ at $P$.
Write $F=T^L U+3W$, $\deg W<L$, with $U(0)$ a unit.
The frames $T^{-L}/U$ locally and $1/F$ off the disks have ratio
$1+3W/(T^L U)$. Thus each residue is
$[T^{L-1}](W\omega_j/(U\,dT))$ modulo three. The script takes traces
for the last two supports.

For three further classes take the following degree-two divisors.
$$
\begin{array}{c|c|c}
 A&X^2=-6&Y=262144(1+X)\\
 B&T^2=3/2&H=161344+186304T\\
 E&T^2=-3/2&H=(1-2T^2)^6(1+T)
\end{array}
$$
Use $A-2P_0$, $B-2P$, $B+E-4P$. The ratios are
$X^2/(X^2+6)$, $T^2/(T^2-3/2)$, $T^4/(T^4-9/4)$,
with depths $1,1,2$. Up to units, the vectors read coefficients
of degrees $1,1,3$ in the respective differentials. The seven
vectors have rank seven.

## Two more directions

We have $f(-1)\equiv6\bmod9$ and $f'(-1)\equiv0\bmod3$.
Thus no point lies over $X\equiv-1\bmod3$. For a reciprocal pair
of units one abscissa would have that residue. Consequently one
point reduces over zero and one at infinity. Subtract the known
rational center with the matching ordinate in each disk. With
local parameter $s=X$ or $1/X$ and proposed value $u\ne0$, the
frame ratio $s/(s-u)$ has first term $u/s$ beyond one. The two
directions are therefore the first and last coordinate vectors
up to units. The script verifies rank nine after adjoining them.
