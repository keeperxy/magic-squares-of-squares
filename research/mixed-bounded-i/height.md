# A plane height bound from a common pole

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

This sharpens the [plane-curve calculation for a shared side](../double-boundary/height.md).
The auxiliary forms vanish to extra order in two charts. A restriction
to lines shows that one such form is nonzero at the arithmetic point.
This allows the height to be read directly from three simultaneous
values, including at a singular point.

Use natural logarithms and absolute logarithmic Weil heights. Write
$H$ for the projective height of a coefficient list, $H^+$ for its
height with one adjoined, and $H(u)=H([1:u])$ for a number.

**Lemma.** Let $L\ge8$ be an integer and $B_*\ge4$. Let an
irreducible plane curve over $\overline{\mathbf Q}$ be a component
of the zero set of a nonzero polynomial $P_0\in\overline{\mathbf Q}[Z,W]$
of degree at most $L$ with
$H^+(P_0)\le LB_*$. Suppose the projective closure has a point
$[Z:W:0]$ with $ZW\ne0$. At an affine algebraic point $(z,w)$
on this component assume
$$
 \min(|z|,|w|)\le
 \begin{cases}
 1 &\text{at every finite place},\\
 16&\text{at every infinite place}.
 \end{cases}
$$
Then
$$
                   \boxed{H([1:z:w])\le64 L^4 B_*} .             \tag{1}
$$
The hypothesis at infinity holds in particular for the image of
two functions with a common pole of equal positive orders. Their
ratio has a finite nonzero value at the pole.

## 1. Height of the irreducible factor

Write $R(Z,W,T)$ for the irreducible homogeneous equation of the
component, of degree $d\le L$, scaled to have a coefficient one.
We have
$$
                         H^+(R)=H(R)\le 2LB_* .                 \tag{2}
$$
Here is a factor estimate linear in $L$. At finite places the
coefficient maximum is multiplicative. For univariate complex
polynomials $f,g$ with product of degree at most $L$,
$$
       \|f\|_{\max}\|g\|_{\max}
                  \le 2^L \sup_{|t|=1}|f(t)g(t)| .
$$
Indeed the absolute leading coefficient times the product of
$\max(1,|\alpha|)$ over roots $\alpha$ is multiplicative and bounds
the coefficient maximum up to two to the degree. It is at most
the supremum on the unit circle. To see this, replace each factor
$t-\alpha$ with $|\alpha|<1$ by $1-\bar\alpha t$. This preserves
the boundary modulus and the new constant term has the claimed
modulus.

Factor $P_0=R(Z,W,1)Q(Z,W)$. First apply the
univariate inequality in $Z$ at each $|W|=1$, bounding the product
of any two chosen coefficient polynomials there. Apply it again
in $W$ to those two coefficient polynomials, choosing them to
contain coefficients of maximal modulus in the respective factors.
The product of the two coefficient maxima is at most
$4^L\binom{L+2}{2}\|P_0\|_{\max}$. Summing logarithms over the
places and using nonnegativity of the other factor's projective
height gives (2), since $L\log4+\log\binom{L+2}{2}\le LB_*$.

## 2. A form nonzero at any specified affine point

Set
$$
                     n=3d^2,\qquad k=n+d .
$$
Let $m_1,m_2$ be the multiplicities of $R$ at $[1:0:0]$ and
$[0:1:0]$, taking multiplicity zero off the curve. Restricting to
$T=0$ can only increase the vanishing orders, and the restriction
has another root by hypothesis. Hence $m_1+m_2\le d-1$.

Write $\mathcal A_j$ for the degree $j$ part of
$\overline{\mathbf Q}[Z,W,T]/(R)$. For each $j$ let
$\mathcal W_j\subseteq\mathcal A_j$ consist of forms whose
dehomogenizations in the two charts agree with multiples of
the respective local equations through total degree $k-1$ at
the chart origins. Explicitly, for a representative $F$, ask
for polynomials $B_1,B_2$ of degrees below $k$ such that
$$
 \begin{aligned}
  F_1(W,T)&=F(1,W,T)-B_1(W,T)R(1,W,T),\\
  F_2(Z,T)&=F(Z,1,T)-B_2(Z,T)R(Z,1,T)
 \end{aligned}                                                   \tag{3}
$$
have all terms of total degree at least $k$. Here $k$ is
**fixed** as $j$ varies. These conditions descend to the quotient
and are preserved under multiplication by homogeneous forms, since
the local multipliers can be truncated modulo terms of degree $k$
and higher.
In chart $i$ the codimension is at most
$$
           \binom{k+1}{2}-\binom{k-m_i+1}{2}\le k m_i ,
$$
since multiplying by the local equation is injective on polynomials
of degree below $k-m_i$ modulo terms of degree at least $k$, by
addition of initial orders. Counting forms modulo multiples of $R$
gives $\dim\mathcal A_j=dj-d(d-3)/2$ for $j\ge d$. Thus
$$
 \dim\mathcal W_{n-d}
 \ge d(n-d)-d(d-3)/2-(d-1)k=(d^2+5d)/2>0 .                     \tag{4}
$$

We claim that $\mathcal W_n$ contains a form nonzero at $(z,w,1)$.
For any line $\ell=0$ avoiding the two chart origins and not a
component of $R$, restriction gives a map
$$
       \mathcal W_n\longrightarrow
       \big(\overline{\mathbf Q}[Z,W,T]/(\ell,R)\big)_n .
$$
Its kernel is $\ell\mathcal W_{n-1}$. In fact a class restricting
to zero is divisible by $\ell$ in $\mathcal A$, and $\ell$ is
a unit in both local rings modulo terms of degree at least $k$.
Multiplication by $\ell$ is injective on $\mathcal A$ since it is
a domain. The image dimension
$\dim\mathcal W_n-\dim\mathcal W_{n-1}$ is consequently independent
of the line.

Choose a representative $F_*$ of a nonzero class in (4).
Its common projective zeros with $R$ are finite by coprimality.
Choose a line as above missing them all. The restrictions of
$F_*,R$ to this line are relatively prime binary forms. On the
binary polynomial ring modulo the restriction of $R$, multiplication
by the restriction of $F_*$ is therefore injective from degree $d$
to degree $n$. Both spaces have dimension $d$, by subtracting
the dimensions of the multiples of a degree $d$ binary form.
Thus this map is
surjective. Every product of $F_*$ by a degree $d$ form lies in
$\mathcal W_n$, and every binary form lifts to the plane. Hence
the displayed restriction from $\mathcal W_n$ has rank $d$.

Now use a line through $[z:w:1]$ avoiding the same two chart
origins and distinct from the curve if $d=1$. Its target also has
dimension $d$, and restriction is again surjective. Lifting the
class of $T^n$ gives a form taking value one at $[z:w:1]$.
This proves the claim without any assumption on the point's
multiplicity.

## 3. Coefficients and evaluation

Use the coefficients of $F,B_1,B_2$ in (3) for $j=n$ as
unknowns in a homogeneous linear system. Its rank satisfies
$s\le k(k+1)\le20d^4$. A spanning set of its kernel from
maximal minors has each vector of height with one at most
$$
                  s(2LB_*+\log s)\le60d^4 LB_* .
$$
Indeed the entries are zero, signed ones or signed coefficients
of $R$. Use the coefficient maximum at finite places and at most
$s!$ products per determinant at infinite places. For rank zero
take coordinate vectors. By §2 at least one such vector has
$F(z,w,1)\ne0$. Forming both differences in (3) gives for this
choice
$$
 H^+(F,F_1,F_2)\le60d^4 LB_*+2LB_*+
      \log\left(1+\binom{d+2}{2}\right)\le63d^4 LB_* .            \tag{5}
$$

Put $y=F(z,w,1)$. If $|z|\ge\max(1,|w|)$, then
$$
          z^d y=z^{n+d}F_1(w/z,1/z)
                 =\sum_{i+j\ge k} c_{ij}w^i z^{k-i-j} .
$$
The variable part of each term is at most one at finite places
and at most $16^{5d^2}$ at infinite places, since
$\deg F_1\le k-1+d\le5d^2$. This bounds the largest of
$|y|,|z^d y|,|w^d y|$. Use $F_2$ for dominant $w$, and $F$ when
both are bounded by one. Summing the local bounds from (5) gives
$$
 \begin{aligned}
 d H([1:z:w])
 &= H([y:z^d y:w^d y])\\
 &\le 63d^4 LB_*+5d^2\log16+\log\binom{5d^2+2}{2}
 \le 64d^4 LB_* .
 \end{aligned}
$$
The last two terms together are at most $25d^2$ and $LB_*\ge32$.
Dividing by $d$ gives (1).
