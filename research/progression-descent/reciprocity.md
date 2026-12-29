# Reciprocity among the eight progression gcds

**2026-12-29. Proposed AI-generated proof, unrefereed.** These
necessary conditions use no bounds on heights, multiplicities or
the number of prime divisors. The [Pell calculation](README.md)
is independent.

Write the squared entries in coefficient order as $E+iA+jB$,
$E=e^2$, $-1\le i,j\le1$. Assume a primitive proper grid of
integer roots. Denote by $X,Y,U,V$ the positive gcds of the three
roots on the central progressions of respective steps
$A,B,A+B,A-B$. Write $R_\pm$ for the gcds on the outer lines
with middle entries $E\pm A$, and $S_\pm$ for those with middle
entries $E\pm B$.

For an odd prime write $\chi_p$ for the quadratic character.
Use ordinary Jacobi symbols on products with multiplicities.
For products of primes $\pm1\bmod8$ define the multiplicative
sign $\eta$ by
$$
 \eta(p)=
 \begin{cases}
  1&p\equiv\pm1\bmod16,\\
 -1&p\equiv\pm7\bmod16 .
 \end{cases}
$$
For $N$ supported on primes $1\bmod4$, and $b$ a nonzero
square modulo each such prime, write
$$
 [b/N]_4=\prod_{p^k\parallel N}\chi_p(\sqrt b)^k .
$$
Either square root gives the same answer.

## 1. Statement

At every prime $q$ of either $R_\pm$ we have
$$
 \chi_q(eY)=\chi_q(XU)=\chi_q(XV)=1,\qquad
                  \chi_q(XY)=\eta(q).                         \tag{1}
$$
This includes $q\equiv7\bmod8$. For $S_\pm$ exchange $X,Y$.
At every $p\mid U$,
$$
 \chi_p(X)=\chi_p(Y),\qquad
 \chi_p(V)=\chi_p(R_\pm)=\chi_p(S_\pm)
           =[2/p]_4\,\chi_p(X).                              \tag{2}
$$
Exchange $U,V$ for primes of $V$.

Put $h=(U/V)$ in Jacobi notation. The global relations include
$$
 \begin{aligned}
 (X/R_+)=(X/R_-)=(Y/S_+)=(Y/S_-)&=h,\\
 [2/U]_4=[2/V]_4&=:\delta,\\
 (X/U)=(X/V)=(Y/U)=(Y/V)&=h\delta,\\
 \eta(S_\pm)&=h\delta\,[\pm B/X]_4,\\
 \eta(R_\pm)&=h\delta\,[\pm A/Y]_4 .                         \tag{3}
 \end{aligned}
$$
In particular $\eta(S_+S_-)=(2/X)$ and
$\eta(R_+R_-)=(2/Y)$. If **either** $X$ or $Y$ has no
prime $5\bmod8$ to odd order, then $\delta=1$.

For example, if all four central gcds are squares, then *every*
prime in the four outer gcds is $\pm1\bmod16$, even when the
outer gcds are nonsquares. Moreover, every such prime sees $e$
as a quadratic residue. If in addition only $R_+$ among the eight
gcds is allowed to be nonsquare, every $q\equiv1\bmod8$ dividing
$R_+$ sees 2 as a fourth power. Indeed the opposite line is flat
with middle root $\pm e\sqrt2$ at $q$, so its gcd has character
$\chi_q(e)[2/q]_4$ by the rule below.

## 2. A local rule for a progression

All roots are odd. If $e$ were even the opposite-pair equations
modulo four would force all roots even. With $e$ odd they force
all odd. The eight gcds are pairwise coprime. Vanishing of a line
forces the affine form $E+iA+jB$ modulo an odd prime to vanish
on that line. Two such lines would make the form identically
zero and violate primitivity. Every prime of $e$ is $1\bmod4$
since some nonzero offset and its negative are squares there.
A prime of $U,V$ also sees 2 as a square, by comparing a nonzero
axis offset and its double up to signs. At a prime of an outer
gcd the opposite line has square entries $2E$ with $e$ a unit.
These observations justify the supports in §1.

Sign every root to be $1\bmod4$, in particular taking $e>0$
since its primes are $1\bmod4$. For a line $u,v,w$ write $g$
for its gcd and $g^*=(-1)^{(g-1)/2}g$. Then
$$
             (2v+u+w)/4,\qquad (2v-u-w)/4
$$
are $g^*$ times integer squares. Indeed $(u+w)/2$ is odd,
$(u-w)/2$ is even, and these two numbers are the legs of a
right triangle with signed hypotenuse $v$ and content $g$.
After division by $g$ the positive hypotenuse is $1\bmod4$
by the primitive Pythagorean parametrization. The sign of $v$
therefore equals that of $g^*$. The two displayed integers
after division by $g^*$ are nonnegative, coprime, and have
square product $((u-w)/(4g))^2$. For the divisibility by four
use $u,w\equiv1\bmod4$ and the oddness of $g$.
This is the same square class used in the
[outer-line calculation](../hadamard/README.md#the-exclusion-for-1249).

At any odd prime not dividing $g$, at least one of
$2v\pm(u+w)$ is nonzero modulo the prime by the progression
equation. Its character equals that of $g^*$. Three special cases
will be used.

* If the squares are equal and 2 is a residue, the character is
  $\chi_p(v)$ since one of the expressions is $4v$ or $2v$.
* If just one endpoint is zero, it is
  $\chi_p(v)\eta(p)$. Here $\chi_p(2\pm\sqrt2)=\eta(p)$
  since their product is 2 and a square root of $2+\sqrt2$ is
  $\zeta+\zeta^{-1}$ for a suitable primitive sixteenth root of
  unity. Frobenius fixes this sum exactly for $p\equiv\pm1\bmod16$.
* If the middle root is zero and the other roots are $u,\pm Iu$
  with $I^2=-1$, it is $\chi_p(u)\chi_p(1\pm I)$. The two choices
  of sign differ in character by $\chi_p(2)$.

## 3. Outer and diagonal primes

At $q\mid R_+$ we have $A=-E,B=0$ in the residue field. The
line for $Y$ is flat with midpoint $e$. Those for $X,U,V$
each have midpoint $e$ and one zero endpoint. Their gcds are
positive and $1\bmod4$, so (1) follows. Reversing $A$ treats
$R_-$.

At $p\mid U$ put $r^2=A$ locally, so $B=-A$ and $E=0$.
Here $p\equiv1\bmod8$ and signs on roots and gcds have no
effect on characters. The first two central lines give
$\chi_p(r)\chi_p(1+I)$ and the line for $V$ gives the same
times $[2/p]_4$. Each outer line has one zero endpoint with
midpoint among $\pm r,\pm I r$, giving $\chi_p(r)\eta(p)$.
These agree as in (2) since $(1+I)/\sqrt2$ has order eight,
and hence character $\eta(p)$. Reversing $B$ treats $V$.

For any $R=R_\pm$, reciprocity now gives
$$
        (X/R)=(U/R)=(R/U)=(V/U)=h .
$$
Transposing gives $(Y/S_\pm)=h$. Also
$(X/U)=(Y/U)=h[2/U]_4$ and similarly at $V$.

## 4. The possible primes five modulo eight

At $p\mid X$ we have $E=A=0$ and $B\ne0$ locally.
Write $u_\pm$ for the two corner roots in the column $j=1$
and $v_\pm$ in $j=-1$, with the subscript giving $i$. They
are respectively $\pm r$ and $\pm I r$ modulo $p$ for $r^2=B$.
The lines for $R_+,R_-,U,V$ have zero middle and endpoint pairs
$$
 (u_+,v_+),\quad (u_-,v_-),\quad (u_+,v_-),\quad (u_-,v_+).
$$
All sign effects below refer to the fixed global root signs.
Let $a$ be 1 if $u_+=-u_-$ locally and 0 otherwise, and define
$b$ likewise on $v_+,v_-$. Write $\lambda=\chi_p(2)$.
The zero-middle rule gives
$$
 \chi_p(R_+V)=\chi_p(R_-U)=\lambda^a,\qquad
 \chi_p(R_+U)=\chi_p(R_-V)=\lambda^b .                         \tag{4}
$$
For the two flat lines here 2 can be a nonresidue. Their
characters are
$$
          \chi_p(S_+)=[B/p]_4\lambda^a,\qquad
          \chi_p(S_-)=[-B/p]_4\lambda^b,                       \tag{5}
$$
since opposite endpoint roots leave $2v$ in the local rule,
and equal endpoint roots allow $4v$. Signs of the gcds do not
matter at $p$.

Multiplying the first two equal characters in (4) gives
$(R_+R_-UV/X)=1$. By reciprocity and §3, $(R_+R_-/X)=h^2=1$.
Thus $(UV/X)=1$, giving $[2/U]_4=[2/V]_4$. Multiplying (5)
by the matching characters in (4) and taking the product over
$X$ yields
$$
          [\pm B/X]_4=(S_\pm/X)h(h\delta)=h\delta\,\eta(S_\pm),
$$
using (1) on the transposed array. Transposition also gives the
last row of (3). Finally if every $5\bmod8$ prime in $X$ has
even multiplicity, then $(R_+V/X)=1$ by (4). It also equals
$h(h\delta)=\delta$. The same argument applies to $Y$.
