# A reciprocity obstruction on a degree-eight progression cover

**2026-12-31. Proposed proof, AI-generated and unrefereed.** The
existence of a proper magic square of squares remains open.

There are two results here.

* On the full progression cover and its twists there is an explicit
  algebraic Brauer class that distinguishes **two lifts of the same
  nine signed roots** at infinity relative to the component at two,
  with the other finite components fixed. The degree-eight quotient
  is minimal for the specific representative (7). We determine
  exactly where that formula is unramified.
* For a primitive integer grid the eight progression gcds determine
  **which of two opposite real sectors** contains each of two
  canonically signed Gaussian integers. Equation (3) below is a
  short joint test using just three Jacobi symbols. There are also
  prime-by-prime splitting conditions on four linear factors per
  axis.

Neither result restricts the number of primes or their exponents.
The integer proof is elementary and independent of the geometry.
The common idea is to specialize at a **zero step**, where four
transverse progression classes have a prescribed product.

The background is [Mynka, §§10–12][M], especially the spinor model
and the compact classes in §12.1, and the earlier
[eight-gcd reciprocity calculation](../progression-descent/reciprocity.md).
The symbols here use linear factors on two different central
progressions. Their residues are killed by products of **four**
progression classes on each axis. The obstruction concerns weak
approximation upstairs. It is compatible with the existence of
adeles orthogonal to all compact classes in Mynka's Theorem 5.

## 1. The integer theorem

Use coefficient order. Write $E=e^2$ and take integer roots of
$E+iA+jB$ for $i,j=-1,0,1$. The usual magic array has offsets
$$
 \begin{pmatrix}
 A&-A-B&B\\
 B-A&0&A-B\\
 -B&A+B&-A
 \end{pmatrix}.
$$
Conversely, the line sums give opposite pairs summing to $2E$
and force this array on choosing the two top corners. Assume the
roots have gcd one and the nine entries are distinct and positive.

Each of the eight lines **in coefficient order** is a progression
of squares. Put $X,Y,U,V$ for the positive root gcds of the central
lines of steps $A,B,A+B,A-B$. Put $R_\pm,S_\pm$ for the positive
root gcds of the lines with middle entries $E\pm A,E\pm B$.
For odd $k>0$ write $k^*=(-1)^{(k-1)/2}k$. Sign each root to be
$1\bmod4$, including $e$, which is positive. The elementary facts
justifying these conventions are proved below.

Use the following table separately for each axis.

| Step $T$ | Signed endpoint roots $z_\pm$ | $g$ | $P_+,P_-$ |
|---|---|---|---|
| $A$ | $x_\pm$ at $E\pm A$ | $X$ | $R_+,R_-$ |
| $B$ | $y_\pm$ at $E\pm B$ | $Y$ | $S_+,S_-$ |

Write $d_\pm=P_\pm^*$ and $D_T=UVd_+d_-$. There is a unique
coprime pair $m=m_T,n=n_T$ with $m$ odd, $n$ even and
$m+n\equiv1\bmod4$ such that
$$
 e=g(m^2+n^2),\qquad z_\pm=g(m^2-n^2\pm2mn).
$$
Define $\sigma_T$ as the sign of $m+n$ if $D_T>0$, and the sign
of $m$ if $D_T<0$. Neither can vanish.

**Theorem 1.** For every odd prime $p$,
$$
 \begin{array}{lll}
 p\mid gmn &\Longrightarrow& (D_T/p)=1,\\
 p\mid (m+n)(m-n)&\Longrightarrow&(-D_T/p)=1 .
 \end{array}                                                     \tag{1}
$$
For $q\equiv\pm1\bmod8$ put $\eta(q)=1$ for $q\equiv\pm1\bmod16$
and $-1$ otherwise. For $q\equiv1\bmod8$ put
$\theta(q)=( (1+I)/q )$ with $I^2=-1\bmod q$. Extend both signs
multiplicatively on their respective supports. Then
$$
 \boxed{\displaystyle
 \sigma_T=\theta(UV)\,\eta(P_+P_-)
                  \left(\frac{g d_+}{P_-}\right).}              \tag{2}
$$
The two signs satisfy the simpler identity
$$
 \boxed{\displaystyle
 \sigma_A\sigma_B=\left(\frac2{XY}\right)
           \left(\frac{R_+^*}{R_-}\right)
           \left(\frac{S_+^*}{S_-}\right).}                     \tag{3}
$$
All composite denominators are positive and the symbols retain
multiplicities. A symbol with denominator one equals one.

For example, if $U,V$ and the four outer gcds are squares, then
**both** primary Gaussian parameters satisfy
$$
             m>0,\qquad |n|<(\sqrt2-1)m .
$$
In fact $z_\pm>0$ on both axes, and (2) gives $m+n>0$.
Moreover every prime dividing either $m+n$ or $m-n$ is
$1\bmod4$ by (1). No condition on the square classes of $X,Y$
is needed here. More generally, keeping the signed endpoint
pattern fixed, negating both parameters preserves the three
roots. The congruence at two picks one of these lifts, and (2)
prescribes its real sign from the gcds alone.

For instance the entire primitive family from $m_0=12k+3$,
$n_0=4$, $k\ge1$, has two positive endpoints $1\bmod4$ and
hypotenuse $1\bmod24$. The primary pair is $(-m_0,-n_0)$.
Even after multiplying all three roots by any positive integer
$1\bmod4$, this cannot occur on a central axis if the two
diagonal gcds and the two outer gcds at its endpoints are all
squares. Here (1) alone suffices. The integer $m_0+4$ is
$3\bmod4$, so some prime $3\bmod4$ divides $m+n$.

## 2. A square class on a line

The opposite pairs force all roots even if $e$ is even, by
reduction modulo four. Thus $e$ and all roots are odd. An odd
prime dividing two line gcds would make $E+iA+jB$ vanish on
two distinct lines modulo the prime, hence identically, contrary
to primitivity. The eight lines remain distinct even modulo three.
A prime of $e$ sees some nonzero offset and its negative as
squares, so is $1\bmod4$. At a prime of $U$ or $V$, one axis
offset and twice that offset up to sign are nonzero squares,
so the prime is $1\bmod8$. At a prime of an outer gcd the
opposite line has value $2E$ with $e$ a unit. Such primes are
$\pm1\bmod8$. In particular every $D_T$ is $1\bmod8$.

For a line of signed roots $(u,v,w)$, $u^2+w^2=2v^2$, let
$G$ be its positive gcd. The coprime legs after division by $G$
are $(u+w)/(2G)$ and $(u-w)/(2G)$, odd and even respectively,
with hypotenuse $|v|/G$. This hypotenuse is $1\bmod4$, since
every prime factor sees $-1$ as a square. Thus $v$ has the
sign of $G^*$. The two integers
$$
                 \frac{2v\pm(u+w)}{4G^*}
$$
are nonnegative, coprime and have square product
$((u-w)/(4G))^2$. They are squares. The first is odd since
$u^2+w^2=2v^2$ and $u,w\equiv1\bmod4$ imply
$u\equiv w\bmod8$, so $(u+w)/2\equiv1\bmod4$. Choosing their
roots with $4G^*mn=u-w$ gives the claimed parametrization,
unique up to simultaneous negation before imposing $m+n\equiv1\bmod4$.

Over any field of characteristic different from two, for a
nonzero triple on this conic let $t(u,v,w)$ denote the square
class of either nonzero $2v\pm(u+w)$. They have square product
$(u-w)^2$ and cannot both vanish. For an integer line reduced at
an odd prime away from $G$, this class is $[G^*]$. Brackets
denote multiplicative square classes. Scaling the triple by $c$
multiplies $t$ by $[c]$. Flipping either endpoint multiplies it
by $[2]$, since
$$
              (2v+u+w)(2v-u+w)=2(v+w)^2 .
$$
Choose the sign of $w$ so $v+w\ne0$ when flipping $u$, using
the freedom to negate both endpoints without changing $t$.
If $u=0$ the same formula is consistent because 2 is a square.

For later use, a flat line with middle root $v\ne0$ has class
$[v]$ for equal endpoints and $[2v]$ for opposite endpoints.
With one endpoint zero, the character over $\mathbf F_q$ is
$\chi_q(v)\eta(q)$, where $\chi_q$ is the quadratic character.
Indeed $2\pm\sqrt2$ have the same character, their product being
2. A square root of $2+\sqrt2$ is $\zeta+\zeta^{-1}$ for a
suitable primitive sixteenth root of unity. Frobenius fixes this
sum precisely for $q\equiv\pm1\bmod16$.

## 3. The four transverse lines

Consider $T=B$ and specialize to $B=0$. The argument works
over any field of characteristic different from two. The columns
at $j=\pm1$ and the two diagonals each have endpoint squares
$E+A,E-A$. Assume $e\ne0$. Their middle roots are $y_+,y_-,e,e$,
with $y_\pm=\epsilon_\pm e$, $\epsilon_\pm=\pm1$. Comparing
all four lines to the central line of step $A$, each corner
endpoint occurs twice. Thus the endpoint flips cancel and
$$
                  t_Ut_Vt_{S_+}t_{S_-}
                     =[\epsilon_+\epsilon_-].                  \tag{4}
$$
Here $t_L$ denotes the line class. Indeed changing just the
midpoint from $e$ to $-e$ multiplies the class by $[-1]$.
If an endpoint is zero then 2 is already a square. If $e=0$
and $A\ne0$, all four middle roots vanish, the endpoints are
nonzero, and the same cancellation gives product $[1]$.

In the integer problem $B=4Y^2mn(m+n)(m-n)$. At any odd
$p\mid B$ the four lines in (4) stay nonzero, since vanishing
would force $E=A=B=0\bmod p$. For $p\mid mn$ the two endpoints
$y_\pm$ agree, while for $p\mid m\pm n$ they are opposite.
If $e=0\bmod p$ then $-1$ is square there. This proves (1)
including the primes of $g=Y$, since then $e=0\bmod p$
and (4) gives the trivial class. Transpose for $A$.

## 4. The sign at infinity

Write $D=D_T$ and let $w_o$ denote the positive odd part of
$|w|$ for a nonzero integer $w$. For $w$ prime to $D$, ordinary
quadratic reciprocity and $D\equiv1\bmod8$ give
$$
 \left(\frac{w}{|D|}\right)=
    \operatorname{sgn}(w)^{[D<0]}\left(\frac D{w_o}\right),
$$
where an exponent in brackets is the indicator of the condition.
By (1) the last symbol is one for $w=m$. For $w=m+n$ it is
$(-1/|m+n|)=\operatorname{sgn}(m+n)$ by the primary convention.
Consequently
$$
               \left(\frac{m(m+n)}{|D|}\right)=\sigma_T .        \tag{5}
$$
At a prime $q\mid D$, write $r=n/m$ in the residue field.
We evaluate the character of $1+r$ in (5).

* At $q\mid UV$ one has $r^2=-1$ because $q\mid e$ and
  $q\nmid g$. This gives $\theta(q)$, independent of the choice
  of $I$ since $(1+I)(1-I)=2$.
* At $q\mid P_+$ one has $1+2r-r^2=0$, so $1+r=2\pm\sqrt2$
  gives $\eta(q)$.
* At $q\mid P_-$ one has $1-2r-r^2=0$, so $s=1+r$ satisfies
  $s^2=2$. Since $rs=2-s$, the character of $s$ is
  $\eta(q)\chi_q(r)$. Here $z_+=4gmn\bmod q$. The opposite
  outer progression with midpoint $z_+$ is flat and 2 is a
  square, so $\chi_q(z_+)=\chi_q(d_+)$. Thus
  $\chi_q(r)=\chi_q(g d_+)$.

Multiplication proves (2).

## 5. Eliminating the diagonal factors

We can remove $\theta$ and the common factor in (2). For
$p\equiv1\bmod8$ write $[2/p]_4=\chi_p(\sqrt2)$, and extend
multiplicatively. Since $(1+I)^2=2I$, the element
$(1+I)/\sqrt2$ has order eight. Its character is
$(-1)^{(p-1)/8}=\eta(p)$. Thus
$\theta(p)=\eta(p)[2/p]_4$.

The [eight-gcd reciprocity identities, equation (3)](../progression-descent/reciprocity.md#1-statement)
give $[2/U]_4=[2/V]_4$, hence $\theta(UV)=\eta(UV)$.
They also give $(X/R_-)=(Y/S_-)=(U/V)$,
$\eta(R_+R_-)=(2/Y)$ and $\eta(S_+S_-)=(2/X)$. Thus
$$
 \begin{aligned}
 \sigma_A&=\eta(UV)\left(\frac UV\right)
       \left(\frac2Y\right)\left(\frac{R_+^*}{R_-}\right),\\
 \sigma_B&=\eta(UV)\left(\frac UV\right)
       \left(\frac2X\right)\left(\frac{S_+^*}{S_-}\right).
 \end{aligned}
$$
Multiplication proves (3).

## 6. The projective obstruction and the exact quotient

Work over $\mathbb Q$. For this part choose arbitrary nonzero rational
weights $d_\ell$ on the eight lines, with the four central weights
positive. For an integer grid take
$$
 (d_X,d_Y,d_U,d_V,d_{R_+},d_{R_-},d_{S_+},d_{S_-})
          =(X,Y,U,V,R_+^*,R_-^*,S_+^*,S_-^*).
$$
Use $D_A=d_Ud_Vd_{R_+}d_{R_-}$ and
$D_B=d_Ud_Vd_{S_+}d_{S_-}$. On the full cover $W$ take eight
pairs of projective coordinates $(m_\ell,n_\ell)$ with **one**
common scaling in $\mathbf P^{15}$. For each line use the three roots
$$
 d_\ell(m_\ell^2+2m_\ell n_\ell-n_\ell^2,\quad
                m_\ell^2+n_\ell^2,\quad
                m_\ell^2-2m_\ell n_\ell-n_\ell^2)               \tag{6}
$$
and equate the expressions for each common cell. On $X,Y$ take
the $+A,+B$ endpoints first, and abbreviate their pairs by
$(m_A,n_A),(m_B,n_B)$. The other endpoint orders are immaterial.
The base $V_0$ has the nine projective root coordinates with
squares $E+iA+jB$. The independent block flips, modulo the
simultaneous flip, form a group $G$ of order 128. Its characters
are the even subsets of lines with addition by symmetric difference.

For a subspace $H$ of characters let $W_H=W/H^\perp$ where
$H^\perp$ is the subgroup on which all characters in $H$ are
trivial. Write
$$
 \begin{aligned}
 C_0&=\{X,Y\},\\
 C_A&=\{U,V,R_+,R_-\},\\
 C_B&=\{U,V,S_+,S_-\},\qquad H_0=\langle C_0,C_A,C_B\rangle .
 \end{aligned}
$$
On every $W_H$ with $C_0\in H$ define the following sum of
quaternion classes over the function field.
$$
 \begin{aligned}
 \alpha={}&\left(D_A,\frac{m_A}{m_A+n_A}\right)
       +\left(D_B,\frac{m_B}{m_B+n_B}\right)\\
       &+\left(-1,\frac{m_A+n_A}{m_B+n_B}\right).
 \end{aligned}                                                   \tag{7}
$$
Indeed only the last ratio changes under any block flip, and its
character is exactly $C_0$.

**Theorem 2.** For $C_0\in H$, the class (7) belongs to
$\operatorname{Br}_{\mathrm{nr}}(\mathbb Q(W_H)/\mathbb Q)$ **if and only if** $H_0\subseteq H$. In that
case $W_H$ itself is smooth projective. The class lies in
$\operatorname{Br}_1(W_H)[2]$ and does not come from the base,
even modulo constants. The minimum cover in this family has
degree eight over $V_0$.

On a fiber over a real grid with distinct positive squared entries
and a real full lift, changing the sign of the $X$ block adds $1/2$
to the real invariant. For fixed finite components of an adele,
exactly half the real lifts over that grid pass reciprocity for
$\alpha$. In particular every everywhere locally soluble $W_H$
with $H_0\subseteq H$ fails weak approximation. For the untwisted
weights all equal to one there is a rational point with all blocks
$(1,0)$. In fact infinitely many distinct degree-eight covers
in this family have a rational point and fail weak approximation.

The minimality assertion concerns this specific expression on
the indicated intermediate fields. It does not classify all
Brauer classes of smaller covers.

### The model and the fields

Here are the geometric details needed for the proof. The row
and column equations make the cell squares bilinear in $i,j$
and one diagonal kills the $ij$ term. Thus (6) maps to $V_0$.
The nine lines in the coefficient plane are distinct. Their
square roots in projective ratios give a geometrically integral
cover by independence of square classes, seen by taking orders
at the individual lines. Equivalently, on any chart with one
root set to one the eight monic square equations give a free
algebra over the corresponding plane chart with field as generic
fiber.

The only triple intersections correspond to the eight collinear
triples of the coefficient grid, with no four collinear. Away
from these intersections the root surface is smooth by taking
the vanishing linear forms as local coordinates. Over a triple
intersection the other six roots are units and locally étale
after choosing a frame. The remaining equation is the cone
$u^2+w^2=2v^2$. A nonzero block parametrizing it by (6) is
étale of degree two locally after fixing scale, since (6) is an
invertible linear change of the three quadratic monomials.
At the vertex the block replaces the cone by the smooth plane
with the simultaneous sign involution. Two blocks cannot vanish
together. This proves smoothness of $W$, finiteness by projectivity
and finite fibers, and shows that the only nontrivial stabilizers
are individual block flips over the corresponding nodes.

In a rational frame for the roots, put $f_\ell=t_\ell/[d_\ell]$
in square classes, using §2. For an even subset $C$, adjoining
the square root of $\prod_{\ell\in C} f_\ell$ realizes its
character, by $2v+u+w=4d_\ell m_\ell^2$. This product is
frame independent modulo squares. The seven independent characters
give independent square classes even over algebraically closed
constants. Indeed on blowing up a node of type $\ell$ the
corresponding linear form has order one along the exceptional
conic, since the conic spans its plane. For each other block
one can take a nonzero tangent chart there, of order zero.
Thus every nonempty even subset has an odd order somewhere.
This proves geometric connectedness and gives the stated group
and the field of $W_H$ by adjoining the square roots for $C\in H$.
If $H$ contains $H_0$, every line belongs to one of its masks,
so no individual flip belongs to $H^\perp$. The subgroup $H^\perp$ thus acts
freely, with smooth quotient.

### Sufficiency

Use the usual residue rule for a quaternion $(a,f)$ with
constant first slot. At a divisor its residue is the square
class of $a^{\operatorname{ord}(f)}$. We use purity for the
Brauer group of a smooth variety, so vanishing of these
residues suffices for extension.

The only possible divisors in (7) lie over $A=0$ or $B=0$
because $T=4d_\ell^2 m_Tn_T(m_T+n_T)(m_T-n_T)$ for the
corresponding central line. At the generic point of $B=0$ the
other axis is nondegenerate and $e\ne0$. One can use a nonzero
coordinate on $X$ for the common scale of the two central
blocks since $C_0\in H$. The residue at $m_B=0$ is $[D_B]$
and that at $m_B+n_B=0$ is $[-D_B]$. The zeros are simple
because the root and block covers are étale at the generic
point above $B=0$ and exactly one linear factor vanishes.
On the first divisor the two $Y$ endpoints agree, on the
second they are opposite. Equation (4) gives precisely these
two constants as the specializations of $\prod_{\ell\in C_B}f_\ell$
in square classes. They become squares on $W_H$ when $C_B\in H$.
Interchange the axes to finish. The class is algebraic since
all first slots become squares over algebraically closed constants.

### Necessity

Suppose $C_0\in H$ but $C_B\notin H$. Choose a nonsquare
$\Delta$ from $D_B,-D_B$. On $W_{\langle C_0\rangle}$ consider
the divisor over $B=0$ with the following central coordinates:
$$
 \begin{array}{c|c|c}
 \Delta &(m_B,n_B)&(y_+/e,y_-/e)\\ \hline
 D_B &(0,1)&(-1,-1)\\
 -D_B&(-1,1)&(-1,1).
 \end{array}
$$
In this frame $e$ is the nonzero constant
$d_Y(m_B^2+n_B^2)$. The other central pair varies on the
geometrically integral conic $m_A^2+n_A^2=e/d_X$ with
function field $F$. The two row midpoints $x_+,x_-$ are
given by (6). The four corner roots can independently be
chosen to be $\pm x_+$ in the first row and $\pm x_-$ in the
second. Each sign choice gives a component with field $F$.
Indeed the two central blocks in common scale and the other
root coordinates in the induced frame are exactly the data of
the $C_0$ cover on this open. No rational point on the conic
is required.

The classes of $x_+,x_-$ are independent modulo constants
in $F^\times/F^{\times2}$. Over algebraically closed constants
each has simple zeros disjoint from those of the other. To
see this, use the two distinct linear factors of
$m_A^2\pm2m_An_A-n_A^2$ on the conic. Each line through
the origin meets it transversely in two affine points since
neither direction is isotropic. Also the constants inject
on square classes by geometric integrality.

At the generic point all eight triples are nonzero. In passing
to $W_H$ the residue field is obtained by adjoining square
roots of the specialized products for $h\in H$. Indeed we may
use unit charts for every $t_\ell$, and these are étale square
root extensions there. By elementary multiquadratic theory a
constant becomes square precisely when its class lies in the
span of those products. Any product involving $R_+$ or $R_-$
has respectively a factor $x_+$ or $x_-$ modulo constants,
since those lines are flat. Hence to obtain a constant it
suffices to consider the subspace $H'$ of $H$ avoiding both
of these lines.

Encode the four corner sign changes relative to their row
midpoints by $b\in\mathbf F_2^4$. Write $h$ as an indicator
vector of lines. For $h\in H'$ the specialized product has form
$$
                         \kappa(h)[2]^{\,L(h)\cdot b},           \tag{8}
$$
where $\kappa$ is a linear map into rational square classes
written multiplicatively. In fact the $X$ tangent class is
$[d_X]$ in the chosen frame, and the $Y$ class is $[d_Y]$.
Each of the four transverse lines has constant class at $b=0$
because its endpoints are $x_+,x_-$ and its midpoint is
$\pm e$. Each changed endpoint contributes $[2]$. Thus $L(h)$
at a corner is the sum of the two bits of $h$ for the diagonal
and column through that corner.

On the entire even-subset space avoiding the two rows,
$\ker L=\langle C_0,C_B\rangle$. Indeed each of the two
diagonals meets both columns, forcing all four transverse
bits equal, and even parity forces the $X,Y$ bits equal.
On $H'$ the kernel therefore consists only of $0,C_0$, and
$\kappa(C_0)=1$.

Choose a binary functional $\lambda$ on the rational square
classes in play with $\lambda([2])=\lambda([\Delta])=1$.
This is possible since both are nonzero, even if equal.
The linear functional $\lambda\kappa$ on $H'$ kills $\ker L$,
so it has the form $L(h)\cdot b$ for some choice of corner
signs $b$, by extending a functional from the image of $L$.
For that component every value in (8) is killed by $\lambda$.
Consequently $\Delta$ stays nonsquare in the residue field
upstairs. The extension is étale here, so the simple residue
$[\Delta]$ of (7) survives. This proves necessity for $C_B$.
Transposition proves necessity for $C_A$.

### Evaluation

The $X$ flip fixes the first two terms of (7) and changes the
third by $(-1,-1)$. This shifts the invariant by $1/2$ at
both two and infinity. In particular, a simultaneous flip at
all places preserves the sum. A fixed point of the induced
flip would have to lie above an $X$ or $Y$ node (apply
$C_0$ to a stabilizer). At such a node the remaining nonzero
step and its negative must both be squares in a root frame,
impossible over $\mathbb R$ or $\mathbb Q_2$. Real full
lifts with distinct positive squared entries exist for the
given weights. Choose $E=1$, small positive steps with distinct
offsets, $e=1$, signs of the four axis roots matching their
outer weights, and any corner signs. Each triple then lifts
over $\mathbb R$ since its midpoint divided by its weight is
positive, by (6) or the real circle parametrization. The flip
pairs the real lifts without fixed points. Its change of
invariant proves nonconstancy even on a single fiber, so
$\alpha$ cannot be a pullback from the base.

For an everywhere locally soluble quotient, retain arbitrary
finite components and use this real fiber. Exactly one member
of each pair has invariant sum zero since the class is
2-torsion. The other member has an open neighborhood excluded
from rational points by Hilbert reciprocity, local constancy
and vanishing of evaluations outside a fixed finite set of
places for a proper variety. This proves the weak approximation
assertion. The two members have identical images downstairs.

For the infinite family, set $B=0$ and repeat a single triple
$(u,v,w)$ in all three columns. Use (6) with weight one,
$m$ positive odd, $n=2$ and $m>5$, so $v=m^2+4$. Give the
five lines $X,U,V,S_+,S_-$ weight one, ordering each from
$i=1$ to $i=-1$. Give $R_+,Y,R_-$ weights $u,v,w$ respectively
and use $(1,0)$ for these three flat lines. This gives a rational
full lift on the coincidence locus. The square class of $v$
can take infinitely many values. Given any finite set of odd
primes choose $m>5$ odd divisible by them all. Any prime $p$
of $m^2+4$ is then new, and by replacing $m$ by $m+2kp$ one
can arrange valuation one at $p$. Indeed $2m$ is a unit there.
If the valuation was greater than one, any $k$ prime to $p$
works. Otherwise keep $m$ unchanged.
The $C_0$ radicand changes by this varying constant square
class. The resulting $H_0$ fields are distinct over the base,
because the three radicands are geometrically independent, so
the only product with the same geometric class as the $C_0$
radicand is that radicand itself. No proper grid is claimed
in this construction.

### Comparison with the integer formula

Finally, in an affine frame (7) is the sum over $T=A,B$ of
$$
                 (D_T,m_T)+(-D_T,m_T+n_T).
$$
A common change of scale contributes two copies of the same
symbol $(-1,c)$, which cancel. For the integer lifts of §1
each pair has real invariant zero exactly when $\sigma_T=1$.
It has trivial dyadic symbol by $D_T\equiv1\bmod8$ and $m_T+n_T\equiv1\bmod4$,
and trivial odd symbols away from $D_T$ by (1). The remaining
odd symbols give exactly (5). Thus the arithmetic and geometric
obstructions use the same specialization, with the primary
integer normalization retaining the two signs separately.

[M]: https://aixiv.online/pdf/2612.04758#page=31
