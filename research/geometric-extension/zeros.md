# Simultaneous relations at the two zero-step fibers

This is the curve calculation used in the
[joint height theorem](joint.md). Let $p,q$ be nonconstant
functions on a smooth complete complex curve. On
$\mathcal E:y^2=x^3-x$ take the two triples
$$
 x(R_i)=(1+ip)/q,\qquad x(S_j)=(1+jq)/p,\qquad
 i,j\in\{-1,0,1\}.
$$
Assume a specialization comes from a proper rational grid
with $p=A/E$, $q=B/E$, $E=e^2$. The curve may already include
a finite cover for the ordinates.

**Lemma.** There cannot be nonzero integer vectors $m,n$ such
that both $\sum m_i R_i$ and $\sum n_j S_j$ are constant torsion
points. This statement does not require the two torsion orders
to be bounded.

We use the [small-degree torsion calculation](small-torsion.md)
for the fixed curve. Local expansions may use Puiseux series,
and individual signs in the integer relations can be changed
to match the chosen branches. Their absolute values remain fixed.
A torsion combination of points specializing to torsion has
zero local logarithm after subtracting the specialized values.
Near infinity the logarithm, up to sign, is
$x^{-1/2}(1+O(x^{-2}))$, with the correction a series in $x^{-2}$.
At any finite nonbranch abscissa use a primitive $F$ of
$dx/(2\sqrt{x^3-x})$ on the chosen branch. Near $x=1$ use a
local logarithm based at $(1,0)$, equal to a nonzero constant
times $\sqrt{x-1}(1+O(x-1))$ up to sign. Analogous expansions
hold at the other branches.

## 1. Exceptional limits at a zero of $q$

Choose any zero of $q$, and denote the order there by $v$.

**Both steps tend to zero.** If $p\to0$, the three $R_i$
are formal. Divide their logarithms by $\sqrt q$ and choose
compatible signs. The resulting functions have the form
$h(ip,q^2)$ with $h(z,0)=(1+z)^{-1/2}$ analytic at zero.
A constant linear relation first needs $\sum m_i=0$.
Subtracting the common term $h(0,q^2)$ and dividing by $p$
gives $m_+=m_-$. The second difference divided by $p^2$
now has nonzero limit $h_{zz}(0,0)$, impossible.

**The other step tends to infinity.** If $p$ has a pole,
translate the $S_j$ by $(0,0)$ to get abscissas
$-p/(1+jq)$. Dividing the formal logarithms by
$1/\sqrt{-p}$ gives $h(jq,1/p^2)$ with
$h(z,0)=(1+z)^{1/2}$. The same first and second differences
exclude a nonzero $n$.

**The other step tends to a branch value.** Changing $p$ to
$-p$ if needed, suppose $p\to1$. This exchanges the outside
$R$ points and applies the common CM automorphism
$(x,y)\mapsto(-x,\mathrm i y)$ to the $S$ points, up to signs.
Put $a=v(p-1)$, $b=v(q)>0$.

* If $a<b$ the $R_i$ are formal. The depth of $R_-$ is
  $(b-a)/2$ and the other two have depth $b/2$ with leading
  logarithm ratio $\pm\sqrt2$. No rational relation is possible.
* If $a>b$ all $S_j$ specialize to $(1,0)$. The two outside
  logarithms have depth $b/2$ and leading ratio $\pm\mathrm i$,
  whereas the middle depth is $a/2$. Again there is no relation.
* If $a=b$, put $X=\lim(1-p)/q\ne0$. The two formal $R_0,R_+$
  have leading ratio $\pm\sqrt2$, so $m_-\ne0$.
  The specialization of $R_-$ at abscissa $X$ must be torsion.
  The deviations $x(S_j)-1$ divided by $q$ tend to $X+j$.
  If $X=\pm1$ two nonzero leading logarithms have ratio
  $\pm\sqrt2$ or its reciprocal. The third is of strictly greater
  depth and not identically zero, since a proper grid forbids
  $x(S_j)\equiv1$. Otherwise we would need a nontrivial rational
  relation on $\sqrt{X-1},\sqrt X,\sqrt{X+1}$. This is excluded
  by [the torsion calculation](small-torsion.md#2-the-two-tests).

Thus the limiting value $a=\lim p$ at every zero of $q$
is finite and outside $\{0,\pm1\}$.

## 2. The two outside coefficients have equal magnitude

At a zero as above the three $R_i$ specialize to infinity.
The logarithm relation divided by $\sqrt q$ gives
$$
 g(p)=O(q^2),\qquad
 g(z)=\frac{m_-}{\sqrt{1-z}}+m_0+\frac{m_+}{\sqrt{1+z}} .
                                                                    \tag{1}
$$
Match signs of the $S_j$ so all specialize to the same point
over $x=1/a$ and put $N=n_-+n_0+n_+$ on these signs.

If $N=0$, take $v_0=1/p$ and expand the primitive
$F(v_0+j qv_0)$ on the common branch. The constant term
$F(v_0)$ cancels identically and the linear term forces
$n_+=n_-$. Hence $n_+=n_-\ne0$ and the quadratic term
requires $F''(1/a)=0$. This means $a^2=3$.

If $N\ne0$, the point with abscissa $1/a$ is torsion.
It follows from the [torsion calculation](small-torsion.md)
that $a$ is not rational. This is also true in the case $N=0$.
In particular the root $a$ of $g$ is simple. Otherwise the
equations $g(a)=g'(a)=0$ give $m_0 m_-m_+\ne0$ and
$$
 (1-a)^3=4m_-^2/m_0^2,\qquad
 (1+a)^3=4m_+^2/m_0^2 .
$$
By addition and subtraction, $a^2$ and $a(3+a^2)$ would be
rational. The only remaining case $a^2=-3$ gives two cubes
equal to $-8$, impossible.

Equation (1) therefore gives $p-a=O(q^2)$. Even when $N\ne0$,
the linear term in the expansion of the $S$ relation now
forces $n_+=n_-$, since $F(v_0)-F(1/a)=O(q^2)$.
They cannot both vanish as $p$ is nonconstant.
Since $p$ also has a zero, transposition proves
$$
 |n_-|=|n_+|\ne0,\qquad |m_-|=|m_+|\ne0.                       \tag{2}
$$

## 3. Collinearity

At a zero of $q$, (1) and (2) imply that
$$
 c=\frac{1}{\sqrt{1-a}}\ \pm\ \frac{1}{\sqrt{1+a}}
 \quad\text{is rational},\qquad |c|=|m_0/m_-| .
$$
It is nonzero since $a\ne0$. For a suitable sign of $r$,
$$
 r^2=\frac1{1-a^2},\qquad c^2=2r^2+2r .
$$
Hence $r$ is real of degree at most two. This excludes $a^2=3$,
so $N\ne0$ in §2 and $1/a$ is a torsion abscissa. By the
[second torsion test](small-torsion.md#2-the-two-tests) we
must have $c^2=1$. Thus the three $m_i$ have the same nonzero
absolute value.

All three $R_i$ specialize to infinity at this zero of $q$.
The signed sum with coefficients $\pm1$ is torsion, so its
specialization at infinity makes it identically the identity
on the constant elliptic curve. At our proper rational grid
we obtain three signed rational points with distinct abscissas
$E-A,E,E+A$ on $y^2=x^3-B^2x$ whose sum is the identity.
They lie on one nonvertical rational line. The square of its
slope equals the sum of the three abscissas, namely $3E=3e^2$.
This is impossible over $\mathbf Q$, proving the lemma.
