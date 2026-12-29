# Clearing the poles of intermediate Hadamard rows

**Proposed computer-assisted proof, 2026-12-29. AI-generated and
unrefereed.** This is a restriction on a three-group case of the
magic square of nine distinct positive squares. The general problem
remains open.

## Hypotheses

Use the [three-group normalization](../three-near-full/). Every prime
of the primitive center root belongs to one of three nonempty groups of
identical normalized Gaussian rows up to sign. Write the extreme
magnitude in group $i$ as $k_i$ and its one intermediate magnitude as
$k_i-n_i$, with $0<n_i<k_i$. The signs of the three rows give distinct
directions up to negation and their four-sign products agree. Put
$\alpha_i=k_i/n_i$. Each group can contain several primes and arbitrary
prime powers.

**Theorem.** In increasing order the slopes satisfy
$$
                 \alpha_{(1)}>6,\qquad \alpha_{(2)}>9 .
$$
Thus **every** intermediate magnitude exceeds five sixths of
its row width and at least two exceed eight ninths. The sorted
widths are at least $(7,10,10)$ componentwise. Sections 1–6
below give the first bounds $\alpha_{(1)}>3,\alpha_{(2)}>5$.
The [higher-order calculation](bands.md) proves the stated
bounds using a lower bound for the product of the three gaps.

**Uniform finiteness.** The [uniform argument](uniform.md)
with its [interpolation lemma](interpolation.md) proposes an
effective finite search independent of the slopes. The
[explicit estimate](gap-bound.md) is
$$
                  \log\left(\prod_i P_i^{n_i}\right)<2^{384}
$$
with natural logarithms. For bounded gap product the remaining
fixed genus-one equations reduce to effective two-variable
$S$-unit equations. The search bound is far too large to use
directly. See the [explicit bound for the center](../three-prime-bound/).
**Emptiness remains open.**

The bounded-slope input has a separate [curve proof](effective.md)
and [quantitative proof](quantitative.md) giving
$$
                \log_2 e < 2^{200}\alpha_{(1)}^7 .
$$
Thus the relative gap at **every** exception is less than
$(2^{200}/\log_2 e)^{1/7}$. This part uses a four-residue
obstruction on the normalization of a curve.

**Two consequences.**

* The [positive multiplicative relation](../three-near-full/README.md#6-the-multiplicative-relation)
  has smallest weight greater than $31/36$ times its largest weight.
  Indeed, if the largest weight is $d$, the three absolute
  differences of pair sums are each below $d/6$ and two are
  below $d/9$. Twice the difference of the extreme weights is
  the sum of the two largest differences of pair sums.
* With $E=e^2$ and $D$ as in the
  [slope obstruction](../slope-obstruction/), we have
  $D>E^{31/36}$. In particular both T-shaped elliptic quotients
  there need rank at least three, using that separate proposed
  result. Here are the details of the size bound.

Use $x_i=k_i\log P_i$, $g_i=n_i\log P_i$, $z_i=2x_i-g_i$,
$H=\log e=\sum x_i$, $G=\sum g_i$ and $L=\log5$.
At each center prime exactly one integer offset has positive
valuation, equal to $2un_i$ since the exceptional magnitude is
nonzero. Thus the common step is a unit at that prime and
$\log D=2(H-G)$. Let $i$ attain the smallest slope. Integrality
gives $6g_i\le x_i-L$ and $9g_j\le x_j-L$ for both other groups.
If $\delta=G-5H/36\ge0$, then $18G\le2H+x_i-7L$ gives
$x_i\ge H/2+7L+18\delta$. Hence
$z_i\ge 11H/12+R$ with $R=13L+33\delta$, while
$\sum z_j=2H-G\le67H/36$ gives some other $z_j\le17H/36$.
Now $(z_i-z_j)^2/(z_i+z_j)$ increases in $z_i$ and decreases
in $z_j$ in this range. Since
$$
 \frac{(4H/9+R)^2}{25H/18+R}
       > 5H/36+R/2 > G+L
$$
by expansion, this contradicts the
[Vieta bound](../three-near-full/README.md#3-keeping-the-gap-contribution-throughout-vieta-iteration).
Thus $G<5H/36$.

## Repeated signs at more primes

Two separate notes allow arbitrarily many prime divisors without
requiring identical rows inside three groups. They assume a
nonconstant positive relation among the four index columns after
switches, with largest weight at most 1.01 times the smallest.
As the weights approach equality in relative terms and the
primitive center root grows, the [gap contributions](split-mass.md)
in each direction must split evenly between its two exceptional
slots up to a vanishing fraction of the total. The
[signs of the original square roots](root-signs.md) subdivide
this mass further. The estimates alone allow balanced distributions.

## 1. Keeping the signed phases

Take the rational circle squares $W_j$ with imaginary parts $a,b,a+b,a-b$,
the offsets in center-one units, for $j=0,1,2,3$ in this order. A sign
on an offset can be absorbed by multiplying a phase by $-1$, itself
a circle square. If $m$ represents the missing sign direction of the
given parity, use
$$
                  w_j=m_jW_j^{m_j}.
$$
These phases still have the prescribed imaginary parts. After this
switch each row has two pluses and two minuses. Orient each row so
its exception is positive. Number the three rows by $i=0,1,2$
according as the partner of slot 0 is $1,2,3$ in the partition
into equal signs. If $o$ is the exceptional slot, its partner is
$r=o\mathbin{\mathrm{xor}}(i+1)$.

Use the base $P_i$ of the group, with the three bases pairwise coprime.
At $p^u\parallel P_i$, take the place over $p$ at which $w_r,w_o$
have poles of orders $2uk_i,2u(k_i-n_i)$ respectively. The other
two phases have zeros of order $2uk_i$. This choice can be made at
each prime separately. All calculations below use the actual $w_j$,
including whatever real signs occur. No leading square-root signs
are chosen independently at different primes.

As in [the previous interval proof](../three-near-full/intervals.md),
independent exchanges of the two corners and the two edges act on the
placements. Exchanging the corners changes the sign of $a-b$.
Replacing $b$ by $-b$ exchanges the edges. Multiplication by $-1$
handles the changed offsets and leaves valuations unchanged. Either
single swap exchanges rows 1 and 2. Thus there are 20 representatives
of the $4^3$ exception triples. Slope conditions are assigned **after**
choosing a representative.

## 2. An identity for a whole unbounded interval

The witnesses are rational numbers
$$
 J=\sum_v c_v\Im w^v,\qquad
 2\mathrm iJ=\sum_v c_v(w^v-w^{-v}),\qquad c_v\in\mathbf Z,
 \quad v\in\mathbf Z^4,\quad \sum v_j\equiv0\pmod2 .
$$
Here $\mathrm i$ is the imaginary unit. At the place just chosen set
$$
 t=1/w_r,\qquad q=w_o/w_r,\qquad X=t^2/(2q),\qquad Q=q/2 .
$$
The valuation of $X^xQ^y$ is $2un_i$ times
$\omega_\alpha(x,y)=(2\alpha-1)x+y$, with $\alpha=\alpha_i$.
Following [the series calculation](../three-near-full/intervals.md#1-two-local-parameters),
write $\Im w_j=A_j\Im w_r+B_j\Im w_o$ for the two other slots, and
$w_j=-t/(A_jK_j)$. Then
$$
 K_j=1+\beta_j(Q-X)-4XQ+\delta_j XQ/K_j,\qquad
 \beta_j=2B_j/A_j,\quad \delta_j=4/A_j^2.
$$
Both parameters are integers and $A_j$ is a signed power of two.
The solution with constant term one and its inverse are integral
series, convergent at the place. The actual unit $K_j$ satisfies
this equation, reduces to one and is unique by subtracting the
equations of two units.

For either signed exponent vector $v$ in $2\mathrm iJ$ put
$A=\sum v_j/2-v_r-v_o$, $B=A+v_o$. Its expansion is
$$
 w^v=2^{A+B}X^A Q^B\prod_{j\ne r,o}(-A_j)^{-v_j}K_j^{-v_j}.
 \tag{1}
$$
Call the two exponents on the $K_j$ in (1) $m_1,m_2$.
All coefficients are dyadic rationals.

We need all terms with $x<0$ to vanish identically when the upper
endpoint of a slope interval is infinite. This admits a finite check
even though there is no a priori bound on $y$. For a single factor
write $L=1+\beta Q$, $K=L V$. Then
$$
 V=1+X(-\beta-4Q)/L+X\delta Q/(L^2 V).
$$
For any integer $m$ the coefficient of $X^d$ in $V^m$ is a polynomial
of degree at most $2d$ in $Q$ divided by $L^{2d}$. Indeed the first
coefficient input $(-\beta-4Q)L$ and the second $\delta Q$ have
degrees at most two after clearing $L^2$. Products preserve the
bound and inversion at constant term one does too by the geometric
series. Induction in $d$ using the equation proves the assertion.

Fix $x<0$. Over the starting terms with $A\le x$ put
$$
 D_j=\max\big(0,\max(2(x-A)-m_j)\big)\quad(j=1,2).
$$
Multiplying the coefficient of $X^x$ by $L_1^{D_1}L_2^{D_2}$ gives
a Laurent polynomial in $Q$ of degree at most
$$
                 D_1+D_2+\max(B+m_1+m_2).                 \tag{2}
$$
In fact the two $X$ degrees used in a product sum to $x-A$ and the
bound above for $V^{m_j}$ gives exactly this estimate. Both $L_j$ have
constant term one. Checking zero coefficients of the original series
from the smallest starting $B$ through (2) therefore proves an
identity. This argument also covers coincident factors and negative
upper bounds. For $x\ge0$ only the lower slope endpoint matters.
For finite upper endpoints use the smaller of the two endpoint
weights. In either case all required coefficients follow by finite
expansion of (1). The checker uses the previous series recurrence
and clears powers of two separately in each coefficient row.

## 3. Forcing a contradiction at a marked group

At an ordinary closed slope interval, including a singleton, cancel
all terms whose minimum weight is below one. At an open unit interval
$(l,l+1)$ with integral $l\ge1$, cancel terms of negative minimum
weight and the constant term. In that case $n_i\omega_\alpha\ge2$
for every remaining term. Indeed $x>0$ gains at least
$2x(k_i-ln_i)$ from the left endpoint, $x<0$ gains at least
$2|x|((l+1)n_i-k_i)$ from the right, and $x=0$ uses $n_i\ge2$.
In all other groups $n_i\omega_\alpha\ge1$.

The target group has interval $(l,h]$ or $(l,\infty)$. Use the
ordinary conditions on its closure, with the identity check above
at infinity. Also cancel every term with $x<0$ attaining weight one
at a finite upper endpoint. Thus the **only** possible term of
weight one in the target is $(0,1)$, since $x>0$ gains strictly from
the left endpoint. This does not require the coefficient to be
nonzero in every witness.

At 3, circle squares reduce to $\pm1$ in the norm-one group, so
$3\mid J$. At 2, the even coordinate of a rational circle point is
divisible by four and the denominator is odd, by reduction of the
norm equation modulo eight. Thus $8\mid J$. There are no other
denominators away from the center. Since $J$ is rational, the checks
at the chosen places suffice. In particular for $h\ge3$ whenever
$2^h\mid J$ we have
$$
              3\cdot2^h\left(\prod_i P_i
                        \prod_{i\text{ open unit}}P_i\right)^2\mid J .
$$
For the target we use no open-unit bonus. The sorted lower bounds for
the $P_i$ are $(5,13,17)$ with zero or one exceptional edges counted
by group, $(5,17,41)$ with two, and $(17,41,73)$ with three.
Indeed all primes split and an exceptional edge requires 2 to be
square modulo its primes, by the ratio of the other edge to a corner
when the exceptional offset vanishes. Use distinct prime divisors
of the three bases, as in the previous proof.

Every accepted row has sum of absolute coefficients strictly below
the resulting lower bound for a nonzero $|J|$. For any extra factors
use the smallest floors. Consequently $J=0$ for all these rows.
The gcd of their target coefficients at $(0,1)$ after clearing a
common power of two has no prime divisor above 3 and is nonzero.
Divide $2\mathrm iJ$ by $Q$ at a target prime and reduce. Every term
other than $(0,1)$ disappears. This would make all those coefficients
zero modulo that prime. The target group is nonempty, giving the
contradiction.

## 4. Extra divisibility with all real signs retained

For the additional checks at 2 take $a=8s$, $b=8t$ and
$d=(s,t,s+t,s-t)$. On $\mathbf Z_2^2$ use
$$
 w_j=\epsilon_j\sqrt{1-64d_j^2}+8\mathrm i d_j,
 \qquad \epsilon_j=\pm1 ,
$$
where the square root is one modulo four. Its coefficient of
$d_j^{2m}$ is divisible by $2^{4m}$ since the denominator of
$\binom{1/2}{m}$ has 2-adic order at most $2m$.
Inverses use the conjugate formula. Hence in $J$ each term of total
degree $d$ has coefficients divisible by $2^{2d}$. Modulo $2^h$
we may truncate at total degree $\lfloor h/2\rfloor$.
The checker evaluates the full expressions for all nonnegative
integers $s,t$ with $s+t\le\lfloor h/2\rfloor$, omitting the origin
where every imaginary part vanishes. The square roots are lifted
one bit at a time, checking the square modulo $2^{h+1}$ and the
branch modulo four. These specify the root modulo $2^h$ because
the sum of two roots on the branch has order one.
By [Newton interpolation](../variable-width/interpolation.md#3-from-finitely-many-values-to-every-point),
vanishing on the simplex suffices. All binomial-basis coefficients
are integer differences of values there and the binomial polynomials
are integral-valued on $\mathbf Z_2$.

Negating every real sign changes $w_j$ to $-w_j^{-1}$ and thus
negates every $J$ by even total exponent. It suffices to do eight
separate calculations with $\epsilon_0=1$, allowing different
witnesses on every branch. No such restriction is used for rows
with only $h=3$.

## 5. The pair determinant

For the calculation with two unbounded slopes it is useful to have
functions with no negative $X$ degrees at either of their generic
full directions. Let $i$ be the remaining partition. Order the slots
as $(a,b,c,d)$ here according to the following table, using letters
for indices only. For partition 2 multiply the phase in slot 1 by
$-1$ **in the determinant calculation**. Put $R_j=\Re w_j$ after
this sign change, if any. The matrix $T$ takes the column of the
first two imaginary parts to that of the last two.

| $i$ | $(a,b,c,d)$ | $T$ |
|---|---|---|
| 0 | $(0,1,2,3)$ | $\left(\begin{smallmatrix}1&1\\1&-1\end{smallmatrix}\right)$ |
| 1 | $(0,2,1,3)$ | $\left(\begin{smallmatrix}-1&1\\2&-1\end{smallmatrix}\right)$ |
| 2 | $(0,3,1,2)$ | $\left(\begin{smallmatrix}-1&1\\2&-1\end{smallmatrix}\right)$ |

Use the integral Laurent polynomial
$$
 B=4\det\left(\binom{R_b}{R_a},\ T^{\mathsf T}\binom{R_d}{R_c}\right).
$$
Writing $x,y$ for the cosines of the two pair products (including
the sign change), we have
$$
 (B/4)^2=\begin{cases}
 4x^2+y^2-1 & i=0,\\
 (1+x-y)^2+4(1+x)(1-y)& i=1,2 .
 \end{cases}                                                \tag{3}
$$
In detail put $A(x)=\left(\begin{smallmatrix}1&x\\x&1\end{smallmatrix}\right)$,
$D=T^{\mathsf T}A(y)T$, $u=1-x^2$, $v=1-y^2$ and let $z$ be
the column of the first two sines. By the addition identities,
$A(x)z$ equals the first column in the determinant times the
first pair's sine, and $Dz$ similarly uses the second. Hence
$z^{\mathsf T}A(x)z=u$, $z^{\mathsf T}Dz=v$ and
$\det(A(x)z,Dz)^2=uv(B/4)^2$.
For $N=vA(x)-uD$ we have $Nz=\det(A(x)z,Dz)(z_2,-z_1)^{\mathsf T}$
by expansion, giving $-\det N=\det(A(x)z,Dz)^2$ for nonzero $z$.
Expanding $-\det N/(uv)$ gives (3). Neither pair has zero sine
at a grid of the specified type, since each has a nonzero order
at group $i$. The calculation also proves the identity on the
phase surface by working generically. There is no branch ambiguity.
For another group the two pair products have $X$ degree zero
in its expansion, since the two signs are opposite within each
pair. Thus (3) makes the $X$ order of $B$ nonnegative there as
well. In the finite calculation even these cancellations are
checked by §2.

Let $U=w_a w_b$, $V=w_c w_d$ using the original phases.
For parameters $R,T_0$ the checker uses
$$
  B^z\Im(U^{(j+r)/2} V^{(j-r)/2}),\qquad
  z=0,1,\quad 0\le r\le R-z,\quad |j|\le 2T_0,\quad j\equiv r\pmod2.
$$
At $r=0$ take only $j>0$. Each expression is expanded using
$2R_j=w_j+w_j^{-1}$ and the indicated sign change. The size check
uses the sum of absolute Laurent coefficients, even when (3) would
give a smaller bound.

## 6. Coverage and reproduction

The previous [simultaneous exclusion](../three-near-full/intervals.md)
gives $\max\alpha_i>3$. Mark a group with slope above three.

* If the other two slopes are at most four, their ranges are covered
  independently by $(1,2),[2,3],[3,4]$. The target ranges are
  $(3,6]$ and $(6,\infty)$. This gives
  $20\cdot3\cdot9\cdot2=1080$ boxes. Two boxes use the refinement
  $[3,4]=\{3\}\cup(3,4)\cup\{4\}$ in a nontarget position.
  Use the individual monomials in [finite.txt](finite.txt) for
  the finite target and [basis.txt](basis.txt) for the other,
  retrying with the latter and $h=20$ if needed. These are short
  exponent lists, with no assertion of spanning or independence.
* Thus at least two slopes exceed four. Let $i$ be the remaining
  group, and take $(i+1)\bmod3$ as target. For each of the
  $20\cdot3$ placements and choices of $i$, cover
  $(1,2),\{2\},(2,3),\{3\}$ at $i$, always allowing
  $(4,\infty)$ at each of the other groups. There are 240 boxes.
  For the first two cases use $(R,T_0)=(4,10)$, retrying with
  $(5,11)$ and $h=24$. For the last two use $(6,16)$ and $h=48$
  when $i=0$ has an exceptional edge, $(4,12)$ and $h=16$ when
  $i=0$ has an exceptional corner, and $(5,15)$ and $h=34$
  for either mixed partition. Extra divisibility is only used
  when needed.
* We now have $\alpha_{(1)}>3$ and $\alpha_{(2)}>4$. Suppose
  $\alpha_{(2)}\le5$. Mark a group attaining the maximum.
  The two remaining slopes are in $(3,4]$ and $(4,5]$ in either
  order, or both in $(4,5]$. The [last calculation](through_five.py)
  covers these three cases with targets $(4,6]$ and $(6,\infty)$,
  giving $20\cdot3\cdot3\cdot2=360$ boxes. Use
  [basis.txt](basis.txt) with $h=24$ for the first target and
  [longer.txt](longer.txt) with $h=30$ for the other. The ordinary
  nontarget conditions cover the closed intervals. For four boxes
  we split both nontarget intervals $(j,j+1]$ into the open unit
  interval and the singleton $\{j+1\}$, using $h=36$.

Run from the repository root with Python and python-flint.
The calculation was developed with Python 3.14.4 and python-flint
0.9.0. The first command checks the earlier input.

~~~sh
python3 -B research/three-near-full/verify.py
python3 -B research/hadamard-intermediate/check.py
python3 -B research/hadamard-intermediate/through_five.py
~~~

In the stated environment the second command verified 1,324 final
boxes with 6,416 expressions, including 252 boxes using interpolation.
The third verified 372 final boxes with 3,376 expressions, including
176 boxes using interpolation. Counts include the subdivisions in
place of their parents. Witness choices can depend on LLL output.

The [checker](check.py) constructs witnesses in memory. It computes
a nullspace, uses triangular lattice bases to find integral
combinations and uses LLL for short rows. For extra divisibility it
does the same with the lattice of evaluations modulo $2^h$.
These are discovery steps. The verification multiplies the integer
rows back into the complete cancellation and evaluation matrices
and checks the absolute bound and target gcd exactly. Failure to
find rows stops the calculation, with no inference from a failed
search. The series recurrence, determinant on the four offset
forms and orbit representative routine are imported from the
earlier [verifier](../three-near-full/verify.py).
