# Two target points on a genus-three quotient

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

We sharpen the two height estimates that use a genus-five curve.
In both cases $x=p^kq^\ell$ is one of the two largest coefficient
corner roots, and the two shared powers are $A=p^g$ and $B=q^h$,
both strictly partial. The other hypotheses and choice of extra
midpoint are exactly those of the respective earlier proofs.

| Position of the powers | Weights $\rho,\sigma$ | Large range |
| --- | --- | --- |
| [Both on the diagonal](README.md) with $A\ge B$ | $2k/g,2\ell/h$ | $\rho\ge10^{12}$ |
| [A side agreeing with a diagonal](../side-diagonal/mixed-jets.md) | $2k/g-1,2\ell/h-1$ | $\min(\rho,\sigma)\ge10^{12}$ |

**Theorem.** In the large range of each row,
$$
              \boxed{\log_2(AB)<2000,\qquad\log\log x<780.}
$$
The bound on $\log\log x$ holds for **every** pair of ratios in
either row by [the complementary estimates](#6-the-smaller-ratios).
Unsubscripted logs are natural.

The involution that exchanges the two choices in each old list
lets us work with eight points. We retain both signs of the
midpoint as **additional evaluation points**. Their evaluation
rows are independent of the rows counted at each pair of
complementary levels. This removes the cost of the target
orders from the leading term of the Wronskian estimate.

## 1. The quotient and the two evaluations

Use $X,D$ from the indicated proof, $H=\log_2(AB)$ and
$P=\rho\log A$, $Q=\sigma\log B$. At a chosen place above each
of $p,q$, the orders of $X$ are $g,h$, those of $D$ are
$\rho g,\sigma h$ respectively. At the conjugate places they
are opposite, and there are no other finite orders. We have
$$
     \min(\rho,\sigma)\ge9\cdot10^{11},\qquad 0.99<Q/P<1.01 .    \tag{1}
$$
For the mixed case see [the height comparison](../side-diagonal/mixed-jets.md#1-two-coordinates-with-separate-supports).
For the common diagonal use the [biquadratic recurrence](../double-series/README.md#1-the-common-variable-and-height-recurrence)
directly with 1000 steps. It gives
$$
 |P-Q|\le(P+2\log16)/1000+1001(8\log(16A)+\log432)+2\log16
          <0.002P
$$
since $\rho\ge10^{12}$ and $A\ge7$. Thus no large lower bound
on $A$ is required. Also $B\le A$ gives $\sigma>0.99\rho$.

In the genus-five construction the variable $s$ specializes to
$D$. Take the quotient by the following involution, retaining
the functions $f$ and pole weights $b(f)$ listed in the table.
We use $U=a^2+b^2$ in the mixed row only.

| Construction | Involution | $f$ | $b(f)$ in order |
| --- | --- | --- | --- |
| [Diagonal curve](README.md#2-a-complete-linear-series-on-the-fixed-curve) | negate $W_1,W_2$ together | $1,W_1W_2,W_3,W_1W_2W_3$ | $0,2,1,3$ |
| [Mixed curve](../side-diagonal/mixed-jets.md#2-a-different-curve-with-eight-sheets) | negate $a,b,T$ together | $1,U,aT,bT$ | $0,2,2,2$ |

There are no fixed points in the first row since the first two
radicands have no common zero, including in the frames at infinity.
In the second row $ab=s$ rules out fixed points for finite
nonzero $s$, and one of the two framed coordinates $a,b$ is
nonzero over zero and infinity. Riemann–Hurwitz gives genus three
in both rows. The degree over $s$ is four. Write $E_0,E_\infty$
for the two reduced fibers over zero and infinity on the quotient.

Take $L=12$. A basis for $L(E_0+E_\infty)$ is
$$
                s^j f,\qquad -L\le j\le L-b(f).
$$
Independence follows by restriction of the old bases. The count
$d=8L-2=94$ is the Riemann–Roch dimension. The degree is 96,
so arbitrary initial lists of Taylor coefficients at distinct
points of combined length at most 91 are independent. Indeed the
remaining degree is at least five, strictly above $2g_C-2=4$.
Use $s$ or $1/s$ as parameter at the two fibers with the old
regular frames, multiplying by $s^L$ or $s^{-L}$ respectively.

Let $c$ be the evaluation row at the arithmetic point, and $c'$
that at the point obtained by negating just the midpoint $W_3$
or $T$. These are distinct since the midpoint is nonzero and the
two points are not identified by the quotient involution. We have
$D\ne0,\infty$. Both rows have entries integral away from $p,q$
and bounded by $2^{10000}$ at infinity, as in the old bases.

## 2. The eight lists

Keep the conic $E^2=1+M^2$ and the coefficient algebra of
[the arithmetic proposition](arithmetic.md#1-hypotheses-and-conclusion).
For each lift $\alpha^2=1+X^2$ we have two distinct conic points
$$
            P_+=(X,\alpha),\qquad P_-=(X,-\alpha).
$$
At each of the four labels $x_0=0_\delta,\infty_\delta$ take the
rows $J_{x_0 i j}$ at prime $i=p,q$ and Taylor index $j\ge0$.
Use the [diagonal table](README.md#3-the-sixteen-lists-and-local-matching)
or the [mixed table](../side-diagonal/mixed-jets.md#3-which-point-gives-each-list).
The two points formerly indexed by $\eta$ now give one point.
This yields the eight distinct quotient points over zero and
infinity. Changing the midpoint sign interchanges $\delta=\pm1$.

At a place over $i$, divide orders by $e_i$ with $e_p=g,e_q=h$,
and put $\omega_p=\rho,\omega_q=\sigma$. Set $t=D$ at a zero
of $X$ and $t=1/D$ at a pole. Thus $t$ has scaled order $\omega_i$.
For **both** pairs $(P_+,c)$ and $(P_-,c')$ there is an expansion
$$
             t^L c_\pm=\sum_{j\ge0}J_{x_0 i j}t^j,\qquad
                    \operatorname{ord} J_{x_0 i j}/e_i\ge-j-1,  \tag{2}
$$
using $c_+=c,c_-=c'$ and the label of reduction of $P_\pm$.
The earlier local calculations give (2) for $c$. Replacing
$\alpha$ by $-\alpha$ in the reduction label alone changes
the selected midpoint sign and gives (2) for $c'$ with the
**same** lists. Explicitly, let $S_{\rm mid}$ act by
$+1,+1,-1,-1$ on the columns attached to the four functions
in the order of either row in §1. Then
$c'=cS_{\rm mid}$ and $J_{x_{-\delta}ij}=J_{x_\delta ij}S_{\rm mid}$,
without changing the chosen value of $\alpha$ in the coefficient
algebra.
In the diagonal row this uses the bound $-j$ after substituting
$t=mt'$ there. In the mixed row the only possible loss is one
from the multiplier $X$ at infinity. Decreasing $L$ changes
only the nonnegative powers in the regular frames.

For $j\le41$ the vanishing condition for a row can be written
over $\mathbf Z[\sqrt2,\beta]$ where $\beta=AB\alpha$. Indeed
the pieces multiplying the formerly ambiguous square root
$\gamma$ vanish on these invariant columns. The common
multipliers and coefficient bounds of [the diagonal proof](README.md#4-equations-over-the-coefficient-algebra)
and [the mixed proof](../side-diagonal/mixed-jets.md#4-coefficients-of-the-fixed-lists)
therefore apply directly. In the four rational basis coordinates
$1,\sqrt2,\beta,\sqrt2\beta$ the integer entries after clearing
are bounded by $2^{10^6(H+1)}$. Clearing is only used to impose
the equations. The valuation estimates refer to the original rows.

## 3. Interpolation at both points

Let
$$
 \begin{gathered}
  S=1/\rho+1/\sigma,\qquad N=\lfloor 40.75/S\rfloor>10^{13},\\
  T_0=\lfloor0.501N\rfloor,\qquad r=\lfloor0.15N\rfloor,\qquad
  a_{ij}=\lceil N-j\omega_i\rceil .
 \end{gathered}
$$
As in [the conic lemma](interpolation.md#1-the-interpolation-problem)
take a vector $F$ of $d$ functions with poles bounded by
$T_0 Z_\infty$, where $Z_\infty$ is the reduced pole divisor of $M$.
For $a_{ij}>0$ impose order at least $a_{ij}$ on the scalar
$J_{x_0 i j}F$ at $x_0$, first multiplying by $M^{-T_0}$ at
infinity. Only $j\le40$ occur.

**Claim.** The first $r$ coefficients of $cF$ at $P_+$ and of
$c'F$ at $P_-$ together range over the entire space of dimension
$2r$.

To prove this use the [dual differential](interpolation.md#3-a-dual-differential-and-its-wronskian)
for a nontrivial relation among these coefficients, now with
a possible pole of order $r$ at each of the two targets. At least
one target principal part is nonzero. Write $W$ for the smallest
constant row space containing this differential, $w=\dim W\le94$.
Let $b_0$ count the targets at which a pole actually occurs.
Thus $W$ contains the corresponding $b_0$ independent evaluation
rows. At each target one can choose a basis of $W$ in which
only one coordinate has a pole there. The total cost of the
target poles before differentiation is at most $r b_0$.

For each $1\le k\le N$ pair the level $k$ at both points over
zero with the level $N+1-k$ at both points over infinity, as
in the [multiple-prime argument](../diagonal-jets-multiple/complementary.md).
At each label and prime the lengths are respectively
$\lceil(N-k+1)/\omega_i\rceil$ and $\lceil k/\omega_i\rceil$.
The combined length over all four labels and the two primes is
less than
$$
                 2((N+1)S+4)<90 .
$$
Adding both evaluations gives length at most 91, hence independence
by §1. Consequently the four row spaces at the paired levels
form a direct sum, also in direct sum with the $b_0$ evaluation
lines. Their intersections with $W$ have dimensions summing to
at most $w-b_0$. Over all levels the cost of the four sets of
principal parts in the regularized frames is at most $N(w-b_0)$.

The Wronskian of the $w$ coordinates has total order $-w(w+1)$
on the conic. Undoing the regularization contributes $2T_0 w$.
Differentiating costs at most $w(w-1)/2$ at each of the six
possible poles. Hence
$$
 2T_0 w\le N(w-b_0)+rb_0+3w(w-1)-w(w+1)
           \le Nw+2w^2 .
$$
This is impossible by the choice of $T_0$ and $w\le94$, proving
the claim.

## 4. A small nonzero jet

Parametrize the conic by
$$
       W=E+M,\qquad E=(W+W^{-1})/2,\quad M=(W-W^{-1})/2 .
$$
Its poles of $M$ are $0,\infty$ in $W$, its zeros $1,-1$.
Use the scalar basis $W^l$ for $-T_0\le l\le T_0$. At the
two poles the order equations amount to setting individual
Laurent coefficients to zero, after taking the specified row
combination. At the zeros multiply by $W^{T_0}$ before expanding
at $W=\pm1$, which costs at most $2^{2T_0}$ in any coefficient.

Write the system over the same degree-four rational algebra as
in [the earlier integer construction](arithmetic.md#2-an-integral-system-of-linear-equations).
There are $m_0=4d(2T_0+1)<400N$ integer unknowns. For each $i$ the sum of the
positive $a_{ij}$ equals
$\sum_{k=1}^N\lceil k/\omega_i\rceil\le N+N(N+1)/(2\omega_i)$
by counting levels. The sum over both primes is thus below
$22.5N$. There are at most $180N$ scalar equations from the two zeros
and at most $180N$ from the two poles. The logarithms to base
two of the coefficient bounds in these groups are respectively
$$
          2T_0+2\cdot10^6 H,\qquad 2\cdot10^6 H .
$$
Indeed, reducing $\beta^2$ after multiplication by a basis
element adds at most $2H+16$ to the cleared bound in §2.

Over $\mathbf C$ the system splits into four independent
summands, also when the algebra splits over $\mathbf Q(\sqrt2)$.
By §3, simultaneous vanishing of all the target coefficients in
all summands therefore has codimension $8r$ inside the kernel.
There is a solution with integer coordinates bounded by $Z$
which avoids that subspace, with
$$
                  \log_2 Z<151N+7\cdot10^8 H .                 \tag{3}
$$
In fact choose independent equations spanning the system, with
entry bounds $A_j\ge1$. Use the least integer $Z$ strictly above
$(\prod_j 4m_0 A_j)^{1/(8r)}$. Some fiber on the integer box
$[0,Z]^{m_0}$ contains more than $(Z+1)^{b-8r}$ points, with
$b$ the kernel dimension. Differences of its points span more
than $b-8r$ dimensions by projection to independent coordinates.
This is the [integer fiber argument](arithmetic.md#3-a-small-solution-with-a-nonzero-scalar-jet)
with the two groups of entry bounds kept separate. For (3) use
$$
  \log_2 Z\le1+
     \frac{180N(2T_0)+360N(2\cdot10^6 H+\log_2(4m_0))}{8r},
          \qquad 8r>1.199N .
$$

Take a nonzero target coefficient of order $k_0<r$ in one
summand. For the operator
$\partial_j f=[u^j]f(W(1+u))$ this means
$$
                 J=c_\pm(\partial_{k_0}F)(P_\pm)\ne0 .
$$
Indeed $W(P_\pm)\ne0,\infty$, so this only rescales an ordinary
Taylor coefficient. The selected summand is an embedding of the
number field generated by $\sqrt2$ and the chosen value of $\beta$.
We use $J$ in this field. The operator multiplies each $W^l$ by
the integer $\binom{l}{k_0}$, bounded by $2^{T_0+k_0}$ in
absolute value even for negative $l$. Both $W$ and $W^{-1}$
at either target are integral off $p,q$, and their real absolute
values are less than 33. Thus $J$ is integral off $p,q$ and at
each infinite place
$$
                      \log_2|J|<155N+8\cdot10^8 H.             \tag{4}
$$
This follows from (3) using at most $m_0$ terms, the basis
multiplier below $32\cdot2^H$ for the coefficient algebra,
$|c_{\pm,l}|\le2^{10000}$, and $33^{T_0}2^{T_0+k_0}$.

## 5. The product formula and one small prime

At a place over $i=p,q$, keep the scaled orders of §2.
At a zero of $X$, $W(P_\pm)$ differs from its label $1$ or
$-1$ to scaled order one, by the conic equation. On power
series at that label the operator $\partial_{k_0}$ loses at
most $k_0$ orders. At a pole of $X$ the coordinate $W$ has
scaled order $1$ or $-1$, and the operator preserves every
Laurent exponent. These statements apply to the original rows
of (2) since the order conditions hold identically before
specialization. After removing their common valuation loss
$j+1$, all row coefficients are integral at this place. The
series operations at $1,-1$ preserve integrality by the integral
binomial coefficients.

The term of index $j$ in (2) gains $j\omega_i$ before these
losses. The first unused index is $\lceil N/\omega_i\rceil\le41$
and $j\omega_i-j-1$ increases thereafter. Undoing the two
regularizations therefore gives the respective lower bounds
$$
 \begin{aligned}
  \operatorname{ord}_{X\ {\rm zero}}J/e_i
                   &\ge N-42-r-L\omega_i,\\
  \operatorname{ord}_{X\ {\rm pole}}J/e_i
                   &\ge N-42-T_0-L\omega_i .
 \end{aligned}
$$
This uses both arithmetic signs of the midpoint as in (2),
at every embedding of the selected field. Each place of the
quadratic field over $i$ has total weight $1/2$. By (4),
$$
 (2N-r-T_0-84)H-2L(\rho\log_2 A+\sigma\log_2 B)
                          \le310N+16\cdot10^8H .
$$
From (1) we have
$S(\rho\log_2 A+\sigma\log_2 B)\le 2.02H$ as in the
[original product estimate](arithmetic.md#5-the-product-formula).
Since $2L\cdot2.02/40.75<1.19$, the subtracted term is less
than $1.19(N+1)H$. Moving the last term of the right side to
the left thus gives $0.158NH<310N$, proving $H<2000$.

In particular $\log(AB)<1400$ and $\log l<700$ for
$l=\min(p,q)$. Put $T_1=\log x$. At the selected place above
$l$ take the corresponding three-factor estimate for
[the common diagonal](../double-series/height.md#3-two-finite-places)
or [the mixed case](../side-diagonal/mixed-jets.md#5-the-two-logarithmic-forms).
In either case the order multiplied by $\log l$ is $2k\log p$
or $2\ell\log q$ respectively, hence greater than $T_1/2$ by
(1) and the lower bounds on the weights. The other prime
logarithm is below 1400 and the same unit decompositions apply.
Using $l/\log l<\exp(700)$ and the bounds $2807,1402,1$ on
the three height factors gives
$$
       \frac{T_1}{\log(5T_1)}
                    <2\exp(752)\cdot2807\cdot1402 .
$$
The left side increases for $T_1\ge1$, and
$2\cdot2807\cdot1402(780+\log5)<\exp(28)$.
Thus $\log T_1<780$.

## 6. The smaller ratios

For the mixed case use [the degree-five estimate](../mixed-bounded-i/)
to obtain $\log\log x<243$. For the common diagonal keep the
[bounded-ratio parameters](README.md#5-from-the-product-to-the-corner-height)
$b,d<10^{17}$ and $\mathsf h(\mu)<10^{51}$. Use the functions
$z,w$ of the [diagonal boundary argument](../diagonal-boundary/height.md)
with $L_1=12bd$, $B_*=4+2\mathsf h(\mu)$ and $s_1=2a\le b$
in its notation. There $z=U^{-s_1}$ with $U^b=v$, so in fact
$|z|\le16$ at all infinite places. Its polynomial $P_0$ and
common pole therefore satisfy [the sharper plane height lemma](../mixed-bounded-i/height.md)
and give $\mathsf h(z)\le64L_1^4 B_*$. In the last height comparison
of the boundary argument this yields
$$
 \log x\le\frac{b+2bd}{s_1}\,64L_1^4B_*+
               d(4\mathsf h(\mu)+\log12)
         <40L_1^5(1+\mathsf h(\mu)).
$$
Here $s_1\ge2$, $(b+2bd)/s_1\le L_1/8$ and $d\le L_1/12$.
Thus $\log\log x<540$, as required.
