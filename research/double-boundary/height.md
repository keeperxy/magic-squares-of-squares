# A height bound from the unused place

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

We prove (10) of the [boundary theorem](README.md#5-using-the-places)
by the [plane-curve construction for two sides](../asymmetric-sides/height.md#4-the-plane-equation).
All logarithms are natural. Use the absolute logarithmic Weil height
$H$. For polynomials write $H$ for the projective height of the
coefficient list and $H^+$ for the height with one adjoined.
For several polynomials $H^+$ uses all coefficients in a single list.
Heights use the usual absolute values extending those of $\mathbf Q$,
weighted by the local degrees and divided by the field degree.
Equivalently the infinite sum counts all complex embeddings separately.

Use (8) of the boundary theorem. Case (9) follows by interchanging
the coordinates and exponents. Set
$$
 A=2a\le b,\qquad L=4bd\ge8,\qquad B=1+H(\mu)+\log T.
$$
Write $r=U$ or $U^{-1}$ so that $z=r^A$, and
$w=1/(V^d+\sigma)$. Both functions are nonconstant on our component.
On its normalization they have a common pole of the same order.
At the arithmetic point they satisfy
$$
 \min(|z|,|w|)\le
   \begin{cases}
     1&\text{at every finite place},\\
     T^A&\text{at every infinite place}.
   \end{cases}                                                  \tag{1}
$$

## 1. The equation of the image

Let $F^*(r,V)$ be (1) of the boundary theorem in the new coordinates,
clearing by $r^{2b}$ if $r=U^{-1}$. Form the nonzero polynomial
$$
 P(r^A,V^d)=\prod_{\lambda^A=1,\ \eta^d=1}
                      F^*(\lambda r,\eta V).
$$
Invariance under both groups of roots of unity gives the indicated
powers. The degrees of $P$ in its two arguments are at most
$2bd,2dA$, respectively. Thus
$$
                 P_0(z,w)=w^{2dA}P(z,w^{-1}-\sigma)
$$
has total degree at most $L$, and
$$
 H^+(P_0)\le Ad(4H(\mu)+\log12)+2dA\log2\le LB.                \tag{2}
$$
Indeed at a finite place use the coefficient maximum and at an
infinite place the sum of absolute values. Each factor costs at most
$\max(1,|m|,|m^{-1}|)$, with an extra factor $12$ at infinity.
The global logarithmic cost of the maximum is $2H(m)=4H(\mu)$.
The substitution costs at most $2^{2dA}$ at infinity.

The irreducible equation $R(z,w)$ of the image divides $P_0$ over
$\overline{\mathbf Q}$. Normalize a nonzero coefficient to one.
Then
$$
             D=\deg R\le L,\qquad H^+(R)=H(R)\le3L^2 B .       \tag{3}
$$
For the factor estimate substitute $z=t,w=t^{L+1}$, preserving
all coefficients of the product and of each factor. The resulting
degree is at most $M=L(L+1)$. In one variable, the height of either
factor is at most the product height plus $M\log2+\log(M+1)$.
Indeed the finite coefficient maximum is multiplicative. At
infinity the absolute leading coefficient times the product of
$\max(1,|\alpha|)$ over the roots $\alpha$ is multiplicative,
at most the coefficient sum by Jensen's formula, and bounds the
coefficient maximum after multiplying by two to the degree.
Sum these estimates and use nonnegativity of the other factor's
projective height. This gives (3) from (2).

## 2. A nonconstant polynomial with bounded value

Homogenize $R$ to $R_h(z,w,t)$ of degree $D$. At the common pole
the ratio $z/w$ has finite nonzero value, so the closure of the
image has a point $[z:w:0]$ with $zw\ne0$. The multiplicities
$m_1,m_2$ of $R_h$ at $[1:0:0]$ and $[0:1:0]$ therefore satisfy
$m_1+m_2\le D-1$. Indeed restriction to $t=0$ can only increase
the vanishing orders, and the restriction is nonzero. Give a
point off the curve multiplicity zero.

Put $N=D^2+1$. Homogeneous forms $G$ of degree $N$ modulo multiples
of $R_h$ have dimension
$$
 \binom{N+2}{2}-\binom{N-D+2}{2}=DN-D(D-3)/2.
$$
In the chart $z=1$ ask that
$$
 G_1(w,t)=G(1,w,t)-B_1(w,t)R_h(1,w,t)
$$
have no terms of degree below $N$, with $\deg B_1<N$. Impose
the transposed condition in the chart $w=1$, obtaining $G_2,B_2$.
At a point of multiplicity $m_i$ this costs at most
$$
               \binom{N+1}{2}-\binom{N-m_i+1}{2}\le m_i N
$$
conditions on $G$. Multiplication by the local equation is injective
on polynomials of degree below $N-m_i$ modulo terms of degree at
least $N$, by addition of initial orders. Both conditions descend
to the quotient by $R_h$. At least $N-D(D-3)/2>1$ dimensions
remain, so $G(z,w,1)$ can be taken nonconstant on $R=0$.

For coefficients, include both multipliers as unknowns. The rank
$s$ is at most $N(N+1)\le2L^4$. Entries are zero, signed ones or
signed coefficients of $R$. A spanning set of the kernel from
maximal minors has, for each vector, height with one bounded by
$s(3L^2B+\log s)\le8L^6B$ (use the coordinate vectors if $s=0$).
This follows by expanding the determinants, using the maximum
at a finite place and at most $s!$ products at infinity. One
such vector gives a nonconstant $G$. Forming the two differences
then gives
$$
 H^+(G,G_1,G_2)
 \le 8L^6B+3L^2B+\log\left(1+\binom{D+2}{2}\right)\le9L^6B .
$$

At the arithmetic point put $y=G(z,w,1)$. When
$|z|\ge\max(1,|w|)$ write $y=z^N G_1(w/z,1/z)$. Each term is
$c_{ij}w^i z^{N-i-j}$ with $N\le i+j\le N+D$. Thus the
variable part is bounded by one at a finite place, and by
$T^{A(N+D)}$ at an infinite place, by (1). Use $G_2$ when
$w$ dominates and the original $G$ when both are bounded by
one. Each expression has at most $4L^4$ terms. We conclude
$$
        H(y)\le9L^6B+\log(4L^4)+A(N+D)\log T\le10L^6B.          \tag{4}
$$

## 3. Recovering the coordinates

The resultants of $R$ and $G(z,w,1)-y$ eliminating either variable
are nonzero, since $R$ is irreducible and $G$ is nonconstant on
it. The input coefficient height with one is at most
$3L^2B+8L^6B+10L^6B+\log2\le19L^6B$. The Sylvester determinants
have size at most $D+N\le2L^2$, with at most $N+1$ terms in
each entry. As in the minor estimate, allowing the terms of
each entry at infinity, their coefficient heights with one are
at most
$$
           2L^2\big(19L^6B+\log(2L^2)+\log(N+1)\big)
                  \le40L^8B.
$$
By the univariate root bound at each place and the product formula
for the leading coefficient,
$H(z),H(w)\le40L^8B+\log2$. Hence
$$
 H(v)+H(u)\le (b/A)H(z)+H(w)+\log2\le100L^9B.
$$
The poles of $v$ and $u$ over $p$ and $q$ contribute $k\log p$
and $\ell\log q$ to their respective absolute heights. This
proves (10). The common pole was used only to control multiplicities
at infinity, so the arithmetic point itself need not be smooth.

## 4. Substitution of the reduction bounds

Assume the output of the [fixed-curve reduction](../double-reduction/)
for $p^g\ge q^h$ and $k/g\le R$ with $R\ge2$. Its original
thresholds, writing $M$ for the coefficient bound called $H$ there,
are
$$
 N=24\cdot300(4R+20),\qquad M=2^{4(N/24)^5},\qquad
 T_0=M^{10N},\qquad A_0=T_0^{10N}.
$$
Then
$$
                \boxed{\log(p^kq^\ell)<512 N^{23}.}
$$
Indeed for $p^g>A_0$, the reduction gives $b,d\le N$,
$T_U,T_V\le16$ and $\theta=\mu^{bd}\in K$ with both real
absolute values at most $16^{2bd}$. An integer at most $M^dT_0^b$
clears its denominators. Hence
$$
 H(\mu)\le2\log16+(1/b+10N/d)\log M.
$$
Multiplying out, and using $\log M>1+2\log16$, gives
$$
 (bd)^9(1+H(\mu))\le12N^{18}\log M.
$$
Apply (11) of the boundary theorem and use
$400\cdot4^9\cdot12\cdot4\log(2)/24^5<512$.
For $p^g\le A_0$ the reduction already bounds the logarithm by
$20\log2+3R\log A_0=20\log2+300RN^2\log M<512N^{23}$.
