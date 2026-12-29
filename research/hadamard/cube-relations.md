# When can one vertex be the cube of another?

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the [normalized phases and notation](common-parts.md) of a
primitive proper grid. Let $s,t$ represent two distinct projective
directions, oriented so that
$$
                          U_t=U_s^3.
$$
Write $U_s=(A+\mathrm i B)/N$ in lowest terms and $K=A^2-B^2$.
There are no size or support hypotheses.

**Necessary conditions.** Exactly three signs change from $s$ to
$t$. The center root is $e=N^2$, and the two vertex denominators are
$N,N^3$. Every center prime is nonfull with normalized width two.
All six possible normalized rows must occur.
Moreover
$$
   N\ge715641265,\qquad N\equiv1\pmod {24},\qquad
   N>10^{16}\quad\text{if }N\text{ is a square}.
$$
Every prime of every vertex factor $K_v$ is $\pm1\bmod24$.
Writing $L$ for the product of the four outer root gcds, we have
$$
        L^2\mid K,\qquad \gcd(L,K/L^2)=1.
$$
If the unchanged slot is an edge, $L=1$ and every prime of $N$
is $1\bmod8$, giving $N\ge49635891049$. A separate
[projective sieve](cube-height.md) strengthens these bounds to
$N>10^{28}$ in general and $N>10^{30}$ for an unchanged edge.
The [balance argument](cube-balance.md) gives bounds on each
of the six group products and
[all eight vertex denominators](cube-balance.md#5-all-eight-vertex-denominators).
These conditions leave the general cube question open.

## 1. The three sign patterns

Put $z_j=Z_j^{s_j}$ and $D=\{j:t_j\ne s_j\}$. The cube equation
gives
$$
               \prod_{j\notin D}z_j\prod_{j\in D}z_j^2=1.    \tag{1}
$$
Indeed, the square of this product is one, and it is one modulo four
at two. Conversely (1) gives the cube equation. Distinct directions
give $1\le |D|\le3$.

* For $|D|=1$, square (1). The resulting relation on the $W_j$
  has absolute coefficients $1,1,1,2$. It is excluded with the
  doubled slot at [an edge](edge-1112.md) or
  [a corner](corner-1112.md).
* For $|D|=2$, the [endpoint argument](variable-keys.md#3-two-vertices-cannot-use-the-same-base)
  applies without its later size restriction. A deficient slot with
  coefficient one would have to cancel an odd multiple of the
  maximum index. With coefficient two it must be zero. All rows
  would thus be endpoints, forcing rank four despite (1).

Suppose $|D|=3$. Call the unchanged slot $0$. Equation (1) gives
$$
                   z_0=U_s^2,\qquad \prod_{j\ne0}z_j=U_s^{-1}.
$$
At $p^k\parallel e$, write $r_j=s_j m_{pj}$ for the signed
Gaussian indices. The equation $r_0+2\sum_{j\ne0} r_j=0$ excludes
a full row by parity. If slot zero were deficient, the other three
indices would sum to an odd multiple of $k$, again impossible.
Choose the prime above $p$ so that $r_0=k$. Then $k=2g$ and,
up to permutation of the last three entries,
$$
                     (r_0,r_1,r_2,r_3)=g(2,-1,2,-2).          \tag{2}
$$
Indeed the two full indices other than $r_0$ must cancel for the
remaining index to have smaller magnitude. The row sum is $g$,
so $v_p(N)=g$ and $e=N^2$. The index of $U_t$ is $3g$.

## 2. All six rows are necessary

After grouping identical primitive rows up to sign, there are six
possibilities in (2). We exclude the absence of **any one** of them.
The [low-rank exclusion](../prime-support/edge-norm.md#4-low-rank)
and (1) give rank exactly three. Neither the number of primes in
each group nor their exponents enter the calculation.

By interchanging $a,b$ and reversing $d$, or reversing $b$ and
interchanging $c,d$, we can put the distinguished slot at $a$ or
$c$. Write $j$ for its zero-based index in physical order $a,b,c,d$.
Put $V_l=W_l^{s_l}$. Equation (1) becomes
$$
                  V_j=\left(\prod_{l\ne j}V_l\right)^{-2}.
$$
Use as generators $Y_1,Y_2,Y_3$ the three other $V_l$ in physical
order. Thus the exponent matrix $R$ has the three unit columns
and column $(-2,-2,-2)$ at $j$. For any $t\in\mathbf Z^3$ put
$Y^t=\prod_iY_i^{t_i}$. In the notation of the
[rank-three calculation](../rank-three/proof.md#1-census-and-bases),
the matrix $C$ of valuation directions consists of the permutations
of $(-2,-1,2)$ that occur, and $CR$ inserts a $2$ at $j$.
The columns of $C$ are independent since $CR$ has rank three.
The physical offsets are the imaginary parts of $V_l^{s_l}$.
Simultaneously conjugating all four $V_l$ lets us fix $s_a=1$.

For each choice of distinguished slot, signs and missing direction
the [certificate file](cube_rows.jsonl) gives a Laurent polynomial
$$
                  P=\sum_t c_t(\Re Y^t-1)
$$
and a list of inert primes. Each line contains
$[j,s,\text{missing direction},\text{terms},\text{primes}]$,
with terms $[t_1,t_2,t_3,c_t]$. The [checker](cube_rows.py)
requires all $2\cdot8\cdot6=96$ choices exactly once.
It invokes the [existing verifier](../rank-three/verify.py)
with the following tests.

1. [Triangular cancellation](../rank-three/proof.md#2-direct-exclusions-and-whole-phase-witnesses)
   proves integrality at every prime in the five other directions.
   We impose cancellation even for directions that might also be
   absent. This uses only the actual valuation directions for the
   integrality conclusion. Away from the center integrality is
   automatic.
2. The [dyadic expansion](../laurent-certificates/proof.md#5-a-finite-expansion-for-the-other-systems)
   proves $P\ne0$ and gives a divisor between 64 and 2048. For
   every nonzero $t$, independence gives $Y^t\ne\pm1$, so
   $|P|<\sum|c_t|+|\sum c_t|$.
3. For each listed inert prime the [finite sieve](../rank-three/sieve.py)
   enumerates possible reductions of the three generators among
   squares in the norm-one group, requiring the two offset
   identities. No nonzero multiple of the divisor in the strict
   height range survives all listed tests. In 15 cases the height
   bound alone suffices.

The largest height bounds for the corner and edge are 4,419,282
and 8,778, respectively. The largest auxiliary primes are 103
and 59. Run the following from the repository root with Python
3.11 or later. No third-party packages are needed.

~~~sh
python3 -B research/hadamard/cube_rows.py
~~~

The expected counts are 48 corner cases with a sieve, 15 edge
cases without one and 33 edge cases with a sieve. A different
way to verify the weaker lower bound of five directions is to use
the [three-group result](../width-six/) and the
[four-group census](../rank-three/proof.md#1-census-and-bases).
All 120 records of absolute kernel type $1,2,2,2$ in the
[four-group list](../rank-three/data/2-2-2-2.jsonl)
use triangular cancellation, without any requirement of a common
local root choice in each group.

### How the witnesses were found

The search is unnecessary for verification. In each possible
pole direction $v$ take as uniform parameter the generator of
degree $-1$. Write each full phase, inverted for negative degree,
as the parameter to power $-2$ times a unit. The leading units
$k_0,k_+,k_-$ at the distinguished slot and the other slots of
degrees $2,-2$ satisfy $k_0 k_+^2=k_-^2$. Two independent linear
relations between them come from the leading offset equations.
They fix the ratios, and the displayed equation fixes the scale.
Subsequent coefficients follow by formal expansion.

For exponents $t$ with $|v\cdot t|\le12$ at all six directions,
form the matrix of principal parts of $\Re Y^t$ using
$(Y^t+Y^{-t})/2$. Choose independent columns of the full matrix,
then take short integer vectors in the kernel after omitting the
rows for one direction. This produces candidates with possible
poles confined to the omitted direction and its conjugate.
The verifier checks them directly with rational arithmetic.

## 3. The outer gcds

The distinguished slot satisfies $W_0^{s_0}=U_s^4$. Its offset is
$$
                       s_0 D_0=4ABK/N^4.                     \tag{3}
$$
Suppose $q\mid L$ and put $h=v_q(L)$. By the
[common divisor calculation](common-parts.md#3-where-the-common-factors-occur)
we have $q\nmid 6e$, $q\mid K$, and there is a unique corner
whose offset is zero modulo $q$. Both edge offsets and the other
corner are $\pm1$ there. Thus (3) identifies slot zero with that
corner. In particular $L=1$ for a distinguished edge. In the
corner case both outer gcds with midpoints at $\pm D_0$ equal one.

In fact $v_q(K)=2h$. To see this, write $m$ for the other corner
and $l,n$ for the edges. Use the notation $t_j=D_j\bmod q=\pm1$
and $u_j=R_j/q^h$ for these three slots. We have
$D_j\equiv t_j\pmod{q^{2h}}$ and $D_0\equiv0\pmod{q^{2h}}$.
As $q\nmid AB$, (3) gives $v_q(K)\ge2h>h$.
By formula (6) of the common divisor calculation this forces a
signed sum of $u_m,u_l,u_n$ to vanish modulo $q$. Also
$2u_m^2=u_l^2+u_n^2$ there, with at least one entry nonzero.
Hence $u_l^2\pm4u_lu_n+u_n^2=0$, so $u_l^2\ne u_n^2$ since
$q\nmid6$. Now
$$
        2(1-t_jD_j)\equiv q^{2h}u_j^2\pmod{q^{4h}}
$$
and $t_l D_l-t_n D_n=\pm2D_0$. Subtraction gives
$v_q(D_0)=2h$, proving the claim by (3).

If $L=1$, both center characters of the
[edge denominator calculation](edge-denominator.md#1-local-character-rules)
are one, forcing $(2/p)=1$ at every center prime. They are all
$1\bmod4$, so all are $1\bmod8$.

## 4. Congruences and size

Section 3 and the [identity for $d_3$](common-parts.md#1-statement)
give $d_3(L)=1$, since a prime of $L$ at which three is nonsquare
would have the same order in $K$ and $L$. Thus $d_3(K_v)=1$
for every vertex $v$. A prime $q$ of $K_v$ is away from six
and has $(3/q)=1$. Also $U_v$ has order eight in the norm-one
group modulo $q$, since $U_v^2$ has real part zero. Thus
$8\mid q-(-1/q)$, proving $q\equiv\pm1\pmod{24}$.
As $A\pm B\equiv1\pmod4$, both signed factors are one modulo 24.
In particular $A\equiv1$, $B\equiv0\pmod3$. From
$A+\mathrm i B=(x+\mathrm i y)^2$ with $N=x^2+y^2$ we obtain
$3\mid y$ and $N\equiv1\pmod3$.

To check the residue modulo eight, it suffices to treat a
distinguished corner. Denote the central pair gcds by $g_j$.
For either edge $j$, every prime of $g_j$ is $1\bmod8$ by the
[edge deficiency argument](variable-denominators.md#1-assigning-the-squarefree-parts-of-the-center-slots).
Thus $e/g_j\equiv1\pmod8$. This is the norm $u^2+v^2$ of the
primitive Gaussian parameter for $Z_j$, with $u$ odd and $v$ even.
For any slot we have
$$
          D_j=\frac{4uv(u^2-v^2)}{(u^2+v^2)^2}.
$$
Hence $16\mid D_j$ at two exactly when $4\mid v$, equivalently
$e/g_j\equiv1\pmod8$. Both edges have this property. So does
the distinguished corner by (3), since $4\mid B$. The other
corner is a signed sum of an edge and the distinguished corner,
so it has the property too. Thus all $g_j$ are one modulo eight.
By (2) their product equals $N$, as required.

For a numerical bound, each of the three nondistinguished
central gcds has at least two distinct prime divisors by §2.
For a distinguished edge, §3 gives
$$
      N\ge17\cdot41\cdot73\cdot89\cdot97\cdot113=49635891049.
$$
For a distinguished corner, each $g_j$ is in fact one modulo 24.
Indeed $d_3(L)=1$ gives $R_j\equiv1\bmod3$ by
[the signed comparison](common-parts.md#4-the-two-factors-and-reduction-at-three),
where $R_j\equiv e/g_j\bmod3$. The nondistinguished corner gcd
is therefore at least 145, since none of $1,25,49,73,97,121$
has two distinct prime divisors. The product of the two edge
gcds has at least four distinct primes, all one modulo eight.
The least possible product $17\cdot41\cdot73\cdot89$ is two
modulo three. Increasing an exponent or taking a different prime
set gives at least $17\cdot41\cdot73\cdot97$. Hence
$$
             N\ge145\cdot17\cdot41\cdot73\cdot97=715641265 .
$$
If $N$ is square, its square root has at least six prime divisors
of which at least four are one modulo eight. Thus
$\sqrt N\ge5\cdot13\cdot17\cdot41\cdot73\cdot89=294346585$.
None of these bounds requires a denominator search.
