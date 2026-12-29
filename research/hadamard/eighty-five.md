# Denominator eighty-five

**Proposed computer-assisted proof, 2026-12-29. AI-generated research, unrefereed.**

**Theorem.** No vertex of a primitive magic square of nine distinct
positive squares can have least denominator 85.

The [composite calculation](composite-cm.md) excludes the normalized
vertices $(77\pm36\mathrm i)/85$. This note excludes the remaining
$(13\pm84\mathrm i)/85$. Its main step uses two independent characters
to test whether local halves can come from global points.

Run the [certificate](eighty_five.gp) in a fresh PARI/GP 2.17.3
or 2.19.1 session. It needs no class group or unit index calculation.

~~~sh
gp -fq -s256M research/hadamard/eighty_five.gp
~~~

Put
$$
        A=13,\qquad B=84,\qquad n=85,\qquad J=B^2-A^2=71\cdot97.
$$
For $h=-4AB+\epsilon n^2$ put $d=5n^2-8\epsilon AB$.

## 1. Two classes and an adjacent pair

Suppose $m,l$ are coprime integers with $m$ odd and $4\mid l$,
$m^2+l^2$ square and
$$
 J^2(m^2-l^2)^2+2Jhml(m^2-l^2)-4J^2m^2l^2
             \in\mathbf Q^{\times2}                            \tag{1}
$$
for both signs. We prove that $l/m=0$ or $84/13$. Both parameters
work by the [reference calculation](uniform-aligned.md#4-two-explicit-classes-with-reference-points).
The two sets of data are
$$
\begin{array}{c|r|c|c}
  \epsilon & h & d & k_0\\ \hline
 +1&2857&61\cdot449&-85J\cdot61\\
 -1&-11593&113\cdot397&-85J\cdot397
\end{array}
$$
The [aligned matrix](aligned-matrix.md#2-matrix), with blocks
$(5,17,71,97),(61,449),(113,397)$, has nullity three. The two
classes
$$
           [J\{J(m^2-l^2)+(h+85\sqrt d)ml\}]
$$
over the respective real quadratic fields are therefore both
trivial or both equal to the corresponding $[k_0]$.
Use $h=-11593$, $d=44861$ from now on. Choose the reference
$(m_0,l_0)=(1,0)$ in the first case and $(13,84)$ in the second.
Write $r=l/m$ and $r_0=l_0/m_0$.

Apply [the rational descent at twenty-five](twenty-five.md#2-a-rational-descent)
with $D_0=h^2+4J^2=85^2d$. It uses the curve
$Y^2=(J(1-r^2)+hr)^2-D_0r^2$ and the rational dual
$y^2=x(x^2+J^2D_0)$. For clarity, the dual abscissa image consists
of $1,d$ for this curve. The positive squarefree representative
$u$ has support among the primes of $J\cdot85d$, as the order at
two is even by dominance. At an odd prime write
$J^2D_0=p^v c$ with $c$ a unit. For $v=1$ the unit character of
$u$ must equal $(c/p)^{v_p(u)}$. For $v=2$ the coefficient $c$
is a square locally. Thus $u$ is locally square unless its
order is one, when $u/p$ must have the character of a square
root of $-c$. The script tests the 64 possible values of $u$.
Consequently the two points above $r,r_0$, with the appropriate
ordinate signs, differ by a double over the rationals. At zero
use the origin $(0,J)$. The abscissa $X$ on the rational elliptic
model has a double pole there with square leading coefficient, so
the adjacent-factor argument still applies, as in
[the doubling coset proof](../prime-vertices/adjacent.md#3-a-pair-of-adjacent-factors).

Let $a$ be a root of
$$
   (1-a^2)^2+(2h/J)a(1-a^2)-4a^2=0,\qquad b=(1+a)/(1-a) .
$$
The cyclic quartic $F=\mathbf Q(a)$ has four real embeddings.
The [adjacent factor argument](twenty-five.md#3-two-adjacent-factors-over-a-cyclic-quartic)
gives $[(r-a)(r-b)]=[j_0]$ in $F$, where
$j_0=(l_0-m_0a)(l_0-m_0b)$. Put
$$
 \pi=a-1,\quad U=\frac{j_0(b-a)}{\pi^2},\quad
 E:\ y^2=x(x^2-2Ux+2U^2).
$$
Since $1+r^2$ is square, we have points $P(r)$ and $P_0=P(r_0)$
with abscissa
$$
                x(r)=\frac{j_0(a^2+1)(r-b)}{\pi^2(r-a)}.
$$
This is precisely the curve and map (3) there.

## 2. A two-descent on the cyclic quartic

The script uses $H=F(\mathrm i)$, $R=U(1+\mathrm i)$ and
$R'=U(1-\mathrm i)$, with the prime denoting conjugation over $F$.
The Kummer coordinate of $E$ is $\delta=[x-R]$ in $H$. This is
the usual two-descent, whose triple of classes in the splitting
algebra is
$$
               (\mathrm N_{H/F}\delta,\delta,\delta') .
$$
At $T=(0,0)$ use $[-R]$ and at infinity the trivial class.
The field $H$ is Galois of degree eight with a unique prime over
two, of ramification degree two and residue degree four.
In $F$ the dyadic place $w$ has both degrees two. The uniformizer
is $\pi$ and a residue generator is
$$
         \omega=(1+\{J(a-1/a)-h\}/85)/2 .
$$
Indeed $\omega^2-\omega=(d-1)/4$.

Take the 25 primes of $H$ over the divisors of $2\cdot85Jd$ as
the support $S$. We have $R,R-R'\in\mathcal O_{H,S}^\times$.
All Selmer classes therefore have even valuations away from $S$.
As in [the dimension argument at twenty-five](twenty-five.md#4-rank-over-the-cyclic-quartic),
localization on the entire space of classes with this support
is injective. Otherwise the kernel contains a nonzero invariant
class. The unique dyadic decomposition group gives a complement
in the corresponding Galois extension, so the class would come
from a rational number supported on the ramified primes
$2,5,17$ and the two factors of $d$, up to sign. Both $-1$ and
$d$ are squares in $H$. The four remaining generators, keeping
only the smaller prime in $d$, have independent localizations.
The sum of the local dimensions is $10+24\cdot2=58$.
Hence Hilbert reciprocity gives the upper bound 29. The supplied
elements and their Galois conjugates attain it. The script checks
their ideal factorizations for even valuations off $S$.
Coordinates are in the basis $1,a,a^2,a^3$ and its products by
$\mathrm i$.

At odd places the orders of $R,R',R-R'$ agree. For even order
the images consist of unit classes, by good reduction after
rescaling. For odd order use $T$ at a nonsplit place, and $T$
and $(R,0)$ at a split place, with the derivative convention
at the zero of a factor. The ranks are respectively one and
two, the full local dimensions. At $w$ take $T$ and four
abscissas in $F$. For each indicated integer, use its four
base-four digits starting with the least significant as the
coefficients of $1,\pi,\omega,\omega\pi$, respectively.
$$
 \begin{array}{c|c|c|c}
    r_0&\text{abscissas}&\dim\mathrm{Sel}_2&\dim\mathrm{loc}_w\mathrm{Sel}_2\\ \hline
    84/13&180,203,221,233&2&2\\
    0&90,203,210,221&4&2
 \end{array}                                                    \tag{2}
$$
The four candidates have local ordinates, checked by even valuation
and a unit square modulo $\pi^5$. The five images are independent,
giving the full local dimension $[F_w:\mathbf Q_2]+1=5$.
At the real places $E$ is connected, and $H$ has only complex
places. Intersecting the specified images gives (2).

The first row proves $r=r_0$ immediately. Indeed
$E(F)[2]=\{O,T\}$, so its rank is at most one. Apply
[the comparison of formal parameters](twenty-five.md#5-the-dyadic-comparison).
The argument uses $J,h,n$ odd, $d\equiv5\bmod8$, and
$4\mid l,l_0$. Here too $v_w(\pi)=1$, $v_w(2)=2$,
and $\pi^2/2$ reduces to one of the two roots of $z^2+z+1$.
Thus $2P_0$ has formal parameter of order two, whereas
$P(r)-P_0$ for $r\ne r_0$ has formal parameter of odd order
$2v_2(r-r_0)-1$ after choosing the signs of the ordinates.
This contradicts the rank bound because both points are nontorsion
and integer multiples preserve these parities.

## 3. The possible local half

We now work exclusively with $r_0=0$.
Write $v$ for the normalized order at $w$ or its unique extension
to $H$. Assume $r\ne0$ and choose the ordinate signs as in §2.
Put $D=P(r)-P_0$ and $j=v_2(r)\ge2$.
We have
$$
             v(z(D))=2j-1,\qquad
             z(D)\sim \frac{\pi r}{2ab},                     \tag{3}
$$
where $z=-x/y$ and $\sim$ means equality of the leading residue.
Indeed the reciprocal of the chord slope gives the leading residue
of $z(D)$, and $x'(0)/(2y_0)=\pm\pi/(2ab)$ from the point formula.

On the formal group $[2]z=2z(1+O(z^2))$ with integral
coefficients inside the parentheses. To check the factor two,
write $A_2=-2U$, $A_4=2U^2$, $s=1/x$. The duplication formulas give
$$
 \frac{z(2P)}{2z(P)}=
 \frac{(1+A_2s+A_4s^2)(1-A_4s^2)}
      {1+2A_2s+6A_4s^2+2A_2A_4s^3+A_4^2s^4}.
$$
Hence doubling maps each formal group of depth $k\ge1$
bijectively to depth $k+2$. Indeed $[2]z/2$ has integral
coefficients and admits an integral inverse series. There is a local point
$Q\in E(F_w)$ with
$$
                D=2^{j-1}Q,\qquad z(Q)\sim t=\pi/(ab).
$$
Here $r/2^j$ reduces to one. In $H_w^\times/H_w^{\times2}$
its Kummer coordinate is
$$
                    Y=[1+R't^2-RR't^4].                      \tag{4}
$$
Indeed $x=z^{-2}+2U-2U^2z^2+O(z^4)$ with integral coefficients,
so the expression before replacing $z$ by $t$ follows by multiplying
$x-R$ by $z^2$. The error is zero modulo $\pi^5$. Since
$v(z-t)\ge2$, replacing $z$ by $t$ in the fourth power is harmless
to that precision. In the square it can introduce a term of order
four. Its coefficient after dividing by $4$ has residue in the
base residue field $\mathbf F_4$. This is true also after
multiplication by $R'$, since $R'$ is a unit whose square lies in
$F_w$ up to the factor $\mathrm i$, and $\mathrm i$ has residue one.
Any $1+4u$ with $u$ integral of residue in $\mathbf F_4$ is a square
in $H_w$. Indeed $X^2+X=u$ has a solution modulo the uniformizer
by the trace criterion over $\mathbf F_{16}$, and then by Hensel's
lemma in the local ring. This proves (4).

## 4. Testing the half

Let $K$ be the kernel of dyadic localization on the two-Selmer
group. By (2) it has dimension two. The two columns of
`testsminus` give $h_1,h_2\in F^\times$ viewed as classes in $H$.
They determine cohomology classes with triples $(1,h_i,h_i)$.
The script checks that these are locally Kummer at every place
except possibly $w$, using the odd-place tests of §2.

Suppose $P\in E(F)$ has $\delta(P)=\eta\in K$ and $2Q'=P$
locally at $w$. By [the omitted place lemma](relaxed-halves.md#1-statement),
$$
               (h_i,\delta(Q'))_{H_w}=\lambda_i(\eta).
$$
The left side is a single Hilbert symbol since the norm component
of the test triple is trivial. On the right, $\lambda_i$ is the
product of the tangent evaluations away from $w$ in §5. It is
a character on all of $K$, whether or not its classes are
represented by global points.

The certificate verifies three facts.

* $Y$ lies outside the dyadic image of the Selmer group.
* The two symbols $(h_i,Y)_{H_w}$ are positive, as are the
  symbols against $\delta(T)$ and $\delta(P_0)$.
* The two characters $\lambda_i$ are independent on $K$.
  The sign matrix in the computed kernel basis is
  $\begin{pmatrix}-1&1\\1&-1\end{pmatrix}$.
  The code checks the rank after converting negative signs to
  one and positive signs to zero.

Now take a global $P$ locally equal to $2^k Q$ for $k\ge1$,
where $Q$ is as in §3. Its local half $Q'=2^{k-1}Q$ has class
one or $Y$. Thus both characters are positive on $\delta(P)$,
forcing $\delta(P)=1$. Take a global half and adjust it by
two-torsion to agree with $Q'$. All local two-torsion is global
since $H_w/F_w$ is quadratic. Iterating from $D=2^{j-1}Q$ produces a global point
with dyadic image $Y$, a contradiction.

## 5. Tangent certificates

For $c=h_1$ or $h_2$ use respectively the points in
`pointone` or `pointrelax`. The covering has equations
$$
         z_0^2-cz_1^2=Rw^2,\qquad z_0^2-cz_2^2=R'w^2
$$
with $z_1,z_2$ conjugate. For this paragraph $w$ is a projective
coordinate. Each supplied triple $(u,b_1,g)$ satisfies
$u^2-cb_1^2=Rg^2$. Take
$$
 \begin{aligned}
    L_2 &=u z_0-cb_1 z_1-Rg w,\qquad L_1=L_2',\\
    L_0 &= c(z_1-z_2)/(2\mathrm i)-U(z_1+z_2)/4+Uw .
 \end{aligned}
$$
The last tangent is at $(1,-U/(2c),1)$ on
$2cXY+Uw^2=0$, with $X=(z_1+z_2)/2$, $Y=(z_1-z_2)/(2\mathrm i)$.
For $\xi\in K$ the contribution is the product over
places of $H$ above the given place of $F$ of
$$
                            (\xi',L_0L_2).                       \tag{5}
$$
Indeed the first component of the triple for $\xi$ is $\mathrm N\xi$,
so its symbol with $L_0$ can be absorbed into the product over
$H$. The tangent $L_2$ omits the coordinate corresponding to $R'$.
This explains the conjugation in (5). One may take any common
linear denominator nonzero at the local point, since only its
square appears.

At an odd place of odd order of $U$, use a lift over the origin
for $v(c)$ even and one over $T$ for $v(c)$ odd. At a nonsplit
place the parity distinguishes the two images. At a split place
$c$ has the same valuation in the two split components while the
extra local root contributes opposite valuation parities, leaving
the same two choices.
In the first case take $(1,1/s,1/s',0)$ with $s^2=c$. At a split
place use the same root in both components. Then
$L_0=-U/(2s)$ if $s'=s$ and $s/\mathrm i$ otherwise.
In the second case take $(0,s,s',1)$ with $s^2=-R/c$.
At a nonsplit place take the conjugate of the chosen root.
The script uses Newton lifting. An approximation $s$ to a square
root of $d_1$ has error of order $v(s^2-d_1)-v(s)$ at these odd
places. The script checks that the induced errors in each nonzero
tangent have positive relative order, preserving the square class.

At odd places with $v(U)=2e$ even put $v(c)=2b$. The test
class is unramified, so (5) depends only on the parity of the
tangent orders. Multiply $z_1,z_2$ by the $b$-th power of a
uniformizer and $w$ by its $e$-th power, then take primitive
coordinates. Both projections reduce to nonzero points on smooth
conics, since at most one coordinate can be omitted and the
equations forbid a single nonzero coordinate. In these variables
the minimum coefficient orders of the two tangents are
$$
       m_0=\min(b,2e-b),\qquad
       m_2=\min(v(u),v(b_1)+b,v(g)+e).
$$
Each tangent divided by its content has even evaluation order
at any primitive point away from its zero. Indeed its point
of contact is integral projectively. In coordinates over the
local ring a smooth isotropic ternary form is a hyperbolic plane
and a unit times a square. Choose the first basis vector at
the contact point. The tangent is then a unit times the second
coordinate, which has even order by the equation whenever it
vanishes on reduction. Local lifts can always be moved off the
finite zero sets. Thus the product has order $m_0+m_2$ modulo
two. We need only the support $S$, the divisors of $c$, and
the common ideal divisors of $u,b_1,g$. The code verifies
integrality of all four elements.

## 6. Consequence for the grid

A primitive vertex of denominator 85 comes from
$(M,N)=(9,2)$ or $(7,6)$, up to complex conjugation, with
$A=M^2-N^2$, $B=2MN$. For the latter the
[four-norm matrix](../free-support/vertex-norms.md#1-statement)
on columns $71,97$ has trivial kernel already on rows $5,17$.
Thus $|J|/L$ is square and $L=71\cdot97$.
By [the edge denominator test](edge-denominator.md) the squarefree
part of $m^2+l^2$ divides 17. Since $(17/71)=-1$ it equals one.
The [aligned squares](uniform-aligned.md#5-neither-reference-point-can-occur-in-a-proper-grid)
supply (1), and exclude both reference parameters in a proper
grid. The first representation is covered by the
[composite calculation](composite-cm.md).
