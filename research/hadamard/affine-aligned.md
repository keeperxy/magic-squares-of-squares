# Aligned classes with a nontrivial norm class

**Proposed proof, 2026-12-30. AI-generated research, unrefereed.**

The [four-norm test](../free-support/vertex-norms.md#1-statement)
can leave several possibilities for the square class of the outer
gcd product. Here each possibility gives an affine binary system
using two rational conic points. In particular, we can still
test the **nontrivial** kernel vectors, where the original
[aligned matrix](aligned-matrix.md) need not apply.

## 1. The norm and the two supports

Take a signed vertex $U=(A+\mathrm iB)/n$ of a proper primitive
grid, in lowest terms with $n>1$ and $A$ odd. Orient the axes
as in [the joint calculation](joint-aligned.md#1-two-equations-on-the-original-support)
so $s_a=s_b=1$ and $s_c=s_d$. Write $L=\prod_{i=1}^4g_i$,
$\ell=(-1)^{(L-1)/2}L$, $\Lambda=g_1g_2$, $K=A^2-B^2$, $J=-K$.
Let $\lambda$ be the **signed squarefree** representative of
$K/\ell$. It is a product of distinct $q^*=(-1)^{(q-1)/2}q$
with $q\mid J$, $q\equiv\pm1\bmod24$, by the four-norm test.
In particular $\lambda\equiv1\bmod8$. Use the following index sets.
$$
 P=\{p:v_p(n)\text{ odd}\},\qquad
 S=\{q:v_q(J/\lambda)\text{ odd}\}.
$$
Thus $S$ is the support of $L$ modulo squares. In this calculation
$S$ can **differ** from the odd-order support of $J$.

Put $C+\mathrm iD=Z_c^{s_c}Z_d^{s_d}=(m+\mathrm il)/(m-\mathrm il)$
with $m,l$ coprime, allowing an overall sign on the edge product.
For $\epsilon=\pm1$ set
$$
 \begin{aligned}
 h_\epsilon&=-4AB+\epsilon n^2,&
 d_\epsilon&=5n^2-8\epsilon AB=f_\epsilon^2\Delta_\epsilon,\\
 A_\epsilon&=J(m^2-l^2)+(h_\epsilon+n\sqrt{d_\epsilon})ml,&
 j_\epsilon&=JA_\epsilon ,
 \end{aligned}
$$
where $\Delta_\epsilon$ is squarefree and $f_\epsilon>0$. Work
in $F_\epsilon=\mathbf Q(\sqrt{\Delta_\epsilon})$. With
$X=\Re(U^2/(C+\mathrm iD)^2)$, the
[separate aligned classes](../aligned-curve/areas.md#1-removing-the-denominators)
give
$$
  N(A_\epsilon)=K n^2(m^2+l^2)^2(X-\epsilon CD)
                           \in\lambda\mathbf Q^{\times2}.       \tag{1}
$$
As in [the aligned quartics](uniform-aligned.md), we can take
$m$ odd and $4\mid l$. Indeed $\lambda$ is locally square at two,
so the same norm test modulo sixteen and eight applies. Then
$j_\epsilon\equiv1\bmod8$ and is locally square at two.

Use additive quadratic characters throughout, so a nonsquare has
bit one. At any odd prime $p$, $\chi_p$ will use the **unit part**
$u_{(p)}=u/p^{v_p(u)}$ when necessary.

## 2. Choosing a fixed class

Suppress $\epsilon$ temporarily. In this section only, let $a,b,c$
denote a primitive integral conic point
$$
                     a^2-\Delta b^2=\lambda c^2,\qquad c\ne0 .
$$
Such a point is necessary by (1). The checker uses supplied
points and verifies them. For $q\mid J$ the field splits since
$n^2d=h^2+4J^2$ with $h$ a unit there. Label the components
$-$ and $+$ according as $h+n\sqrt d$ reduces to zero or $2h$.
Choose
$$
  e_0=\gcd(2,c),\qquad
  T=\prod_{\substack{q\mid\lambda\\a n f-b h\equiv0\bmod q}}q,
  \qquad
  \beta=\pm T(a+b\sqrt\Delta)/e_0 .
$$
At odd primes outside
$\lambda$ all valuations of $\beta$ are even. At $q\mid J$
its minus valuation is even, and its plus valuation has the
parity of $v_q(\lambda)$. In fact, at an odd split prime at most
one component of $a+b\sqrt\Delta$ is divisible by the prime
by primitivity and squarefreeness of $\lambda$. Its parity
follows from the norm. Multiplication by $T$ puts the odd
valuations in the plus components. At odd inert primes the
element is a unit by primitivity, and at odd ramified primes
it is a unit since $p\mid a$ there would force $p\mid c$ and
then $p\mid b$.

Choose the sign so that $\beta^3\equiv1\bmod4$. To see why this
works, $\Delta\equiv5\bmod8$ so two is inert. If $c$ is even,
$a,b$ are odd and $v_2(c)=1$ by the conic. Thus $\beta$ is a
unit with locally square norm. Any element of a quadratic
field with square norm has a rational square class, by dividing
by a square root of the norm and applying Hilbert 90. Applied
locally, this leaves just the classes of $\pm1$ for such a
unit, since five is square in the completion. For a square
unit its cube is one modulo four, by cubing a square root to
give residue one. Thus $\beta$ is locally square for the chosen
sign.

It follows from (1) and the same Hilbert 90 argument globally that
$$
                     [j_\epsilon]=[\beta_\epsilon r_\epsilon],
                         \qquad r_\epsilon\in\mathbf Q^\times .
                                                                  \tag{2}
$$
Normalize $r_\epsilon$ to be signed squarefree. It is odd and
one modulo four by the local square condition at two, so each
possible prime factor $p$ contributes $p^*$. Away from $2nJd$
there are no further factors. Indeed the two conjugates of $A_\epsilon$
cannot vanish at the same prime there, by their difference
$2n\sqrt d\,ml$ and coprimality of $m,l$. Equation (1) gives
even orders.

## 3. The discriminant blocks

Use a separate block of variables for each sign. At $p^u\parallel d$
write $z_p$ for the exponent of $p$ in $r$ for that sign.
All such primes are one modulo four and coprime to $nJ$.
Keep the following columns and equations.

* For $u$ odd keep $z_p$ with
  $$
           \chi_p(r)+z_p\chi_p(d_{(p)})=\chi_p(\beta).
  $$
  Here the right hand side uses the residue in the ramified
  quadratic field.
* If $4\mid u$, set $z_p=0$.
* For $u\equiv2\bmod4$ and $p$ split, reject $\chi_p(\lambda)=1$.
  Otherwise keep $z_p$ with
  $$
      \chi_p(r)+z_p\chi_p(2Jn\sqrt{d_{(p)}})=\chi_p(\beta).
  $$
  Either embedding can be used, since the norm of $\beta$ is
  locally square.
* For $u\equiv2\bmod4$ and $p$ inert, set $z_p=\chi_p(\lambda)$.

These rules follow from
$$
          4j=(2Jm+hl)^2-n^2d l^2+4Jn\sqrt d\,ml .                \tag{3}
$$
If the first square dominates then $j$ is locally square.
Otherwise $ml$ is a unit and the last term has order $u/2$
for the valuation with $v(p)=1$. For odd $u$ it cannot lead
since its norm would have odd order. The character equation
then follows by dividing $r$ by $d^{z_p}$ up to a square and
taking the residue. For $4\mid u$ even a tie gives even order
in at least one component by choosing the sign without
cancellation. At an inert prime cancellation is impossible
since $\sqrt{d_{(p)}}$ has irrational residue.

For $u\equiv2\bmod4$ there is no tie. The leading square case
requires $\chi_p(\lambda)=0$, while the leading radical case
requires $\chi_p(\lambda)=\chi_p(d_{(p)})$ by taking the norm.
The respective orders have parity zero and one. For split $p$
in the radical case, $m/l\equiv-h/(2J)$ is a square root of
$-1$ modulo $p$ and so has the character of two. This yields
the indicated coefficient of $z_p$.

## 4. The common block

We claim that the remaining columns of $r_+,r_-$ are common,
with possible factors only at $P$ and $S$. Write $R=r_+r_-$.
Modulo squares this product only contains discriminant factors.

**At the center.** For $p\mid n$ use
$E=s_c m_c+s_d m_d$, $F=m_a+m_b$ as in
[the center calculation](aligned-support.md#2-at-primes-of-the-vertex-denominator).
Both fields split and $\chi_p(\lambda)=0$ by the four-norm
test. Thus $\chi_p(\beta_\epsilon)$ is independent of the
component. In (3) the same comparison as in that calculation gives
$v_p(j_\epsilon)\equiv v_p(n)[|E|>|F|]\bmod2$.
In particular at $p\in P$ there is no tie. The common exponent
$x_p=[|E|>|F|]$ satisfies
$$
   \chi_p(r_\epsilon)+x_p\chi_p(n_{(p)}(B+\epsilon A))
                                  =\chi_p(\beta_\epsilon).      \tag{4}
$$
This uses $\mathrm i=-A/B\bmod p$. The first square leads when
$x_p=0$ and the radical when $x_p=1$.

At every $p\mid n$ require
$$
   \chi_p(R)+\chi_p(\beta_+)+\chi_p(\beta_-)
                 =\chi_p(\Lambda)=\sum_{q\in S}\chi_p(q)y_q ,    \tag{5}
$$
where $y_q=[q\mid\Lambda]$. The common value must be zero if
$p\equiv1\bmod8$ and $x_p$ if $p\in P$ and $p\equiv5\bmod8$.
Indeed the product of the two characters of $j_\epsilon$, in
multiplicative notation, is the character of $\Lambda$ by
[the center calculation and the center rule](aligned-support.md#3-coupling-the-signs).
This also covers a tie $|E|=|F|$. The local argument uses
the actual $j_\epsilon$, whose norms are locally square at $p$ by the four-norm test.
For $p\in P$ the left hand side in (5) already equals
$x_p\chi_p(2)$ by (4).

**At the outer support.** Fix $q\mid J$, write $k=v_q(J)$
and use the components of §2. We have
$$
 \begin{array}{c|c|c|c}
  &\text{component}&v_q(j_\epsilon)&
                         \text{unit part modulo }q\\\hline
  q\nmid\Lambda&-&2k&J_{(q)}^2(m^2-l^2)\\
  q\mid\Lambda&+&k&2J_{(q)}h_\epsilon ml .
 \end{array}                                                     \tag{6}
$$
If $q\mid\Lambda$ then $C=0$, $m=\pm l\bmod q$, by the
[axis calculation](aligned-support.md#1-support). Conversely,
if $m^2=l^2\bmod q$, we have $C=0$ and the two terms
$\Re(U^2/(C+\mathrm iD)^2)$ and $\Re((C+\mathrm iD)^2)$
reduce to $0,-1$. The [two conics](common-parts.md#2-denominators-and-a-norm-identity)
force $c=d$ and $a^2+b^2=1$ modulo $q$ when $q\nmid e$,
so the offset $b$ vanishes and $q\mid\Lambda$. If $q\mid e$
its row would be full as $q\nmid n$. Clearing the second conic
by $e^4$ forces $e^2 b=0\bmod q$, impossible at a full row.
This proves the required converse, including when $q\nmid L$.
Now (6) follows as $h_\epsilon+n\sqrt{d_\epsilon}$ has minus
order $2k$ and plus order zero.

By (6) and the parities of $\beta$ the two exponents in (2)
at $q$ agree and equal
$$
          [q\mid\Lambda]\,(k+v_q(\lambda))\pmod2 .
$$
This is exactly $y_q$ on $S$, and zero away from $S$.
In particular $\chi_p(\Lambda)$ in (5) uses **only** $S$.

Write $b_{\epsilon,q}=\chi_q(\beta_\epsilon^-)$ using the
minus embedding. Its plus analogue differs by
$\chi_q(\lambda_{(q)})$. At $q\in S$, $q\equiv1\bmod4$, append
$$
      \chi_q(r_\epsilon)+y_q
      \chi_q(2J_{(q)}h_\epsilon\lambda_{(q)})=b_{\epsilon,q}.    \tag{7}
$$
In the second row of (6), $ml$ is square modulo such $q$.
In the first row $q$ divides $L/\Lambda$, so $ml=0\bmod q$
and $m^2-l^2$ is square there.

For any $q\mid J$ with $q\in S$ or $\chi_q(3)=0$, require
$$
       \chi_q(R)=b_{+,q}+b_{-,q}+
          \begin{cases}
           \chi_q(3)y_q & q\in S,\\
           0 & q\notin S .
          \end{cases}                                           \tag{8}
$$
This follows by multiplying the two residues in the applicable
row of (6), since $h_+h_-\equiv3n^4\bmod q$. The two corrections
$\chi_q(\lambda_{(q)})$ cancel. In particular (8) applies at
**every** prime dividing $\lambda$, including primes away from
$L$. On the overlap with (7) it follows by addition.

This completes the system. For example, each term $\chi_p(r_\epsilon)$
in (4) or (7) is the linear form taking $\chi_p(v)$ on all its
columns indexed by $v\ne p$ and zero on column $p$. The same
rule on the two discriminant blocks gives $\chi_q(R)$, even
at inert Gaussian primes, since all those columns are one modulo
four. The fixed $\beta_\epsilon$ contribute the affine constants.
An inconsistent system excludes the chosen $\lambda$ at every
height.

## 5. A finite comparison

Run the [integer checker](affine_aligned.py) with
`python3 -B research/hadamard/affine_aligned.py`.
Use the same 1,593 triples as in
[the joint test](joint-aligned.md#4-projected-dimensions-and-a-finite-check).
All 39 nontrivial four-norm kernels have dimension one. Each
fixture gives the denominator, the signed nontrivial representative
and the two conic points. The checker verifies membership in the
kernel and uses only rational integer arithmetic thereafter.
For example at a split prime where the chosen conic component
vanishes modulo the prime, its unit character is obtained from
the nonzero opposite component and the unit part of the norm.

| First inconsistent conditions | Count |
|---|---:|
| Split primes of discriminant order two modulo four | 4 |
| Other discriminant tests and equations | 9 |
| (4) | 12 |
| (7) and (8) | 5 |
| (5) | 2 |

This excludes 32 of the 39 nontrivial classes. Seven survive at
$n=125,701,2197,4913,6353,7765,8941$. The comparison measures
only the strength of the affine equations. For sharper conclusions
in this range see [the variable-denominator theorem](variable-denominators.md).
