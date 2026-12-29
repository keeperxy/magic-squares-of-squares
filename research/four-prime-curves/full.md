# At least four rays including a full ray

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**

Use the [signed surface and column switches](../hadamard-intermediate/two-split.md)
$$
 w_j=Z_j^2,\qquad w_j-w_j^{-1}=2\mathrm i D_j,\qquad
 D=(a,b,a+b,a-b).
$$
Slots 0 and 1 are corners, 2 and 3 edges. Let $C$ be a fixed
geometrically irreducible curve over $\mathbf Q(\mathrm i)$ on this
surface. On the smooth projective normalization take the nonzero
pole vectors $(-\operatorname{ord} Z_j)_j$, divide each by its
maximum absolute entry and identify opposite vectors. Call these
rays. At least three entries have absolute value one, since any
two of the forms $D_j$ span the plane of linear forms and the pole
order of $D_j$ is twice the absolute order of $Z_j$ when nonzero.
A full ray has four such entries.

**Theorem.** Suppose a positive rational vector $c$ annihilates all
rays, at least four rays occur and at least one is full. Then the
Gaussian rational points with all $|Z_j|=1$ and finite valuations
supported over at most **five rational primes** form an effectively
finite set. This includes the primitive proper grids on $C$ with
$\omega(e)\le5$. No rank condition on individual points or prior
identification of their rows is needed.

Clear denominators in $c$. The character $Z^c$ is constant, say
$\kappa$, by its divisor. We can assume $|\kappa|=1$ since otherwise
there are no points of interest.

## 1. Every full ray acts on the curve

Choose either occurring orientation $f$ of a full ray, put
$d_j=f_j c_j$ and note that $\sum d_j=0$. We prove that
$$
             \sigma_f\colon Z_j\longmapsto\mathrm i^{f_j}Z_j
$$
preserves $C$. The inverse acts for the opposite orientation.
The only extension needed in the
[full-ray chart](../hadamard-intermediate/two-split.md#1-the-symmetry-at-a-full-boundary-point)
is to remove the bound on the spread of the weights and allow
one sign against three.

Indeed near the boundary point set $z=1/Z_0^{f_0}$,
$x_j=zZ_j^{f_j}$, $t=b/a$ and $L=(1,t,1+t,1-t)$. Thus $x_0=1$
and at $z=0$ all $x_j$ are units and $t\ne 0,1,-1,\infty$.
The equations are
$$
 f_j(x_j^2-z^4/x_j^2)=f_0(1-z^4)L_j(t)\quad (j=1,2,3),
 \qquad \prod_j x_j^{d_j}=\kappa .
$$
At $z=0$ the first three solve locally for the $x_j$ as functions
of $t,z$. Squaring the last there gives $F(t)=\pm\kappa^2$, where
$$
 F(t)=t^{d_1}(1+t)^{d_2}(1-t)^{d_3}.
$$
We show that $|F(t)|=1$ excludes the critical equation
$$
              d_0t^2+(d_2-d_3)t+d_1=0.                 \tag{1}
$$

* If $d_2,d_3$ have opposite signs, replace $F$ by its reciprocal
  and change $t$ to $-t$ as necessary to write
  $d=(A,B,P,-Q)$ with $A,P,Q>0$, $B\ne0$ and $Q=A+B+P$.
  The left side of (1) is negative at $-1$ and positive at $1$.
  One root lies below $-1$, the other between $-1$ and $1$.
  For $t=-r<-1$ we have
  $|F|=r^B(r-1)^P/(1+r)^Q<r^{-A}<1$.
  The inner root is negative for $B>0$, giving $|F|<1$ directly,
  and positive for $B<0$, giving $|F|>1$.

* Suppose $d_2,d_3$ have the same sign and $t$ is real. Then
  $F(t)=\pm1$. In $\mathbf Q(t)$ the three numbers $t,1+t,1-t$
  must all be units. At any finite place with $v(t)>0$ we would
  have $v(F)=d_1v(t)\ne0$, and for $v(t)<0$ we would have
  $v(F)=-d_0v(t)\ne0$. Thus $v(t)=0$, after which the other
  two valuations are nonnegative and their weighted sum cannot
  vanish unless both vanish. This includes places over 2.
  A rational unit $t$ would be $\pm1$, so (1) makes $t$ quadratic.
  The field norm satisfies
  $$
           N(1+t)+N(1-t)=2+2N(t).
  $$
  Both terms on the left are $\pm1$, forcing $N(t)=-1$.
  But (1) gives $N(t)=d_1/d_0$, whence $d_2+d_3=0$, a contradiction.

* In the remaining nonreal case, (1) gives $d_1/d_0=|t|^2>0$.
  After overall reversal write $d=(A,B,-P,-Q)$ with all four
  weights positive and $S=A+B=P+Q$. From (1),
  $|1+t|^2=2P/A$ and $|1-t|^2=2Q/A$. Hence
  $$
          |F|^2=\frac{A^A B^B}{(2P)^P(2Q)^Q}<1 .
  $$
  Indeed $A^A B^B<S^S$ and convexity of $x\log x$ gives
  $(2P)^P(2Q)^Q\ge S^S$.

Thus the last equation has nonzero derivative in $t$ after solving
the first three at $z=0$. The germ is a single smooth curve,
preserved by $\sigma_f$ since it fixes $x_j,t$ and sends $z$ to
$-\mathrm i z$. It is the germ of the closure of $C$ in this chart.
The chart recovers all $Z_j$ off $z=0$, so irreducibility gives
$\sigma_f C=C$.

## 2. At most one nonfull ray can escape a sign change

Orient a nonfull ray $h$, with exceptional slot $o$ satisfying
$|h_o|<1$. At a point $Q_*$ of this orientation the three ordinary
$B_j=Z_j^{h_j}$ have equal poles. For ordinary $j,k$,
$$
  (B_j/B_k)^2(Q_*)=\left(\frac{h_jD_j}{h_kD_k}\right)(Q_*).
$$
The exceptional offset has smaller pole order. Setting it to zero
in the leading terms shows that for a corner exception every
ordinary pair has leading offset ratio $\pm1$. For an edge exception
the two corners have this property. On these pairs $B_j/B_k$ thus
takes a value in $\{\pm1,\pm\mathrm i\}$. Call the ray split if
one such ratio takes both opposite values at the same orientation.

The action of $\sigma_f$ preserves the oriented orders and multiplies
$B_j/B_k$ by $\mathrm i^{f_jh_j-f_kh_k}$. If a ray is unsplit,
the entries $f_jh_j$ therefore agree on the indicated pairs.

* For a corner exception orient $f$ to agree with $h$ on all
  three ordinary slots. Orthogonality to $c$ forces $h_o=f_o$,
  impossible.
* For an edge exception orient $f$ to agree on the two corners.
  At the remaining ordinary edge $j$ we must have $h_j=-f_j$,
  since agreement again forces $h_o=f_o$. Thus
  $$
                   h_o=f_o+2f_j c_j/c_o.
  $$
  The strict inequality $|h_o|<1$ requires opposite edge signs
  in $f$ and $c_o>c_j$. Only the heavier edge can be exceptional,
  and the entire ray is then determined up to reversal.

Moreover, in the second case **every** full ray must have the same
three ordinary signs after orientation, so orthogonality makes
them identical. With two distinct full rays all nonfull rays split.

## 3. Counting marks

There are at most two full rays when at least four rays occur.
A one-against-three equality makes its singleton weight half the
total, so it is the only full partition. Three two-against-two
equalities would make all weights equal, ruling out any nonfull
ray since three signs have sum of absolute value at least one.
There are only three full partitions of this latter type.

With one full ray at least two of the remaining rays split. With
two full rays all remaining rays split. Mark one boundary point
per ray and an additional point of the same orientation with
opposite ratio sign on each of two split rays. At least six marks
satisfy precisely the conditions of the
[effective place argument](../hadamard-intermediate/two-split.md#3-counting-rational-primes-effectively).
In particular, two places above the same rational prime seeing
the same orientation must restrict to the same Gaussian place,
where the two opposite Gaussian ratio values cannot both be
approximated beyond $v(2)$. Distinct rays also require distinct
primes. With at most five primes some mark is missed, giving the
effective bound by the single-pole functions there. The signed
root phases of primitive grids have support only over the center
primes and determine the primitive scale as in that argument.
