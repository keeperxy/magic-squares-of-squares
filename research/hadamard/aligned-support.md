# Axis and center restrictions on both aligned quadratic classes

**Proposed proof, 2026-12-29. AI-generated research, unrefereed.**

Use a vertex $U_s=(A+\mathrm i B)/n$ of a proper primitive grid,
with $K=A^2-B^2$, $J=-K$ and $|K|/L$ square.
Orient the signs as in [the vertex theorem](vertex-ranks.md#2-denominators-and-mixed-pairs)
so $s_a=1$, $s_b=s_c s_d$.
Take $C+\mathrm iD=Z_c^{s_c}Z_d^{s_d}=(m+\mathrm il)/(m-\mathrm il)$
with $\gcd(m,l)=1$, $m$ odd and $4\mid l$. Use
$$
 h_\epsilon=-4AB+\epsilon n^2,\qquad d_\epsilon=5n^2-8\epsilon AB,
 \qquad \epsilon=\pm1.
$$
The [aligned squares](uniform-aligned.md#5-neither-reference-point-can-occur-in-a-proper-grid)
say exactly that
$$
 A_\epsilon=J(m^2-l^2)+(h_\epsilon+n\sqrt{d_\epsilon})ml
$$
has nonzero square norm, for both signs.
Consider the classes
$$
   [j_\epsilon]=[JA_\epsilon],\qquad
   [L_\epsilon]=[A_\epsilon/(m^2+l^2)]                          \tag{1}
$$
over $\mathbf Q(\sqrt{d_\epsilon})$.
These give the twists in [the two-quartic criterion](uniform-aligned.md)
and [the one-quartic criterion](one-aligned.md), respectively.

## 1. Support

Write $g_1,g_2,g_3,g_4$ for the outer root gcds with midpoints
in order $+a,-a,+b,-b$. Write $g_a,g_b,g_c,g_d$ for the central
root gcds. Of the two axis products $g_1g_2,g_3g_4$, choose
$$
 \Lambda=\begin{cases}g_1g_2&s_b=1,\\g_3g_4&s_b=-1.\end{cases}
$$
Write $d_0$ for the squarefree part of $n$.
For any center prime $r$ use the four Gaussian orders $m_j$ in
one split component. Set
$$
        E=s_c m_c+s_d m_d,\qquad F=m_a+s_b m_b,\qquad
        N_E=\prod_{r\mid d_0,\ |E|>|F|}r .
$$
Thus $v_r(n)=|E+F|$, $v_r(m^2+l^2)=|E|$ by the
[phase factorization](common-parts.md#2-denominators-and-a-norm-identity).
For odd $x>0$ put $x^*=(-1)^{(x-1)/2}x$.

**Theorem.** For each sign one can take a positive squarefree
$H_\epsilon\mid d_\epsilon$ such that
$$
  [j_\epsilon]=[\Lambda^* N_E H_\epsilon],\qquad
  [L_\epsilon]=[ -(L/\Lambda)^* N_E g_cg_d H_\epsilon].           \tag{2}
$$
In the second formula $N_Eg_cg_d$, up to squares, is the product
of those primes of $d_0$ for which the full pair opposite the
deficient slot has equal signed orders. Here the two pairs are
the corners and the edges. The choices for $H_\epsilon$ are
identified up to multiplication by $d_\epsilon$ modulo squares.
Further restrictions on these choices follow below.

To prove this, set $a_0=J(m^2-l^2)+h_\epsilon ml$ and write
$w^2=a_0^2-n^2d_\epsilon m^2l^2$. A rational representative
of $[j_\epsilon]$ is either of
$$
             2J(a_0+w),\qquad 2J(a_0-w),                       \tag{3}
$$
as follows by squaring $A_\epsilon\pm w$. The terms are nonzero
since $ml\ne0$ in a proper grid. Their product is
$(2Jnml)^2d_\epsilon$.

The integers $n,J,d_\epsilon$ are pairwise coprime. For the only
less immediate pair, at $r\mid J$ one has $A\equiv\pm B$,
$h_\epsilon/n^2\equiv\epsilon\mp2$, and $3\nmid J$.
Use $n^2d_\epsilon=h_\epsilon^2+4J^2$.
Hence every prime of $d_\epsilon$ is one modulo four and both
$d_\epsilon$ are five modulo eight. At two, $JA_\epsilon$
is one modulo eight, hence locally square. A rational number
square in $\mathbf Q_2(\sqrt{d_\epsilon})$ has class 1 or 5 in
$\mathbf Q_2$. Thus after removing rational squares (3) is odd
and one modulo four. At an odd prime away from $nJd_\epsilon$,
either the product in (3) is a unit, or $ml$ vanishes modulo
the prime and $a_0$ is a unit. In the latter case the two
orders are even since one is zero and their sum even.

Consider $r\mid J$, with $k=v_r(J)$. The quadratic field splits
there because $n^2d_\epsilon\equiv h_\epsilon^2$ is a unit.
For $p=h_\epsilon+n\sqrt{d_\epsilon}$ the two orders are zero
and $2k$. If $r\mid ml$, use the second embedding to see
$v_r(JA_\epsilon)=2k$. If $r\nmid ml$, the first embedding
gives order $k$. Only $r\mid L$ can therefore contribute.
At such a prime $r$ the denominator $m^2+l^2$ is a unit
since $r\nmid e$. For a disappearing midpoint on axis $a$,
$W_c=W_d=\pm\mathrm i$ modulo $r$, whereas for axis $b$ one
has $W_c=-W_d=\pm\mathrm i$. In particular
$$
      (C+\mathrm iD)^2=W_c^{s_c}W_d^{s_d}
       =\begin{cases}-1&r\mid\Lambda,\\1&r\mid L/\Lambda
         \end{cases}\pmod r .
$$
Since $C^2+D^2=1$, the first case has $C=0$, $D=\pm1$ in the
residue field and the second has $D=0$. Hence $r\nmid ml$
exactly for the selected axis. This proves the claimed support
at $J$.

For $r\mid n$ the verification is given in §2. It shows that the
parity there is exactly that of $N_E$. The sign of (3) is now
fixed by the condition one modulo four, proving the first formula
in (2). For the second, multiply the first by $J(m^2+l^2)$
modulo squares. We have $[J]=[-L^*]$ and
$[m^2+l^2]=[g_cg_d]$ over $\mathbf Q$. Indeed its order $|E|$
has the parity of $(k-|m_c|)+(k-|m_d|)$ at $r^k\parallel e$,
using $v_r(g_j)=k-|m_j|$. For each $r\mid d_0$ a unique
slot is deficient. If in the corner pair, the edge pair
has $|E|=0$ or $2k$, while $0<|F|<2k$. If in the edge pair
the roles reverse and the factor $g_cg_d$ toggles the parity.
This proves the last assertion of the theorem.

## 2. At primes of the vertex denominator

For every $r\mid n$ take $\mathrm i=-A/B\bmod r$, equivalently
the component where $U$ is a zero, so $u=E+F=v_r(n)>0$.
Let $\chi$ denote the Legendre character at $r$, and use
unit parts if a rational representative has nonzero order.
In particular $\chi(\mathrm i)=\chi(2)$ and
$$
      d_\epsilon\equiv8\epsilon\mathrm i B^2
             =(2B(1+\epsilon\mathrm i))^2\pmod r.
$$
Thus the real quadratic field splits. We claim the following
table, with $j_\epsilon$ represented rationally.
$$
\begin{array}{c|c|c}
 & v_r(j_\epsilon)\bmod2 & \text{character condition}\\\hline
 |E|<|F| &0& \chi(j_\epsilon)=1\\
 |E|>|F| &u\bmod2& \chi(j_\epsilon/n)=\chi(B(1-\epsilon\mathrm i))\\
 |E|=|F| &0& \chi(j_\epsilon)=
    \chi(g_1g_3 g_a g_b)\chi(2)^{[s_c\ne\epsilon]}
\end{array}                                                       \tag{4}
$$
The third case occurs only for a matching full row. An equivalent
formula with no progression characters is given below.

The identities
$$
 \begin{aligned}
 4J A_\epsilon&=(2Jm+h_\epsilon l)^2
            -n^2d_\epsilon l^2+4Jn\sqrt{d_\epsilon}\,ml,\\
 h_\epsilon-2\mathrm iJ&=2\mathrm i(A+\mathrm iB)^2+\epsilon n^2
 \end{aligned}
$$
give the first two rows. Indeed $m+\mathrm il$ has order
$\max(E,0)$ and $A+\mathrm iB$ has order $2u$. Since $E+F>0$,
$|E|<|F|$ means $E<u/2$. In that case the first square dominates
and the class is locally trivial. If $E>u/2$, the last summand
dominates, with $ml\equiv-\mathrm i l^2$.
The asserted character follows by substituting the displayed
square root and $J\equiv2B^2$.

Now suppose $E=F=u/2>0$. At least three of the $m_j$ have
full magnitude $k$ at $r^k\parallel e$. The fully occupied
pair has sum $2k$, so both pairs do. Write $X_j=e x_j$ and
$Y_j=e y_j$ for the [integer slot roots](common-parts.md#1-statement).
Then $Y_j=-\mathrm i s_j X_j$ in the residue field and
$$
      z=X_b/X_a,\qquad c=X_c/X_a,\qquad d=X_d/X_a,\qquad
             c^2=1+z^2,\qquad d^2=1-z^2 .
$$
These are nonzero. Put
$$
       \kappa=\frac{(1-\mathrm i s_c)(1-\mathrm i s_d)}
                       {(1-\mathrm i)(1-\mathrm i s_b)}\in\{1,-1\}.
$$
The aligned companion $V=U/(C+\mathrm iD)^2$ is a unit with
residue $\kappa cd/z$, since $eZ_j^{-s_j}$ has residue
$(1-\mathrm i s_j)X_j$.

Taking the terms of least order now gives
$$
       A_\epsilon/(2Bnml)\equiv 2/V\pm(1+\epsilon\mathrm i)
                                  \pmod r .                     \tag{5}
$$
Indeed, the rational part of $A_\epsilon$ equals
$$
 -\tfrac12\{(A+\mathrm iB)^2(m-\mathrm il)^2
          +(A-\mathrm iB)^2(m+\mathrm il)^2\}+\epsilon n^2ml.
$$
Use $U=V(m+\mathrm il)^2/(m-\mathrm il)^2$ and
$m\equiv-\mathrm il$ to get the leading term.
At least one sign in (5) gives a unit. This proves the claimed
parity since $u=4k$.

For the individual character, the product of the two signs on
the right of (5) is the square of
$(1-\epsilon\mathrm i)(1+\epsilon\mathrm iz^2)/(cd)$.
For either nonzero sign the class is therefore
$$
 \left[\frac{2(1-\epsilon\mathrm i)
                (1+\kappa z)(1+\kappa\epsilon\mathrm iz)}{cd}\right].
$$
In fact adding the indicated square root to $2/V$ and doubling
gives this expression, and multiplying it by either of the
two original values gives a square. The expression is nonzero
since $zcd\ne0$. Taking characters, signs of $z$ and of
$\mathrm iz$ inside the brackets may be changed since the
conjugate products are $d^2,c^2$.

We have $-2\mathrm iB\equiv(n/e^4)\prod_j(1-\mathrm i s_j)X_j$
and $\chi(\prod_j(1-\mathrm i s_j))=1$. Hence
$\chi(B)=\chi(n)\chi(zcd)$, using unit parts. Substitution in
(5) gives the promised alternative to the last row of (4):
$$
        \chi(j_\epsilon)=\chi((1-\epsilon\mathrm i)
                                  z(1+z)(1+\mathrm iz)).          \tag{6}
$$
To recover the progression form put $e'=(c+d)/2$. The identity
$(1+x)^2=(2+x+x^{-1})x$ for $x=(1+z)/d,(1+\mathrm iz)/c$ gives
$$
 \chi((1+z)(1+\mathrm iz))=\chi((1+c)(1+d))
                          =\chi(2e'(1+e')).
$$
The [outer progression rule](outer-classes.md#1-signed-classes-on-the-four-outer-progressions)
gives
$$
 \chi(g_1)=\chi(2X_a(1+e')),\qquad
 \chi(g_3)=\chi(X_a(1-\mathrm i s_d)e').
$$
For the second identity use
$2z+c-\mathrm i s_d d=2z+(1-\mathrm i s_d)e'
 +(1+\mathrm i s_d)f'$ with $f'=(c-d)/2$. The last two
summands have product $z^2$. If the sum vanishes, use
$2z-c+\mathrm i s_d d$ instead, which gives the same character
because $-1$ is a square. Similarly $1+e'$ is nonzero since
$e'^2+f'^2=1$ and $2e'f'=z^2\ne0$.

Finally $[eZ_j]=[g_j]$ over $\mathbf Q(\mathrm i)$ for every slot,
by comparing the exponents $k\pm m_j$ in the Gaussian factorization.
Thus $\chi(z)=\chi(g_a g_b)\chi(2)^{[s_b=-1]}$ by reducing
the two units $eZ_a^{-1},eZ_b^{-s_b}$. Combining gives (4).

## 3. Coupling the signs

First record the center character rule for all $r\mid e$. Take
one split component. Use $h_j=m_j/k$ at a full slot and take
$h_j=\pm1$ arbitrarily in a deficient slot, where both roots
vanish. Thus $Y_j=-\mathrm i h_j X_j$ modulo $r$ in all slots.
We have
$$
 \chi_r(g_1g_2)=\chi_r(2)^{[h_c=h_d]},\qquad
 \chi_r(g_3g_4)=\chi_r(2)^{[h_c\ne h_d]} .
$$
Indeed, for the endpoints $u,w$ and midpoint $v$ of an outer
progression of roots, flipping one endpoint multiplies the
character of a nonzero $2v\pm(u+w)$ by $\chi_r(2)$. This follows
from $(2v+u+w)(2v-u+w)=2(v+w)^2$, choosing the sign of $w$ to
avoid a zero right hand side. If $v=w=0$, all three roots vanish,
which is impossible at a center prime. The two choices of sign
in $2v\pm(u+w)$ give identical characters whenever both are
nonzero by their square product.

The positive lines have endpoints $(X_c,X_d)$ and $(X_c,Y_d)$.
Divide the negative lines by $-\mathrm i h_a$ and $-\mathrm i h_b$
respectively, compare with the positive lines, then count the
endpoint flips. The removed factors have character $\chi_r(2)$.
If either edge is deficient then $\chi_r(2)=1$ by the squares of
the surviving endpoints and midpoint. Thus the rule is independent
of the arbitrary sign.

The product $H=H_+H_-$ has a particularly simple test.
$$
 \boxed{\begin{aligned}
   \chi_r(H)&=\chi_r(\Lambda) &&(r\mid n),\\
   \chi_r(H)&=
       \begin{cases}
          \chi_r(3)&r\mid\Lambda,\\
          1&r\nmid\Lambda
       \end{cases} &&(r\mid J).
 \end{aligned}}                                                 \tag{7}
$$
For the first line (4) gives one when $|E|<|F|$ and
$\chi_r(2)$ otherwise. This equals $\chi_r(\Lambda)$ by the
center character rule just proved.
Indeed when two is a nonsquare both edge slots are full, so
$|E|\ge|F|$ exactly when the two signed edge indices agree.

For $r\mid J$ and $r\mid ml$ use the embeddings where
$h_\epsilon+n\sqrt{d_\epsilon}$ has order $2v_r(J)$.
Then both $A_\epsilon/J$ have the same unit residue $m^2-l^2$.
If $r\nmid ml$, use the embeddings where those elements
are units to get $A_\epsilon\equiv2h_\epsilon ml$.
Thus $\chi_r(H)=\chi_r(h_+h_-)=\chi_r(3)$ in this case
since $h_+h_-\equiv3n^4$. At $r\mid L$ the result follows
from the selected axis condition. At $r\nmid L$ the
[common divisor theorem](common-parts.md#1-statement) gives
$\chi_r(3)=1$, as needed.

## 4. Pruning the discriminant primes

All the prime factors of $d_\epsilon$ are one modulo four.
If $r^a\parallel d_\epsilon$ with $a$ even, a necessary
condition for $r\mid H_\epsilon$ is
$$
 r^k\parallel e,\quad k>0,\qquad
 a\equiv2\pmod4,\qquad a<8k,\qquad
                \chi_r(d_\epsilon/r^a)=1 .                       \tag{8}
$$
In particular this prime must admit a full row orthogonal to
the vertex. For the proof return to (3). The parity is common
to the two choices of sign since $a$ is even. For this parity
to be odd one needs $a_0\equiv0\bmod r$, hence $ml$ a unit
and $2Jm+h_\epsilon l\equiv0$. Since $h_\epsilon^2\equiv-4J^2$
this forces $r\mid m^2+l^2$. As $r\nmid n$ this is a full
row with $v_r(m^2+l^2)=2k$.

Choose $\mathrm i$ with $h_\epsilon\equiv2\mathrm iJ\bmod r$.
Then $m+\mathrm il$ has order $2k$, and
$h_\epsilon-2\mathrm iJ$ has order $a$.
The identity $4J a_0=(2Jm+h_\epsilon l)^2-n^2d_\epsilon l^2$
shows that
$$
 \min(v_r(a_0),v_r(w))=\min(v_r(a_0),a/2)=\min(4k,a/2).
$$
Indeed $2Jm+h_\epsilon l$ has order at least $\min(2k,a)$
with equality when the two orders differ. If the displayed
minimum is odd then $a/2$ is odd and $a<8k$. In this case
$w^2$ has leading term $-n^2d_\epsilon m^2l^2$,
so the final character in (8) follows.
