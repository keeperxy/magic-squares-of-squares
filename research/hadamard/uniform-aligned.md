# A uniform rank obstruction on the aligned quartics

**Proposed proof, 2026-12-29. AI-generated research, unrefereed.**

The [denominator-thirteen method](thirteen-dyadic.md) has a local
part independent of the denominator. The rank criterion below
needs no computation in a local field.

Let $A^2+B^2=n^2$ be primitive with $n>1$, $A$ odd and $B$
even. Then $4\mid B$. Put
$$
 K=A^2-B^2,\quad J=-K,\quad
 h_\epsilon=-4AB+\epsilon n^2,\quad
 d_\epsilon=5n^2-8\epsilon AB,\quad \epsilon=\pm1.
$$
Consider coprime integers $m,l$ for which both
$$
 J^2(m^2-l^2)^2+2Jh_\epsilon ml(m^2-l^2)-4J^2m^2l^2           \tag{1}
$$
are nonzero squares. We identify $(m,l)$ up to simultaneous
negation or rotation to $(-l,m)$. As in
[the denominator-thirteen argument](thirteen-dyadic.md#1-one-real-quadratic-class),
odd $m,l$ give twelve modulo sixteen. Make $m$ odd. Then
$l\equiv2\bmod4$ would give five modulo eight, so $4\mid l$.
Define
$$
 t=-\frac{ml}{J(m^2-l^2)},\qquad
 p=h_\epsilon+n\sqrt{d_\epsilon},\qquad
 q=h_{-\epsilon}+n\sqrt{d_{-\epsilon}},\qquad b=2J\mathrm i .
$$
The parameter $t$ distinguishes the equivalence classes, by
solving for $l/m$.

For either sign fix the real quadratic class
$$
 [j]=[J\{J(m^2-l^2)+pml\}]
           \in \mathbf Q(\sqrt{d_\epsilon})^\times/
                         \mathbf Q(\sqrt{d_\epsilon})^{\times2}.
                                                               \tag{2}
$$
We use a representative $j$ of this form. Write $q'$ for the
conjugate of $q$ in its real quadratic field. Set
$$
 F=\mathbf Q(\mathrm i,\sqrt{d_\epsilon}),\quad
 R=j(p-q')(b-q)/4,\quad R'=j(p-q)(b-q')/4 .
$$
Then $R+R',RR'$ belong to $F$.

**Theorem.** Two distinct parameters satisfying (1) with the same
class (2) force
$$
           \operatorname{rank} E_j(F)\ge2,\qquad
           E_j:\ y^2=x(x-R)(x-R').
$$
In fact their associated points are independent modulo torsion
already in the dyadic completion of $F$. One parameter forces
rank at least one.

## 1. The points

We have $pp' = qq'=-4J^2$, where $p'$ denotes the real quadratic
conjugate of $p$. Also
$$
 (p-q)(p-q')=4\epsilon n^2 p ,\qquad
 u=j(p-q)(p-q')/4=\epsilon j n^2 p .                           \tag{3}
$$
Indeed $h_\epsilon^2+4J^2=n^2d_\epsilon$.
The product $(1-qt)(1-q't)$ is a rational square by (1).
Using $1-bt=(m+\mathrm il)^2/(m^2-l^2)$ and (2) gives
$$
      D(t)=j(1-pt)(1-bt)(1-qt)(1-q't)\in F^{\times2}.
$$
Hence on $E_j$ take the point
$$
 x(t)=u\frac{1-bt}{1-pt},\qquad
 y(t)=\frac{u(p-b)\sqrt{D(t)}}{2(1-pt)^2}.                     \tag{4}
$$
For example $x(t)-R=j(p-q')(p-b)(1-qt)/(4(1-pt))$.
The other difference is obtained by interchanging $q,q'$.
Both roots are nonzero and distinct, since $p-b\ne0$,
$q\ne q'$ and (3) is nonzero.

## 2. Four independent local classes

Write $K_2=\mathbf Q_2(\sqrt5)$ and $L_2=K_2(\mathrm i)$.
Both $d_\epsilon$ are five modulo eight, so $L_2$ is the unique
dyadic completion of $F$ and contains all three roots. Use
congruences modulo powers of **two** in these fields.
Choose the square roots of $d_{\pm\epsilon}$ so that
$$
                \sqrt{d_{\pm\epsilon}}\equiv n\sqrt5\pmod{16}.
$$
Indeed $d_{\pm\epsilon}/(5n^2)\equiv1\bmod32$.
For $d_\epsilon$ this just chooses an embedding. The two
choices for the other root only interchange $R,R'$.

Now $t\equiv0\bmod4$, $j\equiv1\bmod8$, and $J\equiv-1\bmod8$.
With $a=(\epsilon+\sqrt5)/2$ we have modulo eight
$$
   p/2\equiv a,\qquad q/2\equiv a-\epsilon,\qquad
   q'/2\equiv-a,\qquad b/2\equiv-\mathrm i .
$$
Since $(p-q)/2\equiv\epsilon$, equation (3) gives
$(p-q')/4\equiv a\bmod8$. Thus
$$
       R/2\equiv-(a\mathrm i+1),\qquad
       R'\equiv\epsilon(a-\mathrm i),\qquad
       u/2\equiv\epsilon a\pmod8.                              \tag{5}
$$
Here $a^2=1+\epsilon a$ was used in the expression for $R$.

Use the local Kummer pair
$\delta=[x-R,x-R']$ in the two copies of $L_2^\times/L_2^{\times2}$,
taking the derivative of the cubic at a zero of a factor.
The chord identity makes this a homomorphism, trivial on doubles.
Let $T=(0,0)$ and $T_R=(R,0)$. We claim that
$$
   \delta(T),\qquad \delta(T_R),\qquad \delta(P(t)),\qquad
                Y=[1+4R',1+4R]                                \tag{6}
$$
are independent. Here $P(t)$ is the point of (4).

Take the product of the two components. The four images are
$$
             1,\qquad [R'],\qquad [2a],\qquad
                       [1+4\epsilon(a-1)] .
$$
Indeed $R/R'$ has class $[-2\mathrm i]=1$ by (5), and
$x(t)/u\equiv1\bmod8$. For $Y$, note that $R$ is even and
$R'\equiv\epsilon(a-1)\bmod(1+\mathrm i)$. Units congruent
to one modulo $(1+\mathrm i)^5$ are squares by Hensel's lemma.
The sign $\epsilon$ is itself a square in $L_2$.

Only $R'$ has nonsquare norm down to $\mathbf Q_2$, of class
$[5]$ since the norm of $a^2+1$ from $K_2$ is five.
An element of $K_2$ square in $L_2$ must be a square or a
negative square in $K_2$. The order of $2a$ in $K_2$ is odd.
The unit $1+4\epsilon(a-1)$ is nonsquare there since a square
root would be $1+2w$ and
$w^2+w=\epsilon(a-1)$ is impossible by the residue trace one
in $\mathbf F_4$. Its negative is also nonsquare, being minus
one modulo four. Thus the last three products are independent.
The first vector itself is nontrivial by the class of $R'$ in
its second component. This proves (6).

## 3. Independence of two points

The injectivity of $\delta$ on local two-torsion excludes local
points of order four. A torsion point therefore has Kummer class
in the span of $\delta(T),\delta(T_R)$, so $P(t)$ is nontorsion.

Suppose $t_1\ne t_2$ and let $h=v_2(t_2-t_1)\ge2$.
The radicands in (4) are one modulo eight. Choose the signs
of their roots to be one modulo four at the dyadic place.
Then $G=P(t_2)-P(t_1)$ satisfies
$$
         z(G)\equiv2^h\pmod{2^{h+1}},\qquad z=-x/y .
$$
Indeed the abscissa difference in (4) is
$u(p-b)(t_2-t_1)/((1-pt_2)(1-pt_1))$. The ordinate sum divided
by $u(p-b)$ is one modulo two. Hence the chord slope $\lambda$
has $2^h\lambda\equiv1\bmod2$. The input coordinates are
integral, so the addition formulas give $z(G)\lambda\equiv1\bmod2$.

In the formal group doubling maps $z\in2^k\mathcal O_{L_2}$
bijectively to $2^{k+1}\mathcal O_{L_2}$ for $k\ge1$, taking
$z$ to $2z\bmod2^{k+2}$. This follows by successive lifting
from the integral odd series $[2]z=2z+O(z^3)$. Odd multipliers
preserve the leading residue. If the two points were dependent
modulo torsion we could multiply away torsion and write
$mG=n'P(t_1)$ with nonzero integer $m$. Put
$d=h+v_2(m)-1\ge1$. Then
$$
                  2^d H=n'P(t_1)
$$
for a local formal point $H$ with $z(H)\equiv2\bmod4$.

Apply $\delta$. By (6), $n'$ is even. Dividing by two gives
an equality up to local two-torsion. At each subsequent step
the right hand multiplier must again be even and the torsion
difference zero by (6), as long as a factor of two remains
on the left. We conclude that $H$ is an integral multiple
of $P(t_1)$ up to local two-torsion. But
$x(H)=z(H)^{-2}+R+R'+O(z(H)^2)$ gives
$$
  (x(H)-R)z(H)^2\equiv1+4R'\pmod8
$$
and similarly for the other factor. Thus $\delta(H)=Y$,
contrary to (6).

## 4. Two explicit classes with reference points

The parameters
$$
            t=0\quad\text{and}\quad t=AB/K^2
$$
arise from $(m,l)=(1,0),(A,B)$ respectively. In the second
case (1) is $K^2 n^2(A-\epsilon B)^2$.
Their classes (2) are
$$
            1,\qquad [nK((M-2\epsilon N)^2+N^2)] ,             \tag{7}
$$
where $A=M^2-N^2$, $B=2MN$ and $n=M^2+N^2$.
The primitive Pythagorean parametrization permits the indicated
choice of $M,N$. Interchanging $M,N$ allows either sign of $A$.

Indeed for the second parameter the expression in (2) is
$K(K^2-pAB)$. Write
$$
 K^2-pAB=nW,\qquad
 W=n(n^2-\epsilon AB)-AB\sqrt{d_\epsilon}.
$$
The norm of $W$ is $K^2(A-\epsilon B)^2$. Hence
$(W+K(A-\epsilon B))^2/W$ is
$$
 2[n(n^2-\epsilon AB)+K(A-\epsilon B)]
       =4M^2(N+\epsilon M)^2((M-2\epsilon N)^2+N^2),
$$
which gives (7).

## 5. Neither reference point can occur in a proper grid

Suppose $U=U_s=(A+\mathrm iB)/n$ is a vertex with $|K|/L$
square and $V$ is the vertex with both edge signs reversed.
Take $C+\mathrm iD=Z_c^{s_c}Z_d^{s_d}$, so
$U/V=(C+\mathrm iD)^2$. Write
$C+\mathrm iD=(m+\mathrm il)/(m-\mathrm il)$.
The [aligned classes](../aligned-curve/areas.md#1-removing-the-denominators)
give
$$
 \Re(UV)\pm\tfrac12\Im(U/V)
      =\frac{K(C^2-D^2)+(4AB\pm n^2)CD}{n^2}
                     \in K\mathbf Q^{\times2}.
$$
Thus (1) holds. The first parameter of §4 would give
$C+\mathrm iD=\pm1$ and equal absolute edge offsets. The second
would give $C+\mathrm iD=\pm U^2$, so $V=U^{-3}$. Now
$$
        X=\Re(UV)=K/n^2,\qquad Y=\Re(U/V)=2X^2-1 .
$$
Use the [two conics](common-parts.md#2-denominators-and-a-norm-identity),
interchanging $a,b$ if necessary to put $1+Y$ on the $a^2$ term
of the second conic. For $v=s_as_b\,b/a$ we obtain
$$
 \begin{aligned}
 0&=(1-Y^2)(1+2Xv+v^2)-2(1-X^2)((1+Y)+(1-Y)v^2)\\
  &=4v(1-X^2)((2X^2-1)v+2X^3).
 \end{aligned}
$$
The root $v=0$ is excluded. The other gives
$$
       a^2=\frac{(1-X^2)(2X^2-1)^2}{1-4X^2(1-X^2)^2}.
$$
Since $1-X^2=(2AB/n^2)^2$, the denominator must be a rational
square $Z^2$. Thus $(u,w)=(1-X^2,(Z-1)/2)$ lies on
$$
                    w^2+w=u^3-u^2 .                           \tag{8}
$$

But $0<u<1$ and $(4u,8w+4)$ lies on
$y^2=x^3-4x^2+16$. This is precisely the
[doubled-corner obstruction](../endpoints/README.md#6-the-two-pairs),
with a [descent for the cubic](../endpoints/descent.md#absolute-discriminant-44).
Thus the second parameter is also impossible.

Consequently any grid parameter in either reference class (7)
forces rank at least two on its indicated twist, for each sign
where this occurs.
