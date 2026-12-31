# A pencil at one of four full directions

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

In a primitive proper grid with center $e^2$, suppose that all rows
are full and the four projective directions of one parity occur.
Let $P$ denote the entire block product in any one of these
directions. There is no hypothesis on axial square classes.

**Theorem.** For each of the four blocks,
$$
                  e>\frac{960}{\sqrt{10}}P^2>303P^2 .
$$
For lower bounds using only generic orders of Laurent polynomials
on the four full directions, the exponent two is optimal. The
second assertion concerns this method alone.

## 1. Two linear forms

Let $a,b,c=a+b,d=a-b$ be offsets in center-one units, and use
the physical phases $W_j=R_j+\mathrm i j$ with $R_j\equiv1\bmod4$.
For the marked block take the row $(1,s,u,v)$ and set
$$
 A=R_a,\qquad B=sR_b,\qquad C=uR_c,\qquad D=vR_d,\qquad
 L=2A-C-D,\qquad M=2B-C+D .
$$
The integer $e^2L$ is divisible by $P^4$, and so is $e^2 M$.
Indeed, for $q^l\parallel P$ take the place where $W_a$ has
pole order $2l$. If $n_j$ denotes the row entry, the difference
$n_jR_j-\mathrm i j=n_jW_j^{-n_j}$ has order $2l$. The linear
terms cancel in both forms. As their values are rational, the
valuation bound holds over $\mathbf Q$.

Write $\Phi$ for the following integral combination.

| Condition | $\Phi$ |
|---|---|
| $u=v=1$ | $L$ |
| $u=v=-1$ | $L-2sM$ |
| $v=-u,\ s=u$ | $sM$ |
| $v=-u,\ s=-u$ | $sM-2L$ |

Each row is a linear combination of the four $R_j$ with coefficient
sum zero and absolute coefficient sum at most ten. In the first and
third rows $\Phi=2R_j-R_c-R_d$ for $j=a$ or $b$. This is nonzero
by the strict triangle inequality. Indeed equality would make $W_a$
the average of $W_c,W_d$ in the first case, or $W_b$ the average of
$W_c,W_d^{-1}$ in the third, forcing a zero offset.

For the other two rows use the [quartic matching theorem](../four-prime-endpoints/quartic.md#1-consequences-for-four-full-directions),
which gives $64\mid a,b$ at two. Put $m=\min(v_2(a),v_2(b))\ge6$.
For each slot,
$$
       R_j=1-j^2/2+O(2^{4m-3}).
$$
Indeed $R_j-1=-j^2/(R_j+1)$ first gives order at least $2m-1$,
and substituting into $2(R_j-1)=-j^2-(R_j-1)^2$ gives the claim.
The quadratic parts of $\Phi$ in rows two and four are
$$
        -2a^2+b^2+4s ab,\qquad a^2-2b^2-4u ab
$$
respectively. They have order $2m$ or $2m+1$ since the first
two terms have different valuation parities and the cross term
has order at least $2m+2$. This proves nonvanishing. All four
rows have quadratic parts with integral coefficients, the other
two being $b^2$ and $a^2$. Thus $2^{12}\mid\Phi$ at two.

Neither three nor five divides $e$. The first is inert. For the
second, fullness would make all four integral offsets nonzero
modulo five, each a square because $5\mid e$. But two nonzero
squares modulo five agree up to sign, so an edge offset would vanish.
At either prime $\ell=3,5$ the norm-one group has order four.
The $W_j$ are squares in it, and all their ratios are fourth
powers because each center prime has full magnitude at every slot.
For the latter assertion use the Gaussian phase factorization
with every unit fixed by $Z_j\equiv1\bmod4$, where $Z_j^2=W_j$.
Thus all $W_j$ reduce to the same sign. Every offset vanishes
modulo $\ell$, so $R_j^2=1-j^2$ gives the same sign modulo
$\ell^2$. The coefficient sum now gives $\ell^2\mid\Phi$.

Since all $|R_j|<1$ and $P$ is prime to 30,
$$
              960^2P^4=2^{12}3^2 5^2 P^4
                     \le e^2|\Phi|<10e^2 .
$$

## 2. A weighted obstruction on four lines

Consider the complex affine surface with $x=\mathrm i a$,
$y=\mathrm i b$ and
$$
          (A^2,B^2,C^2,D^2)
          =(1+x^2,1+y^2,1+(x+y)^2,1+(x-y)^2).
$$
Homogenize using the coordinate $h$ in place of each constant 1
before squaring. This is the [phase surface](../global-gaussian/runge.md#2-intersections-force-the-negative-case),
up to signs. The boundary $h=0$ consists of sixteen lines. For
each sign vector $\sigma$, take the line on which the four
coordinates are the signed versions of $(x,y,x+y,x-y)$. Opposite
vectors give a projective direction. For a nonzero regular
function $f$ on the affine surface let $a_\sigma$ be the average
of its two boundary orders in this direction, with poles negative.
The four occupied directions are of even parity after the sign
changes defining $A,B,C,D$. We claim
$$
               \boxed{3a_{++++}+a_{++--}+a_{+-+-}+a_{+--+}
                         \le0 .}                                 \tag{1}
$$

To see this use the pencil $L=\tau M$ for generic complex $\tau$,
taking the projective closure of its affine fibers. The two forms
have no common affine zero, since
$$
                   4AL+4BM-L^2-M^2=4h^2 .
$$
We record all boundary points of a generic fiber and their
multiplicities. At a smooth point of a boundary line, $h$ and the
slope $t=y/x$ in the chart $x=1$ are local coordinates. On the
last three even lines the ratios $L/M$ are respectively
$$
                 1/t,\qquad -(1-t)/(1+t),\qquad (1+t)/(1-t) .
$$
Thus the pencil cuts one simple point on each. On the first line
$L,M$ both vanish. Expanding the radicals to order two gives
$$
 L/h^2=-t^2/(1-t^2)+O(h^2),\qquad
 M/h^2=1/(t(1-t^2))+O(h^2).
$$
After removing the common factor the ratio on this line is
$-t^3$, giving three simple points. At each of these points the
closure of the affine fiber meets the boundary transversely.
The opposite lines give the same counts, since changing all four
signs preserves the ratios.

On every odd line the ratio is constant. In fact it differs from
one of the two all-equal sign vectors in one slot. Both linear forms
vanish at the node where that slot vanishes, and at least one form
restricts to a nonzero linear form on the odd line. Thus the only
possible extra points lie at nodes incident to an all-equal line.
Here there are no extra points. In a projective chart fixing a
nonzero offset, use coordinates $u_0,v_0$ equal to the sum and
difference of the vanishing radical and its signed offset.
They satisfy $u_0 v_0=h^2$. Choose labels so the all-equal line
is $u_0=h=0$. The other radicals are analytic functions of
$u_0,v_0$ by the choice of their nonzero roots, since they depend
on $h$ only via $h^2=u_0v_0$. As a function of $u_0,v_0$ the form
$L-\tau M$ is therefore divisible by $u_0$. Its restriction to
$v_0=0$ has a simple zero for generic $\tau$ by the odd-line
calculation. Thus the quotient is a unit and no affine fiber
accumulates at that node.

A generic fiber avoids any prescribed finite set of points on
the nonconstant boundary lines and has no component in the
affine zero set of $f$. On the normalization of each component,
the orders of $f$ sum to zero. There are no affine poles. At the
listed points the orders are the generic line orders since the
intersection is transverse and one can avoid the exceptional
zeros or poles of the leading coefficients. Summing proves (1).

In particular, assigning order at least $G$ at the marked block
and order at least $-S$ at each other block gives $G\le S$.
For a rational Laurent value nonzero on the grid these orders
alone give a comparison of the form
$P^{2G}\le C(e/P)^{2S}$, with exponent $1+G/S\le2$.
The same generic obstruction applies on a finite monomial
cover by taking the norm. There is a single divisor above
each line on such a cover by the
[full-line calculation](../global-gaussian/runge.md#3-units-and-covers),
and the order downstairs of the norm is the cover degree times
the order upstairs measured in units of $h$. This argument does
not constrain extra vanishing at particular residue values or a
method selecting only some branches on a different cover.
