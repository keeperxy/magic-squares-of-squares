# Lifting a non-pure class at 41

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

We construct the covering $B$ used in the
[aligned calculation](aligned.md) and evaluate the product there
in equation (4) for $h=h_2$. The comparison below only requires
tangents to two conics over $K$ and two more over quadratic
extensions of $K$. The [certificate](intermediate.gp) uses the
[stored data](data.gp).

## 1. A covering of degree eight

Let $\beta=C+\mathrm i E_1$ and $M=C^2+E_1^2$ be as in
[the aligned calculation](aligned.md#2-the-possible-classes).
On its two-covering
$$
         M z^2=\beta(u+\mathrm i v)^2+U(1+\mathrm i)s^2
$$
the two equations are
$$
       A_j(u^2-v^2)+2B_j u v=m_j l_j^2,\qquad j=1,2,
$$
with data
$$
\begin{array}{c|rrrrr}
  j&A_j&B_j&M_j=A_j^2+B_j^2&m_j&l_j\\\hline
  1&E_1&C&M&-U&s\\
  2&C-E_1&-C-E_1&2M&M&z .
\end{array}
$$
Use the triples $(X,Y,Z)$ in the data for each row, which satisfy
$X^2-M_jY^2=A_j m_j Z^2$. The tangent of that conic is
$$
        L_j=Xu+\frac{B_j X-M_j Y}{A_j}v-m_j Zl_j.
$$
Parametrize the conic by $g_j(x,y)=(u,v,l_j)$ with
$$
\begin{aligned}
 p&=(x^2+M_jy^2)/2,\qquad q=xy,\\
 A_j u+B_j v&=(Xp-M_jYq)/(m_j Z^2),\\
 v&=(Yp-Xq)/(m_j Z^2),\\
 l_j&=(M_j y^2-x^2)/(2m_j Z).
\end{aligned}
$$
Then $L_j(g_j)=x^2$ and
$$
        Y(A_j u+B_j v)-Xv=A_jxy.                              \tag{1}
$$
The identities follow using the triple equation.

Take $c$ from the vector `c41` in the data. Define $B$ in
$\mathbb P^3$ with coordinates $(x,y,z',t')$ by the equality of
the first two components of
$$
                         g_1(x,y),\qquad c\, g_2(z',t').
$$
Reading the two remaining components as $s,z$ maps $B$ to the
two-covering above. Neither block of coordinates can vanish, since
$u=v=0$ would give the zero vector on either conic. Geometrically
this map has degree two, with the two preimages differing by a
sign on one block. By (1) its function field is obtained by
adjoining $\sqrt{L_2/(cL_1)}$.

The divisor of $L_2/L_1$ is twice a divisor of class $T=(0,0)$
on $E$. Indeed the tangencies cut double fibers for the projections
omitting $s$ and $z$. The composition of the two sign changes
negates those coordinates, equivalently the two nonrational root
coordinates, and is translation by $T$. See
[the pure isogeny calculation](../hadamard/pure-isogeny.md#2-why-both-conics-suffice).
Thus this is the connected étale double cover corresponding to
$\hat\phi$. More explicitly, after identifying the two-covering
geometrically with $E$, the square root gives the same extension
as $\sqrt{x_E}$ because the half-divisor classes agree. This
extension is the one from $\hat\phi$ by its abscissa formula.
The composite is geometrically $\psi=2\hat\phi$. Any two
identifications over the target differ by a translation in
$\ker\psi$, giving a class $\eta$ mapping to $\beta$ as required.
Smoothness also follows directly from the four distinct singular
members of the pencil described next.

## 2. The four tangent planes

Put $L=K(\sqrt{205})$, $J_*=K(\sqrt{410})$ and
$H=K(\sqrt2)$. They are the three quadratic subfields of
$V=K(\sqrt{205},\sqrt2)$, with
$\sqrt{410}=\sqrt{205}\sqrt2$. These degrees are verified in
[aligned.gp](aligned.gp). Choose $r_1=m\sqrt{205}$,
$r_2=m\sqrt{410}$, where the stored $m$ has $205m^2=M$.

Project the two equations of the pencil along
$\ell_j=A_j u+(B_j-r_j)v$. In block $j$ this gives
$k(x+r_jy)^2$, where here $(x,y)$ denote the variables of that
block. In the opposite block write the result as
$Pz'^2+2Qz't'+R_*t'^2$. Thus, with $c_1=c,c_2=1/c$,
the singular quadric is the cone
$$
     k(x+r_j y)^2=c_j(Pz'^2+2Qz't'+R_*t'^2).
$$
The certificate checks the substitutions and rank three. A
stored linear form
$$
             \Lambda_j=a(x+r_j y)+b z'+d t'
$$
is checked as a tangent plane by the dual conic equation
$$
       c_j(PR_*-Q^2)a^2=k(R_*b^2-2Qbd+Pd^2).
$$
The terms in block $j$ are always stored first.

The four singular members, in order $\ell_1,\bar\ell_1,\ell_2,
\bar\ell_2$, have parameters
$$
       p_1,p_2=\frac{-C\pm r_1}{E_1},\qquad
       p_3,p_4=\frac{C+E_1\pm r_2}{C-E_1}.
$$
Indeed these are the roots of the two binary forms in $u/v$.
They are pairwise distinct. The determinant
$A_1B_2-A_2B_1=-M$ prevents a common root, and each discriminant
is nonzero. Hence the determinant of the pencil has four simple
roots. This also proves smoothness, since a singular point of the
intersection would be a vertex lying on the other quadric,
making the corresponding pencil root multiple.

Denote the degree-two half-divisor classes of the four tangent
sections by $D_1,D_2,D_3,D_4$. For a rank-three cone the tangent
plane cuts a double ruling, so twice each class equals the
hyperplane class $\mathcal H$. Their differences on
$\operatorname{Pic}^0(B)=E'$ satisfy
$$
              D_2-D_1=T',\qquad D_3-D_1=(R,0),
              \qquad D_4-D_1=(\bar R,0).                      \tag{2}
$$
Here is the identification including the order of the last two.
Geometrically the pencil is the quotient of
$\operatorname{Pic}^2(B)$ by $D\mapsto\mathcal H-D$. Indeed for
$D\ne\mathcal H-D$ the two degree-two linear systems give the
rulings of a unique smooth quadric in the pencil. Their products
span the four hyperplane sections, since the kernel of
multiplication is $H^0(\mathcal H-2D)=0$ by the base-point-free
pencil sequence. Conversely a smooth quadric gives precisely
these two rulings. At $\mathcal H=2D$ the three symmetric products
give the rank-three cone with ruling $D$. Equivalently the rational
map from the quotient to the pencil is generically one-to-one
and hence an isomorphism of projective lines in characteristic
zero. The cones give its four branch values for the double cover.

With $D_1$ as origin the quotient map thus differs from the
abscissa on $E'$ by a projectivity. The difference $D_2-D_1$
is rational and nonzero, so equals $T'$. The abscissa on the
pencil is therefore proportional to $(p-p_2)/(p-p_1)$.
The ratio at $p_3,p_4$ is
$$
 \frac{(p_3-p_2)(p_4-p_1)}{(p_3-p_1)(p_4-p_2)}
   =\frac{1-\sqrt2}{1+\sqrt2}=\frac R{\bar R}.
$$
This proves (2).

## 3. Comparing products by norms

Suppose the isomorphism $f:B\to C_\gamma$ in
[the global comparison](aligned.md#3-an-extra-local-half-and-a-global-comparison)
exists. On $C_\gamma$ use the functions $F_R$ of equation (4)
there and $F_0=N_{H/K}F_R$. Their half-divisor classes are $(R,0)$
and $T'$ respectively. The isomorphism $f$ acts by negation on
the Jacobians, which fixes two-torsion.

Divide both $\Lambda_j$ by a common linear section over $K$,
writing $l_j$ for these functions. By (2),
$$
        l_1l_2 \equiv f^* F_R\quad\text{over }V,\qquad
        N_{L/K}l_1 \equiv f^* F_0\quad\text{over }K,           \tag{3}
$$
where $\equiv$ allows squares of functions and constant factors
in the indicated field. Indeed the respective half-divisors have
the same class, and a geometrically principal rational divisor
is principal over its field of definition by Hilbert 90.

Take $h=h_2=a+b\sqrt2$, $n=N_{H/K}h$. The stored witness
$g_1=x+y\sqrt{205}$ satisfies $N_{L/K}g_1=n$ and $t=2(x+a)\ne0$.
Put
$$
       g_2=\frac{2(n+ax-by\sqrt{410})}{n},\qquad
       p=1+h/g_1.
$$
Multiplication gives
$$
    N_{V/L}p=t/g_1,\qquad N_{V/J_*}p=g_2,\qquad
    N_{V/H}p=th/n .
$$
In particular $N_{L/K}g_1\,N_{J_*/K}g_2=t^2$.

Use a common family of local points $B_u$ over $K$. For every
expression in brackets in (4), first combine **all** the Hilbert
symbols over each place $u$ of $K$, using all places of each
indicated field above $u$, and only then multiply over $u$.
In particular the two tangent evaluations on the left form
one local factor. Their common linear denominator cancels by
$N_{L/K}g_1\,N_{J_*/K}g_2=t^2$. Section 4 proves finite support
for the combined product. Constants in (3) disappear by
reciprocity. The norm formula gives
$$
\begin{aligned}
 [g_1,l_1]_L[g_2,l_2]_{J_*}
    &=[p,l_1l_2]_V[t,N_{L/K}l_1]_K\\
    &=[th/n,f^*F_R]_H[t,f^*F_0]_K\\
    &=[\bar h,f^*F_R]_H.
\end{aligned}                                                 \tag{4}
$$
In the last step $F_0=N_{H/K}F_R$ and $h/n=1/\bar h$.
All equalities can first be evaluated off the zeros and poles
of the functions in use. The products extend locally by continuity
because the paired functions in (3) have even divisors. Thus
the left side evaluates exactly the quantity needed in the
[second test](aligned.md#4-testing-the-comparison).

## 4. Local points and verification

The code [intermediate.gp](intermediate.gp) first checks the
construction and the two tangent equations. It then applies the
following rules.

**Real places.** Choose a rational $y$ near $1/\sqrt M$ and
evaluate $g_1(1,y)=(u,v,s)$, using the parametrization in §1.
Set
$$
 q=\big((C-E_1)(u^2-v^2)-2(C+E_1)uv\big)/M,\qquad z=\pm\sqrt q .
$$
Here $q>0$. Choose the positive sign if possible, with the
condition $L_2(u,v,z)/c>0$. The second block of coordinates is
$$
 z'=\sqrt{L_2(u,v,z)/c},\qquad
 t'=\frac{Y(A_2u+B_2v)-Xv}{A_2 c z'}
$$
by (1) for row two. The same rational choice and sign rule are
used for all extensions of each real place. The rational choices
are stored explicitly. The inequalities and the signs of the tangents
are certified over the rationals. Multiplication by $z'$ reduces
a tangent sign to the sign of $a+b\sqrt q+d z'$. Comparing
squares for terms of opposite signs leaves a single square root,
handled the same way. Signs in the base field of this calculation
are checked by rational isolating intervals.

**Exceptional finite places.** Include the support of
$2,C,E_1,C-E_1,M,U,c$, all denominators in the two linear
transformations from $(x^2,y^2,2xy)$ to conic coordinates and
their inverses, and the primes below odd orders of either test
element. The result has 21 places over
$$
        2,5,7,13,17,31,41,619,811,1069,1931,6151,138647,599303.
$$
The local search proposes a primitive quadruple. Each defining
quadratic is scaled to be integral and primitive. At the dyadic
place include also the equation $s=0$ from the first block, so
the point on the two-covering maps to $O$. Let $w$ be the least
valuation of the residuals and $a$ the least valuation of a
maximal Jacobian minor. The checker verifies $w>2a+8$.
Fixing the unused variables, multivariate Hensel gives a true
point congruent to the proposed one modulo the $(w-a)$th power
of the maximal ideal. Indeed Newton correction via the adjugate
has that precision, the new residual has order at least
$2(w-a)$ and the chosen determinant keeps order $a$.

For each place above this one, let $e$ be the relative ramification
index, $\nu$ its normalized valuation and $b$ the least valuation
of the coefficients of the tangent. Its value $l$ on the proposed
quadruple is checked to satisfy
$$
                  \nu(l)+2\nu(2)< b+e(w-a).
$$
Its square class is therefore determined. The local degree sum
for the places used above each base prime is checked to be two.

**All other finite places.** The two parametrizations and their
inverses are integral, and $c$ is a unit. The two maps to $(u:v)$
are separable double covers with disjoint simple branch pairs
by the determinant calculation in §2, valid in the residue field.
Thus the four pencil roots remain distinct, and $B$ has good
reduction. The reduced curve is a smooth geometrically connected
genus-one curve, so has a finite-field point by the Hasse bound
and a local lift by Hensel. In the singular cone the three
projected coordinates remain primitive on a primitive point,
as the vertex is off the curve. The cone is a smooth conic in
these three coordinates after projection. Indeed the parametrizing
matrices are invertible, the coefficient of the squared linear
form is a unit, and disjointness of the branch pairs keeps the
other block nonsingular.

After removal of its content, each tangent therefore has even
order on a primitive point, by the double intersection on this
smooth conic. For example a primitive tangent comes from a
primitive conic point under the unimodular polar matrix. The
intersection divisor on the integral conic is twice that section
with no vertical component. The test element has even order,
so only odd orders of the tangent content ideal can contribute.
The code factors this ideal and uses the residue character of
the unit part of the test.

For the first tangent the products over exceptional odd, dyadic,
exterior and real places are $(+,+,+,+)$. For the second they
are $(+,-,+,+)$. Their total in (4) is $-1$.
