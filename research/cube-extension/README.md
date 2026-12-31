# Prime classes inside each row of a vertex cube

**Proposed computer-assisted proof, 2026-12-31. AI-generated and unrefereed.**

Take a primitive magic square of nine distinct positive integer squares.
Suppose two distinct projective vertex directions admit orientations
with one vertex equal to the cube of the other, in the notation of the
[cube relation](../hadamard/cube-relations.md). Write $N$ for the smaller
vertex denominator. The center root is $e=N^2$.

**Theorem.** The following lower bounds hold at every height.
The prime counts are of distinct rational primes. Each nontrivial
central pair gcd accounts for two rows. In the corner cases the
two signs refer to the edges in the smaller vertex.

| Unchanged slot | Each of rows 0, 1 | Each of rows 2–5 | Total in $N$ | $\operatorname{rad}(N)$ | $e$ |
|---|---:|---:|---:|---:|---:|
| Corner, opposite signs | 4 | 4 | 24 | $>10^{61}$ | $>10^{122}$ |
| Corner, equal signs | 6 | 4 | 28 | $>10^{61}$ | $>10^{122}$ |
| Edge | 6 | 6 | 36 | $>10^{92}$ | $>10^{184}$ |

The primes in each row split into four classes by two signs defined
below. For **each** of the resulting 24 products $P$ of prime powers
$p^g\parallel N$,
$$
   P>\frac{N^{1/68}}7, \qquad
   \log P = \frac{\log N}{24}+O(\sqrt{\log N}).
$$
The constant is uniform. There is no cutoff on $N$, the exponents or
the number of its prime factors. The [third sign](third-sign.md#2-the-extra-root)
gives the six-prime counts via two more projections.
For sufficiently large $N$, [individual outer lines](outer-branches.md)
raise the count to 128 primes for an edge and to 96 for a corner
with square outer gcds. For a corner with equal signs the
[third sign](third-sign.md) gives at least 32 without a gcd hypothesis.
The cube relation remains open for unrestricted support. The
[norm calculation](outer-branches.md#6-a-limitation-of-the-fixed-order-argument)
explains why fixed center orders alone lose their power saving
when all those branches are balanced.

Two related arguments use expansions away from the center.
Write the smaller vertex as $(a+\mathrm i b)/N$ in lowest terms.

* For an [unchanged corner](corner-factors.md), all primes of
  $a^2-b^2$ are one modulo 24. Each of $a+b$ and $a-b$ is a
  positive product $g^2 E$ where $g$ is an outer progression
  root gcd. All four factors $g,E$ are pairwise coprime, exceed
  $N^{1/6}/100$ and have logarithm $(\log N)/3+O(\sqrt{\log N})$.
* For an [unchanged edge](edge-factors.md), write
  $a+\mathrm i b=(x+\mathrm i y)^2$. Either both $x,y$ or both
  $x+y,x-y$ contain odd cubes $h^3$ with $h>N^{1/24}/17$.
  All four do when the remaining corner signs are equal.
* [Signs at these finite branches](fibre-signs.md) further split
  the factors for sufficiently large $N$. Each corner factor $g,E$
  then needs at least four distinct primes. Each indicated edge
  cube base $h$ needs at least sixteen distinct odd primes, at
  least eight of them one modulo eight.

An [exhaustive enumeration algorithm](enumeration.md) through
center root $e\le Y$ costs at most $Y^{1/192}$ bit operations
for a corner and $Y^{1/768}$ for an edge, up to powers of $\log Y$.
It uses individual outer lines and local expansions at three.
These are complexity bounds with large constants. No search to
a particular height is claimed.

We use the local sign idea from the
[intermediate sign calculation](../hadamard-intermediate/root-signs.md)
on the cube branches, together with a square root supplied by
the outer progressions.

## 1. The local parameter and axial square roots

Use the [six-row notation and series](../hadamard/cube-balance.md#1-signs-and-local-series).
The unchanged slot $A$ has relation sign $s_A=1$. Slot $B$ has the
same kind and $C,D$ have the other kind. The offsets satisfy
$$
 \begin{array}{c|cc}
    A & & \\ \hline
    \text{corner} & D_C=D_A+D_B & D_D=D_A-D_B \\
    \text{edge}   & D_A=D_C+D_D & D_B=D_C-D_D .
 \end{array}
$$
Write $Z_j^2=W_j=R_j+\mathrm iD_j$ for the normalized phases. Put
$$
 t=s_Bs_Cs_D Z_A,\qquad V_j=s_jW_j^{s_j}\quad(j=B,C,D),\qquad
 T=t^2+t^{-2},\quad M_j=V_j+V_j^{-1}.
$$
Then $V_B V_C V_D=t^{-1}$, $R_A=T/2$ and $R_j=s_j M_j/2$.
At $p^g\parallel N$ orient the place above $p$ so that
$\operatorname{ord}_p t=2g$. Let $v$ be the corresponding row,
a permutation of $(-1,2,-2)$ in order $B,C,D$. Then
$$
 V_j=t^{v_j}\ell_j U_j(t), \qquad U_j\in 1+t\mathbf Z[1/2][[t]].
$$
These series converge at the chosen place. All six rows occur by the
[six-row theorem](../hadamard/cube-relations.md#2-all-six-rows-are-necessary).
We number them in the order of the checker's permutations. To treat
rows $1,3,5$, exchange $C,D$ and reverse the offset and relation sign
of $B$. This sends $V_B,t$ to $-V_B,-t$ and preserves $R_B$.
The remaining rows have the following leading constants.

| Row | $v$ | $\ell$ for a corner $A$ | $\ell$ for an edge $A$ |
|---|---|---|---|
| 0 | $(-1,2,-2)$ | $(-1,1,-1)$ | $(-1,2,-1/2)$ |
| 2 | $(2,-1,-2)$ | $(-1,1/2,-2)$ | $(-1,1,-1)$ |
| 4 | $(-2,-1,2)$ | $(1,2,1/2)$ | $(1,1,1)$ |

Two forms from the [product identity for outer progressions](../free-support/full-labels.md#2-a-product-identity)
supply the extra signs. For a corner $A$, both outer root gcds with
midpoints at $\pm D_A$ are one. For an edge $A$ all four outer gcds
are one. These facts follow from the [cube gcd argument](../hadamard/cube-relations.md#3-the-outer-gcds).
Consequently the relevant form $F$ in each case below is a nonzero
rational square for either choice of $\delta=\pm1$. In the edge case
apply the product identity to the corner $C$, whose two edge slots
are $A,B$. Choose $f\in\mathbf Q$ with $f^2=F$. We have $|f|\le\sqrt2$.
Its denominator is supported on $N$ since this holds for the $R_j$
and $R_j\equiv1\bmod8$ at two.

* **Corner $A$, target row 2 or 4.** Use
  $F=R_A+\delta(R_C-R_D)/2$. Thus
  $4F=2T+\sigma M_C+\kappa M_D$ with $\sigma=\delta s_C$ and
  $\kappa=-\delta s_D$. Choose $\kappa=-1$ on target 2 and
  $\kappa=1$ on target 4. In both cases $t^2F$ has constant
  $\lambda=1$. Both values of $\sigma$ are checked.
* **Edge $A$, target row 0.** Use
  $F=R_C+\delta(R_A-R_B)/2$ with $\delta=s_C$. Thus
  $4F=s_C(2M_C+T+\sigma M_B)$ with $\sigma=-s_B$.
  Here $t^2F$ has constant $\lambda=s_C/2$.
  All four choices of $\sigma,s_C$ are checked.

The choice of $F$ uses the target row. Keep that same expression when
expanding it at any of the other rows.

## 2. Labels at a single target

Write $B,C,D$ also for the corresponding unit vectors in $\mathbf Z^3$,
and write $X$ for a fourth coordinate. A character is denoted by
$q=(a,r)=a+rX$. Take the following initial pair $q_1,q_2$.

| $A$ | Target | $q_1$ | $q_2$ |
|---|---|---|---|
| Corner | 0 | $C$ | $D$ |
| Corner | 2 or 4 | $B$ | $X$ |
| Edge | 0 | $C+D$ | $C+X$ |
| Edge | 2 or 4 | $B$ | $D$ |

Use the four indices $0,q_1,q_2,q_1+q_2$, with **ordinary integer
addition** in the last one. Write $F=\lambda t^{u_v}(1+O(t))$ at
the target. For the initial pairs $u_v=-2$ whenever a form occurs.
For any such $q$ put
$$
    \epsilon_q=\ell^a\lambda^r,\qquad n_q=(v\cdot a+r u_v)/2 .
$$
Omit $F,f,\lambda$ whenever $r=0$. Directly from the table,
$\epsilon_q=\pm1$, $n_q\in\mathbf Z$, $-2\le n_q\le1$. Choose
a Gaussian unit $\rho_q$ with $\rho_q^2=\epsilon_q\prod_j s_j^{a_j}$
and set
$$
 H_q=\rho_q f^r\prod_j Z_j^{s_j a_j}.
$$
Take $H_0=1$ and $H_{q_1+q_2}=H_{q_1}H_{q_2}$. Then
$$
 H_q^2=\epsilon_q V^a F^r, \qquad
 \overline{H_q}=\epsilon_q V^{-a} H_q .
$$
In particular, at every prime of the target row,
$$
 H_q=\eta_q t^{n_q} S_q(t),\qquad
 S_q=\sqrt{\prod_j U_j^{a_j}\,(t^{-u_v}F/\lambda)^r},\qquad
 \eta_q\in\{1,-1\}.                                             \tag{1}
$$
The formal root starts with one. Its coefficients belong to
$\mathbf Z[1/2]$ by successive division by two. The convergent square
root is unique with this residue, so the sign is determined by
$t^{-n_q}H_q\bmod p$. The pair $(\eta_{q_1},\eta_{q_2})$ labels the
prime, and the product gives $\eta_{q_1+q_2}$. Changing global root
choices just permutes the classes. No independence is assumed.

## 3. Excluding a missing label

We use the four indices above, or just $0,q$ to test one sign.
For each index take a Laurent sum with integer coefficients
$$
  A_q=\sum_b c_{qb}(V^b-\epsilon_q V^{-b-a}),\qquad
  J=\frac{1}{2\mathrm i}\sum_q H_q A_q .
$$
This is a sum of imaginary parts of $H_q V^b$. Thus $J$ is rational
with denominator supported on $N$ and $|J|\le H$, where
$H=\sum_{q,b}|c_{qb}|$ without an axial root and twice this with one.
In particular the factor $2\mathrm i$ introduces no denominator at two.

For fixed integers $d,h>0$ require the following.

1. At each other row $w$, let $u_w$ be a lower bound for the formal
   order of $F$ there. Require
   $\operatorname{ord}_t A_q\ge h-\lfloor(w\cdot a+r u_w)/2\rfloor$.
   This gives $\operatorname{ord}_p(H_q A_q)\ge2gh$ because
   $\operatorname{ord}_p f\ge g u_w$.
2. At the target, the series $t^{n_q} S_q A_q$ start no earlier
   than $-d$ and agree at every power below $h$. Therefore the
   sum in $2\mathrm i J$ has order at least $h$ for any label
   except the all-positive one. Indeed the signs on our indices
   sum to zero for each of those other labels.
3. Use two such witnesses. For each of the other labels, the two
   coefficients of $t^h$ in its signed sums must have no common odd
   factor after clearing powers of two.

Relabel by the choice of $H_{q_1},H_{q_2}$ to make any desired class
the all-positive one. If the class is missing, choose any prime of the
target, which is nonempty. At least one witness then has a unit leading
coefficient by condition 3, so $J\ne0$. By 1 and 2 we get
$J/N^{2h}\in\mathbf Z$, impossible when $H<N^{2h}$.
For a single sign the same proof gives both values.

Once all four classes occur, write $P$ for the all-positive product,
and use a prime in any of the other classes to certify $J\ne0$.
At primes of $P$ the order in $t$ is at least $-d$. Hence
$$
     J P^{2(d+h)}/N^{2h}\in\mathbf Z, \qquad
     P^{2(d+h)}\ge N^{2h}/H.                                    \tag{2}
$$
Our initial four-class witnesses have $d\le67h$ and $H<7^{2(d+h)}$,
giving the claimed lower bound for each class.

## 4. From the first sign splits to the prime counts

The central pair gcd at $A$ is one. At $p^g\parallel N$ the deficient
slot is the one with $v_j=-1$, and $p^g$ divides its central pair gcd
exactly. Define four prime lists in increasing order.
$$
\begin{aligned}
 \mathcal E&=\{p:p\equiv1\pmod8\},\\
 \mathcal T&=\{p\in\mathcal E:(2/p)_4=1\},\\
 \mathcal H&=\{p\in\mathcal E:(1-\mathrm i\mid p)=1\},\\
 \mathcal K&=\mathcal H\cup\{p:p\equiv5\pmod8\}.
\end{aligned}
$$
Here $(1-\mathrm i\mid p)$ is the quadratic character in the residue
field. It is $(-1)^{(p-1)/8}(2/p)_4$ by $(1-\mathrm i)^2=-2\mathrm i$.
Write $L_k$ for the product of the first $k$ primes of a list
$\mathcal L$.

| $A$ | Rows 0, 1 | Rows 2 through 5 |
|---|---|---|
| Corner | $\mathcal K$ | $\mathcal T$ |
| Edge | $\mathcal E$ | $\mathcal H$ |

To verify this table, use [the local character rules, table (5)](../hadamard/edge-denominator.md#1-local-character-rules).
The proof of that table uses one deficient slot and works also when
its gcd order is even. For a corner $A$, an edge deficiency forces
$p\equiv1\bmod8$. The full corner character is one from $A$, so the
outer gcds at $A$ force $(2/p)_4=1$. For deficiency at $B$ and
$p\equiv1\bmod8$ they instead force $(1-\mathrm i\mid p)=1$.
The remaining possible primes are five modulo eight. For an edge
$A$ all primes are one modulo eight by the cube gcd argument.
With a corner deficient, the full edge $A$ forces the common full
character to be one, and all four outer gcds are one. Hence
$(1-\mathrm i\mid p)=1$.

If rows 2 through 5 together have at least $k$ primes from a list
$\mathcal L$, the [row balance bound](../hadamard/cube-balance.md#3-fixed-certificates)
for rows 0 and 1 gives
$$
   N>L_k N^{2/7}/c^2,\qquad N>(L_k/c^2)^{7/5},                 \tag{3}
$$
with $c=7$ for a corner or $31/10$ for an edge. We also use
the following elementary count. If both individual signs and their
product each take both values in a row, there are at least three
distinct pairs. Any two pairs agree on at least one of these three
characters.

Start with [the cube height bound](../hadamard/cube-height.md). The
following tables give the lower bound $N_0$ used to check $H<N_0^{2h}$
at each stage. A target also covers its partner by the symmetry in §1.
An entry with three single signs uses separate two-index witnesses.
Each four-class entry uses a simultaneous four-index witness.

**Corner $A$.**

| $N_0$ | Target and test | Consequence |
|---:|---|---|
| $10^{28}$ | 0 four classes, 2 and 4 single $B$ | $N\ge K_8 T_8>10^{30}$ |
| $10^{30}$ | 2 single $X$ and $B+X$ | $N\ge K_8 T_{10}>45\cdot10^{34}$ |
| $45\cdot10^{34}$ | 4 four classes | $N\ge K_8 T_{14}>10^{47}$ |
| $10^{47}$ | 2 four classes | $\operatorname{rad}(N)\ge K_8 T_{16}>10^{53}$ |

In the last step (3) with $\mathcal T$ gives $N>10^{55}$.

**Edge $A$.**

| $N_0$ | Target and test | Consequence |
|---:|---|---|
| $10^{30}$ | 2 single $B,D,B+D$, 4 single $B$ | (3) with $H_{10}$ gives $N>10^{31}$ |
| $10^{31}$ | 2 four classes | (3) with $H_{12}$ gives $N>10^{39}$ |
| $10^{39}$ | 4 four classes | (3) with $H_{16}$ gives $N>10^{55}$ |
| $10^{55}$ | 0 four classes | $\operatorname{rad}(N)>10^{57}$ |

For the last bound take the first sixteen primes of $\mathcal H$
and then the first eight of $\mathcal E$ outside those sixteen.
This minimizes the product of 24 distinct primes in $\mathcal E$
with at least sixteen from $\mathcal H$. Any missing prime from
the first sixteen can replace a larger one in $\mathcal H$.
The checker performs these numerical comparisons in exact arithmetic.

### Two further projections

Let $\eta_1,\eta_2$ denote the two signs of §2. Use also the root
$H_3$ and sign $\eta_3$ of [the third-sign table](third-sign.md#2-the-extra-root)
for an edge at every target and for a corner with $s_C=s_D$ at target 0.
Only the elementary root formulas there are needed. In each such row,
prove that **both** pairs
$$
       (\eta_1,\eta_3),\qquad (\eta_1,\eta_2\eta_3)
$$
take all four values. Together with §2 this gives at least six primes.
Indeed, for either fixed value of $\eta_1$, both remaining signs and
their product must each take both values, so there are at least three
distinct triples over that value.

For the two projections use $H_3$ and $H_{q_2}H_3$ respectively
in place of $H_{q_2}$ in §§2–3. Use the corresponding exponent $a$
and the product of all the axial forms in that root as $F$. In the
table below $b=0,1$ selects the projection, $\alpha=-1,+1$ at
targets 2, 4 respectively, and $F_j(\delta)$ has the meaning of
the third-sign table.

| $A$ | Target and condition | New second index | $F$ | $u_v$ |
|---|---|---|---|---:|
| Corner | 0, $s_C=s_D$ | $bD+X$ | $F_A(s_C)$ | $-2$ |
| Edge | 0 | $-D+bC+X$ | $F_D(-s_D)F_C(s_C)^b$ | $-2-2b$ |
| Edge | 2, 4, $s_B=-\alpha$ | $bD+X$ | $F_D(\alpha s_D)$ | $-2$ |
| Edge | 2, 4, $s_B=\alpha$ | $C+bD+X$ | $F_C(-s_C)$ | $-1$ |

The leading coefficients $\lambda$ are respectively $1$,
$(-s_D/2)(s_C/2)^b$, $\alpha s_D$ and $s_C$. Hence the new
$\epsilon_q$ and $n_q$ obey the same rules and ranges as before.
There are at most two axial roots, so $|H_q|\le2$ still holds.
For these projections (2) gives $P>N^{1/68}/10$, using
$H<10^{2(d+h)}$.

* For a corner with equal signs the two projections work at
  $N_0=10^{55}$. This gives $\operatorname{rad}(N)\ge K_{12}T_{16}>10^{61}$.
* For a corner with opposite signs the [local test at the center](../hadamard/cube-height.md#1-local-tests-on-the-slope)
  rules out primes five modulo eight. Thus rows 0, 1 contribute
  eight primes from $\mathcal H$ disjoint from sixteen from $\mathcal T$.
  Their product is at least $T_{16}$ times the product of the first
  eight primes of $\mathcal H$ outside those sixteen, which exceeds
  $10^{61}$. Indeed, if a prime from the first sixteen is missing
  from the $\mathcal T$ selection, replace a larger one. If the
  missing prime is already in the $\mathcal H$ selection, move it
  over and fill the vacancy with one of the eight specified primes
  still unused. All eight are below the seventeenth prime of
  $\mathcal T$.
* For an edge, apply the two projections to targets 2 and 4 at
  $N_0=10^{57}$. This gives 24 primes from $\mathcal H$, hence
  $N>10^{89}$ by (3). At this threshold the projections also work
  at target 0. The product of the first 24 primes of $\mathcal H$
  and the first twelve of $\mathcal E$ outside those 24 exceeds
  $10^{92}$, giving the last bound by the same exchange argument
  as for the initial edge count.

## 5. Checking the finite witnesses

Run from the repository root with Python 3.11 or later.

~~~sh
python3 -B research/cube-extension/verify.py
~~~

The [checker](verify.py) uses the standard library and the existing
[series recurrence](../hadamard/cube_balance.py). It requires exactly
47 cases, including all auxiliary signs. Every case in the
[witness file](witnesses.json) specifies two sums. The listed
characters follow the constant character, which is implicit.
The axial forms are encoded by their coefficient vectors on
$T,M_B,M_C,M_D$, with a common denominator four. The sign multiplies
the product of the listed forms to give $F$. The largest verified
height has 861 bits.

High terms use the same [six monomials per layer](../hadamard/cube-balance.md#2-turning-orders-into-height-bounds)
as the row balance proof, now in the signed brackets. Take
$$
   M_{kjl}=t^{-k}(t^2 V_j)^l, \qquad j=B,C,D, \quad l=1,2,
   \qquad k\ge11.
$$
At order $-k$ each such monomial contributes $\ell_j^l$ on the
two rows with $v_j=-2$ and zero on the others. Its paired term
$V^{-a}M_{kjl}^{-1}$ has order at least $k-8-5>-k$.
For each $j$ the two leading values of $\ell_j$ are distinct
and nonzero. Thus two prescribed coefficients at order $-k$
determine both multipliers.

Recover layers $d+2$ down to 11. For the constant character prescribe
zero off the target. The one remaining free multiplier for $l=1$
at each layer is stored in increasing order of $k$ from 11 to $d$
and is zero for $k>d$. For each other character prescribe zero off
the target, and on the target prescribe the constant character's
series divided by $t^{n_q}S_q$. The file stores each distinct low
exponent basis once.
A low bracket has order at least $-10$ on every row. Recover its
multipliers by ordinary linear elimination using the remaining
equations of §3, starting at order $-10$. For the constant character
use only the five other rows. The checker requires a pivot in every
column. This only decodes the sums.
The checker directly verifies all the orders of §3, the coefficient
gcds and both height bounds on the recovered integer sums.

The substitution $t=16z$ and common factor $2^{12}16^{d+2}$ clear
dyadic denominators without changing any odd-prime gcd test.
The checker tests integrality of the scaled coefficients. On the
other rows it expands $t^2$ times each individual form through
degree nine to bound $u_w$ from below. For instance, for a corner with target 2 and
$\sigma=1$, the six bounds are $-2,4,-2,-1,1,-2$.
It retains bracket powers from $-d-2$ through $h+5$, sufficient
since $w\cdot a\ge-5$, $u_w\ge-4$ and $n_q\ge-2$.

To find the witnesses, one can impose the linear vanishing and
matching equations in §3 over the rationals, remove dependencies
among the Laurent columns, then reduce a basis of the integer kernel.
The high layers permit eliminating the principal parts first.
Only the resulting integer sums enter the proof.

## 6. Asymptotic balance of the signed products

Fix a target and one of its four initial classes, relabeled all
positive. Here $u_w\ge-2$ at every row.
We give a version of the [row interpolation argument](../hadamard/cube-balance.md#4-effective-asymptotic-balance)
with 24 columns per layer. Let $L$ be a sufficiently large multiple
of 24 and take
$$
 d=23L/24+16,\qquad h=L-d .
$$
For each of the four characters use just layers 11 through $d$.
This gives $K=24(d-10)=23L+144$ integer variables. Impose the
following homogeneous equations.

* At the five other rows require each bracket sum $A_q$ to vanish
  from $-d$ through $h+3$. This suffices by §3 and takes
  $20(L+4)$ equations.
* At the target require each of the three nonexceptional signed
  sums to vanish from $-d-2$ through $h-1$, taking $3(L+2)$
  equations. All four sums start no earlier than $-d-2$.

There are $23L+86=K-58$ equations. The matrix can be cleared with
one power of two of size $2^{O(L)}$, with resulting integer entries
of size $2^{O(L)}$. Indeed each monomial, after removing its power
of $t$, involves bounded powers of the three units and their inverses,
since $V_BV_CV_D=t^{-1}$. These have convergent series near zero
whose denominators through degree $m$ divide $4^m$ by the row
recurrence. The same exponential bounds on coefficients and dyadic
denominators hold for the finitely many roots $S_q$. For the former
use convergence near zero. For the latter, if the radicand's degree
$j$ coefficient has denominator dividing $2^{Cj}$, the square root
recursion gives a denominator dividing $2^{(C+2)j-1}$ for $j>0$
by induction. Only degrees $O(L)$ are needed.

There is a nonzero integer combination with $H\le2^{O(L^2)}$.
Indeed take inputs in $[0,T_0)$ with $T_0=2^{bL^2}$ for a sufficiently
large fixed integer $b$. The number of outputs is at most
$(T_0 K 2^{O(L)})^{K-58}<T_0^K$. Subtract two inputs with equal
outputs.

The all-positive target sum has a pole. Take the highest nonzero
layer among the four characters. By the two-row leading matrices
of §5 some bracket sum has a pole of that order. This must be at
the target and the factor $t^{n_q}S_q$ leaves a pole. Inverting
the four-by-four sign matrix shows that at least one signed sum
has a pole, so it must be the all-positive one.

Its leading coefficient has nonzero odd numerator of size at most
$2^{O(L^2)}$ by the same coefficient estimates. If $J=0$, this
numerator is divisible by $P^2$. Indeed after removing the leading
power of $t$ at each prime of that class, all subsequent terms are
divisible by $p^{2g}$. Write $n=\log_2 N$. By (2) for the fixed
witnesses, $P^2>N^{1/34}/49$. Choose $L$ a multiple of 24
asymptotic to $c_0\sqrt n$ for a sufficiently small fixed $c_0>0$.
Then $P^2$ exceeds the numerator bound for large $n$. All constants
are uniform over finitely many profiles and sign choices.

We can therefore apply the argument of (2) with $d+2$ in place of $d$,
obtaining
$$
  \log_2 P\ge\frac{h}{L+2}n-O(L)
             =\frac{n}{24}-O(\sqrt n).
$$
The other 23 lower bounds and the product identity give the matching
upper bound.
