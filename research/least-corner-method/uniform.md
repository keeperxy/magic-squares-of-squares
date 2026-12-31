# A uniform cofactor bound from seven roots

**2026-12-31. Proposed AI-generated proof, unrefereed.** The arithmetic
input is the explicit number-field abc inequality in the Sernau library
used in the [global height work](../global-height/README.md). The
argument here has not been formalized. It needs only seven roots and
uses neither the general-type surface nor a search.

Let $a<b<c<d$ be the four corner roots in coefficient order, with
$a,d$ opposite. Assume just
$$
   a^2+d^2=b^2+c^2,\qquad a^2+z^2=2y_z^2\quad(z=b,c,d)
$$
in positive integers of common gcd one. Write $G_z=\gcd(a,z,y_z)$.
All logarithms are natural.

**Theorem.** For *any* prime power $p^k\parallel a$, put $B=a/p^k$.
Then
$$
             \log d<4\cdot10^{12}\log B+2^{2^{10^{364}}}.       \tag{1}
$$
In particular the least prime-power corner has an **absolute** height
bound independent of its base and exponent. The exponent of the
cofactor in (1) is also independent of the removed prime. Compare the
[earlier estimate](../progression-descent/removing-primes.md).
Even for $B=1$ this bound is far too large to settle existence.

More generally put $B=a/\prod_{p\in S}p^{k_p}$, $k_p=v_p(a)$,
for any subset $S$ of the primes of $a$ with the following properties.

1. Two fixed lines have $p\nmid G_z$ for every $p\in S$.
2. After fixed individual sign choices for the three endpoints $z$,
   their ratios $z/y_z$ agree modulo each $p\in S$. At that prime
   cancel the common $p$-power in each line first and omit any line
   for which $p^{k_p}\mid G_z$.

The same bound (1) holds. Every singleton qualifies. In particular
there is no lower bound on the multiplicities in $S$.

## 1. Two applications of abc

Use $K=\mathbb Q(\sqrt2)$ and the absolute logarithmic height $h$.
For $X\in K\setminus\{0,1\}$ write
$$
 r(X)=\tfrac12\sum_{v(X)\ne0}\log Nv,\qquad
 E(X)=\tfrac12\sum_{v(1-X)>0}(v(1-X)-1)\log Nv
$$
over finite places with integral orders. Put
$$
 \eta=10^{-15},\qquad
 C=10+2^{2^{120^{160}(10^{15}+1)^2}} .
$$
We use
$$
                        E(X)\le r(X)+\eta h(X)+C .             \tag{2}
$$
Indeed [Sernau, explicit number-field abc][abc], with degree two,
discriminant 8 and $n=10^{15}-1$, bounds $h(X)$ by $1+\eta$ times
the sum of the absolute logarithmic radical and $\log\sqrt8$, plus
$C-10$. The radical is at most
$r(X)+h(1-X)-E(X)$ by the numerator of $1-X$.
Use $h(1-X)\le h(X)+\log2$ and rearrange. See also the
[MIT verification record][mit] for the exact formal statements.

Write $q=3+2\sqrt2$, $s_b=s_c=1$, $s_d=-1$, and
$$
 w_z=(z+\sqrt2 y_z)/a,\quad M=\log w_d,\quad
 \Delta=\log(w_d/w_b),\quad A=\log a,\quad L=\log B .
$$
The [least-entry theorem](../progression-descent/least-entry.md)
gives $d^2<a^7$, so $M<5A/2+1$. Each $w_z$ has norm $-1$.
The seven roots are odd by primitivity and the midpoint equations.
An odd prime of $a$ divides at most one $G_z$, since divisibility
of two would force all seven roots to vanish modulo that prime.
Hence each such prime splits in $K$ by a primitive midpoint equation,
and is at least 7. At $p\mid a$, put $g_{zp}=v_p(G_z)$ and
$g_p=\max_z g_{zp}$. The two orders of $w_z$ are
$\pm(k_p-g_{zp})$ by its norm after cancelling $p^{g_{zp}}$.

By hypothesis 2 we can fix $W_z=w_z$ or $w_z^{-1}$ so that at
one place $P$ per $p\in S$ the three orders are $-k_p+g_{zp}$.
Indeed inverting negates the endpoint in the Pell expression.
Inverting all three and interchanging the chosen places if needed,
at least two $W_z$ are the original positive-endpoint $w_z$.
For any such choices
$$
                  F=\sum_z s_z W_z^2,\qquad F+\bar F=6 .       \tag{3}
$$
This follows from $w_z^2+w_z^{-2}=2+4z^2/a^2$ and the corner equation.
At a chosen place $\bar F$ is integral, so $F$ is integral there
as well. Thus $B^2F$ is integral in $K$. Set
$$
       G=\prod_{p\in S}p^{g_p},\qquad H=\log G,\qquad
       D=B^2G,\qquad J=\log D=2L+H.
$$
Every ratio $W_i/W_j$ has norm one and becomes integral on
multiplication by $D$, by the orders above. Its inverse does too.

**The exceptional line gcd.** Take the two fixed indices $i,j$
of hypothesis 1. For $X=-s_i s_j(W_i/W_j)^2$ we have $r(X)\le L$.
Neither $X=0$ nor $X=1$ is possible by positivity and distinctness
of the original $w_z>1$. At $P$ the sum $s_iW_i^2+s_jW_j^2$ has
order at least $-2k_p+2g_p$ by (3) and the third term. Therefore
$1-X$ has order at least $2g_p$. The same holds at the conjugate
place since $\bar X=1/X$. This gives $E(X)\ge H$.
At either embedding the logarithm of the absolute value of a ratio
is bounded in magnitude by $2M$, and a denominator $a^2$ suffices
for the ratio at finite places. Since its norm is one,
$h(X)\le 2M+2A$. Thus
$$
                     H\le L+\eta(7A+2)+C .                    \tag{4}
$$

**The gap of the real sizes.** Now choose $i,j$ with
$W_i=w_i,W_j=w_j$, and let $o$ be the remaining index. Put
$$
 U=W_i/W_j,\quad C_1=-s_o(s_i U^2+s_j),\quad
 X=C_1(W_j/W_o)^2 .
$$
Here $C_1\ne0$ and $1-X=s_o F/W_o^2\ne0$ by (3).
At $P$ the latter has order at least $2(k_p-g_{op})$, whence
$$
              E(X)\ge (A-L)/2-H .
$$
Indeed $(2k_p-2g_{op}-1)/2\ge k_p/2-g_p$.
If $g_p=0$, $X$ is a unit at $P$, and so is $C_1$. Since
$\bar C_1=\pm C_1/U^2$, both are units at the conjugate place too.
Outside the primes of $a$, only numerator primes of $C_1$ can
contribute to $r(X)$. Consequently
$$
 r(X)\le L+H+h(C_1),\quad
 h(C_1)\le\Delta+J+\log2,\quad h(X)\le10A+4 .
$$
For the second estimate use $2h(U)\le\Delta+J$, by the norm one,
the two opposite orders at each split prime and the denominator $D$.
For the last one use $J\le2A$, $\Delta<A/2$ by the
[large-pair estimate](../progression-descent/least-entry.md#3-comparing-the-large-corners)
with $T=a$ (in particular $d^2<ab^2/2$), and
$2h(W_j/W_o)\le2M+2A$. Substitution in (2) gives
$$
            A/2\le\Delta+3.5L+3H+\eta(10A+4)+C+1 .             \tag{5}
$$

## 2. A Laurent square with small denominators

Suppose for a contradiction that $A>10^{12}(L+C)$. Equations
(4) and (5) imply
$$
                 J+10<10^{-10}A,\qquad \Delta>0.49A .           \tag{6}
$$
The two large $W_c,W_d$ cannot both have the positive endpoint.
Indeed $0<w_d^2-w_c^2<w_b^2$ by (3) with the original endpoints,
so $0<1-w_c/w_d<\exp(-2\Delta)$. Its conjugate has magnitude
below one since $w_d/w_c<\sqrt2$. A denominator $D$ for the ratio
would contradict the nonzero norm bound $D^{-2}$.

Thus $W_b=w_b$, one large index $j$ has $W_j=w_j$, and the
other large index $o$ has $W_o=w_o^{-1}$. Put
$$
 u=w_b/w_j,\qquad v=w_j w_o,\qquad \sigma=s_j=-s_o,
 \qquad s=-\log u,\quad t=\log v .
$$
Both $u,v$ and their inverses have denominator dividing $D$. We have
$$
 s>0.48A,\qquad 2<t/s<11,\qquad vu^2=w_b^2 w_o/w_j>4,           \tag{7}
$$
by $w_d/w_c<\sqrt2$, $w_b>1+\sqrt2$ and $t\le 2M$.
Choose $Z=\pm(F-3)>0$ at the real embedding. It is anti-invariant,
$\bar Z=-Z$, and $DZ$ is integral. Taking the norm in
$F=\sigma w_j^2(1+\sigma u^2-v^{-2})$ gives
$$
 Z^2=P(u,v):=(1+\sigma u^2)v^2+(1+\sigma u^{-2})v^{-2}
                      +6-\sigma(u^2+u^{-2}).                  \tag{8}
$$
For $m=\lfloor t/(2s)\rfloor\in\{1,\ldots,5\}$ put
$c_r=\binom{1/2}{r}\sigma^r$. Then
$$
 Z=T(u,v)+I,\quad
 T(u,v)=\sum_{r=0}^m c_r(vu^{2r}-v^{-1}u^{-2r}),\quad
 |I|<20,\quad \bar I=-I,\quad 2^{10}D^{11} I\in\mathbb Z[\sqrt2].
                                                                    \tag{9}
$$
Indeed $u<1/2$, so by subtracting squares in (8) the difference
from $v\sqrt{1+\sigma u^2}$ is less than $20/(vu^2)<5$.
The binomial tail costs at most $2vu^{2m+2}\le2$. Each of the
at most six inverse monomials has magnitude at most one. The
denominator and conjugation assertions follow term by term.

## 3. The square holds on a full line of exponents

Form $Q=(T+I)^2-P$ with $I$ fixed. Its exponent pairs $(i,j')$
lie in $[-20,20]\times[-2,2]$. Its coefficients have magnitude
below 2000 at both embeddings by (9), and multiplication by
$2^{20}D^{22}$ makes them integral. Multiplication by
$2^{20}D^{44}$ therefore makes the evaluated terms integral.

Order the nonzero terms by weight $-is+j't$ and cut at all gaps
larger than $200(J+1)$. Every resulting group sums to zero.
Indeed, at a cut with smallest upper weight $e$, the conjugate of
the upper sum is bounded by $C_2\exp(-e)$ where $C_2=205\cdot2000$.
By the norm, if nonzero the upper sum has magnitude at least
$$
             2^{-40}D^{-88}\exp(e)/C_2 .
$$
This exceeds the lower sum bound $C_2\exp(e-200(J+1))$,
contrary to $Q(u,v)=0$. Taking differences proves the claim.

Any difference $(i,j')$ of consecutive exponent pairs within
a group satisfies $|-is+j't|\le200(J+1)$. Such a nonzero
difference has $0<|j'|\le4$ by (6) and (7). Any two have
determinant bounded by $1600(J+1)/s<1$, so all are collinear.
Choose coprime positive integers $n,k$ with $k/n=i/j'$ for such
a difference. We have $n\le4$ and $2m\le k/n\le2m+2$, since the
distance to $t/s$ is below $1/10$. If there are no differences,
every group is a singleton and $Q$ is zero identically, so take
$n=1,k=2m+1$. Every group now scales as one monomial upon replacing
$u,v$ by $uX^n,vX^{-k}$. Thus
$$
                 (T(uX^n,vX^{-k})+I)^2=P(uX^n,vX^{-k})        \tag{10}
$$
identically. This step uses the same separation principle as the
[two-match argument](../progression-descent/match-lifting.md).

## 4. Excluding every identity

Write $U=uX^n$, $V=vX^{-k}$ in this section only, and
$S=T(U,V)+I$. At zero it has leading term $V$ by the bounds on
$k/n$. The coefficient at exponent $r$ is the negative conjugate
of the coefficient at $-r$, by (9).

First let $k>2n$. The Laurent expansion of the positive-leading
square root in (10) gives
$$
 S=V\sqrt{1+\sigma U^2}-\frac{\sigma}{2VU^2}+O(X^k).           \tag{11}
$$
Indeed the correction to $V^2(1+\sigma U^2)$ in (8) is
$-\sigma U^{-2}+O(1)$. The next error after the linear correction
is $O(X^{3k-4n})=O(X^k)$, and expanding the reciprocal square
root in that correction costs $O(X^k)$ as well.

* If $k=2hn$ with $h\ge2$, the constant coefficient in (11) is
  $c_hvu^{2h}$. Its norm is strictly positive, impossible for
  an anti-invariant constant coefficient.
* If $2n<k<4n$, the negative terms are exactly $V+c_1VU^2$.
  There is no constant. Hence the positive terms must be
  $-V^{-1}-c_1/(VU^2)$. But (11) also requires the nonzero term
  $c_2VU^4$ of order $4n-k<k$, even if its exponent coincides with
  the displayed correction. This is impossible.
* Otherwise write $k=2hn+r$ with $h\ge2$, $0<r<2n$. The last
  negative term is $c_h VU^{2h}$. Thus the first positive term
  has order $r$ and coefficient $-c_h/(vu^{2h})$. By (11) that
  term has order $2n-r$ and coefficient $c_{h+1}vu^{2h+2}$,
  since $k-2n>2n$. Hence $v^2u^{4h+2}=-c_h/c_{h+1}$. The left
  side has norm one, but the rational right side has magnitude
  greater than one.

Finally suppose $k=2n$. The only possible form is $S=V-V^{-1}+C_3$
with $C_3$ constant, by the leading term and (9). Comparing constant
and $X^{-2n}$ coefficients gives
$$
 C_3^2=8,\qquad 2C_3=\sigma(vu^2-1/(vu^2)).
$$
Since $vu^2>4$, this requires $vu^2=q$. In fact $vu^2>q$.
To see this, the function
$(z+\sqrt{1+z^2})^2/z=2z+1/z+2\sqrt{1+z^2}$ is increasing
for $z\ge1$, so $w_b^2/q>b/a$. Also
$w_j/w_o\le w_d/w_c<d/c<b/a$ by $d^2-c^2=b^2-a^2$.
This excludes the last identity.

Therefore $A\le10^{12}(L+C)$. The seven-root bound $d^2<a^7$
and $120^{160}(10^{15}+1)^2<10^{363}$ give (1).

## Limits

The constant in (1) is impractical. This proof gives no contradiction
when $B=1$ below that constant. For a general least root the prime
powers need not share fixed signs or a fixed exceptional line, so
the bound cannot simply be iterated to remove them all.

[abc]: https://github.com/lsernau/abc-lean/blob/6b1a33c1a32933e35fb9584b09ac00f74f4eea16/src/Theorems/AbcNumberField.lean#L47-L60
[mit]: https://math.mit.edu/~drew/abc-lean/#L174
