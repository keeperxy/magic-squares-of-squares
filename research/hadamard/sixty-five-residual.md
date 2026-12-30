# A single obstruction to global halving at denominator 65

**Proposed computer-assisted result, 2026-12-29. AI-generated research, unrefereed.**

The [two cyclic exclusions](sixty-five.md) and
[the mixed exclusion](sixty-five-halves.md) leave a possible
vertex $(-63+16\mathrm i)/65$ with both 5 and 13 dividing the
edge denominator. We sharpen the necessary condition on this
remaining case. The [dual calculation](sixty-five-dual.md)
uses this condition to finish the exclusion.

**Theorem.** In the remaining case a proper grid would produce
a point $P\in E(F)$ with both
$$
     \delta(P)=[221]\ne1,\qquad P\in 4E(F_v),                    \tag{1}
$$
where $E,F$ are the cyclic-quartic curve and field defined below
and $v$ is their unique dyadic place. In fact $P$ would belong
to a specific chain of global halves starting at the difference
of the point of the grid and the reference point. This singles
out one nontrivial class among the three nontrivial candidates
in the dyadic kernel of the first descent.

Run both certificates in order in a single PARI/GP session.

~~~sh
gp -fq -s128M research/hadamard/sixty_five.gp research/hadamard/sixty_five_residual.gp
~~~

The [second script](sixty_five_residual.gp) reuses the field
and routines of [the first](sixty_five.gp). Both PARI/GP 2.17.3
and 2.19.1 give the stated results.

## 1. Cyclic curve and formal depth

Use [the reference argument and adjacent pair](sixty-five.md#2-an-adjacent-pair-on-the-plus-quartic)
with
$$
 A=-63,\quad B=16,\quad h=8257,\quad J=-3713,
 \quad (m_0,l_0)=(-63,16).
$$
Thus $F=\mathbf Q(a)$ with $a$ a root of
$(1-z^2)^2+(2h/J)z(1-z^2)-4z^2$. Put
$$
 b=\frac{1+a}{1-a},\quad \pi=a-1,\quad j=(16+63a)(16+63b),
 \quad U=j(b-a)/\pi^2.
$$
Write $H=F(\mathrm i)$, $R=U(1+\mathrm i)$, and denote the
nontrivial automorphism of $H/F$ by a prime. Take
$$
 E:y^2=x(x-R)(x-R'),\qquad \delta(P)=[x(P)-R]\text{ in }H^\times/H^{\times2},
$$
with the usual Kummer conventions. The first argument gives two
$F$-points $P(r)$ and $P(r_0)$ by
[formula (3)](twenty-five.md#3-two-adjacent-factors-over-a-cyclic-quartic),
where $r=l/m$ and $r_0=-16/63$. The reference cannot itself come
from a proper grid, so $n=v_2(r-r_0)\ge2$ is finite.

Normalize the valuation at $v$ by $v(\pi)=1$, so $v(2)=2$.
The [dyadic comparison](twenty-five.md#5-the-dyadic-comparison)
gives $v(z(G))=2n-1$ with $z=-x/y$ and $G=P(r)-P(r_0)$,
choosing the signs there. More precisely
$$
             z(G)/(2^{n-1}\pi)\equiv1\pmod\pi .                  \tag{2}
$$
Indeed the leading term of $z(G)$ is the reciprocal of the
chord slope since both input coordinates are integral and that
slope has negative order. The ordinate sum divided by
$2y(r_0)$ is one modulo $\pi$. Dividing the abscissa difference
by $2y(r_0)$ using (3) gives
$$
 \frac{\pi(r-r_0)}{2}
 \frac{r_0-a}{r-a}
 \frac1{\sqrt{j(1+r_0^2)(r_0-a)(r_0-b)}} .
$$
Both final factors reduce to one since $a,b\equiv1\bmod\pi$.

On every formal disk $v(z)\ge d\ge1$, doubling maps bijectively
onto $v(z)\ge d+2$ with leading term $2z$. Indeed the entire
formal doubling series is divisible by two, since inversion is
$z\mapsto-z$ and hence becomes the identity modulo two. Dividing
the series by two gives an integral series with linear term $z$,
which has an integral compositional inverse.

The formal half at the last step has $z\equiv\pi\bmod\pi^2$ by
(2). Its local Kummer class is
$$
                 Y=[1+R'\pi^2-RR'\pi^4].
$$
In fact $(x-R)z^2=1+R'z^2-RR'z^4+O(z^6)$ by the curve equation.
In $H$ the dyadic extension over $F$ is unramified quadratic, so
precision $\pi^5$ suffices for square classes. The script checks
the same class for $z=\pi+\pi^2(u+w\omega)$ with $0\le u,w<4$,
where $\omega$ is the unramified quadratic generator of $F_v$
used in the first script. These residues more than suffice since
$1,\omega$ span the residue field and $2$ has order two.

## 2. Tests for a local half

Let $K$ denote the space of global square classes in the first
descent satisfying all odd Kummer conditions and trivial at $v$.
Use the same support, basis and odd local spaces as in
[the cyclic descent](sixty-five.md#3-first-descent-over-the-cyclic-quartic).
The second script computes $\dim K=2$ and verifies $1\ne[221]\in K$.

For $i=1,2,3$ put $h_i=(1,\beta_i,\beta_i)$ where
$$
 \begin{aligned}
 2210\beta_1&=1689125+2049081a-1462709a^2-323031a^3,\\
 2210\beta_2&=3524585+5349957a+40718577a^2+7726753a^3,\\
 2210\beta_3&=826693+1015523a-837723a^2-204215a^3.
 \end{aligned}
$$
These are classes in $H^1(F,E[2])$ by the norm condition.
They have Kummer lifts at every odd place, as verified below,
and at the real places because $H$ is totally imaginary.

For each $\beta=\beta_i$ use the same two-covering as in the
[tangent calculation](sixty-five.md#4-a-tangent-pairing-for-the-second-row),
with forms
$$
 L_0=\frac{\beta}{2\mathrm i}(s_1-s_2)-\frac U4(s_1+s_2)+Uw,
 \qquad L_2=t_0s_0-\beta t_1s_1-Rt_w w,\qquad L_1=L_2'.
$$
The script supplies a triple $t$ with $t_0^2-\beta t_1^2=Rt_w^2$.
The same divisor argument gives a further two-covering. For
$\eta\in K$ write
$$
         B_i(\eta)=\prod_{q\nmid2}(\eta',L_0 L_2)_q ,
$$
over the finite places of $H$, evaluating at points over the
corresponding base places. If $P\in E(F)$ has $\delta(P)=\eta$
and $2Q=P$ locally at $v$, the
[omitted place lemma](relaxed-halves.md#1-statement) gives
$$
                B_i(\eta)=(h_i,\delta(Q))_v .                   \tag{3}
$$
The pairing against $Y$ reduces to the Hilbert symbol of $\beta_i$
and its displayed representative in $H$ at two, since
$\beta_i'=\beta_i$.

The verified results are

| Test | Kernel of $B_i$ on $K$ | Pairing against $Y$ |
|---|---|---:|
| $h_1$ | $K$ | $-1$ |
| $h_2$ | $\{1,[221]\}$ | $+1$ |
| $h_3$ | $K$ | $+1$ |

The first two rows suffice for (1). The third records a further
identity available for a descent on the two-isogenous curve.

We detail the finite product to make the nonunit cases explicit.

* At each place over $5,13,17,47,79,101$ where $\beta$ is a
  local square, evaluate above infinity with $s_0=1$, $s_1=1/s$,
  $s_2=1/s'$, $w=0$, $s^2=\beta$. A split pair uses a single
  root and its transport to the other component. The values are
  $L_2=t_0-st_1$ and $L_0=-U/(2s)$ if $s'=s$, or $s/\mathrm i$
  otherwise. One can use $s_0^2$ as the common square denominator
  of the tangent functions here.
* The remaining places in this list are nonsplit, above 47 or 79.
  The script checks $-R/\beta$ is a local square and takes the
  point over zero with $s_0=0$, $w=1$, $s_1^2=-R/\beta$ and
  $s_2=s_1'$. All required square roots are computed to ten
  relative uniformizer digits by Hensel lifting. The script
  verifies that the errors in both linear forms have strictly
  larger order than the evaluated values. This determines their
  square classes at odd primes.
* At every other odd place the roots and their differences,
  apart from the zero root, are units and $v_q(\beta)=2m$ is
  even. Hence the class is locally Kummer by good reduction.
  Scale $s_1,s_2$ by the $m$-th power of a base uniformizer,
  giving unit coefficients on the conics. The content of $L_0$
  then has order $-\lvert m\rvert$, as its sum and difference
  coordinates have orders $-m$ and $m$. That of $L_2$ has order
  $\min(v_q(t_0),m+v_q(t_1),v_q(t_w))$. As in the
  [unimodular conic calculation](sixty-five.md#4-a-tangent-pairing-for-the-second-row),
  the sum of these content orders determines the parity of the
  order of $L_0L_2$ on a primitive lift. Since $\eta'$ has even
  order, only primes in the factorizations of $(t_0,t_1,t_w)$
  and $(\beta)$ need testing. This also handles the auxiliary
  primes 31 and 137.

## 3. The obstruction

Starting with $G$ in (2), consider a global point at odd formal
depth $d\ge3$ in the chain. It is locally divisible by two,
so its class belongs to $K$. Its formal half has trivial class
if $d\ge5$, or class $Y$ if $d=3$. The first row of (3) rules
out the latter. The second row shows that its global class is
either trivial or $[221]$. In the trivial case a global half
exists. The formal half differs from it by a local two-torsion
point, necessarily global since $H/F$ is nonsplit at $v$.
Thus the formal half is global and one can repeat the argument.
As the depth drops by two, the class $[221]$ has to occur at
some depth at least five. At that depth the point has two
successive formal halves, giving (1).

In particular, one can now restrict a further descent to a
single norm class. Indeed $N_{H/F}(221)$ is square, so the point
of (1) lifts through the dual two-isogeny
$\widehat\phi:E'\to E$, where
$$
 E': y^2=x(x^2+4Ux-4U^2).
$$
Given $P=4Q$ locally, choose a global lift $P'$ of $P$.
It differs from $2\phi(Q)$ at $v$ by a point of the rational
kernel of $\widehat\phi$, which can be subtracted globally.
Thus $P'$ is locally twice a point in the image of $\phi$.
The only possible abscissa class of $P'$ in $F$ is $[221]$.
To see this, write $x'=x(P')$. The formula
$$
 x(P)=\frac{x'+4U-4U^2/x'}{4},
 \qquad x(P)-R=\frac{(x'-2\mathrm i U)^2}{4x'}
$$
gives $[x']=[221]$ in $H$, leaving $[221]$ or $[-221]$ in $F$.
The local doubling ensures $x'$ is locally square at $v$,
and 221 is square there since $221/101\equiv1\bmod8$.
The class of $-1$ is nontrivial at $v$ as $H/F$ is nonsplit.
This proves the assertion. The [last step](sixty-five-dual.md)
will also use the formal depth of the second half.

## 4. A uniqueness test on the dual curve

Let $H'=F(\sqrt2)$ and $S'=2U(-1+\sqrt2)$, one of the conjugate
roots of $E'$. The dual Kummer class is $[x'-S']$ in $H'$. By
§3 the required class is locally trivial at $v$ and has norm
$[221]$ in $F$. Among classes satisfying the local Kummer
conditions, trivial at $v$ and of that norm, there are at most
two possibilities. If both occur their ratio is the image in
$H'$ of
$$
          c=(2671596-16149533a+9258130a^2+2201809a^3)/2210.
$$
Moreover $[c]$ in $H'$ equals the class of $N_{H/F}(\xi)$
for either of the two $\xi\in K$ outside $\{1,[221]\}$.

Indeed a ratio of two candidates has square norm, so its class
descends to some $d\in F^\times$. For example, if
$z\in H'^\times$ and $N(z)=u^2$, then
$(z+u)^2/z=\operatorname{Tr}(z)+2u$, and one can change the
sign of $u$ to keep this nonzero. We show that only $1,2,c,2c$
are possible classes of $d$ in $F$.

Take the sixteen primes of $F$ over $2,5,13,17,47,79,101$
and the four real places. Outside this set the curve has good
reduction and $H'/F$ is unramified, so $d$ has even order there.
Localization of these square classes is injective by the
[central extension argument](twenty-five.md#4-rank-over-the-cyclic-quartic).
The cyclic quartic $F$ has a unique prime over two and is
unramified outside $2,5,13,17,101$ by the discriminant of $H$.
A nontrivial kernel would contain an invariant class arising
from a positive rational supported on the ramified primes.
Since $\sqrt{101}\in F$, it suffices to check independence of
$2,5,13,17$ locally. The script does this. The total local
dimension is $6+15\cdot2+4=40$, giving a global upper bound
of 20 by Hilbert reciprocity. The script provides twenty
independent classes with the required support.

The routine `dualtest` imposes the following base-field conditions.

* The class $d$ is totally positive. At each real place the two
  nonzero roots of $E'$ have opposite signs, and the coordinate
  for the smaller root is positive, including at the root by
  the derivative rule.
* At $v$ the class is in the span of 2 because it becomes
  square in $H'_v$.
* At odd primes with $v_q(U)$ even it has even order, by scaling
  to good reduction. At odd order the local Kummer space is
  generated by the local two-torsion, by the valuation argument
  of [the first descent](sixty-five.md#3-first-descent-over-the-cyclic-quartic).
  Over 5, 13 and 101 we impose no further condition.
  Over 17, 47 and 79 the two conjugate roots split.
  The class of $d$ is diagonal, so its norm must be trivial.
  The norms of the Kummer images of $(0,0)$ and $(S',0)$
  are $[-1]$ and $[S']$. The second has odd order. At 47 and 79
  the first is nonsquare, forcing $d$ locally square. At 17 the
  surviving diagonal line is generated by $[-S']$, which is
  computed with $\sqrt2\equiv6\bmod17$.

The surviving space has dimension two with the stated generators
$2,c$. Finally the script computes the norms of the global
representatives of $K$ on the same base-field coordinates.
Together with 2 they span exactly the same space. The norm of 221
is square, so the two other nontrivial classes give the same
nontrivial class modulo the span of 2, as claimed.
