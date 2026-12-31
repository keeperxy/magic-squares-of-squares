# A strict one-twentieth bound when one mixed pair agrees

**Proposed computer-assisted proof, AI-generated and unrefereed.**

Use the hypotheses and notation of [the one-twelfth bound for a
side and a diagonal](mixed_twelfth.md). Recall that
$x=p^kq^j$ is one of the two largest coefficient roots, the
side gcd is $A=p^g>1$, the diagonal gcd is $B=q^h>1$, and
$\rho=2k/g-1,\ \sigma=2j/h-1$.

**Theorem.** If the two lines primitive at $p$ have agreeing
relative signs at both primes, then $g/k<1/20$ independently
of $h/j$. If the pair primitive at $q$ agrees, then $h/j<1/20$
independently of $g/k$.

## 1. Ranges

The trace and norm arguments in §§1–2 of the earlier proof give
the following reductions.

* If $\theta=1$, assume $7\le\rho\le39$. We have
  $B>2A^4/5$ and $B^{\sigma-1}<64A^{2(\rho-1)}\le64A^{76}$.
  Thus $\sigma<24$. Otherwise $A^{16}<64(5/2)^{23}$, which
  contradicts $A\ge7$. This includes the case $h=j$ in the
  range to check.
* If $\theta=-1$, assume $6<\sigma\le39$. We have
  $B^2<3A$ and $A^{\rho-1}<64B^{2(\sigma-1)}<64(3A)^{38}$.
  Thus $\rho<50$, since $A>B^2/3>96$ and $96^{11}>64\cdot3^{38}$.

## 2. Certificates

Use the same local branches, monomials, interpolation, signs
and real estimates as in §§3–5 of the earlier proof. The
[data](mixed_single_change.json) include the residue prime just
after the two target orders $n,d$. With $C_*$ denoting the
largest bound for any row in a cell, the
[checker](mixed_single_change.py) verifies the following.

* For $\theta=1$ the orders are at least $nh$ above $q$
  and $-dg$ above $p$, hence $B^n\le C_* A^d$. The five
  intervals with cuts $1,2,4,8,15,24$ cover $\sigma$.
  They give $B^{4n-d}\le C_*^4(5/2)^d<2^{18(4n-d)}$.
* For $\theta=-1$ the orders are at least $ng$ above $p$
  and $-dh$ above $q$, hence $A^n\le C_* B^d$. The six
  intervals with cuts $2,4,8,15,23,39,50$ cover $\rho$.
  They give $A^{2n-d}\le C_*^2 3^d<2^{20(2n-d)}$.

## 3. Finite checks

Retain the enumeration of positive norm-one elements of given
single-prime denominator from §6 of the earlier proof. Both
trace divisibilities of §1 are now checked directly.

* For $\theta=1$, enumerate $B\le2^{18}$ and $2A^4<5B$.
  First test $A^2\mid v$ with $T=B$.
  Then test $B^2\mid u'$ with $R=p^{2k-g}$ for $4g\le k\le20g$.
* For $\theta=-1$, enumerate $A\le2^{20}$ and $B^2<3A$.
  First test $B^2\mid u'$ with $R=A$.
  Then test $A^2\mid v$ with $T=q^{2j-h}$ for $h<j\le20h$.

No pair passes both divisibilities, which proves the theorem.
For reproduction keep [mixed_common.py](mixed_common.py) and
the JSON file alongside the checker. Run Python 3.9 or later
with the standard library and assertions enabled.

~~~sh
python3 -B mixed_single_change.py
~~~

The final two lines show the sign case, bound, two slope limits
and counts before the tests, after the first and after both.

~~~text
finite 1 262144 39 24 13662 750 0
finite -1 1048576 50 39 1772199 831 0
~~~
