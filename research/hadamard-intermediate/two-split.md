# A full ray forces opposite root signs on a fixed curve

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the signed surface over $\mathbf Q(\mathrm i)$
$$
 w_j=Z_j^2,\qquad w_j-w_j^{-1}=2\mathrm i D_j,\qquad
 (D_0,D_1,D_2,D_3)=(a,b,a+b,a-b).
$$
Slots 0 and 1 are corners and slots 2 and 3 are edges. For opposite
roots $u_j,v_j$ with $u_j^2/e^2=1+D_j$, $v_j^2/e^2=1-D_j$, put
$$
 R_j=\frac{u_j+v_j+\mathrm i(u_j-v_j)}{2e},\qquad W_j=R_j^2 .
$$
Then $|R_j|=1$ and $\Im W_j=D_j$. For the
[column switches](README.md#1-keeping-the-signed-phases) $m_j=\pm1$,
take
$$
 Z_j=\epsilon_j\,\mathrm i^{(1-m_j)/2}R_j^{m_j},\qquad
 w_j=m_jW_j^{m_j},\qquad \epsilon_j=\pm1 .
$$
Thus the offsets stay unchanged. Choose the root signs once for
the whole point.

Let $C$ be a geometrically irreducible curve on this surface. Use
its smooth projective normalization for orders. A ray is the vector
of pole orders $(-\operatorname{ord} w_j)_j$ at a boundary point,
divided by its maximum absolute entry and taken up to overall sign.
Write $H_i$ for the three two-plus/two-minus partitions, each with
either orientation. A partition is **aligned** if its pairs are the
corners and the edges, and **mixed** otherwise.

**Theorem.** Suppose a positive rational vector $c$ with
$\max c_j/\min c_j\le6/5$ annihilates all boundary rays. Suppose
the following five rays occur.

* One full ray $f=H_f$, with $f\cdot c=0$.
* For each other partition orient $H_i$ by $d_i=H_i\cdot c>0$.
  Both rays $H_i-\lambda_{io}e_o$ occur, one for each of its two
  positive slots $o$, with $\lambda_{io}=d_i/c_o\in(0,1/3]$.

If the constant character $Z^c$ (after clearing denominators) has
modulus one, at least three of the four nonfull rays have **both**
signs of an [ordinary root ratio](root-signs.md#1-signs-at-the-three-ordinary-slots)
on $C$, even at a single end of each such ray. If $f$ is aligned
all four do. In particular the single-sign configuration is impossible.

For any given such $C$ over $\mathbf Q(\mathrm i)$ the Gaussian
rational points with $|Z_j|=1$ and finite valuations supported over
at most **seven rational primes** form an effectively finite set.
For aligned $f$ one can allow eight. This includes the primitive
grids with at most five center primes on a given finite list of
these curves. The proof gives no reduction to a finite list of curves.

## 1. The symmetry at a full boundary point

Clear denominators in $c$. The divisor of $Z^c$ is zero by hypothesis,
so $Z^c=\kappa$ is constant. A point with all $|Z_j|=1$ requires
$|\kappa|=1$, which we assume henceforth. We need no torsion condition.

Choose a full boundary point and orient $f$ so that
$X_j=Z_j^{f_j}$ all have poles there. Consider the transformation
$$
 \sigma:\quad Z_j\longmapsto\mathrm i^{f_j}Z_j,\qquad
 w_j\longmapsto-w_j,\qquad (a,b)\longmapsto(-a,-b).
 \tag{1}
$$
It preserves the surface and the character since $f\cdot c=0$.
We show that it preserves the individual curve $C$.

Put $z=1/X_0$, $x_j=zX_j$, $x_0=1$, and $t=b/a$. At the chosen
point $z=0$, all the $x_j$ are units and $t$ is finite and different
from $0,1,-1$, since all four offsets have the same pole order.
Write $L=(1,t,1+t,1-t)$. The exact equations in this chart are
$$
 \begin{aligned}
 f_j(x_j^2-z^4/x_j^2)&=f_0(1-z^4)L_j(t) &&(j=1,2,3),\\
 \prod_j x_j^{f_j c_j}&=\kappa .
 \end{aligned}                                                   \tag{2}
$$
Indeed $2\mathrm i D_j=f_j(X_j^2-X_j^{-2})$ and the powers of $z$
cancel from the character. The transformation (1) fixes $x_j,t$
and sends $z$ to $-\mathrm i z$.

At $z=0$ the first three equations solve locally for the $x_j$
in terms of $t$, since $x_j^2=f_0f_j L_j(t)\ne0$. Squaring the
character there gives, up to a sign,
$$
                 \kappa^2=\pm F(t),\qquad
 F(t)=t^{f_1 c_1}(1+t)^{f_2 c_2}(1-t)^{f_3 c_3}.
$$
We claim $F'(t)\ne0$ whenever $|F(t)|=1$ in this open set.
Write $(A,B,P,Q)=(c_0,c_1,c_2,c_3)$. Reversing $f$ replaces
$F$ by its reciprocal, and $t\mapsto-t$ exchanges the two edge
factors up to a sign. This leaves two calculations.

* For $f=(+,+,-,-)$ we have $A+B=P+Q$ and
  $F=t^B/((1+t)^P(1-t)^Q)$. The logarithmic derivative vanishes
  only if
  $$
                A t^2+(Q-P)t+B=0 .
  $$
  The roots are nonreal conjugates since $|Q-P|<2\sqrt{AB}$ by
  the spread bound. At either root
  $|t|^2=B/A$, $|1+t|^2=2P/A$, $|1-t|^2=2Q/A$. Hence
  $$
              |F|^2=\frac{A^A B^B}{(2P)^P(2Q)^Q}<1
  $$
  since $\max(A,B)<2\min(P,Q)$ and the exponent sums agree.
* For $f=(+,-,+,-)$ we have $A+P=B+Q$ and
  $F=(1+t)^P/(t^B(1-t)^Q)$. The equation is
  $$
                A t^2+(P+Q)t-B=0 .
  $$
  Its roots lie in $(0,1)$ and $(-\infty,-1)$, by the signs
  at $0,1,-1$ and the positive leading coefficient. On the first
  interval $|F|>1$. On the second put $r=-t>1$. Then
  $|F|=(r-1)^P/(r^B(1+r)^Q)<r^{P-B-Q}=r^{-A}<1$.

Thus the last equation of (2) has nonzero derivative in $t$ after
the first three are solved at $z=0$. Squaring did not lose this
information since $\kappa\ne0$. The four equations have invertible
Jacobian in $(x_1,x_2,x_3,t)$, so their germ is a single smooth
curve with parameter $z$. The closure of $C$ in this chart passes
through the point and must contain that germ. Its image under (1)
passes through the same point and therefore has the same germ.
The chart recovers all $Z_j$ for $z\ne0$, so $\sigma C=C$ by
irreducibility. In particular $\sigma$ acts on the normalization.

## 2. Which ordinary signs change

At a nonfull boundary point $Q_*$ of type $(i,o)$, put $H=H_i$,
$M=\prod_j w_j$. The oriented pole vector $H-\lambda_{io}e_o$
corresponds to a zero of $M$ since its sum is negative. Its
negative corresponds to a pole. For ordinary $j,k\ne o$ set
$$
 B_j=Z_j^{H_j},\qquad \eta_{jk}=B_j/B_k .
$$
The $B_j$ for the three ordinary slots have equal orders and
$2\mathrm i D_j=H_j(B_j^2-B_j^{-2})$. Consequently
$$
 \eta_{jk}(Q_*)^2=
 \begin{cases}
 (H_jD_j/(H_kD_k))(Q_*) & M(Q_*)=0,\\
 (H_kD_k/(H_jD_j))(Q_*) & M(Q_*)=\infty .
 \end{cases}                                                     \tag{3}
$$
The exceptional offset has smaller pole order. Setting that offset
to zero in the leading terms of $(a,b,a+b,a-b)$ shows that for
a corner exception all three ordinary offsets agree up to signs.
For an edge exception the two corners agree up to sign. In these
pairs (3) is $\pm1$, so $\eta_{jk}(Q_*)=\alpha$ belongs to
$\{1,-1,\mathrm i,-\mathrm i\}$.

The symmetry keeps all orders and $M$ unchanged and gives
$$
       \eta_{jk}(\sigma Q_*)=
           \mathrm i^{f_jH_j-f_kH_k}\eta_{jk}(Q_*).
$$
Thus the sign reverses whenever the two entries of $fH$
(coordinatewise product) differ. This product is the third
partition up to orientation. For a corner exception some pair
among the three ordinary slots always has different entries.
For an edge exception the two corners have different entries
if $fH$ is mixed.

If $f$ is aligned, both other partitions are mixed and so are
their products with $f$. All four rays split. If $f$ is mixed,
the aligned nonfull partition has mixed product with $f$, so
both its rays split. The mixed nonfull partition has one corner
exception, giving the third split ray. This argument uses no
assumption about the multiplicities of the rays or their two ends.

## 3. Counting rational primes effectively

Mark one geometric boundary point of each of the five types.
On each ray just shown to split, mark also the image under (1)
of the chosen point. These are distinct by the opposite signs.
There are eight marks, or nine for aligned $f$. We give the
place argument because two different places over the same
rational prime must be counted together.

Pass to a number field $K$ containing $\mathrm i$ and defining
the marks. Discard the effectively finite set of singular affine
points. A Gaussian rational point lifts uniquely to the normalization.
For each mark $Q$ take a rational function $h_Q$ over $K$ with
only pole $Q$, of order $b>0$, and put $d_j=-\operatorname{ord}_Q w_j$.
As in [the curve bound](effective.md#3-from-an-unmarked-branch-to-an-effective-bound-on-a-curve),
Riemann–Roch supplies such functions. They are integral over the
affine ring generated by $Z_j^{\pm1}$, so their values at the
points under consideration are effectively bounded in every
archimedean embedding.

Normalize finite valuations by $v(p)=1$. Say a place $v$ sees
$Q$ at $P$ if $-v(h_Q(P))$ exceeds a computable threshold, zero
outside a fixed finite set. We can choose the thresholds so that
the following hold.

1. The vector $(-v(w_j(P)))_j$ is nonzero and, after division by
   its maximum absolute entry, is arbitrarily close to the **oriented**
   vector $d/\|d\|_\infty$. Use disjoint neighborhoods of the
   finitely many distinct oriented vectors and their negatives.
2. At a mark in a split pair with $\eta_{jk}(Q)=\alpha$ we have
   $v(\eta_{jk}(P)-\alpha)>v(2)$.

Indeed the functions
$$
       (w_j^b h_Q^{-d_j})^{\pm1},\qquad
                  (\eta_{jk}-\alpha)^b h_Q
$$
(the last only when needed) are regular at $Q$. They are integral
over $K[s]_{(s)}$ for $s=1/h_Q$ since this fiber over zero consists
only of $Q$. Monic equations with coefficients regular at zero
give lower valuation bounds when $v(s(P))$ is sufficiently large.
Outside finitely many places the bounds are zero for any
$v(s(P))>0$, by normalizing the denominators to have constant
term one. Include the places over 2 in the exceptional set.
At each exceptional place increase the threshold until the
denominators are units and use the minimum coefficient valuations
in the monic root bound. This gives
$b v(w_j(P))=d_j v(h_Q(P))+O_v(1)$ and
$b v(\eta_{jk}(P)-\alpha)\ge -v(h_Q(P))-O_v(1)$, which suffice.
The equations and constants are computable as in the linked proof.

Since $Z_j(P)\in\mathbf Q(\mathrm i)$ has norm one, all places
above a rational prime give the same valuation vector up to
negation. Opposite Gaussian places give opposite vectors. By
property 1 a rational prime can therefore see marks of just one
ray. Two marks on that ray have identical orientation, so places
seeing them would restrict to the **same** Gaussian place. This
is impossible by property 2, since the two values $\alpha,-\alpha$
are Gaussian rational and $v(2\alpha)=v(2)$. Thus each rational
prime sees at most one mark, and only primes in the support can
see any.

With fewer primes than marks some $h_Q(P)$ has effectively bounded
denominators everywhere. Together with the archimedean bounds this
gives a finite list in a fractional ideal of $K$. Taking the finite
fibers for all choices of the missed mark gives the asserted
effective finite set. For the grid application $R_j$ and its
inverse have denominators supported on the center primes by the
equal parity of opposite roots. The normalized roots determine
the primitive scale by clearing denominators and removing the
common gcd.
