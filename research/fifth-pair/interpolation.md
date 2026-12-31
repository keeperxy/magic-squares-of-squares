# Verification of the first-order directions at 19

This gives the algebra behind [directions.gp](directions.gp) for
the [fifth-pair proof](README.md). All polynomial computations
are over $R=\mathbf Z/19^2\mathbf Z$ unless specified otherwise.
The curve $C$ is smooth over this ring. Set $I=\infty_++\infty_-$.

## 1. A chart and its addition law

A monic polynomial $u$ of degree eight and a polynomial $v$ of
degree below eight with $v^2\equiv f\bmod u$ describe the finite
divisor $E(u,v)$ given by $u=0,\ y=v$. We use the class
$$
                 [E(u,v)-4I] .
$$
The program checks that $v$ is invertible modulo $u$ after
reduction at 19. Thus $x$ is étale on the support and the
equations describe an effective relative Cartier divisor of
degree eight. Intermediate divisors need not be reduced.
The same notation works for other degrees.

For two pairs first form the union with multiplicity,
represented by $(U,V)$. For coprime abscissas modulo 19, use
the Chinese remainder theorem. For a double use
$$
 U=u^2,\qquad V=v+u\left(\frac{f-v^2}{u}\,(2v)^{-1}\bmod u\right).
$$
All inversions are checked over $R$. In both cases $U$ has
degree 16. Find polynomials $b,w$ of degrees at most 3 and 12
satisfying $w\equiv bV\bmod U$. In the certificate $b$ is
formed by the signed maximal minors of the three-by-four matrix
taking $b$ to the coefficients of degrees 13 through 15 of
$bV\bmod U$. The asserted congruence and degree bounds are
checked directly.

The function $w-by$ is a section with pole bound $12I$.
The certificate requires
$$
                 w^2-fb^2 = c\,Uq
$$
with $c$ a unit and $q$ monic of degree eight. In particular
the two leading coefficients at infinity of $w\pm by$,
after clearing the pole bound, are units. The certificate
also requires $b$ invertible modulo $Uq$, and $w$ invertible
modulo $q$. Thus on the zeros of $w-by$, its conjugate is a
unit and the equation selects the branch $y=w/b$. This
gives the equality of divisors
$$
            \operatorname{div}(w-by)+12I=E(U,V)+E(q,w/b).
$$
It holds even when the abscissas overlap, since on that
branch the product $Uq$ adds the two Cartier divisors.
Conjugate points above the same abscissa sum to a fiber
linearly equivalent to $I$. Hence the sum of the two input
classes is represented by $(q,-w/b\bmod q)$.

A split is discarded if a required chart condition fails.
For multiplication the program caches the computed multiples
and tries nearby additive decompositions of each positive
integer, always into two smaller positive integers. Only
successful interpolation identities are used in the result.
There is no assumption that the chart contains every class.

## 2. The auxiliary divisor

Small input classes can lie outside this chart. The script
specifies a fixed auxiliary class $B=[E(u,v)-4I]$ over $R$.
For a finite degree-two divisor $D+I$, interpolate its union
with $E(u,v)$, of total degree ten, by $y=w$ with
$\deg w\le9$. Use precisely the preceding residual calculation
with $b=1$ and pole bound $9I$. The result is $B+D$.
For $D_0$ the degree-two scheme at $(0,16)$ has equation
$y\equiv16+80x\bmod x^2$ since $f'(0)=2560$.

For $D_\infty=2\infty_+-I$ choose $w\equiv v\bmod u$ with
leading terms $x^9+5x^8$. They agree with the positive expansion
of $y$ at infinity, so that $\operatorname{div}(w-y)+9I$
contains $2\infty_+$. The degree-eight residual check on
$(w^2-f)/u$ forces the multiplicity to be exactly two.
This again returns $B+D_\infty$.

## 3. Extracting a direction

For each input $A=B$ or $A=B+D$, the certificate computes
$(N+1)A$ with $N=11359051376$ and checks that its representative
$(u',v')$ is identical to $(u,v)$ for $A$ modulo 19.
It follows that $NA$ is in the kernel of reduction. We do
not require $N$ to be the order of the full reduced group.

The certificate checks that $\bar u$ is separable over
$\mathbf F_{19}$. Work after an unramified splitting extension
and pair the roots by their reductions. At a root $\alpha$
of $\bar u$ the displacement in $x$, divided by $19$, is
$$
        -\frac{\Delta u(\alpha)}{\bar u'_{\!x}(\alpha)},\qquad
        \Delta u=(u'-u)/19\bmod19 ,
$$
where $\bar u'_{\!x}$ denotes the derivative of the **original**
reduced polynomial. The branch matches by the equality of $v$
and $v'$ modulo 19. Under the usual identification of invariant
differentials of the Jacobian with forms on $C$ by the Abel
map, the $j$-th coordinate of the tangent vector of $NA$ is
therefore
$$
 -\sum_{\bar u(\alpha)=0}
     \frac{\alpha^{j-1}\Delta u(\alpha)}
          {\bar v(\alpha)\bar u'_{\!x}(\alpha)}
  =-[x^7]\left(x^{j-1}\Delta u\,\bar v^{-1}\bmod \bar u\right).
$$
The last equality is Lagrange interpolation. This is exactly
the coefficient extraction in the script. Subtracting the
direction computed for $B$ from that computed for $B+D$
gives the direction of $ND$. All calculations on the auxiliary
class take place in $J(R)$. A rational lift of $B$ is unnecessary.
