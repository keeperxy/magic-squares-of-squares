# A small bound for the mixed paired patterns

**Proposed proof, 2026-12-27.** The argument includes a finite integer
calculation in [mixed.py](mixed.py). It is unrefereed.

Use the notation of the [one-wide-row reduction](README.md).
In the two **mixed** surviving patterns, each pair of opposite narrow
signs groups a corner with an edge. The wide exception is in just one
of the pairs. Write $n=k-m$, $C=P^n$, $H=2k/n$.

**Theorem.** If $H\ge100$, then $C<625$ in either mixed case, also
for disjoint groups of split primes.

Together with Christopher D. Long's [interval exclusion][interval]
$H\ge101$, this leaves only

| Gap $n$ | Wide base $P$ |
| ---: | --- |
| 1 | $P<625$ |
| 2 | $5,13,17$ |
| 3 | $5$ |

In particular a mixed **edge** exception has $n\le2$ and if $n=2$
then $P=17$. This uses the edge residue restriction in the main note.

Long's [Wronskian argument][long] gave $C<2^{300}$ for all paired
placements. Here the mixed quadratic radical admits a change of
variable that turns its two approximation conditions into parity
conditions on an ordinary power series. We get **four explicitly
independent rows** at every required point. This avoids a multiplicity
estimate and any recurrence in the size of the width.

## 1. The square root

We give details of the input from Long's [determinant and common
sign][pairs] and [expansion][interval] to keep the large-ratio proof
independent of the finite interval calculation.

Use square symmetries to place the two ordinary paired slots at
$a,a+b$ and the exceptional pair at $b,a-b$. Here $a,b$ are the
**normalized** corner offsets. Let $\Xi=\sigma X^{2k}$ and
$s_0=\rho X^{-n}$, choosing signs so that the two products of signed
phases are $\Xi$ and $\Xi s_0$, respectively. Both products have the
indicated form since the narrow signs cancel. Put $x=\Re\Xi$,
$y=\Re(\Xi s_0)$, $u=1-x^2$ and $v=1-y^2$. Both $u,v$ are nonzero
rational squares by the nonzero valuations of the phases.

Two sines $c,d$ with cosine $x$ of their angle sum satisfy
$c^2+2xcd+d^2=1-x^2$. Applying this to each pair gives two forms
taking value one at $(a,b)$ with matrices

$$
 \frac1u\begin{pmatrix}2(1+x)&1+x\\1+x&1\end{pmatrix},
 \qquad
 \frac1v\begin{pmatrix}1&y-1\\y-1&2(1-y)\end{pmatrix}.
$$

Subtract them, multiply by $uv$ and write $L=v-2u(1-y)$,
$M=v(1+x)+u(1-y)$ for the lower diagonal and off-diagonal entries.
The negative determinant is $uv((x-y+1)^2+4(1+x)(1-y))$.
The quadratic formula therefore gives

$$
 W=\pm\frac{2(L b/a+M)}{\Im\Xi\,\Im(\Xi s_0)},\qquad
 W^2=4((x-y+1)^2+4(1+x)(1-y)),\qquad |W|\le10.
$$

At each $p^l\parallel P$ take the pole of $X$ and write $O_p(j)$ for
valuation at least $2nlj$. The orders of $\Xi,s_0$ in these units are
$-H,1$. In particular $y/x$ reduces to zero. Modulo the pole prime,
$L/(x^2y)$, $M/(x^2y)$ and $\Im\Xi\,\Im(\Xi s_0)/(xy)$ reduce to
$-2,1,-1$. Thus for the plus sign $W/\Xi$ reduces to $2b/a-1$.
This is the same sign at every pole, since $b/a$ reduces to zero
for exception $b$ and one for exception $a-b$. Choose the sign of
$W$ to have $W/\Xi$ reduce to one.

Let $F(s)^2=f(s)=1-6s+s^2$, $F(0)=1$, $G(s)=6(1-s)/F(s)$.
Expanding $W^2$ gives

$$
 W^2=\Xi^2 f(s_0)+12\Xi(1-s_0)+24-6(s_0+s_0^{-1})
      +12\Xi^{-1}(1-s_0^{-1})+\Xi^{-2}f(s_0^{-1}).
$$

The formal series are integral at odd primes and converge at the
chosen poles. Comparing the squares and dividing by the sum yields

$$
 W=\Xi F(s_0)+G(s_0)+O_p(H-1).
$$

Also $W$ is integral away from $P$ by its displayed square.

## 2. Turning two approximations into one

The rest of the proof uses the following integers. They are auxiliary
indices independent of the slot labels in Section 1.

$$
 r=\lfloor H/2\rfloor+1,\quad K=\lfloor(r-3)/2\rfloor,\quad
 a=K-1,\quad b=a+r+2,\quad L=a+2r.
$$

Then $r\ge51$, $r=2K+3$ or $2K+4$, $b\le H-K$, and
$L+1\ge H+K$. Put $x_s=s+s^{-1}$ and define $z=s+O(s^2)$ by

$$
 z+z^{-1}=x_s-4,\qquad t=-z,\qquad U(y)=y/(1-y)^2 .
$$

Thus $U(t)=-U(s)$. Either the quadratic equation or inversion of $U$
gives an integer series for $z$. The identities

$$
 F(s)=(1-s)\frac{1-z}{1+z},\qquad
 G(s)=6\frac{1+z}{1-z}
$$

follow by squaring and comparing constants.

Take polynomials $D,E$ supported on $a,\ldots,b$, vanishing at $1$,
such that

$$
 D(t)-E(s)=O(s^L). \tag{1}
$$

Write $S=D(t^{-1})+D(t)$ and form

$$
 A=\frac{D(t^{-1})-D(t)}{z^{-1}-z},\quad
 R=\frac{6S}{x_s-6},\qquad
 B(s)=\frac{s}{1-s}(S-2E(s)).
$$

Then $A,S$ are symmetric Laurent polynomials of degrees at most
$b-1,b$ because $t+t^{-1}=4-x_s$. If $D,E$ have integer coefficients,
so do $A,S$ by the Chebyshev recurrences. The numerator in $B$ vanishes
at $s=1$, where $t=1$. Thus $B$ is an integral Laurent polynomial too,
with exponents between $1-b$ and $b$. Direct substitution gives

$$
 AF-B=\frac{2s}{1-s}(E(s)-D(t))=O(s^{L+1}),\qquad
 AG-R=\frac{-12D(t)}{x_s-6}=O(s^{a+1}).
$$

For each integral row let

$$
 J=(x_{s_0}-6)\big(A(s_0) W-\Xi B(s_0)-\Xi^{-1} B(1/s_0)-R(s_0)\big).
$$

It is rational by conjugation and integral outside $P$.
At every chosen pole, before multiplication by $x_{s_0}-6$, the
four errors have orders at least

$$
 L+1-H,\quad a+1,\quad H-b,\quad H-1-(b-1).
$$

All are at least $K$. Multiplication loses one order. Hence

$$
 J\in C^{2K-2}\mathbb Z. \tag{2}
$$

## 3. Four independent rows

Let $v(U)$ be the inverse series to $U(y)$ at zero. Then
$t=v(-U(s))$. Splitting into the sum and difference of $D,E$
reduces (1) to the two subspaces $E=\epsilon D$,
$\epsilon\in\{1,-1\}$. In each space $D(v(U))$ must have zero
coefficient for every index $j$ in $[a,L)$ with $(-1)^j\ne\epsilon$.
There are $r$ such indices, forming a set $I$ in arithmetic progression
of step two.

Write $D(y)=\sum_{i=a}^b d_i y^i$. For $j\ge a$ Lagrange inversion
using $v=U(1-v)^2$ gives

$$
 [U^j]D(v(U))=\frac{(-1)^j(2j)!}{j(j-a)!(j+b)!} \,T(j),
$$

where

$$
 T(X)=\sum_{i=a}^b (-1)^i i d_i
       \prod_{l=a}^{i-1}(X-l)\prod_{l=i+1}^b(X+l).
$$

Indeed $[U^j]v(U)^i=(-1)^{j-i}(i/j)\binom{2j}{j-i}$
when $j\ge i$, and is zero otherwise. The map $D\mapsto T$ is
invertible onto polynomials of degree at most $b-a$, since evaluation at
$a,\ldots,b$ gives a triangular matrix with nonzero diagonal.
At zero $T(0)=(-1)^a b! D(1)/(a-1)!$.

It follows that each space has dimension two with the basis

$$
 T(X)=X^w\prod_{l\in I}(X-l),\qquad w=1,2. \tag{3}
$$

Here is a useful exact nonvanishing property of the four rows.
Fix $s=s_0$ and choose either $t$ with $t+t^{-1}=4-x_s$.
The four numbers $s,s^{-1},t,t^{-1}$ are distinct since $s$ is a
nonreal unit and $t+t^{-1}>2$. If the row
$(A,B(s),B(1/s),R)$ is zero, then $D(t)=D(t^{-1})=E(s)=E(s^{-1})=0$.
Put $\eta=1/U(s_0)$ and set

$$
 \widetilde D(y)=\frac{-yD(y)}{(1-y)^2+\eta y},\qquad
 \widetilde E(y)=\frac{yE(y)}{(1-y)^2-\eta y}.
$$

The denominators divide by the four vanishings. The new polynomials
have support in $[a+1,b-1]$ and both vanish at one. As functions of
the formal variable $s$ their difference at $t,s$ is the old
difference multiplied by $U(s)/(1-\eta U(s))$. Thus they satisfy (1)
with order $L+1$. The preceding dimension argument now gives zero
in each parity. Indeed there are still $r$ required indices and a zero
at $X=0$, whereas the new degree bound for $T$ is only $r$.
This proves injectivity even over the complex numbers.

Consequently the four rows give an invertible matrix at $s_0$.
They cannot all give $J=0$ since the vector with entries
$W,-\Xi,-\Xi^{-1},-1$ is nonzero.

## 4. Bounding the four integers

Let $\lambda=35/6$. On the unit circle at $s=s_0$ both $t,t^{-1}$
are positive and less than $3+\sqrt8<\lambda$. For any row from (3)
with $E=\epsilon D$ put

$$
 M(D)=\sum_{i=a}^b |d_i|\lambda^i .
$$

We have $|A|\le bM(D)$ by the difference of powers formula, and
$|R|\le3M(D)$ since $|x_s-6|\ge4$. Also
$|t-1|^2=t|s-1|^2$ and the same identity holds for $1/t$.
Using $D(1)=E(1)=0$ in the numerator of $B$ gives
$|B(s)|\le 8bM(D)$, again by differences of powers.
As $|W|\le10$, $|x_s-6|\le8$, we obtain

$$
 |J|\le 256 b M(D). \tag{4}
$$

We will show that each basis polynomial has a nonzero scalar multiple
with integral coefficients and

$$
 256 b M(D)<625^{\,2K-2}. \tag{5}
$$

This proves the theorem by (2), (4) and independence.

### The short range

For $51\le r\le234$, [mixed.py](mixed.py) evaluates the moments
$[U^j]D(v(U))$ above for $a\le j\le b$, clears denominators and
divides by the gcd. Substitution of $U=y/(1-y)^2$ gives the coefficients
up to degree $b$ by integer additions with binomial multipliers.
This is the entire polynomial by Section 3. The program checks (5) with
$6$ in place of $\lambda$ for all 736 basis polynomials.

### A uniform size estimate before clearing denominators

For the unscaled choice (3), we claim

$$
 M(D)<2^{13}18^r. \tag{6}
$$

Here is a derivation including the constants. Let $\delta=0$ or $1$
so that the first member of $I$ is $a+\delta$ and put $m=b-a=r+2$.
For $l=r,r+1,r+2$ define
$P_l(X)=\prod_{i=0}^{l-1}(X-a-\delta-2i)$.
Replacing $T$ by $P_l$ for the moment, denote the associated
coefficients by $c_i$. Inverting the series for the moments gives

$$
 c_i=2\sum_{j=a}^i
 \frac{(-1)^j(i+j-1)!}{(j-a)!(j+b)!(i-j)!}\,P_l(j).
$$

Indeed $[y^i]U^j=\binom{i+j-1}{2j-1}$. Insert

$$
 P_l(j)=(-2)^l l!\,[v^l](1-v)^{(j-a-\delta)/2},\qquad
 \frac{(i+j-1)!}{(j+b)!}=
 \frac1{(b-i)!}\int_0^1 x^{i+j-1}(1-x)^{b-i}\,dx .
$$

Summing the binomial in $j-a$ yields, up to a common sign,

$$
 c_{a+p}=\frac{2^{l+1}l!}{m!}\binom mp
 \int_0^1 x^{2a+p-1}(1-x)^{m-p}
 [v^l]\,(1-v)^{-\delta/2}(1-x\sqrt{1-v})^p\,dx.
$$

The coefficients in $v$ here are nonnegative for $0\le x\le1$.
Evaluation at $v=5/9$ bounds the extracted coefficient by
$\frac32(9/5)^l(1-2x/3)^p$. Multiplying by $\lambda^{a+p}$ and
summing gives

$$
 \sum_i |c_i|\lambda^i\le
 3(18/5)^l\frac{l!}{m!}\lambda^a
 \int_0^1 x^{2a-1}
 \left(1-x+\lambda x(1-2x/3)\right)^m\,dx .
$$

For the bracket $B_x$ we have $B_x\le8/3$ by completing the square
and $xB_x\le2$. For the latter, the positive critical point of the
cubic is below $37/40$ and there the value is
$2x/3+29x^2/18<2$. Since $0\le m-(2a-1)\le9$, the integral is
at most $2^m(4/3)^9<14\cdot2^m$.

Finally $XP_l=P_{l+1}+(a+\delta+2l)P_l$.
Apply this once or twice for (3). The factors $a+\delta+2l$ used
are at most $3r$ and $(r+j)!/m!\le r^{j-2}$ for $0\le j\le2$.
The total factor after summing, beyond
$3(18/5)^r\lambda^a\,14\cdot2^m$, is at most
$(3+18/5)^2<44$. Now $a\le r/2$, $(36/5)\sqrt{\lambda}<18$ and
$3\cdot14\cdot4\cdot44<2^{13}$. This proves (6).

### Clearing denominators

Let $\Lambda_r$ be the lcm of $1,\ldots,3r$ with **one factor $p$
removed for each odd prime power $q=p^j$** in either interval

$$
 3r/4<q\le r-7,\qquad r<q\le5r/4-4 .
$$

The following integer clears the coefficients of both polynomials
in both parity spaces.

$$
 S_r=2^r(r+1)(r+2)\Lambda_r. \tag{7}
$$

It suffices to clear the moments for $a\le j\le b$. By (3) the
factor $j$ in their denominator cancels. For a prime power $q$ its
contribution to the denominator valuation before summing over powers
of that prime is at most

$$
 \left\lfloor\frac{j-a}q\right\rfloor+
 \left\lfloor\frac{j+b}q\right\rfloor-
 \left\lfloor\frac{2j}q\right\rfloor-N_q ,
$$

where $N_q$ counts members of $I$ congruent to $j$ modulo $q$.
Zero moments can be ignored. Since $j+b=2j+(b-j)$, the first three
terms sum to at most $1+\lfloor(r+2)/q\rfloor$, and contribute
nothing when $q>2b$. For odd $q$, $N_q\ge\lfloor r/q\rfloor$
by the step two. This proves (7) before the removals, using
$2b\le3r$ and $v_2(r!)<r$.

For a removed $q$, $\lfloor(j-a)/q\rfloor$ counts at most one term,
and if present it is canceled by $j-q\in I$. Indeed $j$ has the
opposite parity from $I$. It remains to count multiples of $q$ in
$(2j,j+b]$.

* If $3r/4<q\le r-7$, only $2q,3q$ are possible since
  $2j\ge2a\ge r-6$ and $2b\le3r$. They cannot both occur, as
  $j<q$ and $j+b\ge3q$ would imply $b>2q$. Either gives
  $j+q<5q/2\le a+2r$.
* If $r<q\le5r/4-4$, only $q,2q$ are possible. Both would require
  $j<q/2$ and $b>3q/2$. Either gives $j+q<2q\le a+2r$.

Thus a positive contribution is canceled by $j+q\in I$, proving
the removals. Substitution of the integral series $U(y)$ completes
the denominator argument.

### The middle and infinite ranges

For $235\le r<2048$, [mixed.py](mixed.py) verifies the integer
inequality $256b\,2^{13}18^r S_r<625^{2K-2}$ directly. Quotients
of lcms with their factors of two removed implement precisely the
two intervals in (7).

For $r\ge2048$ use Rosser and Schoenfeld,
[*Approximate formulas for some functions of prime numbers*][rs],
Theorems 4 and 12, equations (3.14) and (3.35). For the natural
logarithm $\psi(x)$ of $\operatorname{lcm}(1,\ldots,\lfloor x\rfloor)$
they give

$$
 \psi(x)<1.03883x<1.5x\log 2\quad(x>0),\qquad
 \psi(x)>0.92x\quad(x\ge563).
$$

For the second use $\psi(x)\ge\vartheta(x)$ and
$1-1/(2\log563)>0.92$. The removed powers contribute at least
$\psi(5r/4-4)-\psi(3r/4)-7\log r-\log 2$ to the natural logarithm.
Indeed the missing seven integers at $r$ cost at most $7\log r$,
and the full interval contains at most one power of two. It follows
that

$$
 \log_2\Lambda_r
 < 4.5r+1.5(3r/4)-0.92(5r/4-4)/\log 2+7\log_2r+1
 <4r+7+7\log_2r .
$$

Thus $S_r<2^{5r+9} r^9$, and

$$
 256 b\,2^{13}18^r S_r<2^{31} r^{10}576^r
 <625^{r-6}\le625^{2K-2}.
$$

The final strict inequality holds at $r=2048$ and persists since
$576(2049/2048)^{10}<625$. The checker verifies both integer
comparisons. This finishes (5) and the proof.

## Reproduction

Run from the repository root with Python 3.11 or newer.

~~~sh
python3 -B research/one-wide-row/mixed.py
~~~

The calculation bounds polynomial coefficients. It never searches
values of $P,Q,R$ or puts an upper cutoff on $H$.

[interval]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-intervals.md
[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-wronskian.md
[rs]: https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=7
