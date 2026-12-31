# The characters at 5, 7 and 17 for arbitrary incident gcds

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
Use [the seven-root hypotheses](all-gcds.md#1-results) and write
$G_i=(x,z_i)$, $G=G_1G_2G_3$, $D=(z_1,z_2)$. In particular all
corner primes are $\pm1\bmod8$ and primes of either diagonal gcd
are $1\bmod8$. Write $\chi_p$ for the Legendre symbol. The results
allow arbitrary partial or full sharing.

**Seven roots.** The following hold, with brackets denoting indicators.
$$
 \begin{aligned}
 \chi_5(D)&=\chi_5\big(x/(G_1G_2)\big),\\
 \chi_7(DG_3)&=(-1)^{[7\mid x,\ 7\nmid G]},\\
 \chi_{17}(x/G)&=(-1)^{[17\mid D]}\qquad(17\nmid x).
 \end{aligned}                                                    \tag{1}
$$
In particular $x/(G_1G_2)\equiv\pm D\bmod5$.

**Nine roots.** With the two further midpoints,
$$
 \chi_7(DG_3)=1,\qquad \chi_{17}(DG_3)=1\quad(17\nmid DG_3).    \tag{2}
$$
The first equality is also in the
[central character test](../single-side/diagonal.md#3-characters-at-fixed-primes)
which includes 31 and 47.

**Consequence for square $x/G$, including full coverage $G=x$.**
By [the character of 3](all-gcds.md), $D\equiv1\bmod24$. Also
$17\nmid D$ by (1) when $17\nmid x$ and by $(D,x)=1$ otherwise.
Also $\chi_5(DG_3)=1$ already for seven roots by (1).
For nine roots $G_3\equiv1\bmod24$ too, and
$$
 \chi_p(DG_3)=1\quad(p=5,7,31,47),\qquad
 \chi_{17}(DG_3)=1\quad(17\nmid G_3).
$$
In particular, if $G_1G_2=x$, then $D$ is a nonzero square
modulo each of $3,5,7,17,31,47$.

## 1. The triangle at 5

For the progression $a^2+b^2=2m^2$ with gcd $d$, sign its roots
and gcd to be $1\bmod4$. Then $(2m\pm(a+b))/4$ are the signed
gcd times squares by the
[progression square classes](../progression-descent/reciprocity.md#2-a-local-rule-for-a-progression).
When the endpoints are units modulo 5 write their signed values
as $2^r,2^s$ there. Then
$$
                    \chi_5(d)=(-1)^{\lceil(r+s)/2\rceil}.      \tag{3}
$$
Indeed for $b/a=1,2,-1,-2$ the character of a nonzero expression
above, divided by $\chi_5(a)$, is respectively $+,-,-,+$. The
middle root vanishes in the second and fourth cases. The sign
of the gcd does not affect its character at 5.

In a triangle of three such progressions multiply (3) over the
three edges. The result is the majority of the three vertex
characters. To see this, write each exponent $r=2t_r+e_r$
with $e_r\in\{0,1\}$. The $t_r$ terms occur twice. Each edge
contributes a minus sign from the low bits precisely if at least
one of its endpoints has odd exponent, so the product is negative
precisely when two or three exponents are odd.

Apply this to $x,z_1,z_2$ with respective edge gcds $G_1,G_2,D$.
All four corner squares are $1$ or $-1$ modulo 5, equal to the
characters of their roots. If $z_1^2=z_2^2$ in this field, the
corner equation forces $x^2$ to have that same value. Otherwise
the majority is again $\chi_5(x)$. This proves the first row of (1).

## 2. Counting zero endpoints at 7

Two nonzero squares modulo 7 sum to a square only if they are
equal. In a line with midpoint $m$ a unit at 7, write $m^*$ for
the signed midpoint $1\bmod4$, and likewise $d^*$ for the gcd.
The progression square classes give
$$
 \chi_7(d^*)=\chi_7(m^*)\,(-1)^{[\text{one endpoint vanishes}]} .
$$
For equal endpoint squares the nonzero expressions use factors
2 or 4, both squares. For one zero endpoint they use
$2\pm\sqrt2=2\pm3$, both nonsquares.

Apply this to the two diagonals. Their shared midpoint $y_3$
is a unit at 7 since $-1$ is a nonsquare and the corners have
common gcd one. Both gcds are $1\bmod4$. Thus $\chi_7(DG_3)$
is negative exactly when a single corner vanishes. If $x$ is
a unit, every other nonzero corner square equals $x^2$ by the
incident progressions, so a single zero is impossible by the
corner equation. If $x$ vanishes it is the only zero precisely
when $7\nmid G$. With nine roots one may start at any nonzero
corner, proving (2) at 7.

## 3. The sign product at 17

For $17\nmid x$ let $a,b,c$ be $z_1^2,z_2^2,z_3^2$ divided by
$x^2$ modulo 17. The
[endpoint character rule](../single-side/diagonal.md#2-two-ways-to-read-a-line)
gives $\chi_{17}(x/G_i)=H(z_i^2/x^2)$ with the following full domain.
$$
 \begin{array}{c|cc}
 H&+1&-1\\\hline
 \text{argument}&1,-2&0,8,-1
 \end{array}
$$
For instance this follows by substituting the squares $u$ with
$(1+u)/2$ also a square into
$\chi_{17}((\sqrt u+6\sqrt{(1+u)/2})/7)$, choosing a nonzero
numerator. Here $6^2=2$ modulo 17.

Since $c=a+b-1$, the possibilities up to interchanging $a,b$ are
$$
 (1,b,b),\qquad (0,0,-1),\qquad (0,-1,-2),\qquad (8,8,-2).
$$
The product $H(a)H(b)H(c)=\chi_{17}(x/G)$ is negative only
for $(0,0,-1)$, precisely the case $17\mid D$.

For nine roots $a+c,b+c$ must both be squares, eliminating the
last two triples since $-3$ and 6 are nonsquares. If neither
diagonal gcd is divisible by 17, we may start at any unit corner.
Only $(1,b,b)$ remains. Comparing the lines $x,z_3$ and $z_1,z_2$
using the same endpoint rule gives $\chi_{17}(G_3)=\chi_{17}(D)$,
as claimed.

## 4. Full powers at 17 and a rule on the two sides

Suppose $17\mid x$ and $G=x$, already with seven roots.
For the unique index $i$ with $17\mid G_i$ we have
$$
 v_{17}(z_i)=v_{17}(x),\qquad (z_i/x)^2\equiv1\text{ or }-2\pmod{17}.
$$
Indeed the two remaining endpoints $z_j,z_k$ are units. Their
squares are equal or opposite in the field, so they have the
same character since both square roots of $-1$ are squares.
Using $H(0)=-1$ at these two endpoints gives
$\chi_{17}(G_j)=\chi_{17}(G_k)$. Thus
$\chi_{17}(x/G_i)=\chi_{17}(G_jG_k)=1$. On dividing the line
through $z_i$ by $G_i$, the first endpoint is a unit, and the
two positive entries of the table for $H$ give the assertion.

For nine roots, independently of full coverage,
$$
 17\nmid G_3\quad\Longrightarrow\quad
 \chi_{17}(G_1G_3)=1\quad\text{or}\quad\chi_{17}(G_2G_3)=1.
$$
For $x$ a unit, the triples $(1,b,b)$ and $(0,0,-1)$ from §3
give this directly. Otherwise $z_3$ is a unit. Starting there,
one of its neighbors has the same square as $z_3$, and the
other has square zero. Comparing the lines from the two units
to $x$ with $H(0)$ proves the claim.
