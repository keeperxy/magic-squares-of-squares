# The negative corner pair by halving on a Prym variety

**Research proof, computer-assisted and unrefereed.** This handles
case 1 of the [angular reduction](README.md), where the phases with
coefficients of magnitude one occupy the corners and the relative sign
is negative. It uses no restrictions on the support. The main idea is
to halve along two isogenies, controlling local torsion at each step.
The [local calculations](prym-local.md) and their
[finite verification](prym-computation.md) are part of the proof.

## 1. The curve needed

Write $t=r/(xs)$ and $q=x^2$ in the notation of (3) of the angular
reduction. Then
$$
 (4-2t)xy=1-4tq,\qquad y^2=1-\frac{1-q}{t^2q}.
$$
The value $t=2$ would give $q=1/8$, impossible. Squaring and eliminating
$y$ gives
$$
 16t^4q^2-4(t^4-2t^3+5t^2-4t+4)q+5t^2-16t+16=0.
$$
Its discriminant is $16(t-2)^2 f(t)$ with
$$
 f=t^6-10t^4-4t^3+9t^2-4t+4.
$$
On $H\colon h^2=f(t)$ choose the sign of $h$ so that
$$
 q=\frac{t^4-2t^3+5t^2-4t+4+(t-2)h}{8t^4}.
$$
One further square is
$$
 v=1+4q-4xy=\frac{(4t+8)q-t}{2-t}
   =\frac{t^4+2t^3+3t^2+4-(t+2)h}{2t^4}.
$$
Indeed $v=(2x-y)^2+s^2$, and the linear equation with coefficients
$(2x-y,s)$ has the rational unit vector $(\Im E,\Re E)$ in its kernel.
Thus we need a point on
$$
        C\colon z^2=j=q(1-q)v\qquad\text{over }H .
$$
Here and below equations specify smooth projective models. Denote the
double cover by $\pi\colon C\to H$ and its involution by $\iota$.

The following polynomials will be used throughout.
$$
 a=5t^2-16t+16,\qquad b=(2t+3)(6t-5),\qquad
 c=4t^2+14t+16,\qquad g=abc.
$$
The norms of $q,1-q,v$ down to the $t$-line are $a/(16t^4)$,
$b/(16t^2),c/t^4$, respectively. The cover has exactly six branch
points. Over the roots of $a,b,c$ respectively take the sheet where
$q=0,q=1,v=0$. Each zero is simple by the norm and these finite
fibers avoid $h=0$. Only $0,\infty$ need further inspection.
At zero the respective orders of $(q,1-q,v)$ are $(0,2,0)$ and
$(-4,-4,-4)$. At infinity they are $(2,0,0)$ and $(0,0,2)$.
This follows by substitution or from the norms and the finite
nonzero leading terms on the opposite sheets.

Let $b_0=-3/2,b_1=5/6$. The branch points over $b_0,b_1$ have
$h=-17/8,-73/216$ respectively. Denote them by $B_0,B_1$ and their
ramification points on $C$ by $R_0,R_1$.

## 2. A second double cover

We use the [bigonal construction][bigonal]. Here the isogenies and
their kernels can be seen directly. Put
$$
 \begin{aligned}
 T={}&32t^{10}+18t^9-93t^8-60t^7+197t^6-64t^5\\
      &-60t^4+288t^3-272t^2+128t-64,\\
 L={}&(t+2)(8t^6-2t^5-17t^4+56t^3-56t^2+32t-16).
 \end{aligned}
$$
The trace and norm of $j$ are $T/(16t^{12})$ and $g/(256t^{10})$.
Define
$$
 H'\colon y'^2=g(t),\qquad C'\colon w'^2=j'=T+2t^7 y',
 \qquad \pi'\colon C'\to H'.
$$
The identity $T^2-4t^{14}g=fL^2$, with $f$ coprime to $gL$, shows
that the branch points of $C'$ are exactly
$$
             t=\theta,\qquad y'=-T(\theta)/(2\theta^7),
             \qquad f(\theta)=0.
$$
In fact the two factors $T\pm2t^7y'$ cannot vanish together away
from $t=0$ and the roots of $g$. A common zero over a root of $g$
would force $g$ to meet $fL$. Equivalently one checks
$\gcd(g,T)=1$ directly. At infinity both pole orders are ten.
The genera of $H,H'$ are two and those of $C,C'$ are six.

Let $J_D$ be the Jacobian of a curve $D$. Write
$P=\ker(\pi_*\colon J_C\to J_H)$ and define $P'$ similarly.
Both kernels are connected. For example, over $\mathbb C$ the map
on integral first homology is onto. A loop avoiding the branch locus
can be made to lift to a closed loop by appending, if necessary, a
based loop around one branch point. That loop changes no homology
class downstairs. Surjectivity on period lattices gives connectedness.
Both pullbacks on the Jacobians are injective. Indeed if a pullback
is principal the defining function is invariant or anti-invariant
under the involution. An anti-invariant function has odd order at
the ramification points. In the invariant case the function descends.

At a generic $t$ take a pair of points on $C$ with coordinates
$(h,z),(-h,\tilde z)$. The pair corresponds to the point of $C'$ with
$$
       y'=16t^5 z\tilde z,\qquad w'=4t^6(z+\tilde z).
$$
The incidence correspondence induces maps $\alpha\colon J_C\to P'$
and $\beta\colon J_{C'}\to P$ in the two directions.
Indeed the two pairs containing a fixed point map to a fiber on
$H'$ over $t$. The reverse statement is immediate from the definition
of a pair. The maps kill $\pi^*J_H,\pi'^*J_{H'}$ respectively.
Following a point of $C$ through both correspondences gives twice
the point and the two points over the opposite sheet of $H$.
Since the four points together are a fiber over the $t$-line, this
yields
$$
        \beta\alpha=1-\iota\quad\text{on }J_C,\qquad
        \alpha\beta=1-\iota'\quad\text{on }J_{C'}.
$$
For the second identity the two additional pairs are obtained by
changing one sign at a time. Thus the restrictions to $P,P'$ have
compositions $[2]$. Their kernels contain respectively
$$
        K=\pi^*J_H[2],\qquad K'=\pi'^*J_{H'}[2].
$$
Both groups have order 16 and multiplication by two on a
four-dimensional abelian variety has degree 256. Hence these
inclusions are equalities.

## 3. Local data used in the descent

Use additive notation. Denote the connecting maps for these isogenies by
$$
 \begin{aligned}
 \delta_\alpha &: P'(k)\longrightarrow H^1(k,K),\\
 \delta_\beta &: P(k)\longrightarrow H^1(k,K').
 \end{aligned}
$$
For example $\delta_\alpha(Y)$ is the cocycle of Galois differences
of an $\alpha$-preimage in $P$, modulo coboundaries. It vanishes
precisely when such a preimage exists over $k$. We use $k=\mathbb Q$
or $k=\mathbb Q_2$. Identify $K$ with $J_H[2]$. If $\kappa$ is the
ordinary Kummer map of $J_H$ then
$$
           \delta_\alpha(\alpha d)=\kappa(\pi_*d),\quad d\in J_C(k).
                                                               \tag{1}
$$
Subtract $\pi^*$ of a half of $\pi_*d$ to get a preimage in $P$.
Conversely, if $\delta_\alpha(Y)=\kappa(e)$, one can write
$Y=\alpha d$ with $d\in J_C(k)$ and $\pi_*d=e$. Take an
$\alpha$-preimage in $P$ and add $\pi^*$ of a half of $e$, adjusting by
$K$ so the two cocycles cancel. The ambiguity in $d$ is exactly $K(k)$.

In the following list, divisors on $C$ of degree zero represent
elements of $J_C$. Denote the two infinities of $H$ by $\infty_\pm$
and put $e=\infty_+-\infty_-$.

* **Localization.** Localization at 2 is injective on the global
  image of $\delta_\beta$ and on the global image of $\delta_\alpha$
  enlarged by $\kappa(e)$. Also $\delta_\beta(K(\mathbb Q_2))=0$.
* **Local torsion.** Every $S\in P'[2](\mathbb Q_2)$ whose
  $\delta_\alpha(S)$ belongs to the localized global image lies in
  $K'(\mathbb Q_2)$. The latter group is generated by $K'(\mathbb Q)$
  and a single extra element $S_0$. There is $d_0\in J_C(\mathbb Q_2)$
  with $\alpha d_0=S_0$, $\pi_*d_0=e$.
* **A restriction on lifts.** For $\pi_*d=e$ there is an invariant
  $\rho(d)$ in the product of two dyadic square-class groups, defined in
  [the local calculation](prym-local.md#4-restrictions-on-the-first-cover).
  For rational $d$ it lies in a fixed subgroup $U_c$. It satisfies
  $\rho(d+X)=\rho(d)\rho_0(X)$ for $X\in P(\mathbb Q_2)$, where
  $\rho_0$ is a component of $\delta_\beta$. We have
  $\rho(d_0)\notin U_c$.
* **Two terminal points.** For $i=0,1$ there is a point
  $R_*\in C(\mathbb Q_2)$ over $t=b_i+12,b_i+20$ respectively,
  on the local sheet of $B_i$, with $v_2(z)=2$.
  Put $Y_*=\alpha[R_*-R_i]$. There is $X_*\in P(\mathbb Q_2)$ with
  $\alpha X_*=Y_*$, $\rho_0(X_*)\in U_c$, and
  $\delta_\beta(X_*)$ outside the localized global image.

All four assertions are proved in [the local calculation](prym-local.md).

## 4. Halving

For either terminal point no $Y\in P'(\mathbb Q)$ can satisfy
$$
              Y=2^h(Y_*+2U)\quad\text{over }\mathbb Q_2,
              \qquad h\ge0,\quad U\in P'(\mathbb Q_2).       \tag{2}
$$
Write $V=Y_*+2U=\alpha(X_*+\beta U)$. Thus $\delta_\alpha(Y)$ is
locally trivial. By localization take $X\in P(\mathbb Q)$ with
$\alpha X=Y$.

If $h=0$, then $X$ differs from $X_*+\beta U$ by $K(\mathbb Q_2)$.
Hence $\delta_\beta(X)=\delta_\beta(X_*)$ locally, impossible.
If $h>0$, then $X$ differs from $2^{h-1}\beta V$ by $K(\mathbb Q_2)$.
By localization for $\delta_\beta$ there is $Y_1\in P'(\mathbb Q)$
with $\beta Y_1=X$. Locally
$$
                 Y_1=2^{h-1}V+S,\qquad S\in P'[2](\mathbb Q_2).
$$
Since $\delta_\alpha(V)=0$, local torsion gives $S\in K'(\mathbb Q_2)$.
Subtract a rational element of $K'$ so that $S=0$ or $S=S_0$.

In the second case $\delta_\alpha(Y_1)=\kappa(e)$ by (1) and
localization. Thus $Y_1=\alpha d$ with $d$ rational, $\pi_*d=e$.
Locally $d$ differs from
$$
                 d_0+2^{h-1}(X_*+\beta U)
$$
by $K(\mathbb Q_2)$. This contradicts $\rho(d)\in U_c$ by the
last two assertions of Section 3. Thus $S=0$ and $Y_1$ gives (2)
with $h$ decreased by one. This proves the impossibility of (2).

## 5. The local parameter

For a point from the angular reduction $x,y$ are odd at 2 and
$v_2(r)\ge4$ since $U=\sigma X^2$ with $\Im X$ divisible by eight,
as in [the row decomposition](branches.md#1-statement). The equation
$r(2x-y)+s(2xy-1/2)=0$ gives $v_2(s)=v_2(r)+1$. Hence $u=2t$ is
odd. Choose $i=0,1$ so $u\equiv2b_i\bmod4$. With $d=t-b_i$ the
quadratic equation for $q$ is
$$
 4u^4q^2-(u^4-4u^3+20u^2-32u+64)q+5u^2-32u+64=0.
$$
At $q=1$ the left side equals $u^2(u+3)(3u-5)$.
Its derivative in $q$ is odd. Substitution of $u=2b_i+2d$,
$q=1+4dD$ and division by $4d$ gives an integral polynomial in
$d,D$ whose reduction at $d=0$ is $D+1$ modulo two. Hence
$D=D(d)$ is an integral power series with odd constant, and $d$
is even. This is the unique odd $q$ branch. We have
$v=((4u+16)q-u)/(4-u)$, an integral series with odd constant.
Writing $w=z/2$ gives $w^2=-dqDv$. Thus $d$ is an integral series
in $w^2$. The equations in $d,D,w$ define a smooth chart over
$\mathbb Z_2$ near $d=w=0$, $D=1$ modulo two, with parameter $w$.
Their generic fiber maps to $C$ by the formulas above, including the
point $R_i$ by smoothness and properness. Every point under
consideration has $w\in2\mathbb Z_2$ and $w\ne0$.
The terminal point for this $i$ has $v_2(w_*)=1$ and lies on this
same chart.

Write $Y(w)=\alpha[R(w)-R_i]$. It is odd since $\alpha$ kills
pullbacks. By the [Néron mapping property][neron] it extends across
the smooth chart. In formal coordinates about the identity it has
an integral expansion $Aw+Bw^2+\cdots$ with vector coefficients.
If the group law begins $X+Y+M(X,Y)+\cdots$ then $M$ is symmetric
bilinear and $Y(-w)=-Y(w)$ gives $M(A,A)=2B$.

Write $P'_n$ for the points of the formal group with coordinates
in $2^n\mathbb Z_2$. For $n\ge2$ doubling maps $P'_n$ onto
$P'_{n+1}$, by solving $[2]X=2X+O(X^2)$ successively. Hence
$P'_n\subseteq 2^{n-2}P'(\mathbb Q_2)$ for $n\ge2$.
For $v_2(w)=n\ge1$ we have
$$
            Y(2w)-2Y(w)\in P'_{3n+1}.
$$
Indeed the quadratic terms agree by $M(A,A)=2B$, and the cubic
coefficient of each side before subtraction is even. For the
doubling series this uses symmetry of $M$ and the pairing of the
two types of cubic terms of the group law. Higher powers have
valuation at least $4n$.

Finally write $w=2^h w_0$ with $v_2(w_0)=1$. Choose a sign so
$w_0\equiv\pm w_*\bmod8$. Then $Y(w_0)\mp Y_*\in P'_3$.
At step $j=0,\ldots,h-1$ of doubling from $w_0$, the error lies
in $2^{3j+2}P'(\mathbb Q_2)$ and is then multiplied by $2^{h-1-j}$.
Consequently $Y(w)\in 2^h(Y_*+2P'(\mathbb Q_2))$ for either sign.
This contradicts (2) if $R$ is rational and proves the exclusion.

[bigonal]: https://diposit.ub.edu/server/api/core/bitstreams/df07cd9c-4799-47f3-9ee3-ce5156191660/content#page=7
[neron]: https://virtualmath1.stanford.edu/~conrad/BSDseminar/Notes/L3.pdf#page=2
