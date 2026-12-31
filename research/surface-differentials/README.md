# The surface as a symmetric divisor in a cube of a CM elliptic curve

**2026-12-31. AI-generated proposed proofs, unrefereed.** The
existence of a proper rational square remains open. Nothing here
uses a search, a cutoff or a bound on the height.

Use the coefficient grid of the [surface approach](../surface-approach/README.md):
$V\subset\mathbf P^8$ is the surface of the nine roots $X_{ij}$,
$-1\le i,j\le1$, with
$$
 X_{ij}^2=E+iA+jB .
$$
Here $E,A,B$ are the quadrics $E=X_{00}^2$,
$A=(X_{10}^2-X_{-1,0}^2)/2$, $B=(X_{01}^2-X_{0,-1}^2)/2$, and
$\pi:V\to\mathbf P^2$, $X\mapsto(E:A:B)$, is the $(\mathbf Z/2)^8$
cover branched on the nine lines $\ell_{ij}=E+iA+jB$. A point is
proper if the nine squares are nonzero and distinct. A proper point
has $E\,A\,B\ne0$. Call the three cells with fixed $i$ the
**$B$-progressions** (they have step $B$) and the three cells with
fixed $j$ the **$A$-progressions**. The transpose $(i,j)\mapsto(j,i)$
is an automorphism of $V$ exchanging the two kinds.

Throughout, $\mathcal E$ is the curve $y^2=x^3-x$ over
$\overline{\mathbf Q}$, with $[i](x,y)=(-x,iy)$, so
$\operatorname{End}\mathcal E=\mathbf Z[i]$. Put
$\phi(P)=x(2P)$, a function of degree 8 with double poles exactly
on $\mathcal E[2]$. Over $\mathbf Q$ use $\mathcal E_B:y^2=x^3-B^2x$.

## Results

1. **An abelian model.** Let
   $$
    W=\overline{\{(P_{-1},P_0,P_1)\in(\mathcal E\smallsetminus\mathcal E[2])^3:
         \ \phi(P_{-1})+\phi(P_1)=2\phi(P_0)\}}\subset\mathcal E^3 .
   $$
   Then $W$ is an irreducible surface, numerically equivalent to
   $8\Theta$ for $\Theta=\sum_k\operatorname{pr}_k^*(O)$, so
   $W\cdot\Theta^2=48$. An explicit morphism
   $\Psi:W^\circ\to V\smallsetminus\{B=0\}$ identifies $V$
   birationally with $W/[-1]$. Over $\mathbf Q$ the twist
   $W_B\subset\mathcal E_B^3$ plays the same role for the rational
   points whose step $B$ lies in a fixed square class. The pointwise
   statement is the classical Robertson description recalled by
   [Bremner][Br]. The surface-level model and everything below are,
   as far as we can tell, not in the archive.
2. **Explicit differentials.** The canonical forms of $V$ are the
   forms $\Omega_G$ for ambient cubics $G$ (see §2). For the product
   $C_m=X_{m,-1}X_{m,0}X_{m,1}$ along a $B$-progression,
   $$
    \Psi^*\Omega_{C_m}=\pm\frac{16}{c_{ik}}\,\omega_i\wedge\omega_k ,
    \qquad\{i,k,m\}=\{-1,0,1\},\ i<k,
   $$
   with $\omega_i=\operatorname{pr}_i^*\,dx/2y$, $c_{-1,0}=c_{0,1}=1$
   and $c_{-1,1}=2$. So the three $B$-progression products are the
   restrictions of the **translation-invariant** two-forms on
   $\mathcal E^3$. They are pulled back from the Kummer surfaces
   $(\mathcal E\times\mathcal E)/\pm1$ obtained by forgetting one
   progression. The transpose gives the same for the three
   $A$-progression products. These six canonical forms are linearly
   independent.
3. **Theorem A (the Ueno locus).** The translates of positive-dimensional
   abelian subvarieties contained in $W$ are exactly **144 elliptic
   curves**. On 48 boundary curves two coordinates are fixed in
   $\mathcal E[2]$ and one is free. The other 96 curves meet $W^\circ$
   and have the following parametrizations.
   $$
   \begin{aligned}
   &\{(Q,\,c,\,\epsilon iQ+t)\},&& 2c=(0,0),\ \epsilon=\pm1,\ t\in\mathcal E[2]
     &&\text{(32 curves, over } E=0),\\
   &\{(\epsilon Q+t,\,Q,\,\epsilon' Q+t')\},&&\epsilon,\epsilon'=\pm1,\ t,t'\in\mathcal E[2]
     &&\text{(64 curves, over } A=0).
   \end{aligned}
   $$
   No proper point lies over these loci.
4. **Corollary B (unconditional finiteness in each step class).**
   For each $d\in\mathbf Q^\times$ there are only finitely many proper
   points of $V(\mathbf Q)$ with $B/E\in d\,\mathbf Q^{\times2}$, and
   likewise with $A/E\in d\,\mathbf Q^{\times2}$. The proof uses
   Faltings' theorem on subvarieties of abelian varieties and
   Theorem A only, not Bombieri–Lang, Lavault's work or the abc
   library behind the [general height bound](../global-height/).
5. **Corollary C (a count exponential only in a rank).** There is an
   absolute constant $c$ such that the number of proper points of
   $V(\mathbf Q)$ with step classes $[A/E]=d'$, $[B/E]=d$ is at most
   $$
    c^{\,1+3\min(\operatorname{rk}\mathcal E_{d}(\mathbf Q),\
                   \operatorname{rk}\mathcal E_{d'}(\mathbf Q))} .
   $$
   Here $\mathcal E_d:y^2=x^3-d^2x$ is the congruent number curve
   of $d$. The bound does not depend on the height or on the
   factorization of the center.
6. **Theorem D (low-genus curves).** Let $\Gamma\subset V$ be an
   irreducible curve with $\pi(\Gamma)$ different from the three
   lines $E=0$, $A=0$, $B=0$. Let $r_B(\Gamma)$ be the number of
   points of the normalization at which $B/E$ has odd order.
   Equivalently, the number of points at which the two hyperplanes
   $X_{01}=\pm X_{0,-1}$ meet the normalization with odd total
   multiplicity. Define $r_A$ with $X_{10}=\pm X_{-1,0}$. Then
   $$
    g(\Gamma)=0\ \Rightarrow\ r_A,r_B\ge6,\qquad
    g(\Gamma)=1\ \Rightarrow\ r_A,r_B\ge2 .
   $$
   In particular every rational curve of this kind has degree at
   least 3 in $\mathbf P^8$.

Under the Bombieri–Lang conjecture for $V$, which is of general
type, all but finitely many rational points lie on finitely many
curves of geometric genus 0 or 1. Theorem D constrains exactly these
curves. On any curve, each square class of $B/E$ still contributes
only finitely many proper points, by Corollary B.

## 1. The abelian model

**The genus-one curve of a progression.** For $j\in\{-1,0,1\}$ put
$e_j=-j$ and, with $e',e''$ the other two roots of $x^3-x$,
$$
 s_j(P)=\frac{(x-e_j)^2-(e_j-e')(e_j-e'')}{2y} .
$$
Then, identically on $\mathcal E$,
$$
 s_j(P)^2=\phi(P)+j,\qquad y(2P)=s_{-1}(P)s_0(P)s_1(P),
 \qquad \phi([i]P)=-\phi(P),\qquad \phi(P+T)=\phi(P)\ (T\in\mathcal E[2]).
 \tag{1}
$$
The first is the classical duplication identity behind 2-descent.
The second fixes the sign of the product. The third holds because
$x\circ[i]=-x$ and $[i]$ commutes with $[2]$. The fourth because
$2T=O$. [identities.py](identities.py) checks all four symbolically,
the last for $T=(0,0)$. Also $s_j(-P)=-s_j(P)$.

Let $D\subset\mathbf A^4$ be the affine curve $s_j^2=f+j$ and
$\overline D$ its smooth projective model. The extension
$\overline{\mathbf Q}(f)(\sqrt{f+j}:j)$ has degree 8 because the
three linear forms are independent modulo squares. The morphism
$\mathcal E\to\overline D$, $P\mapsto(\phi(P),s_j(P))$, lies over
the $f$-line, and both sides have degree 8 over it. So it is an
isomorphism. In particular a point $P\in\mathcal E\smallsetminus\mathcal E[2]$
is determined by $(\phi(P),s_{-1}(P),s_0(P),s_1(P))$, and every
solution of $s_j^2=f+j$ with $f$ finite comes from exactly one
such $P$.

**The morphism.** On $W^\circ=W\cap(\mathcal E\smallsetminus\mathcal E[2])^3$
write $f_i=\phi(P_i)$ and define
$$
 \Psi(P_{-1},P_0,P_1)=[\,s_j(P_i)\,]_{i,j}\in\mathbf P^8 .
$$
With $B=1$, $E=f_0$ and $A=f_1-f_0$, the relation
$f_{-1}=2f_0-f_1$ and (1) give
$s_j(P_i)^2=E+iA+jB$. So $\Psi$ maps to $V\smallsetminus\{B=0\}$.

Conversely let $[X]\in V$ with $B(X)\ne0$. The representatives with
$B=1$ are $\pm\lambda X$ with $\lambda^2B(X)=1$. For each, the values
$f_i=\lambda^2(E+iA)$ and $s_{ij}=\lambda X_{ij}$ satisfy
$s_{ij}^2=f_i+j$ and $f_{-1}+f_1=2f_0$. By the isomorphism above they
determine a unique point of $W^\circ$. So $\Psi$ is surjective and
its fibers are exactly the orbits $\{P,-P\}$ of $[-1]$, which are
free on $W^\circ$.

**Irreducibility.** Every component of $W^\circ$ is a surface, and
$\Psi$ has finite fibers, so every component dominates the
irreducible surface $V$. With fibers of size two there are at most
two components. If there were two, $\Psi$ would restrict to a
birational map on one of them. Then $s_0(P_0)$ would be a rational
function on $V$ with square $f_0=E/B$. But $E/B$ has order $-1$
along each component of $V\cap\{B=0\}$. Indeed the line $B=0$ is
not a branch line, so $\pi$ is étale at the generic point of each
such component, and $E$ does not vanish identically on the line.
Hence $W$ is irreducible, and
$$
 \overline{\mathbf Q}(V)=\overline{\mathbf Q}(W)^{[-1]},\qquad
 \overline{\mathbf Q}(W)=\overline{\mathbf Q}(V)\big(\sqrt{E/B}\big).
 \tag{2}
$$

**The divisor class.** Let $g=f_{-1}+f_1-2f_0$ on $\mathcal E^3$.
Along each prime divisor $\operatorname{pr}_k^{-1}(T)$,
$T\in\mathcal E[2]$, exactly one term has a pole, of order 2. So
the polar divisor of $g$ is $2\sum_k\sum_{T\in\mathcal E[2]}\operatorname{pr}_k^{-1}(T)$,
numerically $8\Theta$. No component of the zero divisor lies inside
the polar support, so the zero divisor is supported on $W$. It is
reduced because $\partial g/\partial f_{-1}=1$ and $f_{-1}$ is a
local coordinate at a general point of $W$. Hence $W\equiv8\Theta$.
Since $\operatorname{pr}_1^*(O)\cdot\Theta^2=2$, we get
$W\cdot\Theta^2=3\cdot8\cdot2=48$.

**Over $\mathbf Q$.** Let $[X]\in V(\mathbf Q)$ be proper and scale
$X\in\mathbf Q^9$. On $\mathcal E_B$ the points
$$
 R_i=\Big(E+iA,\ \prod_jX_{ij}\Big),\qquad i=-1,0,1,
$$
are rational, and all three differences $x(R_i)-e$ with
$e\in\{0,\pm B\}$ are nonzero squares. By the standard 2-descent
criterion for full rational 2-torsion, $R_i=2P_i$ with
$P_i\in\mathcal E_B(\mathbf Q)$. The 64 choices of $(P_i)$ all lie in
the open part of the closure
$$
 W_B=\overline{\{(P_i)\in(\mathcal E_B\smallsetminus\mathcal E_B[2])^3:
     x(2P_{-1})+x(2P_1)=2x(2P_0)\}}\subset\mathcal E_B^3 ,
$$
which is defined over $\mathbf Q$. Over $\mathbf Q(\sqrt B)$ the
isomorphism $(x,y)\mapsto(x/B,\,y/B^{3/2})$ from $\mathcal E_B$ to
$\mathcal E$ commutes with $[2]$ and divides $x\circ[2]$ by $B$. So it
carries $W_B$ onto $W$. By (1) the image point has
$s_j(P_i)=\pm X_{ij}/\sqrt B$, the signs depending on the choice of
halvings, so $\Psi$ sends it to a point of $V$ with the same nine
squares as $[X]$. Hence proper points with different squares, that
is, different orbits under the $2^8$ sign changes, give disjoint
sets of points of $W_B(\mathbf Q)$. Replacing $X$ by
$\lambda X$ changes $B$ by $\lambda^2$, and $\mathcal E_{\lambda^2B}\cong\mathcal E_B$
over $\mathbf Q$ compatibly with $W$. So only the class of $B/E$ in
$\mathbf Q^\times/\mathbf Q^{\times2}$ matters.

## 2. The constant two-forms

Let $\eta$ be the rational two-form $d(E/B)\wedge d(A/B)$ on
$\mathbf P^2$, with divisor $-3L$, $L=\{B=0\}$. For a cubic $G$ put
$$
 \Omega_G=\frac{G\,B^3}{\prod_{i,j}X_{ij}}\ \pi^*\eta ,
$$
which is homogeneous of degree zero and hence a rational two-form
on $V$. The map $\pi$ is ramified to order two exactly along the
nine curves $R_{ij}=\{X_{ij}=0\}$, so on the smooth locus
$\operatorname{div}\pi^*\eta=\sum R_{ij}-3\operatorname{div}B$.
Hence $\operatorname{div}\Omega_G=\operatorname{div}G$. Since
$K_X=3\pi^*H$ on the crepant resolution
([cubics](../surface-approach/cubics.md#1-removing-low-degree-curves)),
$G\mapsto\Omega_G$ is the identification of cubics with canonical
forms, up to one global constant.

Pull back by $\Psi$ and use the chart $B=1$, so $X_{ij}=s_j(P_i)$
and $dE\wedge dA=df_0\wedge df_1$. From $[2]^*(dx/2y)=2\,dx/2y$ and
(1),
$$
 \omega_i=\frac{df_i}{4\,s_{-1}(P_i)s_0(P_i)s_1(P_i)} .
$$
From $f_{-1}=2f_0-f_1$ we get $df_i\wedge df_k=c_{ik}\,df_0\wedge df_1$
with the constants stated in result 2. For $G=C_m$ the factors
of progression $m$ cancel, which gives
$$
 \Psi^*\Omega_{C_m}=\frac{df_0\wedge df_1}{\prod_j s_j(P_i)\prod_j s_j(P_k)}
 =\frac{16}{c_{ik}}\,\omega_i\wedge\omega_k ,
$$
up to the sign convention for $\omega$. The form $\omega_i\wedge\omega_k$
is invariant under $[-1]$ and under the translations, so it is the
pullback of the two-form of the Kummer surface of
$\mathcal E\times\mathcal E$ along the projection forgetting $P_m$.
This projection has degree 8 on $W$ (given $P_i,P_k$, the value
$\phi(P_m)$ is fixed), and $V$ maps to that Kummer surface with
degree 8.

The six squarefree cubic monomials $C_m$ and their transposes are
linearly independent on $V$. Indeed $V$ is cut out by diagonal
quadrics $\sum c_{ij}X_{ij}^2$, and a cubic in the ideal is a sum of
linear forms times diagonal quadrics. Such a sum contains only
monomials $X_aX_b^2$ and $X_b^3$, never a squarefree one.

## 3. Proof of Theorem A

**Boundary.** With just one coordinate in $\mathcal E[2]$, the
local equation of $W$ obtained by clearing the double pole of
$g$ has nonzero constant term. With two such coordinates $k,l$,
use local parameters $z_k,z_l$ translated from the origin.
If the third coordinate is not in $\mathcal E[2]$, the equation
is
$$
 4z_k^2z_l^2g=w_k z_l^2+w_l z_k^2+z_k^2z_l^2 h=0,
 \qquad (w_{-1},w_0,w_1)=(1,-2,1)
$$
with $h$ regular. Neither coordinate divisor is a component,
as in §1. Hence the entire curve obtained by fixing those two
coordinates belongs to the closure, including its points where
all three are two-torsion. These $3\cdot4^2=48$ elliptic
curves exhaust $W\smallsetminus W^\circ$.

A translate of an elliptic curve in $\mathcal E^3$ is the image of
$\mathcal E$ under $P\mapsto(\alpha_{-1}P+c_{-1},\alpha_0P+c_0,\alpha_1P+c_1)$
with $\alpha_k\in\mathbf Z[i]$ not all zero. Indeed a nonzero
projection $p$ of the curve to a factor is an isogeny, and composing
the inclusion with its dual gives such a map. Fix such a curve
inside $W$ **meeting** $W^\circ$. No $f_k$ is identically infinite.
Then
$$
 F(P)=f_{-1}+f_1-2f_0,\qquad f_k(P)=\phi(\alpha_kP+c_k),
 \tag{3}
$$
vanishes identically on $\mathcal E$.

**Principal parts.** Let $z$ be the formal parameter $-x/y$ at $O$.
Since $[i]^*z=iz$, the formal group law of $\mathcal E$ contains only
terms of total degree $\equiv1\pmod4$, so $[\alpha]z=\alpha z+O(z^5)$
for $\alpha\in\mathbf Z[i]$. Also $x=z^{-2}+O(z^2)$. If $\alpha_k\ne0$,
the function $f_k$ has poles exactly on the coset
$S_k=\{Q:2(\alpha_kQ+c_k)=O\}$ of $\ker[2\alpha_k]$, which has
$4N(\alpha_k)$ points. At $Q\in S_k$, in the parameter $z$ of $P-Q$,
$$
 f_k=x\big([2\alpha_k](z)\big)=\frac{1}{4\alpha_k^2z^2}+O(1),
$$
with no $z^{-1}$ term. If $\alpha_k=0$ then $f_k$ is constant and
$S_k=\varnothing$. So $F\equiv0$ forces, at every $Q\in\mathcal E$,
$$
 \sum_{k:\,Q\in S_k}\frac{w_k}{\alpha_k^2}=0,\qquad (w_{-1},w_0,w_1)=(1,-2,1).
 \tag{4}
$$
A point in exactly one $S_k$ violates (4). A point in exactly
$S_{\pm1}$ and $S_0$ needs $\alpha_0^2=2\alpha_{\pm1}^2$, impossible
because $\sqrt2\notin\mathbf Q(i)$. A point in exactly $S_{-1}$ and
$S_1$ needs $\alpha_1^2=-\alpha_{-1}^2$. A point in all three needs
$\alpha_{-1}^{-2}+\alpha_1^{-2}=2\alpha_0^{-2}$.

*Case $\alpha_0\ne0$.* Then $\varnothing\ne S_0\subset S_{-1}\cap S_1$,
so all three $\alpha_k$ are nonzero and the triple condition holds.
A point of $S_{-1}\smallsetminus S_0$ would lie in $S_1$ and give
$\alpha_1^2=-\alpha_{-1}^2$, so the triple condition would read
$0=2\alpha_0^{-2}$. Hence $S_{-1}=S_0=S_1$, so the three norms agree.
Then $u=\alpha_0^2/\alpha_{-1}^2$ and $v=\alpha_0^2/\alpha_1^2$ have
absolute value one and $u+v=2$, so $u=v=1$ and $\alpha_{\pm1}=\pm\alpha_0$.
Since $\phi$ is even, $f_{\pm1}(P)=\phi(\alpha_0P\pm c_{\pm1})$. Equal
pole sets force $2c_0=\pm2c_{\pm1}$, and since $\phi(P)$ depends only
on $2P$ we get $f_{-1}=f_0=f_1$. These are the 64 curves over $A=0$:
$\phi(P')=\phi(P)$ iff $2P'=\pm2P$ iff $P'=\pm P+t$, $t\in\mathcal E[2]$.

*Case $\alpha_0=0$.* Both $\alpha_{\pm1}$ are nonzero, $S_{-1}=S_1$
and $\alpha_1=\pm i\alpha_{-1}$. Put $R=2\alpha_{-1}P+2c_{-1}$, which
runs over $\mathcal E$. By (1),
$f_1=x(\pm iR+u)=-x(R\mp iu)$ for a constant $u$, so
$f_{-1}+f_1=x(R)-x(R+u')$ for a constant $u'$. This is constant only
if $u'=O$, and then it vanishes. So $F\equiv0$ forces $\phi(c_0)=0$,
that is $2c_0=(0,0)$, and $f_{-1}+f_1\equiv0$. Reparametrizing by
$Q=P_{-1}$ gives the 32 curves over $E=0$. Conversely (1) shows that
all 96 parametrized curves lie in $W$.

Finally $W$ is not a translate of an abelian surface, because such a
surface contains infinitely many translates of elliptic curves. On
the first family $f_0=E/B=0$, and on the second $A/B=f_1-f_0=0$. A
proper point has $E,A\ne0$. $\square$

## 4. Proofs of the corollaries

**Corollary B.** By Faltings' theorem
([Faltings 1991][F1]; G. Faltings, *The general case of S. Lang's
conjecture*, Barsotti Symposium, 1994),
$W_B(\mathbf Q)=W_B\cap\mathcal E_B(\mathbf Q)^3$
is a finite union of sets $\gamma+(H\cap\mathcal E_B(\mathbf Q)^3)$
with $\gamma+H\subset W_B$ a translate of an abelian subvariety. Over
$\overline{\mathbf Q}$, Theorem A applies to $W_B\cong W$. So every
positive-dimensional piece lies in the boundary or has open part
over $E=0$ or $A=0$. All proper points lift to $W_B^\circ$ since
$2P_i=R_i\ne O$. They lie in finitely many zero-dimensional pieces.
By §1 each proper
point with $B/E\in d\mathbf Q^{\times2}$ gives a point of $W_d(\mathbf Q)$,
and proper points with different squares give different points. The transpose
handles $A/E$. $\square$

**Corollary C.** Apply [Gao–Ge–Kühne, Theorem 1.1][GGK] to
$\mathcal A=\mathcal E^3$ with the symmetric ample $\Theta$, the
subvariety $W$ of degree 48 and the subgroup
$\Gamma\subset\mathcal E(\overline{\mathbf Q})^3$ that is the image of
$\mathcal E_d(\mathbf Q)^3$. It has rank $3\operatorname{rk}\mathcal E_d(\mathbf Q)$.
The theorem covers $W\cap\Gamma$ by at most $c(3,48)^{1+\operatorname{rk}\Gamma}$
translates inside $W$. Every proper point lies in a zero-dimensional
one, by Theorem A. An orbit of sign changes has at most $2^8$ points,
which we absorb into $c$. Use the transpose for the minimum. Since
$\mathcal A$ and $W$ are fixed and only $\Gamma$ varies, Rémond's
earlier count (*Décompte dans une conjecture de Lang*, Invent. Math.
142, 2000) already gives a bound exponential in the rank, with an
explicit constant depending on $W$. We do not evaluate it. $\square$

**Theorem D.** The map $\pi$ is finite, so $\pi(\Gamma)$ is a
curve. By hypothesis $h=B/E$ and $X_{00}$ do not vanish identically
on $\Gamma$. Let $\widetilde\Gamma$ be the normalization and
$\Gamma'\to\widetilde\Gamma$ the normalization in
$\overline{\mathbf Q}(\Gamma)(\sqrt{1/h})$. If $h$ is a square,
take $\Gamma'=\widetilde\Gamma$ with a chosen root. On $\Gamma'$
choose $\sigma$ with $\sigma^2=E/B$ and put
$s_{ij}=\sigma X_{ij}/X_{00}$. Then $s_{ij}^2=f_i+j$ with
$f_i=(E+iA)/B$, and §1 gives a morphism $\Gamma'\to\mathcal E^3$
with image in $W$ meeting $W^\circ$, since $B$ is generically nonzero.
It is nonconstant, because $(E/B,A/B)$
determines a point of $\mathbf P^2\smallsetminus L$ and $\pi(\Gamma)\ne L$
is a curve.

A curve of genus 0 has no nonconstant map to an abelian variety. A
curve of genus 1 maps onto a translate of an elliptic curve. By
Theorem A that translate would force $f_0\equiv0$ or
$f_{-1}=f_0=f_1$ on $\Gamma$, so $\pi(\Gamma)$ would be one of the
lines $E=0$ or $A=0$. Hence $g(\Gamma')\ge2$. If $h$ is a square then
$r_B=0$ and $g(\Gamma')=g(\Gamma)$. Otherwise Riemann–Hurwitz gives
$$
 g(\Gamma')=2g(\Gamma)-1+r_B/2 .
$$
For $g(\Gamma)=0$ this gives $r_B\ge6$, and for $g(\Gamma)=1$ it gives
$r_B\ge2$. The transpose gives the bounds for $r_A$.

For the reformulation,
$B/E=(X_{01}-X_{0,-1})(X_{01}+X_{0,-1})/(2X_{00}^2)$, so the parity
of the order of $h$ at a point is the parity of the total
multiplicity of the two hyperplanes there. Their total intersection
with $\Gamma$ is $2\deg\Gamma$, so $r_B\le2\deg\Gamma$ and a rational
$\Gamma$ has degree at least 3. $\square$

*Equality case.* If $\Gamma$ is rational with $r_B=6$, then $\Gamma'$
has genus 2 and its Jacobian is isogenous to $\mathcal E\times\mathcal E$.
Indeed the map $\Gamma'\to\mathcal E^3$ induces a homomorphism from
the Jacobian onto an abelian subvariety containing a translate of the
image curve. That subvariety is not a curve by Theorem A, so it has
dimension 2, and every abelian surface in $\mathcal E^3$ is isogenous
to $\mathcal E^2$. In general the Jacobian of $\Gamma'$ has a quotient
isogenous to $\mathcal E^k$ with $k\ge2$.

## 5. What this does not give

* **No emptiness.** The model turns every proper square into a
  point of $W_B(\mathbf Q)$ off the Ueno locus. Faltings and
  Gao–Ge–Kühne bound the number of such points by an inexplicit
  exponential in $\operatorname{rk}\mathcal E_B(\mathbf Q)$, but say
  nothing about whether the number is zero. The first missing step
  is an explicit value of the constant in Corollary C. Even then
  a bound of this form need not be small. We have no uniform bound
  on the ranks of $\mathcal E_B$ as $B$ varies.
* **Scope of finiteness.** The archive's proposed general
  height bound, if correct, gives finiteness of all proper squares.
  Corollary B is weaker in scope, finiteness one square class of
  the step at a time. Its value is the different and classical
  input from Faltings' theorem.
* **The diagonal directions have no such model.** The two diagonals
  are not parts of a parallel class of three full progressions.
  Only the six row and column products arise from abelian varieties
  in this way. We do not know whether the two diagonal products, or
  other canonical forms, come from some other abelian variety.
* **The Lang exceptional curves are not determined.** Theorem D
  constrains rational and elliptic curves on $V$ but does not list
  them or show that there are none outside the three lines. The
  products of the two double covers,
  $\overline{\mathbf Q}(V)(\sqrt{E/B},\sqrt{E/A})$, map to
  $\mathcal E^6$. See the [joint calculation](../geometric-extension/joint.md)
  for the restrictions from simultaneous covers.
* **Rank and intersection.** One nonzero linear relation among
  $P_{-1},P_0,P_1$ places the point on a translate of an abelian
  surface. Two independent relations put it on a translate of an
  elliptic curve $C$. For a proper point $C\not\subset W$ by
  Theorem A, so $C\cap W$ is finite with
  $C\cdot W=8\sum\deg\alpha_k$ for a primitive parametrization
  ($\gcd(\alpha_k)=1$ in $\mathbf Z[i]$).
  The [primitive divisor argument](../corner-transformation/)
  excludes two independent relations over $\mathbf Q$ arithmetically.
  The [directional bound](../slope-obstruction/directional.md)
  treats such relations arithmetically.

[Br]: https://matwbn.icm.edu.pl/ksiazki/aa/aa88/aa8837.pdf#page=1
[F1]: https://doi.org/10.2307/2944319
[GGK]: https://arxiv.org/abs/2105.15085
