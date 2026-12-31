# The five other progression gcds

**2026-12-31. Proposed elementary argument, AI-generated and unrefereed.**
Use the [normalization and equations (1)–(5)](README.md) at a corner
with three primitive lines and three local sign patterns. The five
gcds below can all be recovered from polynomials in the three
separate blocks. A local rule determines the three block characters
at every prime $1\bmod8$ of any of these gcds.

All results use the seven incident roots except where the two
additional midpoints are explicitly invoked. The character at 17
also occurs in the [fixed-prime test](../single-side/diagonal.md#3-characters-at-fixed-primes).

## 1. Exact gcds

Write
$$
 D=(z_1,z_2),\qquad L_i=(z_i,z_3),\qquad H_i=(y_i,y_3)
 \quad(i=1,2).
$$
These are the five remaining line gcds for nine roots, since
$z_1^2+z_2^2=2y_3^2$ and $y_i^2+r_{3-i}^2=2y_3^2$ with
$2r_j^2=z_j^2+z_3^2$. Define the odd integers
$$
 K_S=F_S^2-2S^4,\qquad J_S=(F_S^2+S^4)/2.
$$
Then
$$
 \begin{aligned}
 D   &=(F_P,F_Q,G_R),\\
 L_2 &=(G_P,K_Q,K_R),& H_2&=(G_P,J_Q,J_R),\\
 L_1 &=(G_Q,K_P,K_R),& H_1&=(G_Q,J_P,J_R).
 \end{aligned}                                                   \tag{12}
$$
There is an exact refinement for each pair in the first line.
Use $[\cdot]$ for an indicator. Then
$$
 \begin{aligned}
 (F_P,F_Q)&=D\,3^{[e_P=e_Q=1]},\\
 (F_P,G_R)&=D\,3^{[e_P=1,\ e_R=0]},\\
 (F_Q,G_R)&=D\,3^{[e_Q=1,\ e_R=0]}.
 \end{aligned}                                                   \tag{13}
$$
In particular after removing $D$ and the displayed correction at 3
the three quantities have disjoint prime support.

### The diagonal

No prime of $x$ divides any pair from $F_P,F_Q,G_R$.
Indeed at its own block $F_S,G_S$ are units by (1) and conjugation.
At $P$ the other two cannot vanish together since $B^{-2}-C^{-2}=1$
would give $-2=1$. The argument at $Q$ is the transpose, and at $R$
use $A^{-2}+B^{-2}=1$.

At an odd prime $r\nmid x$ work in the residue field at either
place of $\mathbb Q(\sqrt2)$ above $r$, allowing the inert case.
The conditions $r\mid F_P,F_Q,G_R$ respectively mean
$$
                    A^2=-1,\qquad B^2=-1,\qquad C^2=1.
$$
Suppose $r\ne3$. The first two reduce the left side of (4)
to $-3(C+AB)^2$. The first and last give $3(B-AC)^2$, and
the other pair is symmetric. Thus any pair implies
$w_1^2=BC/A=1$, $w_2^2=AC/B=1$ and $w_3^2=AB/C=-1$.
In particular $r\mid D$.

To check the exact orders put $d=v_r(D)>0$, so $r^d\mid y_3$.
The three identities
$$
 \begin{aligned}
 (x/P)^2F_P&=Z_2Z_3+2y_2y_3,\\
 (x/Q)^2F_Q&=Z_1Z_3+2y_1y_3,\\
 2(x/R)^2G_R&=Z_1y_2+Z_2y_1
 \end{aligned}
$$
give the lower bound $d$ in every entry. If two orders were
larger, write $b_i=Z_i/r^d$ for $i=1,2$ and $t=y_3/r^d$.
Modulo $r$ we have $Z_3^2=-x^2$, $y_1^2=y_2^2=x^2/2$.
The first two rows after division, if zero, give respectively
$b_2^2=-2t^2$ and $b_1^2=-2t^2$. The third gives $b_1^2=b_2^2$.
Thus any two force $2t^2=b_1^2+b_2^2=-4t^2$, impossible since
$r\ne3$ and at least one $b_i$ is a unit.

At 3 the norm equation gives $3\mid F_S$ exactly for $e_S=1$,
and $3\mid G_S$ exactly for $e_S=0$. By odd parity of
$e_P+e_Q+e_R$ all three entries cannot vanish, and $3\nmid D$
since primes of $z_i$ are $\pm1\bmod8$. If any pair vanished
modulo 9, the same reductions of (4) modulo 9, followed by
division by 3, would force the third entry to vanish modulo 3.
This proves (13) and the first line of (12).

### The other four lines

It suffices to prove the second line of (12). Use $\epsilon=1$
for $L_2$ and $\epsilon=-1$ for $H_2$. The factors for $B$
come from
$$
 B^2+B^{-2}-6\epsilon
   =\frac{(B^2-\epsilon\lambda^2)(B^2-\epsilon\lambda^{-2})}{B^2}
   =\begin{cases}
       4K_Q/Q^4&\epsilon=1,\\
       8J_Q/Q^4&\epsilon=-1.
     \end{cases}                                                \tag{14}
$$
Use $C,R$ in place of $B,Q$ for the other factor. All three
terms in either gcd cannot vanish at any prime of $x$ by (5),
and neither $K_S$ nor $J_S$ is divisible by 3 since $3\nmid S$.

Suppose a remaining odd prime $r$ divides all three terms of
the gcd on the right of (12). Then $G_P=0$ implies $A^2=1$
in the residue field. Thus $w_2^2w_3^2=1$, whence $z_2^2=z_3^2$ and $z_1^2=x^2$.
It follows that $w_1^2=\lambda^{2\sigma}$
for $\sigma=\pm1$. By (14) both $B^2,C^2$ lie in
$\{\epsilon\lambda^2,\epsilon\lambda^{-2}\}$ and their
product is $w_1^4$. Both must equal $\epsilon\lambda^{2\sigma}$,
since $\lambda^8-1$ has norm $-1152$ with no prime divisors
outside 2 and 3. Hence $w_2^2=w_3^2=\epsilon$, giving the
desired vanishing of the two endpoints or the two midpoints.

Conversely let $d>0$ be the order of the corresponding gcd
$L_2$ or $H_2$. Use
$$
 w_j^2-1=2w_j Z_j/x,\qquad w_j^2+1=2\sqrt2 w_j y_j/x.
$$
Both $w_2^2-\epsilon,w_3^2-\epsilon$ have order at least $d$
and one has order exactly $d$. Thus $A^2-1$ has order at least $d$.
Moreover $z_1^2\equiv x^2\bmod r^{2d}$ by the corner identity,
so $y_1^2\equiv x^2$ as well. It follows that
$w_1^2\equiv\lambda^{2\sigma}\bmod r^{2d}$ for some $\sigma=\pm1$.
In the two versions of (14), the factors for $-\sigma$ are units,
and the factors for $\sigma$ have minimum order exactly $d$. This
proves the required equalities.

## 2. The block signs on these gcds

For $r\equiv1\bmod8$ let $s^2=2$ in $\mathbb F_r$,
$\tau_r=\chi_r(1+s)$ and $\eta_r=(-1)^{(r-1)/8}$.
Whenever $\tau_r=1$, put $\kappa_r=(1+s)^{(r-1)/4}=\pm1$.
The choices of $s$ give the same signs.

At every prime $r\mid D$ we have $r\equiv1\bmod8$ since
$z_3^2=-x^2$ and $2y_1^2=x^2$ there. The block characters are
$$
 \boxed{\big((P/r),(Q/r),(R/r)\big)
       =\big(\eta_r\tau_r^{e_P},\eta_r\tau_r^{e_Q},\tau_r^{e_R}\big).}    \tag{15}
$$
Indeed $A^2=B^2=-1$ makes $a,b$ primitive eighth roots,
of character $\eta_r$, while $C^2=1$ makes $c$ a fourth root
of unity, of character one. Use (1).

For primes $r\equiv1\bmod8$ in the other four gcds, necessarily
$\tau_r=1$. We have
$$
 \begin{array}{c|ccc}
       &(P/r)&(Q/r)&(R/r)\\\hline
 r\mid L_2&1&\kappa_r&\kappa_r\\
 r\mid H_2&1&\eta_r\kappa_r&\eta_r\kappa_r
 \end{array}                                                     \tag{16}
$$
and the transpose for $L_1,H_1$. Indeed $A^2=1$,
$B^2=C^2=\epsilon(1+s)^{2\sigma}$ in the notation of (14).
Since $B$ is a square and both square roots of $\epsilon$
are squares, necessarily $\tau_r=1$. Taking the characters of
$a,b,c$ now gives (16). In particular $(x/r)=1$ on these four
gcds at such primes, whereas $(x/r)=\tau_r$ on $D$.

For nine roots the [eight-gcd reciprocity law](../progression-descent/reciprocity.md#1-statement)
also gives $[2/D]_4=1$, since the diagonal through $x$ is primitive.
As $\eta_r\tau_r=[2/r]_4$ by the
[local rule for 2](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression),
multiplying (15) with multiplicities gives
$$
 \big((P/D),(Q/D),(R/D)\big)
    =\big(\eta(D)^{1+e_P},\eta(D)^{1+e_Q},\eta(D)^{e_R}\big).
$$

## 3. Forcing primes into the opposite diagonal gcd

Here are three converses. The last uses both additional midpoints.
$$
 \begin{aligned}
 17\mid D&\iff (x/17)=-1,\\
 41\mid D&\iff (P/41)=(Q/41)=-1,\quad (R/41)=1,\\
 73\mid D&\iff (x/73)=-1\qquad\text{(nine roots)}.
 \end{aligned}                                                   \tag{17}
$$
In particular if $(x/17)=(x/73)=-1$ in a nine-root grid, then
$$
 (P/17)=-(P/73),\qquad (Q/17)=-(Q/73),\qquad (R/17)=(R/73).
$$
Thus **neither $P$ nor $Q$ can be a square** in that case.
The forward implications and this consequence follow from (15)
using $s=6,17,32$ respectively.

For the converse let $r$ be the indicated prime. In each case the
hypothesis implies $(x/r)=\tau_r$ and $r\nmid x$. Each
$(Z_i+\sqrt2 y_i)/\lambda$ is a square in $\mathbb Z[\sqrt2]$,
since its ideal is a square by primitivity, its norm is positive
and the element is positive, so the remaining unit is a square.
Thus all $w_i$ are squares at $r$. Put
$$
 u_i=z_i^2/x^2,\qquad v_i=w_i^{(r-1)/4}\in\{1,-1\}.
$$
From (1) we have $v_2v_3=\tau_r^{e_P}(P/r)$ and its two analogues.
The small table gives all possible $u_i$ by sign $v_i$.
It can be checked by taking the distinct values of
$(w-w^{-1})^2/4$ for the nonzero squares $w$.
$$
 \begin{array}{c|l|l}
 r&v_i=1&v_i=-1\\\hline
 17&0,16&8\\
 41&0,1,8&32,39,40\\
 73&0,48,54,64,69&3,8,18,24,72
 \end{array}
$$
At 17, $u_3=u_1+u_2-1$ leaves only $(0,0,16)$.
At 41, requiring $v_1=v_2=-v_3$ leaves only $(0,0,40)$.
At 73 the same linear relation leaves $(0,0,72)$ and, up to
interchange of the first two entries,
$$
 (69,69,64),\quad(64,64,54),\quad(69,8,3),\quad(64,18,8).
$$
In the last four triples at least one of $u_1+u_3,u_2+u_3$ is a
nonsquare, respectively $60,45,11,26$. This proves (17).
