# The limiting ratio for two partial sides

**Proposed proof, 2026-12-31. AI-generated and unrefereed.**

We use the seven roots, notation and orientations of the
[finite-share theorem](README.md). In particular $A\ge B$.
Write $P_0=p^k$, $Q_0=q^\ell$. Along any sequence of increasing
height with these hypotheses we have, after discarding finitely
many terms,

* the two-change orientation,
* $A,B,r,s\to\infty$,
* $\log P_0/\log Q_0\to1$ and
  $$\boxed{\quad \log B/\log A\to1/2,\qquad s/r\to2 .\quad}$$

In particular, for any fixed $\epsilon>0$ there are only
finitely many septuples with
$|\max(r,s)/\min(r,s)-2|\ge\epsilon$.
The [two-gap argument](finiteness.md) rules out that remaining
regime using only §§1–3 below. There is no numerical height cutoff.

The new approximation applies to a discriminant on the surface
$$
        (1+X^2)(u^2+v^2)=1+6Xuv+X^2u^2v^2.                      \tag{1}
$$
It gives a bound in the direction complementary to the
[paired approximation](../paired-pade/README.md). The same
three-row determinant proves nonvanishing for either method.

## 1. Three reciprocal approximants

Use the polynomials $P_{d,a},q_{d,a}$ and positive integer
$D_{d,a}$ of the [polynomial lemma](../paired-pade/polynomials.md),
for $d\ge2$ and $a=0,1$. Suppress the indices within each row.
Thus
$$
     P(S)=S^{2d}P(1/S),\quad \deg q=2d+a-1,\qquad
     P(S)(1+S)^{-1/2}-q(S)=O(S^{3d+a}).
$$
The order is exact by the coefficient formula there at
$k=3d+a$. Also $P(0)>0$. Both $DP$ and $Dq$ have integer
coefficients of size at most $C^d$ for an absolute $C$.
For $P$ this follows from (8)–(9) of the lemma, and for $q$
by truncation of the product with $(1+S)^{-1/2}$, whose
coefficients have absolute value at most one.

**Determinant.** For $(d,0),(d,1),(d+1,0)$ form the three
rows
$$
                \big(P(S),q(S),S^{2d}q(1/S)\big),
$$
using the degree parameter of the respective row. Their
determinant is $c S^{3d}(1-S^2)$ for some $c\ne0$.
Indeed, subtract $(1+S)^{-1/2}$ times column one from column
two. Only row one reaches order $3d$. In its complementary
minor only row two has a nonzero constant in column three.
Thus the determinant has order exactly $3d$ at zero.
Substitution $S\mapsto1/S$ negates it after multiplication
by $S^{6d+2}$, since it swaps the last two columns. This
proves the formula.

## 2. A discriminant with a second-order error

Set
$$
              W=\frac{(1+X^2-X^2u^2)v}{Xu}-3 .
$$
This is integral away from $p,q$, bounded at both real places
and a unit at the chosen place over $q$ since $j>h$ and $q>3$.
Equation (1) gives
$$
 \bar W=-W,\qquad
 W^2=(1+X^{-2})u^{-2}+6-X^2-X^{-2}+(1+X^2)u^2 .
$$
For the conjugation formula, use
$((1+X^2)u^2-1)/v=6Xu-(1+X^2-X^2u^2)v$.
According to the orientation set
$$
 (T,R,e)=
 \begin{cases}
 (X,u,1)&\text{two changes},\\
 (u,X,-1)&\text{one change}.
 \end{cases}
$$
In either case the chosen $p$-orders of $T,R$ are $g,\rho g$.
Write $S=eT^2$. Then at that place, for a sign $\delta$,
$$
         \operatorname{ord}_p(TRW-\delta\sqrt{1+S})
                                  \ge 2\rho g .                   \tag{2}
$$
In fact $(XuW)^2=1+X^2+(6X^2-1-X^4)u^2+X^2(1+X^2)u^4$,
so (2) follows by factoring the difference of squares with
the dyadic series branch at one.

For a pair $(d,a)$ as in §1 use
$$
 \begin{aligned}
      P_*&=T^{-2d}P(S),\qquad H=T^{-2d-1}(1+S)q(S),\\
      F&=D\big(P_* W-\delta(H/R-\bar H R)\big).
 \end{aligned}
$$
Here $\bar P_*=P_*$ and $\bar F=-F$. The three $F$ in §1
cannot all vanish. Multiplying each row by $T^{2d}/D$ makes
these three values the matrix of §1 applied to the fixed
column
$$
          \big(W,-\delta(1+S)/(TR),
                       \delta e(1+S)R/T\big)^\intercal .
$$
It is nonzero, and $S\notin\{0,1,-1\}$ by the order of $T$.

At $p$ the contribution from the error in (2) has order
at least $g(\rho-1-2d)$. The other error comes from
$P(S)\sqrt{1+S}-(1+S)q(S)$ and has order at least
$g(4d+2a-1-\rho)$ after including the Laurent factors.
The last summand from $\bar H R$ has order at least
$g(\rho-2d-2a+1)$. These estimates hold after multiplication
by $D$ because all remaining series coefficients are dyadic.
At $q$, $T$ has order $h$ and $R$ is a unit for two changes,
with roles reversed for one change. Hence
$$
  \begin{aligned}
    \operatorname{ord}_p F&\ge
       g\min(\rho-1-2d,4d-1-\rho),\\
    \operatorname{ord}_q F&\ge-h\,J_d,\qquad
    J_d=\begin{cases}
           2d+1&\text{two changes},\\
           1&\text{one change}.
         \end{cases}
  \end{aligned}
$$
At the other places over these primes the bounds are identical
by conjugation. All other finite places are integral.
Since $T,R$ and their inverses are bounded at infinity, §1
gives a bound $C_1^d$ for the real absolute values, uniform
in the septuple and $a$. Taking the norm of a nonzero member
of the triple gives
$$
    \min(\rho-3-2d,4d-1-\rho)\log A
          \le J_{d+1}\log B + (d+1)\log C_1.                   \tag{3}
$$

## 3. The two large prime powers

Consider now a sequence with $x\to\infty$. We have
$r,s\to\infty$ by the [finite-share theorem](README.md).
Also $A\to\infty$. Otherwise pass to a subsequence with
$A,B,p,q$ fixed. For two changes, $X$ then takes only
finitely many values by its support and real bounds. For one
change the same holds for $u$. Fix that value.

The resulting curve (1) has at least four geometric punctures
over zero and infinity of the variable $u$ in the first case
or $X$ in the second. Indeed the equation is quadratic in $v$,
and the discriminant divided by four is
$$
  \begin{cases}
   X^2(1+X^2)u^4+(6X^2-1-X^4)u^2+1+X^2,& X\text{ fixed},\\
   u^2(u^2-1)X^4+(6u^2+1+u^4)X^2+1-u^2,& u\text{ fixed}.
  \end{cases}
$$
Both quartics are squarefree with nonzero constant and leading
coefficients. In the first case a double root would require
$X+1/X=2$ or $4$ by taking the discriminant in $u^2$.
The first contradicts the orders, the second $X\in\mathbf Q(\sqrt2)$.
In the second case $u^2\ne1$ and the constant and leading
coefficients have opposite signs. In particular the double
cover is irreducible and unramified at zero and infinity.
The indicated variable $t=u$ or $X$ has order $2k-g$ tending
to infinity and is a unit outside fixed places over $p,q$.
This gives infinitely many distinct integral points
$(t,t^{-1},XuW)$ away from those places, contradicting
[Siegel's theorem](https://link.springer.com/article/10.1007/s00209-022-03030-7)
as in §4 of the finite-share proof.

Choose $d=\lfloor\rho/3\rfloor$ in (3). The coefficient on
the left is $\rho/3+O(1)$. Since $A\ge B$ and $\log A\to\infty$,
one change is impossible along any infinite subsequence.
With two changes we obtain
$$
                      \liminf\frac{\log B}{\log A}\ge\frac12.    \tag{4}
$$

We next show
$$
                      \rho\log A\sim \sigma\log B.              \tag{5}
$$
For fixed $X$ write $t_0=u,t_1=v$ and extend in both
directions by taking the other root of (1) at each step.
Use projective coordinates, allowing infinity and repeated
roots. For absolute logarithmic heights $H_i=h(t_i)$,
$$
                H_{i-1}+H_{i+1}=2H_i+O(1+h(X))                 \tag{6}
$$
with an absolute constant. Indeed for $t_i=[a:b]$ the
coefficient triple of the binary quadratic is
$$
 \big((1+X^2)b^2-X^2a^2,\ -6Xab,\ (1+X^2)a^2-b^2\big).
$$
Its matrix on $(a^2,ab,b^2)$ is invertible since
$X(1+X^2+X^4)\ne0$. Applying it and its adjugate shows that
the height of the triple differs from $2H_i$ by $O(1+h(X))$.
The same height differs from the sum of the root heights by
$O(1)$, by multiplicativity of the coefficient maximum norm
at finite places and the uniform bounds for the product of
two normalized linear factors at the real places.

Here $2h(X)=\log A+\log B+O(1)$,
$2H_0=\rho\log A+O(1)$ and $2H_1=\sigma\log B+O(1)$
by the two-change orders. For each fixed integer $n\ge1$,
(6) gives
$$
       0\le H_{\pm n}=H_0\pm n(H_1-H_0)+O(n^2(1+h(X))).
$$
Since $1+h(X)=o(H_0)$, first letting $x$ grow and then
letting $n$ grow proves (5). As $r,s\to\infty$ this is
equivalent to $\log P_0\sim\log Q_0$.

## 4. The complementary inequality

Use the [paired approximation, §§1–3](../paired-pade/README.md)
at the two-change places. Its order calculation uses only
the sign pattern and the seven-root identities. No finite
residue calculation is needed. More precisely, that proof
uses $t=w_2/w_1$, $w=w_3$ and a signed sum $H$. The
three auxiliary numbers in its (5) for the parameters of §1
cannot all vanish. After scaling the rows by nonzero factors
they are the same determinant matrix at $S=t^{-2}$ applied
to $(H,-\epsilon w/t,-\epsilon\delta/w)^\intercal$ with
the signs of that proof. Again $t$ has nonzero finite orders.
Its order bound (6), or directly its (7) and the exponential
coefficient bound, yields
$$
 \begin{gathered}
       f_d(r)\log A+f_d(s)\log B\le O(d+1+\log A+\log B),\\
       f_d(z)=\min(z-2d,4d-z).
 \end{gathered}                                                  \tag{7}
$$
Indeed replacing either index by a member of the triple
changes both linear branches by only an absolute constant.

Pass to any subsequence with $\log B/\log A\to\theta$.
By (4) and $A\ge B$ we have $1/2\le\theta\le1$, and by
(5) we have $s/r\to1/\theta$. Put $d=\lfloor r/3\rfloor$
in (7) and divide by $r\log A$. The right side tends to zero.
The left tends to
$$
             \frac13+\theta\left(\frac43-\frac1\theta\right)
                       =\frac{4\theta-2}{3}.
$$
Thus $\theta\le1/2$. Every subsequential limit equals $1/2$,
and (5) gives $s/r\to2$, as claimed.
