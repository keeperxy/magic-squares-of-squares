# A diagonal match excludes every match at the other small corner

**2026-12-29. Proposed AI-generated proof, unrefereed.**
Use the [edge terminology](common-edge.md) and a proper grid of
nine squares. Let $x,a$ be the two small corner roots, $b,c$ the
two large ones, with $x,c$ and $a,b$ opposite. Write $e$ for
the center root, $y$ for the midpoint root of $x,a$ and $r$
for the midpoint root of $x,b$.

**Theorem.** Suppose the edge to $x$ and the diagonal to $b$
match at $a$. Then **no** two incident edges match at $x$.

Indeed the [common-edge theorem](common-edge.md) already excludes
a match at $x$ involving the edge to $a$. We have to exclude
the match of the two edges to $b,c$ at $x$.

## 1. The indices must differ from a doubling by one

Write $\lambda=1+\sqrt2$, $q=\lambda^2$,
$q^i=U_i+V_i\sqrt2$ and $\lambda^i=A_i+B_i\sqrt2$.
Since both $b,c$ are larger than $x,a$, their ratio in either
order is below $\sqrt2$, by $x^2+c^2=a^2+b^2=2e^2$.
The ratio of $b+\sqrt2 r$ and $c+\sqrt2 e$ in either order is
also below $\sqrt2$, since these have the form
$z+\sqrt{z^2+x^2}$. The assumed match at $x$ can therefore
only be a product relation. At $a$ use the positive exponent
taking the smaller endpoint to the larger one. Together
$$
 b+\sqrt2 r=q^m(-c+\sqrt2 e),\qquad
 b+\sqrt2 e=q^n(\epsilon x+\sqrt2 y),\qquad \epsilon=\pm1 ,
$$
for $m,n\ge2$ by the [one-step exclusion](one-step.md).
In particular, writing $x'=\epsilon x$, we have
$$
 b=2V_m e-U_m c,\qquad x'=U_n b-2V_n e,\qquad
 y=U_n e-V_n b .
$$
Thus with $K=U_m U_n$, $D=2(U_n V_m-V_n)$ the line
$x'+Kc=De$ meets $x'^2+c^2=2e^2$ rationally. Consequently
$$
             W^2=2(1+K^2)-D^2=4(1+V_m V_{2n})
$$
for a positive integer $W$. Equality of $m$ and $2n$ is
impossible since $1+V_m^2$ is between consecutive squares.
The [third square test](two-indices.md) now gives
$m=2n+h$ with $h=\pm1$. Also $W=2B_{4n+h}$.

## 2. The two line intersections

The solutions in $(x'/e,c/e)$ are
$$
                \left(\frac{D\pm K W}{1+K^2},
                       \frac{KD\mp W}{1+K^2}\right).
$$
One is the repeated-corner solution $x=a=y=1$, $x'=h$,
$b=c=A_m$ and $r=e=B_m$. Indeed
$q^n(h+\sqrt2)=\lambda^m$ and
$q^m(-A_m+\sqrt2 B_m)=\lambda^m$. As $0<D<2K$ and $W>2$,
this is the solution with sign $h$ in the first coordinate.
We must therefore have
$$
     \frac{x'}e=\frac{D-h K W}{1+K^2},\qquad
     \frac ce=\frac{KD+h W}{1+K^2}.                           \tag{1}
$$

For $h=-1$ we have $V_n W>2K$, since $V_n/U_n>2/3$
by the explicit powers and $n\ge2$, while
$W=2B_{2m+1}=2(U_m+V_m)$ gives $W/U_m>3$.
It follows that $V_n x'/e>1$, whereas
$e=U_n y+V_n x'$ with $y>0$. This excludes that sign.

## 3. The other midpoint for $h=1$

Scale the roots rationally so that
$e=(1+K^2)/B_{2n+1}$. Write $t=q^n$, $d=\sqrt2$, with
$\operatorname{Tr}$ the trace from $\mathbb Q(\sqrt2)$.
Substitute (1) into $b=2V_m e-U_m c$ and $y=U_n e-V_n b$.
Using $B_{2n+1}=((1+d)t+(d-1)/t)/(2d)$ gives
$$
 \begin{aligned}
 e&=\operatorname{Tr}\left(\frac{10+7d}8t^5+
              \frac{18+13d}8t^3+\frac{6+d}4t\right),\\
 y&=3+\operatorname{Tr}\left(\frac{7+5d}2t^4\right).
 \end{aligned}
$$
In this scaling $8e$ and $8y$ are integers. The opposite side
midpoint still requires $F=2e^2-y^2$ to be a rational square,
so $8\sqrt F$ must be integral.

Set
$$
 T=\operatorname{Tr}\left(\frac{7+5d}4 t^5-
            \frac{1+d}4t^3+\frac{7+7d}2t\right).
$$
Direct multiplication, using $\bar t=1/t$, yields
$$
       F-T^2=24+\operatorname{Tr}\big((12+8d)(t^4-2t^2)\big).
$$
For $t\ge q^2>33$ this is positive and less than $24t^4$,
and $T>3t^5$. Thus $0<\sqrt F-T<4/t<1/8$, contradicting
the integrality of $8T$ and $8\sqrt F$.
