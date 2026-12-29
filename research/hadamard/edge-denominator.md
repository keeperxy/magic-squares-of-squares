# The square class of the edge denominator

**Proposed proof, 2026-12-29. AI-generated research, unrefereed.**

Use the notation of [the common divisor theorem](common-parts.md)
for a primitive proper grid. Write $g_1,g_2,g_3,g_4$ for the
positive outer gcds at midpoints $+a,-a,+b,-b$ and $L=\prod_i g_i$.
Write $G_a,G_b,G_c,G_d$ for the positive squarefree parts of the
four central pair gcds. These are pairwise coprime. Put
$$
      D=G_aG_bG_cG_d,\qquad Z=G_cG_d .
$$
For every vertex of denominator $n$ we have $\operatorname{sf}(n)=D$.
The primitive denominator of *either* edge product $Z_c Z_d^{\pm1}$
has squarefree part $Z$. Indeed at $p^k\parallel e$ with signed
phase orders $m_j$ the central gcd has order $k-|m_j|$, and at most
one slot is deficient. This proves both formulas by order parity.

**Theorem.** Every $p\mid Z$ is $1\bmod8$. For any grid,
$$
  \boxed{\quad
       (Z/q)=1\quad(q\mid L),\qquad
       \prod_{p\mid Z}(2/p)_4=1 .
       \quad}                                                   \tag{1}
$$
Here $(2/p)_4=2^{(p-1)/4}\bmod p$ is a sign.
If there is even one vertex with $|K|/L$ square, then also
$$
                         Z\equiv1\bmod16 .                     \tag{2}
$$
The empty product is allowed. In particular if $D$ is prime,
$Z=1$ unless that prime is one modulo sixteen and two is a fourth
power there, assuming the vertex condition of (2).
For several primes a linear system in §3 gives further restrictions.

## 1. Local character rules

Use multiplicative quadratic characters $\chi_p$ in this section.

At $q\mid L$ the prime is away from $e$ and two is square,
since the opposite line of squares reduces to $2e^2$.
Both edge offsets are $\pm1\bmod q$, as is the corner offset of the
disappearing midpoint. For each of these three slots $W_j=Z_j^2$
is $\pm\mathrm i$. Thus the product of any two corresponding
phases reduces to $\pm1$ or $\pm\mathrm i$ in the norm-one group.
Writing this product as $(u+\mathrm i v)/(u-\mathrm i v)$ in reduced
form, the denominator $u^2+v^2$ is a square modulo $q$ because
either $uv=0$ or $u=\pm v$ there. Its squarefree part is the product of
the corresponding two $G_j$ by order parity. Consequently
$$
 \chi_q(Z)=1,\qquad
 \chi_q(G_a)=\chi_q(G_c)\ (q\mid g_1g_2),\qquad
 \chi_q(G_b)=\chi_q(G_c)\ (q\mid g_3g_4).                     \tag{3}
$$

Now let $p^k\parallel e$. Write $X_j,Y_j$ for the integer roots
on the two sides of slot $j$. For a choice of $\mathrm i$ above
$p$ put $h_j=m_j/k$ at a full slot and take either sign at a
deficient slot. Then $Y_j=-\mathrm i h_j X_j$ in the residue
field. At a deficient slot both roots vanish. At a full slot
$$
      \chi_p(G_j)=\chi_p((1-\mathrm i h_j)X_j).
$$
Indeed $eZ_j$ and its conjugate have Gaussian square class $[G_j]$
by their orders $k\pm m_j$ at each center prime and their odd
real parts. The right side uses the nonzero component.

We will use the two center characters
$$
 \chi_p(g_1g_2)=\chi_p(2)^{[h_c=h_d]},\qquad
 \chi_p(g_3g_4)=\chi_p(2)^{[h_c\ne h_d]}.
$$
To check them, take an outer progression with endpoint roots
$u,w$ and midpoint root $v$. Its gcd character equals the
character of either nonzero $2v\pm(u+w)$ by the
[signed line calculation](outer-classes.md#1-signed-classes-on-the-four-outer-progressions).
This step only uses the signed root convention and the progression
equation, since $p\equiv1\bmod4$. Flipping one endpoint multiplies
this character by $\chi_p(2)$, using
$(2v+u+w)(2v-u+w)=2(v+w)^2$ and choosing the sign of $w$ to avoid
$v+w=0$. Both $v,w$ cannot vanish at a center prime. To compare
the negative line with the positive line divide all roots by
$-\mathrm i h_a$ or $-\mathrm i h_b$, respectively. This factor
has character $\chi_p(2)$, and the remaining changes of endpoint
sign are odd in number on the first axis when $h_c\ne h_d$,
on the second when $h_c=h_d$. The formulas follow. An edge
deficiency forces two to be square, so the unused sign does not
affect the conclusion.

Take $p\mid D$, so one slot is deficient.
If the missing slot is $a$, then $X_c^2=-X_d^2$. If it is $b$, then
$X_c^2=X_d^2$. Thus $\chi_p(X_cX_d)$ is respectively
$\chi_p(\mathrm i)=\chi_p(2)$ or $1$. As
$(1+\mathrm i)(1-\mathrm i)=2$, this proves
$$
   \chi_p(Z)=\chi_p(g_1g_2)\ (p\mid G_a),\qquad
   \chi_p(Z)=\chi_p(g_3g_4)\ (p\mid G_b).                       \tag{4}
$$
An edge deficiency forces two to be square, since the nonzero
edge square is twice a full corner square. This proves
$p\equiv1\bmod8$ for $p\mid Z$.

For $p\equiv1\bmod8$ put
$\theta=\chi_p(1-\mathrm i)$ and $\tau=\chi_p(\sqrt2)=(2/p)_4$.
Every full slot gives $\chi_p(G_j)=\theta\chi_p(X_j)$.
The following table gives all the needed characters.
An asterisk denotes the missing slot, and $t$ is the common
character of the full corner gcds (possibly just one).
$$
\begin{array}{c|cccc|cc}
     &G_a&G_b&G_c&G_d&g_1,g_2&g_3,g_4\\ \hline
 a& * &t&t&t&t&\theta t\\
 b& t &*&t&t&\theta t&t\\
 c& t &t&*&\tau t&\tau t&\tau t\\
 d& t &t&\tau t&*&\tau t&\tau t
\end{array}                                                    \tag{5}
$$
Indeed when a corner is missing, the full roots have ratios
$\pm1,\pm\mathrm i$. For the outer gcd character take a nonzero
$2v\pm(u+w)$ for endpoint roots $u,w$ and midpoint $v$.
A zero midpoint gives $\theta$ times the common full root
character. A full midpoint gives the full root character, since
the nonzero factors after division by $v$ are two or four.
When an edge is missing the surviving edge roots have ratios
$\pm\sqrt2$ to the corresponding midpoint roots. The extra factor
in the outer character is then $\chi_p(2\pm\sqrt2)=\theta\tau$.
In fact for $\zeta=(1+\mathrm i)/\sqrt2$ one has
$(1+\zeta)^2=(2+\sqrt2)\zeta$, and $\chi_p(\zeta)=\theta\tau$.

## 2. Two product constraints

Use Jacobi symbols and quadratic reciprocity. By (3), (4) and (5),
$$
 \left(\frac{G_a}{Z}\right)
 =\left(\frac Z{G_a}\right)
 =\left(\frac{g_1g_2}{G_a}\right)
 =\left(\frac{G_a}{g_1g_2}\right)
 =\left(\frac{G_c}{g_1g_2}\right)
 =\left(\frac{g_1g_2}{G_c}\right)=1 .
$$
For $p\mid Z$ the last two rows of (5) give
$\tau=\chi_p(g_1 G_a)$. The product is one by the displayed chain
and $(g_1/Z)=(Z/g_1)=1$. This proves (1).

Suppose $K=A^2-B^2$ for a vertex
$U=(A+\mathrm iB)/n$ with $|K|/L$ square. Every odd-order prime
of $A+B$ then divides $L$, so $\left(\frac{A+B}{Z}\right)=1$ by (3).
At each $p\mid Z$ take $\mathrm i=-A/B\bmod p$. Writing
$A+\mathrm i B=(M+\mathrm i N)^2$, we have $M=-\mathrm i N$
modulo $p$, so $B=2MN$ is square there. Therefore
$\prod_{p\mid Z}\theta=1$. By (1),
$\prod_{p\mid Z}\chi_p(\zeta)=1$ for primitive eighth roots $\zeta$.
This is $\prod_{p\mid Z}(-1)^{(p-1)/8}=1$, proving (2).

## 3. Linear conditions for composite denominators

Write characters **additively** for the rest of the proof.
Let $D_1,D_5$ index the primes of $D$ one and five modulo eight.
Form the symmetric Legendre matrix $M$ with off-diagonal entries
$\chi_p(q)$ on these primes, and diagonal chosen for zero row sums.
Use blocks $M_{11},M_{15},M_{51},M_{55}$. Let $z$ be the indicator
of $Z$ on $D_1$, and $w$ the indicator of $G_a G_c$ on all of $D$.
For $p\in D_1$ let $\theta_p,\tau_p$ now be the bits of the two
signs in (5). Write $\chi_i(k)$ for the column of characters on
$D_i$ when $k$ is coprime to this block.

Then
$$
 \begin{aligned}
 M_{11}z&=0,\qquad \chi_1(q)^{\mathsf T}z=0\quad(q\mid L),\\
 (Mw)_1&=\operatorname{diag}(\tau)z,\qquad
 w_5=M_{51}z+\chi_5(g_3g_4),\\
 \chi_1(g_1g_3)&=\operatorname{diag}(\theta)({\bf1}+z).
 \end{aligned}                                                 \tag{6}
$$
Indeed a row of $M$ on the indicator of a divisor of $D$ evaluates
the character of the side opposite to the row prime. For $Z$
this is zero by (5), and for $G_aG_c$ it is $\tau_p z_p$ by
the same table. At $p\in D_5$, (4) distinguishes the two corners
since the two outer characters are opposite. The remaining rows
are (3) and (5).

If one outer axis product is square, then $\chi_5(g_3g_4)$ is
constant, either zero or all ones. Thus
$$
      (\operatorname{diag}(\tau)+M_{15}M_{51})z
                      \in\operatorname{im} M_{11},             \tag{7}
$$
since $M$ has zero row sums. This gives linear restrictions
without enumerating $w$. When $|K|/L$ is square, even without
knowing the outer gcds, one may impose the first row of (6)
on every odd-order prime of $K$. The last row implies
$\operatorname{diag}(\theta)z$ belongs to the span of
$\chi_1(q)$ for $q\mid K$: the same is true of $\theta$ by
the calculation with $A+B$ in §2. These tests are on the
single edge class shared by all vertices.
