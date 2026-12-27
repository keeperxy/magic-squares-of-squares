# A simultaneous exclusion through slope three

**Proposed computer-assisted proof, 2026-12-27. AI-generated and
unrefereed.** There is no height cutoff. Use the three groups,
exceptional slots and oriented phases of [§1](README.md#1-the-missing-direction).

**Theorem.** It is impossible that $1<\alpha_i\le3$ for all three
groups. Equivalently, at least one of the three intermediate magnitudes
is strictly greater than two thirds of its row width.

The method uses the Laurent integrality idea of the
[variable-width proof](../variable-width/README.md#2-certifying-integrality-on-an-open-interval).
Here we force a zero at all three groups. A matrix of leading
coefficients makes the simultaneous vanishing of the resulting small
integers impossible, even where several leading terms tie.

## 1. Two local parameters

Use $0,1,2,3$ for the slots $a,b,a+b,a-b$. Label the three
partitions by $i=0,1,2$, according as the mate of slot 0 is
$1,2,3$. Thus the mate of slot $o$ is $o\mathbin{\mathrm{xor}}(i+1)$
using the two binary bits of the indices. In group $i$ let $o$ be the
exceptional slot and $r$ its mate. At the place over $p^u\parallel P_i$
chosen in §1 of the linked proof, $w_r,w_o$ have poles and the
other two $w_j$ have zeros. Write $k=k_i$, $n=n_i$, $\alpha=k/n$.
Set
$$
 t=1/w_r,\qquad q=w_o/w_r,\qquad X=t^2/(2q),\qquad Q=q/2 .
$$
The respective orders in units of $2u$ are $k,n,2k-n,n$.
In particular a monomial $X^xQ^y$ has order
$2un\,\omega_\alpha(x,y)$ where
$$
                    \omega_\alpha(x,y)=(2\alpha-1)x+y .
$$
This use of $X,Q$ is local to this proof.

Put $[z]=z-z^{-1}$. Express each remaining slot by
$[w_j]=A_j[w_r]+B_j[w_o]$. The coefficients are determined by
the linear forms $a,b,a+b,a-b$. Their nonzero determinants are
$\pm1,\pm2$, so both coefficients are odd-prime units. Set
$w_j=-t/(A_j K_j)$. Substituting and multiplying by $t/A_j$ gives
$$
 K_j=1+\beta_j(Q-X)-4XQ+\delta_j XQ/K_j,
 \qquad \beta_j=2B_j/A_j,\qquad \delta_j=4/A_j^2.            \tag{1}
$$
Both parameters are integers. There is a unique formal series with
constant term 1 satisfying (1), given recursively by total degree.
It and its inverse have integral coefficients. The series converges
at the chosen place and equals the indicated $K_j$. Indeed the actual
$K_j$ is a unit by the orders of $t,w_j$, so reduces to 1 by (1).
The difference of two unit solutions is itself times
$-\delta_j XQ/(K_j K'_j)$ of positive order, proving uniqueness.

For $v\in\mathbf Z^4$ of even coordinate sum write $w^v=\prod w_j^{v_j}$,
and put
$$
 x=\tfrac12\sum_j v_j-v_r-v_o,\qquad y=x+v_o .
$$
Since $t^2=4XQ$ the exact expansion is
$$
    w^v=2^{x+y} X^x Q^y\prod_{j\ne r,o}(-A_j)^{-v_j}K_j^{-v_j}. \tag{2}
$$
Only powers of two can occur as denominators. Each summand starts
at $(x,y)$ and subsequent terms increase one or both coordinates.
Therefore all terms that can have weight at most one anywhere on
$[1,3]$ are obtained by retaining
$\min(x,5x)+y\le1$ for their exponent pairs. This is a finite
calculation for each starting pair. The checker expands powers in (2)
using $K^m=L K^{m-1}+\delta XQ K^{m-2}$, where $L$ is the part of
(1) independent of $K$. For negative $m$ solve the same identity
at $m+1$ for $K^m$. Away from the term $K^{m+1}$ all right-hand
terms then use strictly smaller total degree.

## 2. Integers divisible by three prime powers

For each supplied coefficient row $c$ consider
$$
     J=\sum_v c_v\Im w^v,\qquad
     2\mathrm i J=\sum_v c_v(w^v-w^{-v}).                     \tag{3}
$$
The rational number $J$ is integral away from the center. At 2 it
is divisible by 8 because every $w_j$ is a rational circle square.
Indeed a rational circle point in lowest terms has odd denominator
and its even coordinate divisible by four, by the norm equation
modulo eight. At 3 each $w_j$ is the square of an element of the
norm-one group of order four and hence reduces to $\pm1$. Thus
$J$ is divisible by 3 as well.

Use two types of intervals for a group.

* On $(1,2)$ the checker kills every coefficient of (3) with
  $\min(x,3x)+y<0$, and also the coefficient at $(0,0)$.
  The remaining terms have strictly positive weight. Moreover
  $n\omega_\alpha(x,y)\ge2$. For $x>0$ the lower bound is
  $2x(k-n)$, and for $x<0$ it is $2|x|(2n-k)$. At $x=0$ it is
  at least $n\ge2$, since $k/n$ is strictly between 1 and 2.
* On $[2,3]$ it kills the coefficients with $\min(3x,5x)+y<1$.
  Thus $n\omega_\alpha\ge n\ge1$, with $n\ge2$ if $2<\alpha<3$.
  When the slope is fixed at 2 or 3 the same bound follows by
  killing all weights below one just at the specified value.

Consequently $J$ is an integer divisible by $24\prod_i P_i^2$,
and by one more $P_i^2$ for every group known to be in an open
interval. It suffices to check a single place at each prime because
$J$ is rational.

An exceptional edge requires $p\equiv1\pmod8$ for every prime in
that group. The three ordinary integer offsets are nonzero squares
modulo $p$, since $p\mid e$ and each translated value is a square.
Two are in ratio $\pm2$ on setting the edge to zero. As $-1$ is a
square at this split prime, so is 2. Accordingly the three bases
in increasing order are bounded below componentwise by
$$
\begin{array}{c|c}
\text{number of exceptional edges counted by group}&\text{floors}\\ \hline
0,1 & 5,13,17\\
2 & 5,17,41\\
3 & 17,41,73 .
\end{array}
$$
Indeed one can select distinct primes from the three disjoint groups.
If $h$ groups are known to be in open intervals and $f_1,f_2,f_3$
are the listed floors, the checker verifies
$$
     |J|\le\sum_v|c_v|<
          24(f_1f_2f_3)^2\left(\prod_{i=1}^h f_i\right)^2 .
$$
The divisibility just proved forces $J=0$ for every row.

## 3. Why the rows cannot all vanish

If any group has slope in $(1,2)$, one such group is designated
in the certificate. In this group consider the coefficients of the
right side of (3) at
$$
                   (1,-1),\quad(0,1),\quad(-1,3).             \tag{4}
$$
Their weights are $2\alpha-2,1,4-2\alpha$. Every other allowed
term has weight strictly greater than the minimum of these three.
Indeed for $x>0$ the smallest possible weight is $x(2\alpha-2)$
and for $x<0$ it is $|x|(4-2\alpha)$. At $x=0$ use $y\ge1$.

Make a matrix with one row per witness and these three columns.
It has full column rank modulo every rational prime $p>3$.
The checker clears powers of two separately
per column and strips 2 and 3 from the gcd of its maximal minors,
obtaining 1. Divide the equations (3) by a uniformizer to the
minimum order of the three monomials in (4) and reduce at a prime
of this group. The three scaled monomials give a vector with at
least one unit. All other terms disappear. Full column rank
contradicts this vector being in the kernel. This includes the
three-way tie at $\alpha=3/2$.

If all groups have slopes in $[2,3]$, designate group 0. For a slope
strictly between 2 and 3 the only possible exponent of weight one
is $(0,1)$, by the two endpoint bounds. For slope exactly 2 or 3
the checker imposes the additional cancellation of all other terms
of weight one at that endpoint. Now use the same argument with
the single column $(0,1)$. The extra factor from an open interval
in §2 is used only in the first of these three cases.

## 4. Coverage and reproduction

Swapping the corners negates the offset $a-b$, and negating $b$
swaps the two edges. Offset signs can be changed by multiplying the
corresponding $w_j$ by $-1$, preserving all valuations and the
circle-square condition. Thus the independent swaps act on the four
slots, each single swap interchanging the two mixed partitions. The
checker takes the least exception triple under these operations.
This gives 20 representatives of the $4^3$ triples. The slope
intervals are assigned after the permutation, so none are lost.

The first line of [witnesses.jsonl](witnesses.jsonl) is the common
list of exponent vectors $v$. Each further line is
`[exceptions, case, target, coefficient_rows]`. A list of three bits
uses 0 for $(1,2)$ and 1 for $[2,3]$, with at least one 0. The
remaining three cases use scalar labels 0, 2 and 3 for group 0
in $(2,3)$, at 2 and at 3 respectively, with groups 1 and 2 in
$[2,3]$. There are 200 records and 699 expressions. To verify all
of them from the repository root with the Python standard library run

~~~sh
nice -n 10 python3 -B research/three-near-full/verify.py
~~~

For discovery we used common shifts of the four exponents by integers
of absolute value at most seven, starting with vectors of even sum
and sum of absolute values at most four. The common shift is a power
of the squared missing phase. Solving the cancellation equations
over the rationals, saturating the integral kernel and using lattice
reduction supplied short rows. The [verifier](verify.py) needs only
the explicit integer rows. Its series recurrence and maximal-minor
checks do not require a lattice or number field library.
