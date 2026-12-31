# The discriminant at a fully shared prime

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Let $x=c$ or $d$ be a large coefficient corner of a primitive
proper grid, $x=p^2q^2r$ with distinct primes. Suppose $q$ is
shared to exponent one and $r$ is fully shared on line $k$.
Sharing at $p$ is arbitrary. Use the
[oriented elements](README.md#1-the-free-power-and-the-signs)
in $K=\mathbf Q(\sqrt2)$. Orient the other two lines $i,j$
to have equal orders over $r$. When $k$ is a side take $j$
to be the diagonal. Put
$$
                 W=w_k,\qquad V=w_i/w_j,\qquad S=w_iw_j .
$$

**Result.** Either a quotient has denominator dividing $p^4$,
or the grid gives a projective slope of height $O(\sqrt q)$
on which one of $O(1)$ integral binary forms of degree 16 for
fixed $p$ takes a square value. Every form is geometrically
nonsquare modulo every prime $\ell\nmid 6p$. For arbitrary
strictly partial exponents §4 proves a genus bound and §5
classifies the geometric squares for general exponents.

## 1. The two discriminants

Both $W,V$ have zero orders over $r$. Choose the place over $q$
where $W$ has positive order $a$. Write $b$ for the order of $V$
there. For $b=0$ its denominator divides $p^4$, giving
$\mathcal B(p)$ grids for fixed $p$ by the
[fixed-denominator theorem](ratios.md). Otherwise set $n=|b|$.
The three absolute orders over $q$ are $1,2,2$, so
$$
                    (a,n)=(1,4),\quad (2,1),\quad (2,3).         \tag{1}
$$
Indeed $b$ is the difference of the other two signed orders.

Choose $t$ of norm one with order one at the chosen place,
order minus one at its conjugate and no other nonzero finite
orders. Write
$$
                     W=A t^a,\qquad V=B t^b.
$$
Then $N(A)=-1$, $N(B)=1$ and $A,B$ have finite orders
supported above $p$, of magnitudes at most 2 and 4 respectively.

Since $w-w^{-1}=2Z/x$, the identity
$z_1^2+z_2^2-z_3^2=x^2$ gives a signed sum of 6 for
$w^2+w^{-2}$, with positive signs on the two sides.
Thus for $k$ the diagonal or a side, respectively,
$$
 \begin{aligned}
 6+W^2+W^{-2}&=(V+V^{-1})(S+S^{-1}),\\
 6-W^2-W^{-2}&=(V-V^{-1})(S-S^{-1}).
 \end{aligned}
$$
The corresponding discriminants are
$$
 \begin{aligned}
 (6+W^2+W^{-2})^2-4(V+V^{-1})^2
    &=\big((V+V^{-1})(S-S^{-1})\big)^2,\\
 (6-W^2-W^{-2})^2+4(V-V^{-1})^2
    &=\big((V-V^{-1})(S+S^{-1})\big)^2 .
 \end{aligned}                                                 \tag{2}
$$
Each expression inside the final square changes sign under
conjugation because $V,S$ have norm one. Thus the applicable
discriminant is $2y^2$ for some $y\in\mathbf Q$.

Take $\sigma=1$ for the diagonal and $\sigma=-1$ for a side.
Put $U=\sigma A^2$, $C=\sigma B^{2\operatorname{sgn}(b)}$.
For an indeterminate $T$ write
$$
 \begin{aligned}
 F(T)={}&U^2T^{4a}+U^{-2}T^{-4a}
     +12(UT^{2a}+U^{-1}T^{-2a})+30\\
        &\hspace{25mm}-4(CT^{2n}+C^{-1}T^{-2n}).
 \end{aligned}                                                 \tag{3}
$$
Expanding (2) gives $F(t)=2y^2$ in both cases.

## 2. Coefficient comparison for a partially shared square

Work over an algebraically closed field of characteristic zero
or greater than three, with **arbitrary** nonzero $U,C$.
For each pair (1), $F$ has poles of order eight at zero and
infinity and no other poles. A rational square root would
therefore be Laurent with extreme exponents $4,-4$. Since
$F$ is even, its root is even or odd, hence even by its
leading term. Write the root as
$$
      H=h_2 z^2+h_1z+h_0+h_{-1}z^{-1}+h_{-2}z^{-2},
                       \qquad z=T^2.
$$

For $(1,4)$ and $(2,1)$, the coefficients at $z^{\pm3}$ in
$F$ vanish, forcing $h_1=h_{-1}=0$. This contradicts the
nonzero coefficient of $z$.

For $(2,3)$ choose $h_2=U$ by negating the root if needed.
Comparing at $z^{\pm4},z^{\pm3}$ gives
$$
       h_2 h_{-2}=\epsilon\in\{1,-1\},\qquad
                         h_1 h_{-1}=4\epsilon .
$$
The missing terms at $z^{\pm1}$ give
$$
          h_2h_{-1}=-h_0h_1,\qquad h_{-2}h_1=-h_0h_{-1}.
$$
Multiplication yields $h_0^2=\epsilon$, so the constant
coefficient requires $11\epsilon=30$. Also the second identity
gives $h_1^2=-4Uh_0$, whence the $z^2$ coefficient gives
$12U=-2Uh_0$. Thus $\epsilon=36$. For $\epsilon=1$ the
characteristic would have to divide both 19 and 35, and
for $\epsilon=-1$ both 41 and 37. This proves nonsquareness
in all the stated characteristics.

## 3. The integral form

As in the [free-prime argument](free-discriminant.md#an-integral-form-on-rational-slopes),
choose a totally positive generator $\pi=h+l\sqrt2$ of the
chosen prime over $q$ of norm $q$ and take
$t=\pi/\bar\pi$ with $1\le t<(3+2\sqrt2)^2$.
Then $h,l$ are coprime, $\max(|h|,|l|)\ll\sqrt q$, and
the projective slope determines $q=h^2-2l^2$.
Since $t,W,V$ and their reciprocals are absolutely bounded,
so are $A,B$ and their reciprocals. For fixed $p$ there are
$O(1)$ choices of $(A,B)$, by the bounded orders and the
spacing of positive norm-one units.

For each choice define
$$
  D(H,L)=2p^8(H^2-2L^2)^8
               F\!\left(\frac{H+L\sqrt2}{H-L\sqrt2}\right).
$$
The eighth power clears the Laurent denominators, $p^8$
clears the coefficient denominators and conjugation interchanges
the two summands at each pair of opposite exponents.
Thus $D$ is an integral binary form of degree 16 with
$D(h,l)=(2p^4q^4y)^2$, an integer square. For $\ell\nmid6p$
the coefficients $U,C$ remain nonzero upon reduction at any
place above $\ell$. Over $\overline{\mathbf F}_\ell$ the
substitution is an invertible fractional linear change and the
prefactor is a nonzero square in the function field. Hence
$D(H,1)$ is geometrically nonsquare by §2.

## 4. Genus for all strictly partial exponents

**Proposition.** Suppose $q$ occurs to exponent $d$ in $x$ and
is shared strictly partially. For $b\ne0$ the curve
$2y^2=F(T)$ in characteristic zero has at least eight branch
points over the $T$-line. Its smooth projective model therefore
has genus at least three. This uses only that $U,C$ are real
and have the same sign.

Indeed the absolute orders at $q$ are $d,d,e$ with $0<e<d$.
Thus $(a,n)=(e,2d)$ or $(d,d\pm e)$. In particular
$n\ne a,2a$. Write
$$
 g=\gcd(a,n),\quad m=a/g,\quad j=n/g,\quad M=\max(2m,j).
$$
Put $z=T^{2g}$, $X=Uz^m$, $Y=Cz^j$, and
$x_0=X+X^{-1}$, $y_0=Y+Y^{-1}$. Then
$$
 F(T)=f(z)=(6+x_0)^2-4(y_0+2),\qquad
             \frac{X^j}{Y^m}=\frac{U^j}{C^m}=:\kappa .
$$
The Laurent polynomial $f$ has $2M$ nonzero roots counted with
multiplicity, since $j\ne2m$. A pair $(X,Y)$ determines at most
one $z$ by coprimality. We bound the number of multiple roots.

At such a root, logarithmic differentiation gives
$$
  m(6+x_0)(X-X^{-1})=2j(Y-Y^{-1}).
$$
Squaring and using $f=0$ yields
$$
 (6+x_0)^2\left(4m^2(x_0^2-4)-j^2((6+x_0)^2-16)\right)=0 .
$$
The only possibilities are as follows.

* At $x_0=-6$ we have $Y=-1$, and $X=-3\pm2\sqrt2$.
  The two possible values of $|\kappa|$ are reciprocal and
  distinct, so at most one such root occurs.
* At $x_0=-2$ we have $(X,Y)=(-1,1)$ and $|\kappa|=1$.
  This excludes the preceding case.
* The remaining value is
  $x_0=2+12j^2/(4m^2-j^2)$. It is greater than 2 for $j<2m$
  and less than $-10$ for $j>2m$. Hence $X$ is real,
  and $Y$ is positive since $y_0>2$. For each of the two choices
  of $X$, the derivative fixes $Y-Y^{-1}$, hence $Y$.
  The two possible pairs are reciprocal, so if both occur
  then $\kappa=\pm1$.

Every multiple root is double. For the first two cases substitute
$z=z_0\exp(s)$ formally at the root. The quadratic coefficients
of $f$ are respectively $32m^2+4j^2$ and $-8m^2-4j^2$.
In the third case the displayed polynomial in $x_0$ has a
simple zero there and $z\,dx_0/dz\ne0$. A root of $f$ of order
at least three would make that polynomial vanish to order at
least two, since its derivation only used $f$ and $zf'$.

Thus there are at most three double roots, giving at least four
simple roots if $M\ge5$. For $M=4$ the reduced pairs $(m,j)$
are $(2,1),(2,3),(1,4)$. Three double roots would require the
second case and both pairs of the third case. For $m=2$ this
is impossible since $\kappa=-1$ in the second case and is
positive in the third. For $(1,4)$ it would require $\kappa=1$,
so $Y=X^4$, whereas the third case gives $x_0=-14$, $y_0=14$,
contradicting $y_0=x_0^4-4x_0^2+2$.
Finally $M=3$ leaves only $(1,3)$. Here $\kappa=U^3/C>0$
and the last two cases both have negative $\kappa$, giving
at most one double root. No smaller $M$ occurs.

Each of the at least four simple roots in $z$ gives $2g$
simple roots in $T$. This proves the branch count and the
genus assertion by Riemann–Hurwitz.

In particular, for fixed exponents and fixed $p$, with $r$
fully shared as above, each of the finitely many coefficient
choices gives only finitely many $t\in K$ by
[Faltings' theorem](https://link.springer.com/article/10.1007/BF01388432).
The normalization in §3 fixes $q$ from $t$. Given $W,V$,
§1 determines $S$ up to at most two choices, since
$V\ne1$ and all three elements are positive. The positive
$w_i,w_j$ then follow from $w_i^2=SV$ and $w_j^2=S/V$.
Primitivity fixes the scale. This gives finiteness without
an effective height bound.

## 5. Uniform nonsquareness with arbitrary exponents

**Proposition.** Over any algebraically closed field of
characteristic zero or greater than seven, for arbitrary
nonzero $U,C$ and positive integers $a,n$, the expression (3)
is a rational square if and only if
$$
                 n=a,\qquad C/U=3\pm2\sqrt2 .                  \tag{4}
$$
Thus §2 extends to every strictly partial $q$ with $b\ne0$
after omitting at most the additional characteristics 5 and 7.
Even when $n=a$ in characteristic zero, (4) forces
$V^{\operatorname{sgn}(b)}/W=B^{\operatorname{sgn}(b)}/A$
to be a unit in $K$, since its square is $C/U$. At any
strictly partially shared prime the orders have magnitudes
$d',d',e'$ with $0<e'<d'$. No signed sum of these three
magnitudes vanishes, ruling out the unit.

**Proof.** We may divide $a,n$ by their gcd. Indeed the
reduced expression has even orders at zero and infinity,
so if it is nonsquare it has a nonzero root of odd order.
Substituting a power of $T$ preserves odd multiplicity there,
since the inseparability degree is odd. We can also rescale
$T$ to make $U=1$, replacing $C$ by a nonzero constant.
For $n=a$ the new $C$ is the original $C/U$.

### Exponent restrictions

Any rational square root $H$ must be Laurent. If $n<a$,
the expansion from infinity through the constant term is
$T^{2a}+6$ up to sign. The expansion from zero gives
$T^{-2a}+6$ with the same sign. This leaves no term of
$H^2$ at $T^{2n}$.

For $n=2a$ the reduced pair is $(1,2)$. With $z=T^2$,
$$
     F=(1-4C)z^2+12z+30+12z^{-1}+(1-4/C)z^{-2}.
$$
The extreme coefficients cannot both vanish. If one vanishes
the two extreme exponents of $H$ in $T$ have opposite parity,
impossible since $F$ is even. Otherwise $H=Lz+h+R/z$.
The coefficients at $z^{\pm1}$ give $2Lh=2Rh=12$, hence
$L=R$ and $C=\pm1$. Neither $L^2=-3$ nor $L^2=5$ gives
$36/L^2+2L^2=30$ in the stated characteristics.

For $n=a$ we have the reduced pair $(1,1)$ and
$H=z+h+\epsilon/z$, $\epsilon=\pm1$. Then
$$
          h=6-2C=\epsilon(6-2/C),\qquad h^2+2\epsilon=30 .
$$
The sign $+1$ would give $C=\pm1$ and a constant term of
18 or 66. The sign $-1$ is equivalent to $C+1/C=6$ and
gives the required square, proving (4) in this case.

Now suppose $n>a$ and $n\ne2a$. Put $d=|2a-n|$.
We first show that $d\mid a$, so $d=1$ by coprimality.

* If $n<2a$, the positive exponents of $H$ are all congruent
  to $2a$ modulo $2d$. Indeed the upper expansion through the
  constant is obtained from
  $T^{2a}\sqrt{1-4CT^{-2d}+12T^{-2a}}$ up to sign, expanding
  the square root from 1. The negative exponents are congruent
  to $-2a$ by the expansion at zero. If $d\nmid a$, the constant
  of $H$ is $\pm6$ and its coefficient at $2a-2d$ is nonzero.
  In $H^2$ only their cross term can contribute at $2a-2d$,
  since sums of two positive exponents are $4a\bmod 2d$ and
  mixed sums are $0\bmod 2d$. This contradicts (3).
* If $n>2a$, the nonnegative exponents of $H$ are all
  $n\bmod 2d$. Indeed the top two exponents of $F$ differ
  by $2d$ and the next gap from the top is $2n-2a>n$.
  The negative exponents are $-n\bmod2d$. Thus the term
  at $2a$ in $H^2$ requires $2a\equiv0$ or $2n\bmod2d$,
  either of which implies $d\mid a$.

### A bound on the reduced pair

Write $m=2a$, so $n=m\pm1$. Put $X=T^m$,
$Y=\sqrt C\,T^n$. Then $F$ factors as
$$
 J_\pm=6+X+X^{-1}\pm2(Y+Y^{-1}),\qquad F=J_+J_- .
$$
Each factor has $2\max(m,n)$ nonzero roots with multiplicity.
They have at most four common roots, since there
$X+X^{-1}=-6$, $Y+Y^{-1}=0$, and $(X,Y)$ determines $T$.

For each factor $J$ the sum of $e-1$ over its roots of
multiplicity $e$ is at most four. First suppose both $m,n$
are nonzero in the field. At a multiple root, $J=TJ'=0$
determines $Y+Y^{-1}$ and $Y-Y^{-1}$ from $X$, hence also
$T$. Moreover the Laurent polynomial
$$
      m^2(X-X^{-1})^2-n^2\big((6+X+X^{-1})^2-16\big)
$$
vanishes to order at least $e-1$ there, by eliminating $Y$
from $J,TJ'$ by squaring. Indeed with $\partial=T\,d/dT$ the
displayed polynomial is $(\partial J_+)(\partial J_-)-n^2J_+J_-$.
The map to $X$ is unramified there.
This polynomial has at most four roots counted with multiplicity,
since its coefficient of $X$ is $-12n^2\ne0$.
If one exponent vanishes in the field, $TJ'=0$ instead
forces the other monomial to be $\pm1$, giving at most four
pairs. These zeros of $TJ'$ are simple, so the repeated
roots of $J$ are double. This proves the bound in all cases.

If $F$ is a square, the odd-multiplicity roots of $J$ are
common roots. Since $e\le2(e-1)$ for $e\ge2$, we obtain
$$
              2\max(m,n)\le4+2\cdot4=12.
$$
Equality requires four common roots. The remaining pairs
$(a,n)$ are $(1,3),(2,3),(2,5),(3,5)$.

### The four pairs

The pair $(2,3)$ is covered by §2.

For $(1,3)$ the odd square root would be
$H=L T^3+B T+D T^{-1}+R T^{-3}$.
Then $L^2=-4C$, $R^2=-4/C$, $LR=4\epsilon$ for
$\epsilon=\pm1$, and $B=1/(2L)$, $D=1/(2R)$.
The constant term requires $65\epsilon=240$, leaving only
characteristic 61 with $\epsilon=-1$. At exponents $\pm2$
we need
$$
           -1/(16C)+C=12,\qquad -C/16+1/C=12.
$$
Subtraction gives $C=\pm1$, neither of which works.

For $(2,5)$ the terms of the root from the two ends must be
$$
 H=L T^5+\frac{T^3}{2L}-\frac{T}{8L^3}
       -\frac{T^{-1}}{8R^3}+\frac{T^{-3}}{2R}+R T^{-5},
                    \qquad LR=4\epsilon,\quad\epsilon=\pm1 .
$$
The constant gives $16641\epsilon=61440$.
The missing terms at $\pm2$ give
$127L^8=127R^8=-8\epsilon$ by expansion.
Multiplying yields $4064^2=1$. Since
$$
     \gcd(4064^2-1,(61440-16641)(61440+16641))=51 ,
$$
only characteristic 17 remains, with $\epsilon=-1$ and
$L^8=1$. The coefficient at 4 is then
$-L/(4R^3)-1/(8L^4)=3L^4$, which cannot equal 12.

For $(3,5)$ the upper expansion through the constant is
$T^6-2CT^4-2C^2T^2+6-4C^3$. At zero the corresponding
expression uses $T^{-1},C^{-1}$ and a sign $\epsilon$.
Thus the constant $h$ of $H$ satisfies
$$
      h=6-4C^3=\epsilon(6-4/C^3),\qquad h^2+18\epsilon=30 .
$$
For $\epsilon=-1$ one obtains $h^2=20$, impossible.
For $\epsilon=1$ one has $C^3=\pm1$, so $h^2+18$
is 22 or 118, leaving only characteristic 11.
But four common roots would require both solutions
$\rho,\rho^{-1}$ of $\rho+\rho^{-1}=-6$ to occur with
$Y^2=-1$. Since $X^5/Y^6$ is fixed, this forces
$\rho^{10}=1$. In characteristic 11 the quadratic has
nonsquare discriminant $32$, hence Frobenius interchanges
the two roots and $\rho^{12}=1$. This would give
$\rho=\pm1$, impossible. This finishes the classification.
