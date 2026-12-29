# The integral normal at the outer progressions

**Proposed results, 2026-12-29. AI-generated and unrefereed.**
Consider a primitive magic square of nine distinct positive squares
with center $e^2$. Use the physical slot order $(a,b,c,d)=(a,b,a+b,a-b)$, in
center-one units, **before** column switches. Write
$(A,B,C,D)$ for a primitive signed integer normal of the
Gaussian index rows for the roots normalized at 2 as in §1.
Write $L_b$ for the product of the
two root gcds on the outer progressions of step $b$ with
midpoints $1\pm a$, and $L_a$ for the product on the
other axis. The first two sections apply at every height
and without any prime count.

## 1. Two congruences and two square tests

If $L_b>1$ then
$$
 A+C+D\equiv0\pmod2,\qquad
             2C^2+2D^2-A^2\text{ is a square modulo }L_b .
                                                               \tag{1}
$$
If $L_a>1$ then
$$
 B+C-D\equiv0\pmod2,\qquad
             2C^2+2D^2-B^2\text{ is a square modulo }L_a .
                                                               \tag{2}
$$
These are squares in the residue ring, allowing nonunits.
For the more precise congruence, choose the normalized
signed roots $x_j,y_j$ of $1+j,1-j$ congruent to one
modulo four at two, and set
$$
 Z_j=((1+\mathrm i)x_j+(1-\mathrm i)y_j)/2,\qquad
 W_j=Z_j^2=R_j+\mathrm i j,\qquad R_j=x_j y_j .
$$
For each prime $q\mid L_b$ put $R_b\equiv(-1)^{u_q}\bmod q$,
and for $q\mid L_a$ put $R_a\equiv(-1)^{v_q}\bmod q$.
Then
$$
 \begin{aligned}
 A+C+D+2u_q B&\equiv0\pmod4 &&(q\mid L_b),\\
 B+C-D+2v_q A&\equiv0\pmod4 &&(q\mid L_a).
 \end{aligned}                                                 \tag{3}
$$

Indeed $Z_a^A Z_b^B Z_c^C Z_d^D=1$. The left side is a
Gaussian unit by the index relation and is one modulo four
by the [physical normalization](../global-gaussian/two-edges.md#1-the-lift-and-a-congruence).
Square this identity. At $q^n\parallel L_b$ use the
[outer progression calculation](../hadamard/common-parts.md#3-where-the-common-factors-occur).
The prime is odd and away from $e$. Modulo $q^{2n}$ we have
$a=c=d=t$ with $t=\pm1$, and $b=0$, so $W_b=(-1)^{u_q}$.
The three quantities
$$
              x=R_a/q^n,\qquad y=R_c/q^n,\qquad z=R_d/q^n
$$
are integral at $q$ with at least one unit, since the partners
of the three disappearing roots are units. Reduction of the
squared character modulo $q$ gives the first congruence of
(3), since $\mathrm i t$ has order four. Expand each
$W_j$ for $j=a,c,d$ as $\mathrm i t(1-\mathrm i t R_j)$
modulo $q^{2n}$. The first variation gives
$$
            Ax+Cy+Dz=0,\qquad 2x^2=y^2+z^2\pmod {q^n}.
$$
For the second identity use
$2R_a^2-R_c^2-R_d^2=2b^2$, even giving precision $q^{2n}$
after division. Put $\Delta=2C^2+2D^2-A^2$. Directly,
$$
 \Delta x^2=(Cz-Dy)^2,\quad
 \Delta y^2=(2Dx+Az)^2,\quad
 \Delta z^2=(2Cx+Ay)^2\pmod {q^n}.
$$
Divide by a unit square and use the Chinese remainder theorem.
Exchanging $a,b$ replaces $W_d$ by its inverse and $D$ by
$-D$, proving the other axis assertions.

## 2. Parities with both axes present

Suppose $L_a,L_b>1$. Exactly one of the following holds.

* $A,B$ are even and $C,D$ odd. Then
  $A\equiv-C-D$ and $B\equiv-C+D$ modulo four, so exactly
  one corner coefficient is $2\bmod4$. Every edge omission
  has **odd width and even primitive gap**, and both edge
  root gcds are squares.
* $A,B$ are odd and exactly one of $C,D$ is odd. There are
  **no full rows**. For an omission with odd coefficient
  the width and primitive gap are both odd. For an omission
  with even coefficient the width is even and primitive gap
  odd. The sign of $R_b$ modulo $q$ is constant over all
  $q\mid L_b$, and likewise for $R_a$ over $L_a$.

The coefficient assertions follow from (3) and primitivity.
For the rows let $k$ be the primitive width and $n$ the gap
from $k$ at an omission $o$. Complete the signs to a vertex
$s$, using either sign at a zero. With $h=(A,B,C,D)$ we have
$$
                     k(h\cdot s)=n s_o h_o,
                     \qquad \gcd(k,n)=1 .                     \tag{4}
$$
The parity of $h\cdot s$ is independent of the signs.
In the first case it is even and $h_o$ is odd for an edge,
so $n$ is even. The actual gap is its multiple and equals
the order in the corresponding root gcd by
[local factorization](../prime-support/block-balance.md#3-exact-local-valuation-spectrum).
In the second case the signed sum is odd, giving the claims.

## 3. Specialization to six center primes

Assume Gaussian rank three and exactly six distinct prime
divisors of $e$. Above the effective bound in the [progression theorem](progressions.md)
both axes are present and some singleton omits a corner with
**odd actual gap**. Thus whenever a full row occurs the first
case of §2 applies, both repeated widths are odd, and all four
outer gcds are nonsquares by that theorem. Whenever a repeated
width is even, all six rows are nonfull and the
[width theorem](arithmetic-widths.md) gives
$\operatorname{rad}(e)<e^\epsilon$ above an effective bound
for every $\epsilon>0$.

There is a sharper rule if one singleton is full. Use the
slot order and nonnegative primitive normal $h$ after switches
in [the two models](six.md#2-statement-for-moving-weights).
Write $p^k\parallel e$ for the other singleton, omitting
corner $o$. Now $k$ is the **actual** exponent. Then
$$
 v_2(h_o)=v_2(k)+
 \begin{cases}
  2 & \text{paired model},\\
  1 & \text{three-weight model, fourth slot an edge},\\
  2 & \text{three-weight model, fourth slot a corner}.
 \end{cases}                                                   \tag{5}
$$
In both three-weight placements only $s_-$ can be full.
In the last case the omitted corner cannot be the fourth slot.

Indeed the two corner weights still differ by two modulo four.
In the paired case the full singleton makes the absolute
signed sum at the other singleton vertex twice the absolute
difference of the corner weights. This has order two at 2.
In the three-weight case the absolute sum is $2h_4$ in
one-based numbering. An omission at slot four would require
gap $2k$ if $h_4>0$, impossible. If $h_4=0$ the full singleton
gives [exact three-weight equality](equality-uniform.md),
already effectively bounded. If $s_+$ were full, the sum on
$s_-$ would be $-2h_4$, so (4) would require an omission
in the first or fourth slot. The first is an edge and the
fourth has just been excluded. Thus in the last case (4) with
actual orders gives $v_2(h_o)=v_2(k)+1+v_2(h_4)$, forcing
$h_o$ divisible by four and $h_4$ exactly $2\bmod4$. In the
middle case $h_4$ is odd. These give (5) since the actual
gap is odd throughout.
