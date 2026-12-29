# Two large weights and two small weights

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**
Use the [signed surface](boundary.md), now with the four columns
ordered by weight, larger ones first. Assume Gaussian rank
three. After column switches suppose the nonnegative relation
is
$$
          c=(1,c_1,c_2,c_3),\quad
          \xi=\max(1-c_1,c_2,c_3),\qquad 0\le c_j\le1.
$$
Write $H=\log e$ for the log of the primitive center root.

**Theorem.** For some effectively computable $\xi_0>0$, all
points with $\xi<\xi_0$ and at most **five** distinct prime
divisors of $e$ lie on a computable finite list of proper
curves or points. This includes unequal large weights, one
or two zero weights and arbitrary multiplicities.

The [boundary estimate](boundary.md#3-uniform-control-of-the-prime-distribution)
supplies the exceptional curves. Away from them, two different
directions each need at least two primes and the other two
directions at least one each. To separate the signs that approach
one vertex we adapt the
[paired-weight interpolation](../paired-wide/near-zero.md).
We work on the entire signed curve above the product of the
two heavy roots. Its 32 points at zero and infinity split
into two lists even when the small weights are unequal.

## 1. Four directions and their heights

Write $y=Z_0 Z_1$, $R=Z_0$. The case $y\in\mu_4$ is impossible,
since then $D_0=\pm D_1$. Thus $\xi>0$. Put
$$
             G=\sum_{p\mid e}|v_{\pi_p}(y)|\log p .
$$
Either Gaussian prime over $p$ gives the same absolute value.
The absolute logarithmic height of $y$ is $G/2$. In particular
$G\ge\log5$. For bounded $G$ apply the
[fixed product proof](zeros.md#1-a-fixed-product-of-two-roots).
Whenever a finite list of exceptional $y$ is excluded below, it
therefore leaves an effective finite search.

Take $\xi<1/100$. At $p^k\parallel e$ orient the pole row
of $Z$ to be positive in slot 0. The heavy slots have opposite
signs and magnitudes at least $(1-3\xi)k$. Indeed at least one
has magnitude $k$, and the light contribution is at most
$2\xi k$. Write $s=(1,-1,\sigma,\tau)$ for the signs with
$\sigma,\tau=\pm1$, choosing either sign at a zero. Put
$$
   d_s=1-c_1+\sigma c_2+\tau c_3,\qquad
   \lambda_s=\begin{cases}
              d_s & d_s\ge0,\\
              -d_s/c_1 & d_s<0 .
              \end{cases}
$$
Call a prime heavy if it has an exception in slot 0 or 1,
and light if it has an exception in slot 2 or 3. Thus
full primes are neither. At a heavy prime
$n=|v_{\pi_p}(y)|=\lambda_s k>0$. For $d_s>0$ the exception
is in slot 0 and $y$ has a zero in this orientation. For
$d_s<0$ it is in slot 1 and $y$ has a pole. The other primes
have $y$ a unit. At a light prime with exception in slot $j$
the gap $n'=k-|\operatorname{ord}Z_j|$ satisfies
$|d_s| k=c_j n'$.

All light gaps together satisfy
$$
                     \sum_{\rm light} n'\log p=O(G).
                                                               \tag{1}
$$
In fact, dividing the individual offset equations by the dominant
heavy phase gives $D_0/D_1\equiv-y^2$ to order $4k$. Setting
the exceptional light offset to zero gives the same ratio up to
order $2n'$, now equal to one of $\pm1,\pm2,\pm1/2$. Each of
the corresponding differences from $-y^2$ is nonzero and has
height at most $G+2\log2$. Summing their positive local orders
gives (1), with an absolute constant. In particular every light
gap is at most $O(G)$ on the logarithmic scale.

Put $x_s=\sum_{p\text{ of signs }s}k\log p$. Given an arbitrarily
small fixed $\delta>0$, choose $\xi$ sufficiently small and
discard the computable exceptional equations in (6) of the
[boundary proof](boundary.md#3-uniform-control-of-the-prime-distribution).
Then
$$
                     |x_s/H-1/4|\le\delta                     \tag{2}
$$
for all four signs. Indeed the four limit vertex orbits have mass
$1/4$. Use disjoint piecewise linear tests between zero and one
supported within sup distance $1/4$ of the respective vertices,
equal to one at them. Their integrals exceed $1/4-\delta/3$
for sufficiently close relations. Every row counted by one
test has those signs, and the total mass is one.

For $d_s\ne0$ define
$$
         l_s=1/\lambda_s-2,\qquad S=\sum_{d_s\ne0}1/l_s.
$$
In particular $S\asymp\xi$, uniformly in the four weights,
since $d_{++}=1-c_1+c_2+c_3\ge\xi$. By (1),
$\sum_s\lambda_s x_s=G+O(\xi G)$. Since
$1/l_s=\lambda_s(1+O(\xi))$, this gives
$$
                  \frac{H}{G}=\frac4S(1+O(\delta+\xi)).        \tag{3}
$$
All constants here are effective. At least two labels satisfy
$|d_s|\ge d_{++}/3$, by $d_{++}+d_{--}=d_{+-}+d_{-+}$.
For each such label $1/(l_s S)\ge1/20$ under the above
bound on $\xi$. We call these labels large. Throughout the
argument we can take $\delta$ as small as needed before fixing
the neighborhood of the limit.

## 2. A curve of degree sixteen

Use an indeterminate $Y$ in place of $y$. Work first over
$\overline{\mathbf Q(\mathrm i)(Y)}$ in the variable $R$.
Set $Z_0=R$, $Z_1=Y/R$, and for $j=2,3$ write
$D_j=A_j D_0+B_j D_1$, with $A_j,B_j$ signed powers of two.
Then
$$
 Z_j^2-Z_j^{-2}=(A_j-B_j/Y^2)R^2-(A_j-B_jY^2)R^{-2}.
                                                               \tag{4}
$$
Adjoining $Z_2,Z_3$ is the same as adjoining the four signed
roots of $1\pm D_j$ for $j=2,3$. Indeed the two roots at each
slot can be chosen as
$$
 \frac{(1-\mathrm i)Z_j+(1+\mathrm i)Z_j^{-1}}2,\qquad
 \frac{(1+\mathrm i)Z_j+(1-\mathrm i)Z_j^{-1}}2 .
$$
Each radicand has four simple zeros away from zero and infinity.
For example its quadratic in $R^2$ after clearing denominators
has discriminant proportional to
$(A_j-B_j/Y^2)(A_j-B_jY^2)-1$, nonzero since $A_j B_j\ne0$.
There are no shared zeros since prescribing both light offsets
would prescribe both heavy offsets and give only finitely many
$Y$. Poles have even order. The four independent square roots
give a geometrically integral cover of degree 16 with sixteen
simple branch values, each contributing eight to ramification.
The genus is 49 by Riemann–Hurwitz. All assertions hold also
at the actual $Y=y$ away from a fixed effective finite list.

Above each of $R=0,\infty$ there are sixteen distinct points.
Use $t=1/R$ at infinity, $t=R$ at zero, and let $s_2=\sigma$,
$s_3=\tau$. In the order of the four possible labels $s$
the regular unit coordinates have values
$$
\begin{array}{c|c|c}
 &\text{coordinate}&\text{square of leading value}\\ \hline
 R=\infty & tZ_j^{s_j}   &s_j(A_j-B_j/Y^2)\\
 R=0      & tZ_j^{-s_j}  &s_j(A_j-B_jY^2).
\end{array}                                                    \tag{5}
$$
The choices of the two square roots are independent at each
label, giving four points. This also follows by simple implicit
expansion of (4). Use the fixed splitting cover of the $Y$-line
generated by all these square roots over algebraically closed
constants. We can work over a fixed number field containing
$\mathrm i,\sqrt2$ and all needed constants. The cover splits
without ramification at zero and infinity. Its generators,
after removing a monomial, are constant multiples of
$\sqrt{1+cY^2}$ or its reciprocal-chart analogues, with $c$
a signed power of two. Their end expansions are integral at
odd primes, with common denominators and coefficient sizes
through degree $q$ at most $\exp(O(q))$ by the binomial theorem.

Let $B$ be a large fixed integer and $D_\infty$ the fiber of
$R=\infty$. Use the following basis $\Phi$ for poles bounded
by $B D_\infty$. For each subset of the four signed roots,
of size $m$, multiply their product by $R^a$ for
$m\le a\le B-m$. Each root has at most simple poles at the
two ends and no others. Independence follows from the radical
basis. The number of functions is
$$
                       N=16B-48 ,
$$
the Riemann–Roch dimension. Use Taylor coefficients in $t$
of these columns at zero and of $t^B\Phi$ at infinity. Initial
segments at any of the 32 points, of combined length at most
$16B-98$, are independent, since the divisor after subtraction
still has degree at least $2g$. The same remains true with
one more evaluation at an ordinary point if the combined length
including that evaluation stays within this bound.

## 3. Marked points at the two ends of the product parameter

Fix a lift $P_*$ of $y$ on the splitting cover. For every
branch $x$ of that cover over $Y=0$ list the four points in
(5) at $R=\infty$ for each $d_s>0$ and those at $R=0$ for
each $d_s<0$. Over $Y=\infty$ take the other choice in each
case. Labels with $d_s=0$ are unused. The choices of roots in
(5) specify functions on the cover which we evaluate at $P_*$
to define the points on the **fixed** curve at $y$. In particular
the two lists are disjoint at this fixed value. The sign labels
within each set of four can depend on $x$.

Here is the integral expansion near a listed point. Put
$u=Y$ at zero and $u=1/Y$ at infinity, and take $T=t/u$ for
the fast parameter. In (5) multiply the indicated coordinate
by $u^\nu$, where $\nu=1$ if its leading square has a pole
at the chosen end of $Y$ and zero otherwise. The square of
this rescaled coordinate at $T=u=0$ is a signed power of two.
Equation (4), multiplied in the chosen orientation by
$u^{2\nu}t^2$, has for the rescaled coordinate $V_j$ the form
$$
      V_j^2-u^{4\nu}t^4/V_j^2=A'_j(u)+T^4 B'_j(u)
$$
with dyadic polynomials $A'_j,B'_j$ and $A'_j(0)$ the
specified unit. Thus there are integral series in $u,T$
at odd primes for either root and its inverse. Each of the
four light signed roots is a linear combination of $Z_j,Z_j^{-1}$
with dyadic Gaussian coefficients. It follows that
$$
            u^4 t^{B_*}\Phi,\qquad
     B_*=\begin{cases} B&R=\infty,\\0&R=0,\end{cases}           \tag{6}
$$
also has integral series. The powers $t$ in the basis exactly
cover the possible simple poles of the light roots, with $u^4$
covering all four additional factors. The coefficients in $T$
at fixed $y$ are the Taylor columns of §2 scaled by nonzero
constants, preserving their independence. Freeze these columns
at $P_*$, keeping the interpolation variable $Y$ separate.

At a heavy prime with label $s$ the place where $y$ has a
zero selects the listed end of $R$ by §1. At the opposite
place the roles reverse. At both places measure orders in
units of the gap $n$. We have
$$
                  \operatorname{ord}u=1,\qquad
                  \operatorname{ord}T\ge l_s ,
$$
since $t$ has order at least $(k-n)/n$. Thus the convergent
expansions just described apply. At each extension of a Gaussian
place, the lift $P_*$ uses one of the branches $x$ of the
splitting cover. Indeed the radicals have all their simple
normalized end expansions at odd primes with the two signs
distinct. Evaluating these compatible expansions exhausts the
fiber. Equivalently take a basis of the independent square
classes among the generators, for which the signs are free,
and recover the remaining generators by the field identities.

For a fixed large label choose a ratio of two ordinary roots
with equal absolute leading offset multipliers in the
[ordinary multiplier table](nonfull.md#1-statement). More
explicitly, if the two heavy slots are edges, use $V_2/V_3$.
The two light corners have equal absolute multipliers and
the common frame cancels. Otherwise choose a light slot $j$
matching the ordinary heavy slot. This is possible since all
multipliers have the same absolute value at a corner omission,
and at an edge omission in a mixed pair the other heavy slot
is a corner. Use $V_j$, which is precisely the ratio in the
chosen orientation. For example at $Y=0$, $R=\infty$ it is
$Z_1 Z_j^{s_j}$, and at $Y=0$, $R=0$ it is $Z_0 Z_j^{-s_j}$.
The chosen ratio's initial square is $\pm1$, so choose one of the two
values $\alpha\in\mu_4$ at $Y=0$. At infinity use the
corresponding value for the inverse coordinate at the conjugate
place. In detail the two expressions at opposite ends are
reciprocals at the given point. If one is congruent to $\alpha$
at a Gaussian place, its reciprocal is congruent to
$\bar\alpha=\alpha^{-1}$ at the conjugate place. Thus a single
rational prime selects exactly one sign, independent of any
extension of its Gaussian places. At each $x$ precisely two
of the four points have the specified sign.

We show that this sign cannot be missing at the chosen large
label. The same argument applies separately to either sign,
for each large label. This will give at least six primes since
all four labels occur by (2).

## 4. Interpolation with unequal rates

Suppose the specified sign is missing. At each $x$ call the
two points of that sign at the chosen label $s_*$ discounted.
Take
$$
 \begin{gathered}
  B=J^2,\quad \eta=1/1000,\quad
  q=\lfloor(4B-40)/S\rfloor,\quad D=\lfloor q/(16J)\rfloor,\\
  \rho=\frac{2}{4l_{s_*}S}\ge\frac1{40},\quad
  e_0=\lfloor2\rho D\rfloor,\quad
  T_0=\lceil q-e_0+4\eta D\rceil,\quad r_0=\lfloor\gamma D\rfloor .
 \end{gathered}                                                \tag{7}
$$
Here $J$ is sufficiently large, $\gamma>0$ fixed sufficiently
small and $\xi$ sufficiently small after these choices. In
particular $q\to\infty$ as $\xi\to0$, and $e_0\le D$.
Use vector functions of length $N$ on the fixed splitting cover
with poles bounded by $T_0$ times the fiber of infinity. At $x$
use the regular frame, multiplying by $Y^{-T_0}$ over infinity.
For each frozen column of index $j\ge0$ at a listed point $P$
require contraction to vanish to order
$$
            \max(0,\lceil q_P-jl_s\rceil),\qquad
       q_P=\begin{cases}q-D & P\text{ discounted},\\
                         q &\text{otherwise}.\end{cases}
$$
Only a fixed finite set of columns is used, since
$q/l_s\le 4B$. Let $c_*=\Phi$ evaluated at the actual point.

**Claim.** On this constrained space the first $r_0$ Taylor
coefficients of the scalar contraction with $c_*$ at $P_*$
range over all of $\mathbf C^{r_0}$.

We supply the counts in the
[dual differential argument](../hadamard-intermediate/interpolation.md#3-the-dual-differential).
If the claim fails, take the indicated differential with nonzero
principal part at $P_*$ along $c_*$. At the ends, pole level $k$
permits the span of the first
$$
                  \max(0,\lceil(q_P-k+1)/l_s\rceil)           \tag{8}
$$
columns at each point, using the dual frame at infinity.
For $a=0,\ldots,J$ project away the first
$b_s(a)=\lceil aD/l_s\rceil$ columns at each of the eight
points per used label across both ends. These are nested
constant subspaces. At most $8JDS+32$ columns are removed, so
$c_*$ survives by §2 with the additional evaluation. The
constant span of the projected differential therefore has
dimension $w_a>0$. Take $J$ large enough that
$N(1-\eta)^J<1$. Some $a<J$ gives
$w_a-w_{a+1}\le\eta w_a$. Work in the quotient at $a$ and
write $W$ for this span and $w=w_a$.

Above level $q-aD$ the images in (8) vanish. On the next
$D$ levels from the top their intersections with $W$ have
dimension at most $\eta w$ since they vanish at the next
projection. For
$$
                aD+D-e_0<k\le q-(a+1)D
$$
pair the branches over zero and infinity by any bijection,
pairing level $k$ with $k'=q-e_0+1-k$. This reverses this
middle interval. Every length before projection is at least
$b_s(a)$. The two lists have disjoint support and total length
at most
$$
     4(q+e_0+1)S-\frac{4D}{l_{s_*}}+32
                     \le4(q+1)S+32\le16B-98 .
$$
Thus their spans are disjoint after projection, by §2 since
all removed prefixes occur in the union. Their intersection
dimensions with $W$ add to at most $w$. Use the trivial bound
$w$ on the lowest $aD+D-e_0$ levels at each end. The
[Wronskian inequality](../hadamard-intermediate/interpolation.md#4-counting-orders-with-a-wronskian)
divided by the cover degree times $w$ gives
$$
   T_0\le 2(aD+D-e_0)+q-2(a+1)D+e_0+2\eta D+r_0+O(1)
        = q-e_0+2\eta D+r_0+O(1).
$$
The constant depends only on the fixed cover and $N$.
This contradicts (7) for $\gamma<\eta$ and large $q$.

## 5. Arithmetic and specialization

Apply [arithmetic on a fixed cover](../paired-wide/near-equal.md#4-arithmetic-on-a-fixed-cover)
with $Y$ the variable and $y$ the evaluating value. The
hypotheses hold by §§1–3. The finitely many frozen columns
are fixed rational formulas in $y$ and the radicals at the
lift, by implicit expansion of (4). Their heights are $O(1+G)$.
Remove zeros and poles of the necessary denominators and
branch parameters as in §1. The scalar rank in §4 is
$\gg q$, with $N,J,\gamma$ fixed. Consequently there are
a vector $\mathcal F$ satisfying the end conditions with
integral coefficients in the indicated basis, a fixed
nonzero polynomial $\Pi$ and $0\le j<r_0$ such that
$$
     I=\Pi(y)^j c_*^{\mathsf T}(\partial_j\mathcal F)(P_*)
              \ne0,\qquad \partial_j f=[v^j]f(Y(1+v)).
$$
The variable in the derivative is independent of the frozen
columns. The archimedean logarithmic sizes of $I$ are
$O(q+G)$ since the actual basis entries at the grid are
bounded by $4$, and the arithmetic estimate bounds the other
factors. Put $C_1=\deg\Pi$ and take $\gamma$ small enough
that $C_1\gamma<\eta$. The choices of cover and generators
in the arithmetic estimate are independent of $\gamma$.
Outside the center support the factors are integral, since
the normalized signed roots are integral there, also at 2.

At a heavy prime normalize orders by $n$ as in §3, and first
use the frame without $\Pi^j$. The contracted expression with
(6) has order at least $q$ at an end over zero and at least
$q-T_0$ at an end over infinity. Indeed at every extension
of the place the actual sign is not discounted. Each column
of index $m$ contributes at least
$\max(0,\lceil q-m l_s\rceil)+m l_s\ge q$ in the regular frame,
including the integral tail. The divided derivative preserves
the constraints even at infinity by acting diagonally on
Laurent coefficients with integral binomial multipliers.
The cost of (6) at the two ends is $8n$ in ordinary orders,
plus at most $Bk$ since exactly one end has $R=\infty$.
The derivative polynomial costs at most $C_1 jn$ in total.

At full or light primes the cleared derivative is integral
at both places since $y$ is a unit. The ordinary pole order
of any entry of $\Phi$ over the pair of places costs at most
$Bk$ altogether. Indeed at the pole of $R$ this follows from
$a+m\le B$ in §2, and at its zero all entries are integral
by $a\ge m$. The absolute normalization of the product
formula gives, after multiplication by two,
$$
            (2q-T_0-C_1j-8)G-BH\ \le\ O(q+G).                \tag{9}
$$
This includes all prime powers with no loss per prime.

For clarity, first take $J$ sufficiently large. Then by (3)
and (7)
$$
       \frac{BH}{G}\le q+1+\frac{40}S+O((\delta+\xi)B/S)
                          \le q+\eta D
$$
for sufficiently small $\delta$ and then $\xi$. Indeed
$D\sim(4B-40)/(16JS)$ as $\xi\to0$, and $40/S$ is
$O(D/J)$. All constants in (3) are independent of $J$.
Also $2\rho D\ge D/20$. Thus the left side in (9) is
at least $DG/30$ for sufficiently large $q$. Since $D\gg q$,
this bounds $G$ effectively once $\xi$ is small enough.
This is the bounded case of §1. All parameter choices were
independent of the primes and allowed finitely many sign
orders and labels. Thus every large label must use both signs
off computable proper equations and a finite set. This proves
the theorem.

## 6. The individual shares with arbitrary support

The argument gives a stronger statement. At $d_s\ne0$, partition
the heavy primes of label $s$ by **all** the Gaussian signs of
their ordinary ratios. There are $b_s=4$ classes for a corner
exception and $b_s=2$ for an edge exception. At a corner
exception the other heavy slot is a corner or an edge, and
both light slots match its absolute multiplier. Take both
$V_2,V_3$ of §3 relative to the ordinary heavy slot. Their
initial squares are signs, with the two choices of each root
independent. At an edge exception use just the ratio of §3.
Each class specifies $m=4/b_s$ points out of the four at
each $x$, compatibly with the opposite end.

For a class $C$ let $G_C=\sum_{p\in C} n_p\log p$. Then
$$
          \frac{G_C}{G}=\frac{1}{b_s l_s S}+o(1) .            \tag{10}
$$
For each positive rational tolerance this holds for effectively
small $\xi$ and large $e$ off computable proper equations, with
no bound on the number of primes. Here and below a formula
with $o(1)$ permits replacing its error by the prescribed
tolerance, with those cutoffs. To allow six center primes in
rank three the [fixed-curve theorem](six.md#1-on-a-fixed-curve)
removes the exceptional equations.

Indeed it suffices to prove a lower bound to arbitrary tolerance,
as both sides sum to one over the at most sixteen classes.
Fix $0<\epsilon<1/10$ and suppose
$$
         G_C/G<\rho-\epsilon,\qquad
                  \rho=\frac{m}{4l_s S}\le 1/2 .
$$
Use (7) with this $\rho$ and $\eta=\epsilon/100$, discounting
the $m$ points of the chosen class at each branch. We have
$\rho>\epsilon$, so no largeness assumption on the label is
needed. In the disjointness count in §4 the saving is now
$2mD/l_s$ in place of $4D/l_s$, still at least $4e_0 S$.
All other counts and projections are unchanged.

At a discounted prime lose $Dn_p$ at each of its two places.
Thus the left side in (9) is reduced by $2D G_C$. Since
$BH/G\le q+\eta D$ and $C_1j\le\eta D$, the new left
side divided by $G$ is at least
$$
        2D(\rho-G_C/G)-6\eta D-O(1)>\epsilon D
$$
for large $q$. As before this gives an effective bound on $G$,
and hence on $e$ by §1. This proves (10).

In particular, when $|d_s|/\xi$ is bounded below by a fixed
positive rational, every class has positive mass for small
enough $\xi$ and large enough $e$ off the exceptions. Since
$n_p=\lambda_s k_p$ for heavy primes of that label, (3) and
(10) then give
$$
                  \frac{\sum_{p\in C} k_p\log p}{H}
                       =\frac1{4b_s}+o(1).
$$
Here first make $\delta$ in (2) small. The factor
$1/(\lambda_s l_s)=1+O(\xi)$, and $S/\lambda_s$ stays
bounded in this range. Thus each substantial label already
uses its entire limiting quarter on heavy primes.
