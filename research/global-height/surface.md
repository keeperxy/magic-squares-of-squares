# The alternative bound via effective Bombieri–Lang and Mordell

**Proposed result.** Let $z$ be the vector of the nine positive square
roots of a $3\times3$ magic square of **distinct** squares, divided by
their common gcd. Let $e$ be the resulting center root. With natural logs,

$$
 \log e\ \le\ \log\max_i z_i\ \le\ A(8,10).
$$

Here $A$ is the [Ackermann function used in mathlib](https://github.com/leanprover-community/mathlib4/blob/fc4f59e577feb1a4956671bc04ac18aaaf8cd842/Mathlib/Computability/Ackermann.lean).
The bound is explicit but far beyond a feasible search. It does not decide
existence. For three distinct prime divisors of $e$, the independent
[three-prime bound](../three-prime-bound/) is much smaller.

This argument uses two **effective** theorems in the same pinned revision
of Sernau's `abc-lean` as [Lavault's paper](https://hexagonmath.org/pdf/2612.08411v1).
Lavault uses qualitative finiteness. We keep his surface and high-genus
calculation, bound the size of the exceptional equation, then project its
lifts to plane curves with controlled degree and height. The last step has
to allow singular rational points and components defined over extensions.

## The surface alternative

Use the [Lucas ordering](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/ConditionalFiniteness.lean#L60)
for the squared entries,

$$
 \begin{pmatrix}
 z_3^2&z_5^2&z_4^2\\
 z_7^2&z_0^2&z_8^2\\
 z_2^2&z_6^2&z_1^2
 \end{pmatrix}.
$$

With $z_0=e$, put $u=z_1/e,\ v=z_2/e$. The six remaining normalized
squares, in increasing index order, are

$$
 2-u^2,\quad 2-v^2,\quad u^2+v^2-1,\quad 3-u^2-v^2,\quad
 1+u^2-v^2,\quad 1-u^2+v^2.
$$

Consider the projective surface of the **roots**. Lavault proves
[general type and the point criterion](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/Finiteness/Jalon1Bridge.lean#L130)
and establishes that the two corner ratios are
[independent parameters](https://github.com/ALavault/mss-finiteness-lean/blob/5096afc1b46c1eb26b5489617e1581ce94b22da0/MSS/Tracks/Finiteness/VarietySurface.lean).
The chart $z_0\ne0$ has size 8. Its ambient space is $\mathbb P^8$.
For every coordinate, use $W^2$ minus its displayed squared value, also
using $1,u^2,v^2$ for the first three. These integer polynomials have
degree two and sum of absolute coefficients at most six.

Apply [effective Bombieri–Lang](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/BombieriLang.lean#L66)
with $g=8$ and both fields equal to $\mathbb Q$. Its height is the
logarithmic projective height $h([z])=\log\max_i z_i$ for our primitive
vector. The field degree and discriminant equal one. This gives either

- $h([z])\le A(8,10)$, or
- a nonzero $F\in\mathbb Z[U,V]$ with $F(u,v)=0$, total degree at most
  $B=A(8,9)$ and sum of absolute coefficients at most $2^B$.

The second case gives a finite list of possible equations. It does not
by itself bound the height of a point on even one of them.

## Closing the exceptional case

The [exceptional-curve proposition](exceptional.md) gives
$h([z])<(128B)^{2\cdot10^{15}+2}$. Its inputs are Lavault's theorem on
the genus of each lift through a distinct square and Sernau's
[effective Mordell theorem](https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/Mordell.lean#L103).

For the last numerical comparison use $A(0,n)=n+1$,
$A(m+1,0)=A(m,1)$, $A(m+1,n+1)=A(m,A(m+1,n))$.
The function is increasing in both arguments and $A(3,n)=2^{n+3}-3$.
In particular $B\ge A(4,2)>2^{64}$ and
$A(4,n)\ge n^n$ for $n\ge1$. For the latter, $A(4,0)=13$, and
$A(4,j+1)\ge 2^{A(4,j)}$ gives $A(4,j)\ge(j+1)^2$ by induction
(check $j=1$ directly). Thus $A(4,n)\ge 2^{n^2}\ge n^n$. Consequently

$$
 (128B)^{2\cdot10^{15}+2} \le B^{4\cdot10^{15}+4}
 <B^B \le A(7,B)= A(8,10).
$$

## Scope of verification

[LucasSize.lean](LucasSize.lean) checks the nine equations, their size and
the application to rational points against the exact arithmetic statement.
[SurfaceBound.lean](SurfaceBound.lean) connects this to Lavault's proof of
general type and Sernau's theorem. The exceptional-curve proposition is
a mathematical argument in this repository, outside those Lean files.

These are unrefereed AI-generated arguments, including the two external
formalizations. The [MIT verification record](https://math.mit.edu/~drew/abc-lean/)
for the arithmetic library concerns the formal statements and their proofs.
It does not independently validate our interpretation or our new argument.
