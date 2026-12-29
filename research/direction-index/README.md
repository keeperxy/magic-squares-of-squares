# Nonfull Gaussian rows force elliptic rank jumps

**Proposed results, 2026-12-29. AI-generated and unrefereed.**
The unoccupied-direction result has a proof by hand. The stronger
divisibility at occupied directions includes one small computer-assisted
step. The general existence question remains open.

Consider a primitive magic square of nine distinct positive squares
with center $e^2$. Use the [Gaussian rows and half phases](../four-prime-endpoints/README.md#1-isolating-one-direction)
$m_p=(v_{\pi_p}Z_j)_j$ on the four slots $(a,b,c,d)=(a,b,a+b,a-b)$.
At $p^k\parallel e$ at least three indices have magnitude $k$.
A direction is a four-sign vector modulo simultaneous negation.
Write $F_s$ for the set of primes having a full row in direction $s$.
Call $s$ unoccupied if $F_s$ is empty.

A nonfull row has one index of magnitude $k-n$, $1\le n\le k$.
Its two endpoints are obtained by replacing that index by either
extreme. The nearer endpoint keeps its sign and the farther one
changes it. At a zero index either order works. Define $D_s$ by
multiplying the following contributions over all nonfull primes.
Use 1 for the empty product.

| Direction $s$ | Contribution to $D_s$ |
|---|---:|
| Nearer endpoint | $p^{4k-2n}$ |
| Farther endpoint | $p^{2n}$ |
| Other | $1$ |

Whenever there is a nonfull row, let $E_s$ be the [marked elliptic curve](../four-prime-endpoints/README.md#3-one-elliptic-curve-for-both-choices-of-coordinate)
of $U=\prod Z_j^{s_j}=(A+\mathrm i B)/N$ in lowest terms, $N>0$.
There is no hypothesis on the Gaussian rank.

**Theorem.** Every unoccupied endpoint of a nonfull row gives
**rank at least three** on $E_s(\mathbb Q)$. More generally, if
$D_s>1$ and the rank is two then
$$
 D_s\mid [E_s(\mathbb Q):H],\qquad
 D_s\mid \mathop{\rm lcm}_{q\in F_s}\#E_0(\mathbb F_q)_{\rm odd},
 \qquad E_0:\ y^2=x^3+64x.                                      \tag{1}
$$
The subscript means the odd part of the order. The empty lcm is 1.
In fact the order of the extra point modulo $H$ and its reductions
give the stronger statement in §5. For $L=\log N$ the rank-two
index satisfies
$$
 [E_s(\mathbb Q):H]\le
 \frac{4(L+0.54)(L+\log 3+4.9)}{\pi(\log 3-0.05)^2}.              \tag{2}
$$

In particular the curves at **at least four different $j$-invariants**
must have rank at least three if no row is full. For exactly three distinct
prime divisors of $e$, even allowing full rows, the bound is
**at least six** different $j$-invariants by the second local
comparison in §§7–8 and the earlier exclusions cited there.
The two mixed pairings give only one new point modulo the marks
up to sign, as shown in §9.
These lower bounds hold at every height.

A stronger count on a larger set of curves comes from
[Christian's vertex ranks](https://github.com/keeperxy/magic-squares-of-squares/blob/e5ca1527492add8939a21201a38fa5c7c235f98f/research/hadamard/vertex-ranks.md).
Including the four signed curves at each vertex gives forty
distinct $j$-invariants. At least 36 curves must have rational
rank at least three, including at least 16 of rank at least four.
The [only exceptional triple](../free-support/vertex-17.md) in the
signed calculation has denominator five. It is
[impossible in a grid](../vertex-five/).

The [missing-direction argument](missing.md) gives an additional
rank jump outside an effective finite range. In the case of three
distinct Hadamard sign rows, this gives **all eight** curves with
three strictly intermediate rows and **at least seven** with two
strictly intermediate rows and a full row. It uses a separate
[uniform interpolation argument](interpolation.md).

## 1. The mixed point and its depth

Use the mixed pairing $ac,bd$. Let
$$
 V=Z_a^{s_a}Z_c^{s_c}Z_b^{-s_b}Z_d^{-s_d},\qquad
 h_p=|v_{\pi_p}U|,\quad g_p=|v_{\pi_p}V|.
$$
Thus $N=\prod p^{h_p}$. Within either parity the four projective
sign vectors are mutually orthogonal. At a nonfull row the four
values of $h_p$ in the nearer parity are $4k-n,n,n,n$ and in the
farther parity they are $2k+n,2k-n,2k-n,2k-n$, the first entry
in each list at the corresponding endpoint. This follows by
changing the exceptional coordinate of a full row by $n$.
The value $g_p$ comes from a different vertex of the same parity.
Thus $h_p>g_p>0$ exactly at the primes contributing to $D_s$,
and $h_p-g_p$ is their indicated exponent. At full rows,
$h_p>0=g_p$ precisely for $p\in F_s$. Every other full row
has $h_p=0$ or $h_p=g_p=2k$.

Assume $D_s>1$. Both $U,V$ have a nonzero valuation, so neither
is a Gaussian unit. The [mixed determinant](../four-prime-endpoints/README.md#2-a-square-from-the-two-mixed-pairs)
applies unchanged. Its two pair products cannot be real since this
would identify two absolute offsets. It gives $t\in\{\pm A,\pm B\}$
and a signed coordinate $v$ of $V$ such that
$(1-2tv/N)^2+4(t/N-v)^2$ is a square. Set
$$
 K=A^2-B^2,\quad M=9N^4+16K^2,\quad C_t=5N^2+8t^2-12Nt.
$$
On $E_s:Y^2=X(X^2-6N^2X+M)$ the extra point $R$ has
$X(R)=C_t(1+v)/(1-v)$. Write $T=(0,0)$ and take the marked
points with
$$
 X(P_A)=C_A(N+A)/(N-A),\quad Y(P_A)=2KX(P_A)/B,
$$
interchanging $A,B$ but retaining $K$ for $P_B$.
By the [independence and torsion argument](../four-prime-endpoints/README.md#4-independence-for-every-rational-circle-parameter),
$H=\langle P_A,P_B,T\rangle$ has rank two, contains all torsion
$\{O,T\}$ and has odd index in its saturation. Indeed its three
generators have independent images modulo squares, so
$H\cap 2E_s(\mathbb Q)=2H$.

It is convenient to use
$$
 I=2P_A+T,\qquad J=2P_B+T,\qquad Z=2R+T,\qquad
 H_0=\langle I,J\rangle .
$$
At $p\mid N$ the curve has good reduction since $p\ge5$,
$A^2\equiv-B^2\ne0$ and $M\equiv64A^4\pmod p$.
Write depth for the valuation of the formal parameter $-X/Y$
on the kernel of reduction, with infinite depth at the identity.
The depth of a nonzero formal point is $-v_p(X)/2$ and multiplication
by an integer $d\ne0$ adds $v_p(d)$ by the formal logarithm.

Direct duplication gives
$$
 X(2P_A)=N^2A^2/B^2,\qquad X(2P_B)=N^2B^2/A^2.
$$
Adding $T$ replaces $X$ by $M/X$, so both $I,J$ have depth $h_p$.
If $g=g_p>0$, then $v_p(v)=-g$ by the two opposite valuations
of $V$. Put $h=h_p$. We have
$$
 v_p(X(R)+C_t)=g,\qquad C_t^2-M=C_t(C_t-C_{-t})\equiv0\pmod {p^h}.
$$
Here $X(R)-C_t$ and $Y(R)$ are units since $X(R)\equiv-C_t$
and $C_t^2\equiv M\ne0$ modulo $p$. Thus
$$
 X(2R)=\frac{(X(R)^2-M)^2}{4Y(R)^2}
$$
gives $Z$ depth at least $\min(h,g)$, **exactly $g$ if $g<h$**.
Doubling again preserves depth, giving the same assertion for $4R$.

Suppose $R$ belongs to the saturation of $H$, and let $d$ be its
order modulo $H$. Then $d$ is odd and $dZ\in H_0$. Indeed,
writing $dR=aP_A+bP_B+cT$ gives $dZ-aI-bJ\in\{O,T\}$, and
reduction at any prime contributing to $D_s$ leaves only $O$.
Conversely $rZ\in H_0$ implies $2rR\in H$, hence $d\mid r$.
The depth calculation now gives
$$
 D_s\mid d,\qquad [H_0+\mathbb Z Z:H_0]=d.                       \tag{3}
$$
This step works even in higher rank if the extra point is dependent.

## 2. A height bound by averaging over a disk

Use the canonical height equal to half the limiting abscissa height.
On primitive coordinates $[x:z]$ put $B_0=\max(|x|,N^2|z|)$.
Under duplication the coordinates before cancellation are
$$
 (x^2-Mz^2)^2,\qquad 4xz(x^2-6N^2xz+Mz^2).
$$
The next maximum is at most $625B_0^4$, since $M\le25N^4$
and $x^2,Mz^2$ are nonnegative. The log of this maximum differs
from ordinary abscissa height by a bounded amount for the fixed curve.
Telescoping gives $\widehat h\le(\log B_0)/2+(\log625)/6$.
Using the two doubled abscissas in §1 yields
$$
 \widehat h(I),\widehat h(J)\le 2L+1.08.                       \tag{4}
$$
Also $j=-4(36N^4-3M)^3/(M^2K^2)$ gives
$h_{\rm Weil}(j)/12\le L+1.04$ since $|36N^4-3M|\le39N^4$.

Suppose a rank-two group $\Lambda$ lies in the formal subgroups
at some good primes of common depth at least $u_p$ at each,
and put $W=\sum u_p\log p>0.05$. It is torsion-free for the odd
primes used here. On its real span use $\|Q\|^2=\widehat h(Q)$.
For $r$ distinct elements $Q_i$ the [Baker–Petsche discrepancy
inequality, proof of Theorem 8, (33)–(35)](https://arxiv.org/pdf/math/0507228#page=13)
gives
$$
 \frac1{r^2}\sum_{i,j}\|Q_i-Q_j\|^2
 \ge \frac{r-1}{r} W-\frac{L+4.24+\tfrac12\log r}{r}.         \tag{5}
$$
In fact the good local intersection terms for distinct points
are at least $u_p\log p$, all other discrepancies are nonnegative
and the subtracted constant before bounding $j$ is
$h_{\rm Weil}(j)/12+16/5$. See also the
[application to the slope curves](../slope-obstruction/README.md#2-a-height-cost-for-a-common-formal-subgroup).

For any point $c$ of the Euclidean plane take all lattice points
with $2\|Q_i-c\|^2<W-0.05$. The left side of (5) is at most
$2\sum_i\|Q_i-c\|^2/r$, by centering at the mean. As
$\tfrac12\log r\le0.05r+0.66$, this proves
$$
 \sum_{Q\in\Lambda}(W-0.05-2\|Q-c\|^2)_+\le W+L+4.9,
$$
also for the empty disk. Integrate in $c$ over a fundamental
parallelogram. The translates tile the plane and the radial
integral is $\pi(W-0.05)^2/4$. Thus
$$
 \operatorname{area}(\Lambda)\ge
 \frac{\pi(W-0.05)^2}{4(W+L+4.9)}.                              \tag{6}
$$

For (2) use the kernel of reduction at 3. The reduction has
four points and $T$ reduces nontrivially. Thus the image of
the kernel in the free lattice has index at most two. In rank
two its area is at most $2(2L+1.08)/(4[E_s(\mathbb Q):H])$
by (4). Apply (6) with $W=\log3$. The same proof applies to
the saturation of $H$ in arbitrary rank.

## 3. How much of the index can disappear under reduction?

Continue under the dependence assumption of (3). For $q\in F_s$
let $b_q$ be the order of $Z$ modulo $q$ and $b$ their lcm.
All these orders divide $d$ by (3). Since $H_0$ reduces to zero
at these primes,
$$
 \Lambda_0=H_0+\mathbb Z bZ
$$
has index $d/b$ over $H_0$ and is formal at **all** primes of $N$.
This last fact uses $g_p>0$ everywhere else. For any $m\mid d/b$
take the intermediate lattice $\Lambda$ of index $m$ over $H_0$.
Every point in it has depth at least $h_p-v_p(m)$ since its
$m$-fold multiple is in $H_0$. In the following applications
$m=p$ or $p^2$ for a prime $p\mid D_s$, so $h_p\ge3$.
With $W=L-\log m$ and (4), (6) yields
$$
 m\le \frac{4(2L+1.08)(W+L+4.9)}{\pi(W-0.05)^2}.                \tag{7}
$$

First suppose $p^2\mid d/b$, and take $m=p^2$. For $p\ge13$
we have $W\ge\log p$, so $L\le3W$. Substituting this upper
bound and $W\ge\log13$ gives a right side below 51, impossible.
For $p=5$ either $N=125$ or $W\ge\log65$. Indeed the endpoint
exponent $h_5$ is 3 or at least 5, and a second prime is at
least 13. Substitution of $L=W+\log25$ and $W\ge\log65$ gives
a right side below 20. These upper estimates follow by dividing
each numerator factor by $W-0.05$ and using monotonicity.

At $N=125$ take $A=117,B=44$ up to signs and interchange by
Gaussian factorization. The following two reductions certify
that $H$ has no index factor 5 in its saturation. Write
$r=\#E_s(\mathbb F_l)/5$. The entries follow by substitution,
counting the quadratic residues and using the chord law.

| $l$ | $r$ | $rP_A$ | $rP_B$ |
|---|---:|---|---|
| 31 | 6 | $O$ | $(20,22)$ |
| 47 | 12 | $(16,46)$ | $(16,1)$ |

Any linear combination divisible by 5 must be killed by these
maps. Hence both coefficients are zero modulo 5. This contradicts
$5\mid d$.

We have shown $p^2\nmid d/b$ for all $p\mid D_s$. In particular
if $F_s$ is empty, (3) already contradicts dependence, since each
positive exponent in $D_s$ is at least two.

Suppose now $p\mid d/b$. Necessarily $p\mid b$, so there is a
full prime $q$ in direction $s$ with $p\mid b_q$, and $q^4\mid N$.
For $p\ge13$ take $m=p$ in (7). Then $W\ge2\log p+4\log 5$,
so $L\le 3W/2$. This gives a right side below 12,
again impossible. The remaining case is $p=5$.

## 4. A possible missing factor of five

Here $5\mid b_q$, so $q\ne5$. For any prime $q\mid N$, scaling
$X,Y$ by $A^2,A^3$ identifies the reduction with $E_0$.
The two primes $13,17$ give orders prime to 5 by substitution.
Hence $q\ge29$ and $L\ge\log(125\cdot29^4)>18$.

Take the lattice of index 5 over $H_0$ in §3. It contains
$G=(aI+b'J)/5$ for some nonzero line $[a:b']$ modulo 5.
We can use any representative of this line since we can multiply
$G$ and add elements of $H_0$. Here $W=L-\log5$.
For any nonzero $G$ in the lattice, (5) on $O,G,2G$ gives
$$
 4\widehat h(G)\ge2W-L-4.8.                                   \tag{8}
$$

There are six lines. For the two axes and $[1:-1]$ use
$\widehat h(G)\le(2L+1.8)/25$, contradicting (8) for $L>18$.
For the third bound, and for $[1:1]$, the chord and duplication
formulas with the ordinate signs of §1 give
$$
 X(I-J)=\frac{16A^2B^2}{N^2},\qquad
 X(I+J)=\frac{4A^2B^2(3N^4-8A^2B^2)^2}{N^6K^2}.
$$
For instance, substitute $A/N=(1-t^2)/(1+t^2)$,
$B/N=2t/(1+t^2)$ in the chord formula. The two abscissas
$X(P_A\mp P_B)/N^2$ are
$$
 \frac{(t^2-4t+5)(5t^2+4t+1)}{(1+t^2)^2}
 \quad\text{times}\quad
 1,\quad \frac{(t^2+2t-1)^2}{(t^2-2t-1)^2}
$$
respectively. Double and use $2T=O$.
The first displayed abscissa of $I-J$ has $B_0\le4N^4$ in §2.
For $[1:1]$, $I+J$ has depth $3h_l$ at every $l\mid N$.
Thus take $W=3L-\log5$ in (8) for the cyclic group of $G$.
This contradicts $\widehat h(G)\le4(2L+1.08)/25$.

For the other two lines take
$$
 G=(I\pm2J)/5,\qquad G'=(\mp2I+J)/5.
$$
Both lie in the lattice since their coefficient vectors are
proportional modulo 5. Their heights sum to
$(\widehat h(I)+\widehat h(J))/5$. On $O,G,G',G+G'$ the left
side of (5) is half this sum. Consequently
$$
 3(L-\log5)-L-4.94\le 2(4L+2.16)/5.
$$
This gives $L<26.6$, hence $N<4\cdot10^{11}$.

### Small reduction certificate

The entire finite calculation is [five.gp](five.gp), run with
PARI/GP 2.17.3 from the repository root.

~~~sh
gp -fq research/direction-index/five.gp
~~~

Since $125q^4\mid N$ and $5\mid\#E_0(\mathbb F_q)$, loop over
split primes $q\ge13$ with these size and order constraints.
Fix one Gaussian prime above 5 by conjugation and allow either
choice $u$ above $q$. Up to a unit all possibilities are
$$
 A+\mathrm i B=(2+\mathrm i)^6 u^8(a+\mathrm i b')^2,\qquad
 a>0,\ b'\ge0,\quad a^2+b'^2\le4\cdot10^{11}/(125q^4).
$$
Indeed coprimality puts all powers over each prime on one side,
and the norm is $N^2$. Multiplication by a unit or conjugation
preserves the curve and $H$. Retain only coprime coordinates.
For each remaining input and each good auxiliary prime $r$
used in the script, multiplication after reduction by
$\#E_s(\mathbb F_r)/5$ kills $5E_s(\mathbb Q)$. Test all six
projective coefficient pairs for $P_A,P_B$ as in §3. Each is
detected as nonzero for at least one such prime. The run gives

~~~
curves = 3530, last auxiliary prime = 269
~~~

Thus in every case $H$ is saturated at 5,
contrary to $5\mid d$. This finishes the occupied-direction proof.

## 5. A product obstruction

For each mixed pairing separately, either $P_A,P_B,R$ are
independent or
$$
 D_s\mid b\mid d\mid [H^{\rm sat}:H],
 \qquad \gcd(D_s,d/b)=1.                                      \tag{9}
$$
Indeed (3) and §§3–4 show that no prime of $D_s$ divides $d/b$.
The proof for the other mixed pairing follows by replacing $b$
in the offset list by $-b$ and exchanging $c,d$, as in the
[pairing table](../four-prime-endpoints/count.md#2-a-determinant-square-for-every-pair-of-directions).
The same $E_s,H$ work for both. In particular (9) implies (1).
Every $q\in F_s$ has $8\mid\#E_0(\mathbb F_q)$ since all
two-torsion is rational there and $2\bar P_A=\bar T$.
For any collection $S$ of rank-two endpoints, (1) and Hasse give
$$
 \prod_{s\in S}D_s
 \le\prod_{s\in S}\prod_{q\in F_s}\frac{(\sqrt q+1)^2}{8}.
$$
Each full prime occurs at most once. If **all** endpoints have
rank two and $B$ denotes the nonfull part of $e$, then the left
side for all endpoints is exactly $B^4$. Thus $B^4$ must be
smaller than the radical of the full part for $B>1$.
There is also a bound involving only $e$. Since $N\mid e^4$,
(2) gives $B^4\le C(4\log e)^{|S|}$ in this case, where $C(x)$
is the right side of (2) with $L=x$ and $|S|\le8$.
In particular $B=O((1+\log e)^4)$ if all endpoints have rank two.

## 6. Counting distinct rank jumps

The union of the endpoints and the full directions has at least
four elements. In the presence of a nonfull row it contains both
parities. If there are at most three elements, make a vertex of
the minority parity all positive by column switches. Each other
vertex is represented by a single minus. At least two columns
are then identical throughout. Every row is in the span of these
vertices, giving equal absolute offsets, impossible. With only
full rows the same count follows from the [endpoint rank
theorem](../endpoints/).

In the presence of a nonfull row all eight $U_s$ have a nonzero
valuation. They give distinct $j$-invariants. Indeed with
$z=M/N^4\in(9,25)$,
$$
 j=1728\frac{(z-12)^3}{z^2(z-9)}
$$
is strictly increasing, by differentiation. Equal $j$ forces the
same unordered absolute circle coordinates, hence equality up to
a unit and inversion. For two distinct directions this would give
a Gaussian column relation on one, two or three slots, with all
nonzero coefficients $\pm1$, by adding or subtracting the signs
and dividing by two. One or two slots would give a zero or
repeated absolute offset. On three slots this is the
[excluded relation 0111](../endpoints/README.md#5-the-three-active-angles)
(the half-angle argument there only uses the three phases).
Alternatively, if any row is full or strictly intermediate, the
three signed indices already cannot add to zero in that row.

Consequently, if there are $f$ full directions and at least one
nonfull row, at least $4-f$ distinct curves require rank at least
three. For $e$ supported on three primes, the
[low rank exclusion](../prime-support/edge-norm.md#4-low-rank)
forces Gaussian rank three. The [endpoint theorem](../endpoints/)
and [one-wide-row theorem](../one-wide-row/) together force at
least two strictly intermediate rows, so $f\le1$. Thus the endpoint
count alone gives three simultaneous rank jumps, or four if no row
is full.

## 7. A rank jump even away from the endpoints

Call a direction **unused** if it is neither an endpoint nor full.
Suppose $s$ is unused, and $p^k\parallel e$ is strictly intermediate
($0<n<k$) with nearer endpoint of parity **opposite** to $s$.
Let $N'$ be the denominator of $V$ for either mixed pairing,
and $L'=\log N'$. Then $E_s$ with the same definition as before
satisfies
$$
 \boxed{\quad N'\le N^3,\quad (p\ge13\ \text{or}\ L\ge10.2)
 \quad\Longrightarrow\quad \operatorname{rank}E_s(\mathbb Q)\ge3.\quad}       \tag{10}
$$
This criterion only needs one pairing satisfying the bound on $N'$.
We give a more general inequality below. No computer calculation is
needed here.

### A second local comparison

Choose the $ac,bd$ pairing, changing $b$ to $-b$ and exchanging
$c,d$ first if needed. Replace $Z_j$ by $\mathrm i Z_j^{-1}$
where $s_j=-1$. This preserves the imaginary part of $Z_j^2$,
so in these coordinates $s$ is all positive. It multiplies the
products by units, preserving $N,N'$ and the marked group.
Write $W_j=Z_j^2$ in these coordinates. Now $t=B$, $v=\Im V$.
Choose the place where $U$ has a pole of order $h=2k-n>n$.
One ordinary $W_j$ has a zero of order $2k$, two ordinary ones
have poles of that order, and the exceptional one has a pole
of order $2k-2n$. We have $g\ge h$.

Write $\ell$ for the formal logarithm and set $r=t/(Nv)$.
We claim that
$$
 \frac{\ell(Z)}{\ell(I)}\equiv\pm(4r-3)\pmod {p^{2h}},
 \qquad \frac{\ell(J)}{\ell(I)}\equiv-1\pmod {p^{2h}}.          \tag{11}
$$
For the second congruence use the depth $3h$ of $I+J$ in §4.
For the first put $z=1/v$, $X=X(R)=-C_t(1+z)/(1-z)$.
In the duplication formula one has
$$
 \frac{X^2-M}{X}=
 -\frac{4[-6Nt(1+z^2)+(5N^2+8t^2)z]}{1-z^2},\qquad
 \frac{Y^2}{X^2}=X-6N^2+M/X\equiv-16t^2\pmod {p^{2h}}.
$$
The second equality modulo $p^{2h}$ uses
$C_t-C_{-t}=-24Nt$ and $v_p(z)\ge h$.
It follows that $X(2R)=-N^2(4r-3+O(p^{2h}))^2(1+O(p^{2h}))$,
whereas $X(2P_A)=-N^2(1+O(p^{2h}))$.
The squared logarithm of a point of depth at least $h$ is its
reciprocal abscissa times $1+O(p^{2h})$, by the parameter
$-X/Y$ and the even integral series for the invariant differential
($p\ge5$). Apply this after translation by $T$ and take square
roots of the factors $1+O(p^{2h})$. This proves (11) even if
$4r-3$ is not a unit.

If $g>h$ then $g-h=2n$, so $v_p(r)=2n$. Otherwise $g=h$ and
$$
 r=\frac{U-U^{-1}}{V-V^{-1}}
 \equiv
 \begin{cases}
 W_b W_d& V\text{ has a pole},\\
 -W_a W_c& V\text{ has a zero}
 \end{cases}
 \pmod {p^{2h}}.
$$
The displayed pair consists of ordinary slots with opposite
orders. From $W_j-W_j^{-1}=2\mathrm i D_j$, with $D_j$ the
normalized offset, its displayed value is $-b/d$ or $-d/b$
in the first case, $a/c$ or $c/a$ in the second, to precision
$p^{4k}$ for the indicated product. The ratio has the following
value $r_0$ when the exceptional offset is set to zero.
Its difference from that value has valuation **exactly $2n$**.

| Exceptional slot | Possible ratio | $r_0$ |
|---|---|---|
| $a$ | $-b/d,-d/b$ | $1$ |
| $b$ | $a/c,c/a$ | $1$ |
| $c$ | $-b/d,-d/b$ | $1/2,2$ |
| $d$ | $a/c,c/a$ | $1/2,2$ |

Indeed the exceptional offset has valuation $-2k+2n$, the other
three have valuation $-2k$, and the linear forms in the table
have determinants $\pm1$ or $\pm2$. Set $r_0=0$ when $g>h$.
Since $2h>2n$, (11) gives a signed odd integer
$\kappa=\pm(4r_0-3)$ with
$$
 v_p\left(\ell(Z)/\ell(I)-\kappa\right)=2n,\qquad
 |\kappa|\in\{1,3,5\}.                                        \tag{12}
$$
For $p=5$ an exceptional edge is impossible since it would make
2 a square modulo 5 from the ordinary offsets, so $|\kappa|\le3$.

### A nonzero integer of controlled size

Assume dependence of $R$ on the marks. All of §1 up to (3)
applies with $D_s=1$, since the given strict row gives nonzero
valuations of $U,V$ and a prime where $I,J,Z$ are formal.
Write $dR=a_0P_A+b_0P_B+c_0T$, with $d$ the order modulo $H$.
Then $dZ=a_0 I+b_0 J$ and $a_0+b_0$ is odd, by reduction at $p$
as in §1. Now $g_l\ge h_l$ for all $l\mid N$, so
$\Lambda=H_0+\mathbb Z Z$ has $W=L$ in (6). From (11)–(12),
$$
 v_p(a_0-b_0-\kappa d)\ge 2n.
$$
If $p\nmid d$ it is exactly $2n$. To see that $p\nmid d$, (6)
and (4) give
$$
 d\le\frac{2L+1.08}{A_L},\qquad
 A_L=\frac{\pi(L-0.05)^2}{4(2L+4.9)} .                        \tag{13}
$$
For $p\ge13$, $L\ge3\log13$ gives $d<8$.
For $p=5$, $L\ge10.2$ gives $d<7$ but allows $d=5$.
In this latter case if $p\mid d$, both $a_0,b_0$ are units
modulo 5 with $a_0\equiv b_0\pmod5$, since a common factor
would contradict minimality of $d$ in the torsion-free lattice.
This is the line $[1:1]$ in §4. The point $(I+J)/5$ would be
formal at every prime of $N$, with total depth $3L-\log5$.
Inequality (8) contradicts $\widehat h((I+J)/5)\le4(2L+1.08)/25$
already at $L\ge10.2$. Thus $p\nmid d$ in both ranges.

The integer in question is therefore nonzero and even.
The determinants of $(Z,I+J)$ and $(I,J)$ in a basis of
$\Lambda$ have absolute values $|a_0-b_0|$ and $d$.
The abscissa of $R$ has $B_0\le50N^2N'$ in §2, giving
$\widehat h(Z)\le4L+2L'+12.13$. Bounding each determinant by
the product of lengths divided by the area gives
$$
 2p^{2n}\le
 \frac{\sqrt{(4L+2L'+12.13)(8L+4.32)}}{A_L}+|\kappa|d.          \tag{14}
$$
If $L'\le3L$, the first term is below 36 at $L\ge3\log13$
and below 32 at $L\ge10.2$, by dividing through by $L$ in the
length and area bounds. For $p\ge13$ this gives
$2p^{2n}<36+5\cdot8$, impossible. For $p=5$ oddness and
$p\nmid d$ give $d\le3$, again impossible since $32+3\cdot3<50$.
This proves (10).

## 8. Six simultaneous rank jumps with three primes

**Corollary.** For three distinct primes dividing $e$ and no
others, at least **six** of the eight curves have rank at least
three. This uses the earlier proposed exclusions cited in §6 and,
with a full prime, the [four-sign-pair theorem](../two-wide-full/).
With three distinct strictly intermediate nearer directions all
of one parity, the bound is **seven**.

For the proof call a vertex marked here if it is full or the
nearer endpoint of a strictly intermediate row. A midpoint marks
neither endpoint. For an unused $s$, the denominator $N'$ of any
**unmarked** mixed neighbor satisfies $N'\mid N^3$. Indeed at a
full row both orders are zero or both $2k$. At a nonfull row of
the same nearer parity we get $n,n$ if strictly intermediate,
and $g\le3h$ also at a midpoint. In the other parity,
$g\le2k+n\le3(2k-n)$. Each vertex has two different mixed
neighbors in its own parity, forming a four-cycle as in the
[pairing table](../four-prime-endpoints/count.md#2-a-determinant-square-for-every-pair-of-directions).
Thus if at most one vertex of a parity is marked, every unused
vertex there has a suitable neighbor. This argument works at
arbitrary support.

* With a full prime, the other two primes are strictly intermediate
  by §6. The four-sign-pair theorem makes the two nearer directions
  and the full direction distinct and of the same parity. The two
  nearer directions give jumps by §3. Every opposite-parity vertex
  gives a jump by §3 or (10), choosing a strictly intermediate
  prime at least 13.
* Without a full prime there are two or three strictly intermediate
  primes. At any unused vertex opposite a strict nearer direction
  the prime condition of (10) holds. Indeed if the strict prime is
  5, all three primes contribute to $N$, so
  $L\ge\log(125\cdot13\cdot17)>10.2$.
  If strict nearer vertices of both parities occur, a parity with
  at most one marked vertex gives four jumps by §3 and (10).
  The other parity gives four too if it has at most one marked
  vertex, and at least two by §3 otherwise.
* If all strictly intermediate nearer vertices have one parity
  and there is no full prime, the opposite parity gives four
  jumps. At least two endpoints occur in the nearer parity.
  Otherwise every row agrees with the unique such vertex on
  a common triple of nonzero slots, omitting the midpoint slot
  if one exists. This is the [coherent triple contradiction](../two-wide-full/README.md#1-four-columns).
  Those two endpoints give two more jumps by §3. Three distinct
  nearer vertices give three more.

These counts distinguish curves by §6. The separate
[three-intermediate sign exclusion](../repeated-directions/)
would force the seven-jump configuration whenever all three
rows are strictly intermediate. The six-jump lower bound does
not need that exclusion.

## 9. Why swapping the mixed pairing does not give a fourth point

There is a direct identity for the two mixed points of one
direction. Suppose there is a nonfull prime. Orient $s$ all
positive as in §7 and put
$$
 \alpha=A/N,\quad \beta=B/N,\quad
 V_1=Z_a Z_c/(Z_b Z_d),\qquad V_2=Z_a Z_d/(Z_b Z_c),
 \qquad x=\Im V_1,\quad y=\Re V_2 .
$$
The mixed constructions use $(t,v)=(B,x),(-A,y)$ respectively.
The change of phase signs above only changes each pair $(t,v)$
by simultaneous negation, as follows by substituting the powers
of $\mathrm i$ into the mixed formulas. Negating both replaces
the abscissa by $M/X$, i.e. adds $T$ up to sign.

The two new coordinates satisfy
$$
 (2\alpha x-2\beta y+3xy)^2=(1-x^2)(1-y^2).                    \tag{15}
$$
In fact let $r=Z_aZ_b$, $l=Z_a/Z_b$, $m=Z_c/Z_d$. Then the
four $W$'s are $rl,r/l,Um/r,U/(rm)$. Write $[z]=z-z^{-1}$.
The two offset identities give
$$
 (r-r^{-1})(l+l^{-1})=[Um/r],\qquad
 (r+r^{-1})(l-l^{-1})=[U/(rm)].
$$
The determinant in $r,r^{-1}$ vanishes. On substituting
$V_1=lm,V_2=l/m$ and dividing by $2\mathrm i$ this says
$2\alpha x-2\beta y+3xy+\Re V_1\Im V_2=0$, proving (15).

The discriminant in $y$ divided by four is
$(1-x^2)F(\beta,x)$ with $F(u,v)=(1-2uv)^2+4(u-v)^2$.
In $x$ it is $(1-y^2)F(-\alpha,y)$. Thus each projection,
keeping the signed square root $w$ of the corresponding quarter
discriminant, gives a birational map to $E_s$ by
$$
 X=C_t\frac{1+v}{1-v},\qquad Y=\frac{2C_t Nw}{(1-v)^2}.
$$
Indeed completing the square recovers the other variable
rationally, the quarter discriminant has four simple roots,
and the displayed transformation is invertible. At a grid these
are precisely the two mixed points up to ordinate signs.
Neither coordinate is $\pm1$ by the nonfull valuation.

On the smooth projective curve the maps differ by translation
and an origin-preserving automorphism of $E_s$ over $\mathbb Q$,
necessarily $\pm1$. The first map sends the point over $x=1$
to $O$. Here $y=-2\alpha/(3-2\beta)$ by (15), so the second
abscissa is
$$
 C_{-A}\frac{3-2\beta-2\alpha}{3-2\beta+2\alpha}
 =5N^2-8AB=\frac{M}{5N^2+8AB}=X(T+P_A-P_B)
$$
by the chord calculation in §4. In particular the two extra
points agree up to sign modulo $H$. Their two abscissas can
give different height bounds. They supply at most one new
independent point on a fixed curve.
