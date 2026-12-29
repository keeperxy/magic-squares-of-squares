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
At least five of the six possible normalized rows must occur.
Moreover
$$
   N>10^8,\qquad N\equiv1\pmod {24},\qquad
   N>10^{16}\quad\text{if }N\text{ is a square}.
$$
Every prime of every vertex factor $K_v$ is $\pm1\bmod24$.
Writing $L$ for the product of the four outer root gcds, we have
$$
        L^2\mid K,\qquad \gcd(L,K/L^2)=1.
$$
If the unchanged slot is an edge, $L=1$ and every prime of $N$
is $1\bmod8$. These conditions leave the general cube question open.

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

## 2. At least five different rows

After grouping identical primitive rows up to sign, there are six
possibilities in (2). The [low-rank exclusion](../prime-support/edge-norm.md#4-low-rank)
and (1) give rank exactly three. Three groups are excluded by
[the width list $(2,2,2)$](../width-six/) even with arbitrarily
many primes in each group.

For four groups one must take care with the
[rank-three census](../rank-three/proof.md#1-census-and-bases).
Its general width budget counts primes separately, and some of
its arguments require a choice of local signs throughout a group.
Here the census inequalities apply to the four *groups*, and
all remaining records for the kernel with absolute entries
$1,2,2,2$ use ordinary triangular cancellation. There are 120 such
records in the [four-row file](../rank-three/data/2-2-2-2.jsonl).
No local root choices are used. The cancellation is checked in
each row direction, hence works at every prime in that group.
The independent phase generators and the final finite-field
checks are unchanged. The following commands from the repository
root verify the two lists and isolate the relevant records.

~~~sh
python3 -B research/width-six/verify.py
python3 -B research/rank-three/verify.py --widths 2 2 2 2
cd research/rank-three
python3 -B - <<'PY'
import json
from collections import Counter
from models import relation

counts = Counter()
with open("data/2-2-2-2.jsonl") as stream:
    for line in stream:
        matrix, signs, proof = json.loads(line)
        kernel = relation(tuple(map(tuple, matrix)))
        if sorted(map(abs, kernel)) == [1, 2, 2, 2]:
            counts[proof["type"]] += 1
assert counts == {"triangle": 120}
PY
~~~

In particular each of the other three slots must be deficient
somewhere, since omitting one of the three choices removes two rows.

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

Finally, suppose $N\le10^8$, or $N$ is a square with
$N\le10^{16}$. Apply respectively the
[general classification](variable-denominators.md) or
[the square classification](square-denominators.md#1-the-key-of-a-vertex).
The cube base in either classification is impossible, since its
denominator would have at least five distinct prime divisors and
its cube would be $N$. Indeed $5\cdot13\cdot17\cdot29\cdot37$
already exceeds $10^{16/3}$. Thus the primary base applies.
It requires every prime of odd order in $K$ to occur in an outer
gcd. But at every prime of $L$ the order in $K$ is even by §3.
This contradicts the [nonsquareness of $|K|$](../four-prime-endpoints/signed.md#3-independence).
