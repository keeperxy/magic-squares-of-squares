# An integer obstruction for coherent Hadamard directions

**2026-12-29. AI-generated proposed proof, unrefereed.** This is an
all-height argument using a finite certificate. The finite computations
are polynomial identities, congruences and coefficient inequalities.
There is no search up to a height bound.

## 1. Statement

Consider a primitive magic square of nine distinct positive squares
with center root $e$. In the coefficient array write the squares as
$e^2(1+ma+nb)$ for $m,n=-1,0,1$. Use the
[signed phases](../hadamard/common-parts.md#1-statement) in the four
slots $a,b,c=a+b,d=a-b$. Assume the following.

* All center primes are full and the four directions of one parity
  occur, with no others.
* The product of the two outer root gcds on the lines with midpoints
  $1\pm a$ is square. The axes may be exchanged, reversing $d$.
* In each of the two matching directions $n_c=-n_d$, the
  [axial sign](../free-support/axial-boundary.md#1-results) is constant
  within the block.

**Proposed theorem.** No such square exists.

The blocks may have arbitrary numbers of primes and arbitrary exponents.
The nonmatching blocks have no sign restriction. The two matching
signs are independent, so either sign of the product of the chosen
axial roots is allowed. Coherence is automatic with one prime per
matching block. In particular with one prime per direction, **both**
axial products must be nonsquares.

Here are two consequences for the number of primes.

* With four distinct center primes, at least two distinct primes
  outside the center occur to odd order in the four outer gcds,
  one on each axis. They are distinct by coprimality. Each is
  $\pm1\bmod32$ by the [block identity](../hadamard/axial-gap.md).
* With more primes, a square axial product forces a matching
  block with at least two primes carrying opposite signs. If
  both products are squares, exchanging $a,b$ reverses $d$ and
  interchanges the matching and nonmatching pairs. Thus two
  disjoint blocks must each contain at least two primes, and
  $e$ has at least six distinct prime divisors.

The argument constructs four rational functions. At a hypothetical
grid all are integral at odd primes. Depending on the local signs at
two, one function is divisible by a specified power of two and strictly
smaller in absolute value than that power. Its resulting zero is
impossible at three.

For the related problem with just seven roots there is a separate
[reconstruction from one block](../hadamard/axial-recovery.md).
It keeps the square and sign hypotheses, and drops the remaining
two roots and the common parity assumption.

### Corollary for four prime divisors

If $e$ has exactly four distinct prime divisors, all full with the
same parity, then
$$
             p^k\parallel e\quad\Longrightarrow\quad p^k>10^8,\qquad e>10^{32}.
$$
Here and in the two consequences above, four occupied directions
follow from the [rank restriction for full rows](../endpoints/).
Each direction therefore contains a single prime power. The theorem
forces both opposite products to be nonsquares.
[Christian (keeperxy)](https://github.com/keeperxy) then excludes
all blocks up to one hundred million in the proposed
[character and halving proof](https://github.com/keeperxy/magic-squares-of-squares/blob/a324eaea16a47392d902bcd3cfdec1a1cfc167ee/research/hadamard/hundred-million.md).
The exponent can be larger than one, so this gives no such lower
bound on the base prime.

Our [independent reconstruction](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2#issuecomment-8200186542)
used proven factorization, Gaussian gcds, binary elimination and direct
finite-field point enumeration to compute the possible images of a
rational half. It reproduced every stage.

| Filter applied | Block parameters | Assignments |
|---|---:|---:|
| Elementary conditions | 1,793,702 | |
| Auxiliary primes through 601 | 10,119 | 40,374 |
| Primes assigned to the line classes | 323 | 1,214 |
| Extra tests at 613, 617, 641, 661, 673 | 315 | 1,186 |
| Common Gaussian class of a half | 0 | 0 |

For 1,170 of the 1,214 assignments the absolute numerator divided
by the product of the absolute squarefree line representatives is
one. The other quotients are $31^2,191^2,257^2,383^2$ with counts
32, 4, 4 and 4. At the final step all 30,640 assignment–class
pairs fail, even after omitting 226 tests in which the prime may
divide the center. The largest witness prime, 1381, removes the
last two assignments for norm 63,030,857.

For comparison, the [earlier calculation through ten million](https://github.com/keeperxy/magic-squares-of-squares/blob/7adf46a4edfd54beecdfc3c418983cd9344e09ce/research/hadamard/ten-million.md)
uses the same mathematical tests on a shorter list.
The [independent calculation](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2#issuecomment-8197912379)
recovered 179,286 parameters. Testing the auxiliary primes
through 601 leaves 3,888 assignments on 979 parameters. The primes
assigned to the outer gcds leave 132 assignments on 36 parameters.
Two more fail at 617. The remaining 130 assignments have a total
of 4,192 candidate Gaussian square classes for one rational half.
Each class fails at some witness prime, even after skipping the
16 applications in which the auxiliary prime can divide the center.
For the norm 4,122,977 a [shorter check](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2#issuecomment-8197642774)
uses just 29, 293 and 881 at the halving stage.

There is also a separate [proof through one million](https://github.com/keeperxy/magic-squares-of-squares/blob/f691e97b9acce3cfa2eb7e2396fe50483c2d5d9f/research/hadamard/million.md)
with a different last step.
A separate calculation reproduced the sieve counts. Of 17,870
oriented parameters, 101 admit 396 assignments at the auxiliary
primes. Testing the primes assigned to individual lines leaves
twelve assignments on three parameters. The
[case checks](https://github.com/uwe-schwarz/magic-squares-of-squares/issues/2#issuecomment-8197153381)
use reductions at 37 and 53 for 456913, the
[signed model](../four-prime-endpoints/signed.md) at 109 for
277841 and the [two-mark model](../four-prime-endpoints/) at
37 for 142561. The earlier [nineteen-block exclusion](../hadamard/axial-twist.md#5-all-nineteen-small-blocks-with-two-nonsquare-axes)
below 10000 remains a separate check.

With multiple primes per direction the character proof applies to
**whole blocks** if both products are nonsquares. Thus a block of
size at most $10^8$ requires a square axial product and a split of
the signs in one of its matching blocks.

## 2. Coordinates and certificate

For $j=a,b,c,d$ write $Z_j^2=R_j+\mathrm i j$ with
$R_j^2=1-j^2$. For $p^k\parallel e$ choose a Gaussian place above
$p$ and write $v(Z_j)=-kn_j$, $n_j=\pm1$. A direction identifies
$n$ with $-n$, and $\epsilon=n_a n_b n_c n_d$ is common.
Put $A=\Re Z_a$, $w=(R_c+R_d)/2$ and $D=(R_c-R_d)/2$.
The [product identity](../free-support/full-labels.md#2-a-product-identity)
gives rational roots
$$
 p_+^2=R_a+D,\qquad p_-^2=R_a-D.
$$
Choose their signs so that in a matching block, with
$\delta=n_a n_c$, one has $p_\delta/Z_a^{n_a}\equiv-1$
at its primes. The two matching directions have different $\delta$.
This uses precisely the coherence assumption.

Use the [axial identities](../hadamard/axial-gap.md#1-an-integer-for-every-numerator)
with notation
$$
\begin{aligned}
 V&=(p_++p_-)/2,& U&=(p_+-p_-)/2,& x&=A^2, & \rho&=AV,\\
 h&=x-V^2,& J&=h(1-h),& r&=1-2h,& W&=a^2+w^2,\\
 s&=\rho(1-x)/h,& q&=\epsilon R_b U w/(Ar).
\end{aligned}
$$
In particular
$$
\begin{gathered}
 R_a=2x-1,\quad a^2=4x(1-x),\quad U^2=x+h-1,\quad
 2UV=D,\quad wD=-ab,\quad r=p_+p_-,\\
 4J=a^2+D^2,\qquad JW=x(1-x),\qquad
 w^2=r^2 W,\qquad R_b^2=4J+w^2.
\end{gathered}                                                    \tag{1}
$$
These follow by squaring and adding, using $w^2+D^2=1-a^2-b^2$.
All divisions here are defined. Indeed $R_a=U^2+V^2>0$,
$1/2<x<1$, $0<h<1$ and $w,D$ are nonzero since $ab\ne0$.
In particular $r\ne0$. Also $W\le1$ by the sum of squares.

Each certificate polynomial is
$$
 f=\sum_{j=0}^7 P_j(h,W) B_j,\qquad
 (B_0,\ldots,B_7)=(1,x,\rho,s,hq,xq,\rho q,x\rho q).            \tag{2}
$$
In [coefficients.txt](coefficients.txt) each of four blocks starts
with two signs and an exponent $m$. It then gives eight polynomials
in order, each on 21 lines. Line $k$ starting at zero gives the
coefficients of $W^k$, in ascending powers of $h$ with trailing zeros
omitted. Both degrees are at most 20.

At primes away from $2e$, the signed and axial roots are integral.
The possibly troublesome fractions in (2) are integral as well, since
$$
 s^2=(1-h)W\big((1-h)W-1+x\big),\qquad
 (hq)^2=h(hW-1+x)R_b^2,\qquad
 (Aq)^2=R_b^2 U^2 W.
$$
Here $xq=A(Aq)$ and $\rho q=V(Aq)$.

## 3. Integrality at center primes

Use $t=(A+V)/(A-V)$ and $z=16t^2Jq$. Put
$$
 C=(t+1)^2,\quad E=t^2-1,\quad L=4t-hC,\quad B=16t^2(1-h).
$$
Then
$$
 x=\frac{hC}{4t},\quad \rho=\frac{hE}{4t},\quad
 s=\frac{EL}{16t^2},\quad W=\frac{CL}{B},\quad
 z^2=F=h\big(h(C+4t)-4t\big)L
       \big(64h(1-h)^2t^2+(1-2h)^2CL\big).                  \tag{3}
$$
These identities are direct substitutions in (1). In the polynomial
ring in $h,t$ define
$$
\begin{aligned}
 T_i&=B^{20} P_i(h,CL/B),& M&=256t^4(1-h)B^{20},\\
 P&=B(16t^2T_0+4thCT_1+4thET_2+ELT_3),\\
 Q&=16t^2T_4+4tCT_5+4tET_6+hCET_7 .
\end{aligned}
$$
Thus $f=(P+Qz)/M$.

Write $X$ for a nonmatching prime and $Y$ for a matching prime.
The two formal expansions, including their required leading terms, are
$$
\begin{array}{c|c|c|c}
 &\text{parameter}&\text{unit coordinate}&\text{leading term of }z\\ \hline
 X & 1/h & t & 2h^3 E(t^2+6t+1)\\
 Y & t & h & (2h-1)h^2 .
\end{array}                                                     \tag{4}
$$
At each actual prime of the indicated kind, the parameter has order
$2k$, and the displayed leading coefficient is a unit.

To see this, write $\sim$ when the ratio reduces to one. Fullness
gives $R_j\sim\mathrm i n_j j$ with all four offsets of order $-2k$.
Thus $R_a R_b\sim n_a n_b wD$. At $X$,
$w\sim\mathrm i n_c a$, $D\sim\mathrm i n_c b$, so $4J$ has order
$-4k$ by $a^2-b^2=cd$. Hence $h$ has order $-2k$.
Both $U,V$ have order $-k$ by their bounded pole orders and their
product, and $A$ has order $-k$ as well. Since
$(A+V)(A-V)=h$, both factors have order $-k$. Thus $t,E,C+4t$
are units by (3) and $U^2=h(C+4t)/(4t)-1$.
At $Y$, $w\sim\mathrm i n_c b$, $D\sim\mathrm i n_c a$, so $W$
has order $-4k$ by the same nonvanishing of $cd$.
Then $J,h,1-h,r$ are units by (1). The selected root
$p_\delta\sim-2A$ while its partner has order $k$ by their product.
Thus $V\sim-A$, so $A-V$ has order $-k$ and $t$ has order $2k$.

For the signs in (4), at both kinds of prime (1) gives
$$
 Jq\sim n_c n_d\,r x(1-x)\frac{2VU^2}{A R_a}.
$$
At $X$ this is asymptotic in the same residue sense to $2h\rho U^2$,
and at $Y$ to $-r x^2$. Multiplying by $16t^2$ gives (4).

**Finite check.** Take the order of a polynomial to be minus its
degree in $h$ at $X$, and its least exponent of $t$ at $Y$.
In either case take the first part to mean all terms achieving
that order. For each of the four functions the first part of $F$
is the square of the displayed term of (4), and the first part
of $P$ is minus the first part of $Q$ times that term. The orders of
$(P,Q,M,P^2-FQ^2)$ are
$$
 X:\ (-41,-38,-21,-62),\qquad
 Y:\ (35,35,44,79)\ \text{or}\ (36,36,44,80).
$$
Therefore $P-Qz$ has formal order equal to that of $P$, and the norm
shows $P+Qz$ has order at least that of $M$.

This last deduction is first made over the rational function field in
the unit coordinate. For specialization, the expansion of $z$ with
the specified sign is obtained recursively by squaring. After removing
the parameter power its only required divisions are by twice the
leading coefficient in (4). These are units at the actual prime.
Likewise $M$ after removing its parameter power is a unit there.
Thus the series for $f$ has integral coefficients after specializing
the unit coordinate, with no negative powers. It converges at the
actual parameter and uses the correct root by (4) and odd residue
characteristic. This proves integrality even if the first part of $Q$
vanishes after specialization.

## 4. Local calculations at two and three

At both places we may take $\epsilon=1$ for evaluating (2).
Indeed if $\epsilon=-1$, replace $b$ by $-b$, interchange $R_c,R_d$
and $p_+,p_-$, and change $\epsilon$ to $1$. All eight entries of
(2) are preserved, as are $h,W$. Simultaneous negation of
$A,U,V$ is also immaterial.

**At two.** Write $a=64u$, $b=64v$ with $u,v\in\mathbf Z_2$,
using the [quartic matching result](../four-prime-endpoints/quartic.md#1-consequences-for-four-full-directions)
and oddness of $e$. All $R_j$ are $1\bmod4$ by convention. Use
the square root $1\bmod4$ for each of $R_j=\sqrt{1-j^2}$ and
$A=\sqrt{(1+R_a)/2}$. The pair of signs $(i,j)$ in the file
selects $p_+,p_-$ by multiplying the roots $1\bmod4$ of
$R_a+D,R_a-D$ by $i,j$ respectively. Locally evaluate
$s=\rho(1-h)W/x$, since $x$ is a unit.

Every coefficient of total degree $2k>0$ in $u,v$ in (2) is
divisible by $2^{8k}$, and only even total degrees occur. In fact
$\binom{1/2}{k}$ has order at least $1-2k$, so the terms of
degree $2k$ in $R_j$ have order at least $10k+1$.
For the next square roots the radicands have nonconstant coefficients
of order at least $10k$ in degree $2k$. Hence those roots have
order at least $8k+1$ in the same degree. Taking half-sums and
half-differences leaves $8k$. Products and inverses of series
with unit constant term preserve the required bounds. All series
converge on $\mathbf Z_2^2$.

Consequently $f\bmod 2^m$ is represented by a polynomial of total
degree at most $d=\lfloor(m-1)/4\rfloor$. The checker evaluates it
at every pair of nonnegative integers with $u+v\le d$, obtaining
zero. This suffices on $\mathbf Z_2^2$ because in the basis
$\binom{u}{i}\binom{v}{j}$ the coefficients are mixed forward
differences at the origin and use only these values. The basis
functions are integer-valued by continuity. The square roots in
the checker are lifted one bit at a time, retaining extra bits
for the subsequent divisions by two.

**At three.** The center primes split in the Gaussian integers, so
$3\nmid e$. Then $a=b=0\bmod3$ by the square conditions $1\pm a,1\pm b$.
The four $R_j$ are all $1\bmod3$.
Indeed the [phase factorization](../hadamard/common-parts.md#2-denominators-and-a-norm-identity)
has equal exponent parities across all slots by fullness. Squaring
in the order-four norm-one group modulo three gives identical
$Z_j^2$, hence equal $R_j$. Then $D=0\bmod3$ and $R_a$ is a
nonzero square by $p_+^2=R_a+D$.

Take $A\equiv1\bmod3$. On each branch the same formulas now use
square roots $1\bmod3$ and the local signs of $p_+,p_-$.
They give integral power series in $a,b$ with only even total degrees,
since all divisions use units, again using $s=\rho(1-h)W/x$.
For each function the checker evaluates its constant term exactly
on all four branches. It is nonzero modulo three on the other three
branches and exactly zero on the branch with the same signs as at two.
For that branch the table gives the quadratic part modulo three on
$(1,0),(0,1),(1,1),(1,-1)$, computed by evaluating at three times
these vectors modulo 27 and dividing by nine. Here the square root
of $1+c$ with $9\mid c$ and residue one is $1+14c\bmod27$.

| Signs | $m$ | Evaluations at two | Quadratic values modulo three |
| --- | ---: | ---: | --- |
| $+,+$ | 75 | 190 | $1,2,2,1$ |
| $-,-$ | 92 | 276 | $1,2,1,2$ |
| $+,-$ | 75 | 190 | $2,1,1,2$ |
| $-,+$ | 74 | 190 | $1,2,1,2$ |

These vectors represent every projective direction over $\mathbf F_3$.
For $l=\min(v_3(a),v_3(b))\ge1$ finite, the quadratic term has
order exactly $2l$ and every higher term has larger order.
Hence **the chosen function cannot vanish** on any branch.

## 5. Real estimate and conclusion

Set $l=\min(h,1-h)$, $u=1-l$ and $y=(1-x)/l$.
We have $0<l\le1/2$ and $0\le y\le1$ by $x\ge h,1-h$.
Use each of the two choices $h=l,u$, and put
$$
 x=1-ly,\quad W=xy/u,\quad P'_i=u^{20}P_i(h,xy/u).
$$
Define
$$
\begin{aligned}
 A_0&=u(P'_0+xP'_1),&
 A_1&=uP'_2+y\begin{cases}uP'_3& h=l,\\ lP'_3&h=u,\end{cases}\\
 A_2&=u(hP'_4+xP'_5),&
 A_3&=u(P'_6+xP'_7).
\end{aligned}
$$
Then $u^{21}f=A_0+\rho A_1+q A_2+\rho q A_3$ and
$$
 R=\rho^2=x(x-h),\quad
 Z=u^2q^2=(x+h-1)y\big(4h(1-h)u+(1-2h)^2xy\big).
$$
By Cauchy–Schwarz, $u^{44} f^2$ is at most
$4\big[u^2(A_0^2+RA_1^2)+Z(A_2^2+RA_3^2)\big]$.

**Finite check.** Subtract this upper bound from $2^{2m}u^{44}$.
For each of the two choices of $h$ the resulting polynomial is
strictly positive on the whole rectangle. The checker uses four
boxes, substituting
$$
 l=\frac{i+(i+1)S}{4(1+S)},\qquad
 y=\frac{j+(j+1)T}{2(1+T)},\qquad i,j\in\{0,1\}.
$$
It clears both denominators to the same exponent, the maximum
of the two degrees, and checks that **every** coefficient in the
resulting square array is positive. This proves positivity for
$S,T\ge0$ and at the upper endpoints as well by the leading
coefficients. The real estimate is therefore $|f|<2^m$.

For the signs at two, $f/2^m$ is a rational integer by §§2–4.
Its real absolute value is below one, contradicting nonvanishing
at three. This proves the proposed theorem.

## 6. Reproduction

Run [verify.py](verify.py) in a Python environment with
`python-flint` (checked with 0.9.0), with assertions enabled.

~~~sh
python3 -B research/axial-integers/verify.py
~~~

For context, the search started with $(P_*+Q_*z)/(t^{10}(1-h)^{15})$
with bidegrees in $(h,t)$ at most $(35,50)$ and $(32,46)$
respectively. The two Laurent cancellations (4) gave linear conditions,
along with affine regularity constraints and a pole bound on one
other branch at $t=\infty$. To convert the results to (2), use
$ht^{\pm1}=2x-h\pm2\rho$, $x^2=x-JW$ and $\rho^2=x(x-h)$.
For each sign pair subtract the constant value at its local
origin and use the lattice of combinations integral on dyadic
samples. Lattice reduction with a norm from real samples gave the
candidates. Neither the search nor any numerical estimate is
required for verification.
