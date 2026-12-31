# No rational pair over X and 2/X

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

Let $C$ be the smooth projective model of $Y^2=f(X)$ with
$$
\begin{aligned}
 f(X)={}&X^{10}+6X^9+41X^8+208X^7+688X^6+1168X^5\\
        &+1336X^4+832X^3+368X^2+96X+16 .
\end{aligned}
$$

**Theorem.** There is no $t\in\mathbf Q^\times$ for which
$f(t)$ and $f(2/t)$ are both rational squares.

The [application to two side gcds](README.md) needs only this
paired statement. We do not classify $C(\mathbf Q)$.
The [PARI/GP certificate](verify.gp) checks two facts. A descent
at two gives $\operatorname{rank} J(\mathbf Q)\le3$ for the
Jacobian $J$. Two rational divisor classes provide directions
at three which, together with the two points in the proposed
pair, would force rank at least four.

## 1. The descent map and its kernel

Write $P_\pm$ for the two infinities, with $Y/X^5$ tending to
$\pm1$. For $k=\mathbf Q$ or $\mathbf Q_2$ put
$L_k=k[\alpha]=k[X]/(f)$, an étale algebra. We use the map
$$
 J(k)/2J(k)\longrightarrow L_k^\times/(k^\times L_k^{\times2}),
 \qquad D\longmapsto (X-\alpha)(D).                            \tag{1}
$$
A point of a closed divisor contributes its norm down to the
coefficient algebra. Move divisors off the branch points and
infinities. Rational divisor representatives exist since $P_+$
is rational. The norm of (1) is square because $f=Y^2$ on $C$.

Here is a justification of the map and the one-dimensional allowance
for its kernel. Let $\Omega$ be the ten roots of $f$, $W_i$ the
branch point over $\alpha_i$, and $W=\mu_2^\Omega/\mu_2$, dividing
by the simultaneous sign. The sequence
$$
       0\longrightarrow J[2]\longrightarrow W
         \xrightarrow{\prod}\mu_2\longrightarrow 0             \tag{2}
$$
identifies $J[2]$ with even subsets up to complement. A subset $S$
represents
$$
         \sum_{i\in S} (W_i)-\frac{|S|}{2}\big((P_+)+(P_-)\big).
$$
This follows by taking divisors of $X-\alpha_i$ and $Y$. A
nontrivial subset up to complement can be chosen of size two
or four. It cannot give a principal divisor, since a function
with poles only at the infinities of orders at most two is a
polynomial of degree at most two in $X$, with even orders at
the branch points. The resulting dimension eight is $2\dim J$.

The pairing with $[W_i-W_j]$ reads the product of signs $i,j$.
For two disjoint pairs the Weil pairing is one by using the
functions $(X-\alpha_i)/(X-\alpha_j)$ in the pairing formula.
For any fixed pair all pairs meeting it in exactly one index
have the same value by bilinearity. This value is $-1$ by
nondegeneracy, since the pairs generate.

Map the Kummer class of $D$ into $H^1(k,W)$ by (2).
It is represented by (1) under the natural injection
$L_k^\times/(k^\times L_k^{\times2})\to H^1(k,W)$ from the
simultaneous-sign quotient. To check this, choose a geometric
divisor $E$ of degree zero and a function $g$ with
$\operatorname{div}(g)=2E-D$, again off the indicated points.
By Weil reciprocity
$$
       \left(\frac{(X-\alpha_i)(E)}{g(W_i)}\right)^2
           =\frac{(X-\alpha_i)(D)}{g(P_+)g(P_-)}.
$$
A common scalar therefore makes this tuple a tuple of square
roots for (1). In its Galois difference, the ratio of entries
$i,j$ is the Weil pairing of $[\sigma E-E]$ with $[W_i-W_j]$,
using the functions $\sigma g/g$ and
$(X-\alpha_i)/(X-\alpha_j)$. This proves the claim. In particular
the kernel of (1) has dimension at most one by (2).

For the local points used below one may subtract $P_-$ to
normalize degrees and take its contribution to be one. Indeed
near $P_-$ the coordinate $X$ tends to infinity and the tuple
$(X-\alpha)/X$ becomes square. Local Kummer maps are locally
constant.

## 2. The rank bound

The polynomial is irreducible with discriminant
$-2^{97}\cdot7615481$, the odd factor prime. Over $\mathbf Q_2$
its two factors give fields of ramification degrees two and
eight, both of residue degree one. The first contains
$\sqrt{-2}$ and the second does not, by the checked local square
classes. Therefore the fields have no common quadratic subfield.

In particular a Galois-invariant sign pattern up to simultaneous
sign has an invariant representative. Otherwise the character
by which it is flipped would cut out a quadratic subfield in
both factors, since the stabilizer of each root fixes its sign.
Thus $W(\mathbf Q_2)$ has dimension one, and the product of signs
is always positive because both factors have even degree.
It follows that $\dim J[2](\mathbf Q_2)=1$. The connecting class
of $-1$ in (2) is nonzero and belongs to the Kummer image.
Indeed a single sign lifted over $\overline{\mathbf Q}_2$
gives the Galois differences of a branch point, and
$2[W_i-P_-]=[P_+-P_-]$. Hence the local kernel of (1) has
dimension exactly one.

The compact local group has an open subgroup isomorphic to
$\mathbf Z_2^4$, so $\dim J(\mathbf Q_2)/2J(\mathbf Q_2)=4+1=5$.
The local image of (1) therefore has dimension four. Its full
preimage in the local square classes of $L_{\mathbf Q_2}$ has
dimension seven, since the scalar classes $-1,2,5$ are
independent there. A basis is given by these scalars and
$$
            -\alpha,\quad 2-\alpha,\quad 4-\alpha,\quad
                     (\alpha+2)^2+2 .                          \tag{3}
$$
The first three come from $X=0,2,4$, where $f(X)\equiv16\bmod128$.
For the fourth take $r^2=-2$. The identity
$$
                 f(-2+r)/1024=(1+r)^2-8
$$
gives a square over $\mathbf Q_2(r)$ by Hensel, as $1+r$ is a
unit. The conjugate pair has the required image. The verifier
computes dimension seven. For each field of ramification degree
$e$ it uses valuation parity and unit classes modulo the
$(2e+1)$st power of the maximal ideal.

For the global calculation every image has a representative
with even orders away from two. Here is the support argument
including the odd discriminant prime. For an odd prime
$\ell$ and a closed point in a divisor, work over each local
field $K$ of that point above $\ell$. First remove a scalar
from $X-\alpha$ if $X$ is nonintegral there, obtaining a unit
in all components. For integral $X$ only roots with the same
reduction as $X$ can contribute. At a simple root of the
reduced polynomial Hensel lifts that root to $K$, and the
valuation of the difference equals the valuation of $f(X)$,
which is even. Taking norms preserves even orders. The scalar
removed in the nonintegral case contributes a rational local
scalar upon taking norms, which can be cleared globally in
valuation parity by powers of $\ell$.

At the odd discriminant prime there is at most one further
place, of ramification degree two and residue degree one.
Indeed the discriminant has order one, so there is no index
factor, and exactly one double linear factor in the reduction.
After the other orders have been made even, the square norm
forces this last order even as well. This proves the assertion.

The number field $L_{\mathbf Q}$ has signature $(0,5)$ and
certified class number one. Hence the square classes with this
support are represented by units and the two dyadic prime
generators, with dimension seven. The square norm condition
leaves dimension six. Write $A$ for their localization matrix
and $B$ for the seven local columns in (3) including the scalars.
The certificate verifies
$$
      \operatorname{rank} A=6,\qquad
      \operatorname{rank} B=7,\qquad
      \operatorname{rank}[A\ B]=9 .
$$
Consequently the local condition leaves dimension $6+7-9=4$
before dividing by rational scalars. At least the independent
classes $-1,2$ disappear on taking this quotient. The global
image of (1) has dimension at most two, and the kernel has
dimension at most one. This proves the rank bound three.

## 3. Leading directions at three

The curve has good reduction at three. Write $\mathcal C$ for
its smooth proper model over $\mathbf Z_3$ and $\bar C$ for its
special fiber. We describe a first-order calculation with line
bundles to make the independence test explicit.

Suppose a degree-zero divisor class on the model is trivial
modulo $3^e$, $e\ge1$. With respect to trivializations off a
finite set of $\mathbf F_3$-rational residue points and on formal neighborhoods of
those points, suppose its transition functions have the form
$$
                        1+3^e A_P\pmod{3^{e+1}}.
$$
Here $A_P$ is a Laurent series on the punctured disk, taken
modulo three. Use the vector
$$
  \left(\sum_P\operatorname{Res}_P(A_P\omega_j)\right)_{0\le j\le3},
      \qquad \omega_j=X^j\,dX/Y .                               \tag{4}
$$
These differentials are regular on $\bar C$.

Four such classes with independent vectors at their respective
depths are independent over $\mathbf Z$ on the generic fiber.
Indeed a relation on the generic fiber also holds on the model.
A vertical error is a multiple of the integral special fiber,
which is principal. For each nonzero coefficient $m$ of the
relation, taking the $m$th power increases the indicated depth
by $v_3(m)$ and multiplies the leading coefficient by the unit
part of $m$ modulo three. This follows by expanding a cube at
each depth $e\ge1$.

Take the smallest resulting depth and sum the corresponding
vectors with those unit coefficients. A trivial bundle must
give zero. To see this, compare its local frames with a global
frame, normalizing the latter so they agree modulo the indicated
power of three. This is possible since global units modulo any
power are constant, by induction from the proper geometrically
connected special fiber. Equivalently, the function obtained on
the punctured curve modulo that power has no pole at any removed
point and extends. At the next digit each transition coefficient
is the difference of a function on the punctured curve and a
regular local series. The second has zero residue against
$\omega_j$, and the first has zero sum of residues. This proves
the assertion and gives the required contradiction to independence.

## 4. Computing the two known vectors

Put $P_0=(0,4)$ and $Q=P_-$. The two classes used are
$$
                 16[P_0-Q],\qquad 80[P_+-Q].
$$
For each $(n,P)=(16,P_0),(80,P_+)$ the checker constructs a
function $F$ modulo nine with only a pole at $Q$, of order $n$,
and reducing to a function with divisor $n(P)-n(Q)$.
Here are the details.

Let $h(T)^2=T^{10}f(1/T)$ with $h(0)=1$ and $k(T)^2=f(T)$
with $k(0)=4$. Their coefficients are computed recursively
modulo nine. Write $h_i$ for the coefficients of $h$.
Use a linear combination of 1 and the functions
$$
              X^jY-\sum_{i=0}^{j+5}h_i X^{j+5-i},
                      \qquad 0\le j\le n-5 .
$$
Their polar and constant terms at $P_+$ cancel. The highest
coefficient is set to one, giving a pole of order $n$ at $Q$
since its leading coefficient is $-2$. The coefficient vector
modulo three is determined by setting the first $n$ coefficients
at $P$ to zero, including the constant coefficient. Lift these
scalars to $0,1,2$ and use the same functions modulo nine. With
$T=X$ at $P_0$ or $T=1/X$ at $P_+$, write the result as
$$
                  F=T^n U(T)+3V(T),\qquad
                  \deg V<n,\quad U(0)\not\equiv0\bmod3 .
$$
The check on $U(0)$ proves the specified divisor after reduction.

Lift the square-root series to $\mathbf Z_3$ with the same constant
terms, retaining the chosen integer coefficients of the combination
defining $F$. By the divisor of its reduction, $F^{-1}$ trivializes
the bundle of $n(P)-n(Q)$ on the formal complement of the residue
disk of $P$ at every finite thickness. At $P$ use the local
frame $T^{-n}U^{-1}$. Their ratio is
$1+3V/(T^n U)$. Thus in (4) the entries are the coefficients of
$T^{n-1}$ in
$$
             \frac{T^j V}{k U}\quad\text{or}\quad
             \frac{-T^{3-j} V}{h U}
$$
respectively. This produces the two vectors
$$
                     (1,2,1,2),\qquad (1,1,1,2)
$$
over $\mathbf F_3$. Their middle two coordinates are independent.

## 5. The two directions forced by a pair

Modulo three $f$ takes the values $1,2,2$ at $0,1,2$, so the
only rational points of the reduction are the two over zero and
the two infinities. For a proposed pair over $t,2/t$, neither
abscissa can be a three-adic unit. Since their product is a
unit, exactly one point reduces over zero and the other to
infinity. Subtract from each the known rational point in that
disk. Both differences are nontrivial to first order at their
respective depths.

Explicitly, if $T$ is the local parameter as above and the
proposed point has parameter $b$ of order $e>0$, the transition
for its difference with the disk center is
$$
               \frac{T}{T-b}\equiv1+\frac bT\bmod3^{e+1}.
$$
Neither parameter is zero since $t$ is finite and nonzero.
Formula (4) now gives a nonzero multiple of $(1,0,0,0)$ at
zero and of $(0,0,0,1)$ at infinity, for either sign of $Y$.
Together with the two vectors of §4 this forces four independent
rational classes. It contradicts §2 and proves the theorem.
