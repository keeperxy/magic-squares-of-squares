# A uniform rank obstruction from one aligned square

**Proposed proof, 2026-12-29. AI-generated research, unrefereed.**

The method at [denominator twenty-nine](twenty-nine.md)
gives a real quadratic rank condition for a single quartic.
The cost of using one square instead of
[both squares](uniform-aligned.md) is a change in the twist.
For vertices of a proper grid the extra factor has prescribed
support, as shown in [the support calculation](aligned-support.md).

Take the notation of [the two quartics](uniform-aligned.md).
Fix $\epsilon=\pm1$ and abbreviate $h=h_\epsilon$,
$d=d_\epsilon$, $K'=\mathbf Q(\sqrt d)$,
$\alpha=(h+n\sqrt d)/2$. For any coprime integers $m,l$ satisfying
the single nonzero square condition (1) with this sign, set
$$
 C=\frac{m^2-l^2}{m^2+l^2},\qquad D=\frac{2ml}{m^2+l^2},\qquad
 \xi=JC+\alpha D,\qquad \rho=\alpha C-JD .
$$
Normalize $m$ odd and $4\mid l$ by rotation as before.
Then $\xi$ has nonzero square norm, and therefore rational
square class over $K'$. Indeed for $a+b\sqrt d$ of norm $w^2$
with $b\ne0$, its class equals $[2(a+w)]$ by squaring
$a+b\sqrt d+w$. Fix a representative $L_0$ of $[\xi]$.

**Theorem.** Two different normalized values $r=l/m$ in this
class force rank at least two for
$$
    E:\quad y^2=x^3+\Delta x\quad\text{over }K',\qquad
    \Delta=-L_0^2(J^2+\alpha^2).
$$
A single value forces rank at least one.
For comparison with the two-quartic criterion, the class there
is $[j]=[J(m^2+l^2)L_0]$.

## Proof

As $\xi^2+\rho^2=J^2+\alpha^2$, put
$$
        P(r)=(-L_0\xi,-L_0^2 w\rho),\qquad w^2=\xi/L_0 .
$$
This defines a point of $E(K')$. Scaling $L_0$ by a square
does not change the rank, so take $L_0$ to be the value of
$\xi$ at any one of the parameters under comparison.

The completion at two is the unramified quadratic extension
since $d\equiv5\bmod8$. Use the formal parameter $z=-x/y$.
We have $C\equiv1$, $D\equiv0\bmod8$. Thus all the values
of $\xi$ are $J\bmod8$ and those of $\rho$ are $\alpha\bmod8$.
Choose $w\equiv1\bmod4$ at this place. Modulo two,
$\alpha$ satisfies $\alpha^2+\alpha+1=0$ by its trace $h$
and norm $-J^2$. Therefore
$$
          x\equiv1,\qquad y\equiv\alpha,\qquad
          \Delta\equiv1+\alpha^2\equiv\alpha\pmod2 .
$$
Twice the tangent slope has residue
$(1+\alpha)/\alpha=\alpha$, which gives
$$
                   z(2P(r))/2\equiv1/\alpha\pmod2 .
$$
Here a slope $\lambda$ of negative order between integral
points, also for the tangent, gives $z\lambda\equiv1\bmod2$
for the resulting sum by the addition law.

For two distinct normalized parameters let $j=v_2(r_2-r_1)\ge2$.
The quantity $(\xi_2-\xi_1)/(2(r_2-r_1))$ has residue $\alpha$
by the formulas for $C,D$. Thus the difference of the abscissas
divided by $2(r_2-r_1)$ and the sum of the ordinates divided
by two both have residue $\alpha$. The chord for the difference
gives
$$
      z(P(r_2)-P(r_1))/2^j\equiv1\pmod2.
$$
For a point with $v_2(z)\ge1$ the residue after removing the
exact power of two is preserved by nonzero integer multipliers.
Indeed odd multipliers preserve it by the linear term in the
integral formal series and $[2]z=2z+O(z^3)$. In particular such
a point with nonzero parameter has infinite order. Since the two
displayed residues are different, the points $2P(r_1)$ and
$P(r_2)-P(r_1)$ cannot have equal nonzero multiples.
This proves the assertion.

## Grid consequences

For a proper grid at a vertex with $|K|/L$ square, the two
reference circle points in
[the two-quartic calculation](uniform-aligned.md#4-two-explicit-classes-with-reference-points)
cannot themselves occur. Their values of $m^2+l^2$ are squares.
Thus if $[L_0]$ is either of the classes
$$
          [J],\qquad [-n((M-2\epsilon N)^2+N^2)]
$$
in the notation of that calculation, the rank must be at least
two. If the classes coincide, this conclusion already follows
from the two reference points themselves.
