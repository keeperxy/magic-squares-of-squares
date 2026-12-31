# The discriminant with a free prime and a partially shared square

**2026-12-31. Proposed proof, AI-generated and unrefereed.**
Let $x=c$ or $d$ be a large coefficient corner of a primitive
proper grid of nine squares. Suppose $x=p^2q^2r$ with distinct
primes, $r$ free and $q$ shared to exponent one. Sharing at $p$
is arbitrary. We use the [oriented elements](README.md#1-the-free-power-and-the-signs)
$w_i\in K=\mathbf Q(\sqrt2)$, with the signs aligned at $r$.

At a chosen place above $q$ write $d_i=\operatorname{ord}(w_i)$.
The two locally primitive lines have absolute order 2, the other
absolute order 1. Indeed dividing out the line gcd leaves coprime
coordinates, so at most one prime above $q$ divides the reduced
numerator. Its norm determines the orders. If the primitive orders
agree, their quotient has denominator dividing $p^4$, giving
$\mathcal B(p)$ grids for fixed $p$ by the
[fixed-denominator theorem](ratios.md).

Suppose henceforth the primitive orders are opposite. Choose
$t$ of norm one with order one at the chosen place and no finite
orders outside $q$. Put
$$
     w_1/w_3=A t^{d_1-d_3},\qquad
     w_2/w_3=B t^{d_2-d_3}.
$$
In the right hand side of [equation (3)](count.md#1-eliminating-the-unshared-power)
replace $t$ by an indeterminate $T$, obtaining $F(T)$. Thus
$F(t)=2y^2$ with $y\in\mathbf Q$.

**Claim.** For every such order row and all $A,B\ne0$, the
function $F(T)$ is geometrically nonsquare in every characteristic
other than two. In particular the claim survives reduction at every
odd prime other than $p$ for the coefficients arising here.

## Coefficient comparison

Write $(A_1,A_2,A_3)=(A,B,1)$ and put $\sigma_{12}=-1$,
$\sigma_{13}=\sigma_{23}=1$, extending by symmetry. Then
$$
 F(T)=6+\sum_{i\ne j}\sigma_{ij}(A_i/A_j)^2 T^{2(d_i-d_j)}.
$$
The increasing order row is $(-2,-1,2)$ or $(-2,1,2)$, so the
three positive differences are $1,3,4$. With $s=T^2$ we obtain
$$
 F(T)=6+Us^4+U^{-1}s^{-4}+Vs^3+V^{-1}s^{-3}+Ws+W^{-1}s^{-1},
 \qquad U=-VW .
$$
Indeed the two adjacent ratios telescope to the extreme ratio
and the three signs multiply to $-1$.

Work over an algebraically closed field of characteristic different
from two. A square root would be a Laurent polynomial with poles of
order four at zero and infinity. Under $T\mapsto -T$ it is fixed
up to sign, and its leading term forces the positive sign. Write it as
$$
                  a s^2+b s+c+d s^{-1}+e s^{-2}.
$$
Comparing coefficients at exponents $\pm4,\pm3,\pm2$ in $s$ gives
$$
    ae=\varepsilon\in\{1,-1\},\qquad bd=\varepsilon/4,\qquad
    b^2=-2ac,\qquad d^2=-2ec.
$$
Hence $c^2=\varepsilon/64$. The constant term requires
$$
               6=c^2+2bd+2ae=161\varepsilon/64 .
$$
Also $U=a^2$, $V=2ab$ and $W=2ad+2bc$. Thus
$$
       -1=VW/U=2bW/a=4bd-8c^2=7\varepsilon/8 .
$$
For $\varepsilon=-1$ the last equality is impossible. For
$\varepsilon=1$ the two equalities require both $15=0$ and
$223=0$, again impossible. This proves the claim.

## An integral form on rational slopes

Choose a generator $\pi=h+k\sqrt2$ of the chosen prime over $q$
with norm $q$ and both embeddings positive. This is possible by
principality and the unit $1+\sqrt2$ of norm $-1$. Multiplication
by a power of $\eta=3+2\sqrt2$ arranges
$$
            1\le t=\pi/\bar\pi<\eta^2 .
$$
Then $h,k$ are coprime, $\max(|h|,|k|)\ll\sqrt q$, and the
projective slope $[h:k]$ determines $q=h^2-2k^2$.

Each $A_i/A_j$ has norm one and finite orders supported above $p$
of absolute value at most four. Its real size and reciprocal are
absolutely bounded by the bounds on $t,w_i,w_j$. Thus for each
fixed $p$ there are $O(1)$ choices of $(A,B)$, since at fixed
orders the positive choices differ by powers of $\eta$.
For each choice the binary form
$$
  D(H,L)=2p^8(H^2-2L^2)^8
                 F\!\left(\frac{H+L\sqrt2}{H-L\sqrt2}\right)
$$
is homogeneous of degree 16 with integer coefficients. The eighth
power clears the Laurent denominators, $p^8$ clears the coefficient
denominators and conjugation interchanges the terms indexed by
$(i,j)$ and $(j,i)$. The grid requires
$D(h,k)=(2p^4q^4y)^2$, hence an integer square.

For every prime $\ell\nmid 2p$, reduce at either place above
$\ell$ if split, or the unique place otherwise. All $A_i/A_j$
remain nonzero. Over $\overline{\mathbf F}_\ell$ the substitution
is an invertible fractional linear change of variable and the
prefactor is a nonzero square in the function field. Consequently
$D(H,1)$ remains geometrically nonsquare for every such $\ell$.
