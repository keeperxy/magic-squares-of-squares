# A single partial side has share below one sixth

**2026-12-31. Proposed computer-assisted proof, AI-generated and unrefereed.**

At a large coefficient corner $x=c$ or $d$ of a primitive magic
square of nine distinct positive squares, suppose $x=p^k q^\ell$
for two distinct primes. Assume that exactly one of its three
incident progressions has a nontrivial gcd, on a side, and that
this gcd is $G=p^g$.

**Exclusion.** The [two-exponent calculation](lifts.md) rules
out this entire case. It uses the following estimates together
with [a finite-place height bound](../single-height/).

**Theorem.** Under these assumptions,
$$
                       6g<k,\qquad G<10^6.
$$
There is no bound on the input primes or exponents. The proof uses
the [single-side restriction](../progression-extension/partial-side.md)
and a reciprocal approximation related to the
[two-side method](../paired-pade/). Removing the other prime power
from a trace-zero expression is what makes the bound independent of
$q^\ell$. A [rational cubic](height.md) then gives effective
finiteness, with $\log\log x<240000$. The
[half-trace numerator](square-trace.md) cannot be a square.
At $G=7$ a [Jacobi symbol argument](rotations.md) leaves just
two residue classes of the two exponents. An
[elliptic projection](seven.md) rules out both. A
[rank and reduction argument](classes.md) for the next 25
models then gives $71\le G<10^6$.
The [eight-gcd calculation](side-characters.md) also bounds each
of the five remaining progression gcds by $14G^2$ in either
orientation. A [related calculation](diagonal.md) treats a
single partial diagonal.

The [Padé argument](pade.md) gives the inequalities used in §3
and the uniform bound for $k>6g$. The [certificate](verify.py)
uses rational arithmetic for the polynomial identities and local
square residues for §4. Run it from the repository root with
Python 3.9 or newer.

~~~sh
python3 research/single-side/verify.py
~~~

## 1. A trace-zero square root supported at one prime

Put $P=p^k$, $Q=q^\ell$, $\lambda=1+\sqrt2$ and
$w_*=\sqrt2+\sqrt3$. Use the notation and factorization of
[the single-side argument](../progression-extension/partial-side.md#1-the-two-factors).
The index $b$ here denotes the partial side. The two primitive
lines are $i,j$, with $i$ matching the partial side at $p$.
For the indicated signs,
$$
 \begin{aligned}
 w_a&=(Z_a+\sqrt2 y_a)/x,\qquad Z_a=\pm z_a,\\
 w_i&=\sigma\tau,\qquad w_j=\sigma/\tau,\qquad w_b=\sigma\omega .
 \end{aligned}
$$
The three $w_a$ are positive of norm $-1$. The orders of $\tau$
are $\pm k$ over $p$, those of $\omega$ are $\pm(k-g)$ with the
same orientation, and both have no other finite support. We know
$p\ge7$, $p\equiv\pm1\bmod8$, $2g<k$ and $p^{7g-3k}<152$.

Write $\epsilon=1$ if $i$ is the remaining side and $-1$ if $i$
is the diagonal. Invert all three $w_a$ if necessary so that
$$
 t=w_i/w_b=\tau/\omega>1,\qquad T=w_i/w_j=\tau^2,\qquad s=\epsilon/t^2 .
$$
Each $w_a$ and its inverse is below $w_*$, and on the diagonal
below $\lambda$. Thus $T,T^{-1}<\lambda w_*$. For $\epsilon=-1$
also $t<\lambda w_*$. For $\epsilon=1$ the two side squares sum to
less than $2x^2$, giving
$t+t^{-1}\le 2+2(z_i^2+z_b^2)/x^2<6$. In either case
$$
              1<t<\lambda w_*,\qquad t+t^{-1},\ T+T^{-1}<8 .
$$

Define $U=w_b^2+\epsilon(w_i^2-w_j^2)-3$. Since
$w_a^2+w_a^{-2}=2+4z_a^2/x^2$, the corner identity gives
$\bar U=-U$. In particular $|U|<33$. We have
$$
 3+U=\sigma^2(T/t^2+\epsilon(T-T^{-1})),\qquad
 3-U=\sigma^{-2}(t^2/T-\epsilon(T-T^{-1})).
$$
Multiplication removes $\sigma$ and gives
$$
 \boxed{U^2=T^2(1+s)+6-s-s^{-1}+T^{-2}(1+s^{-1}).}             \tag{1}
$$
In particular $U$ is integral away from $p$.

At the pole of $t$ over $p$ use $v(p)=1$, so $v(s)=2g$ and
$v(T)=-2k$. Choose $\delta=\pm1$ so $\delta U/T$ reduces to one.
With the square root reducing to one, (1) then gives
$$
 \delta U=T\sqrt{1+s}+T^{-1}\left(-\frac1{2s}+O(1)\right).     \tag{2}
$$
Here $O(1)$ is integral at this place. Indeed the difference
of the squares in (2) before the correction is
$-s^{-1}+O(1)$, and $\delta U/T+\sqrt{1+s}=2+O(s)$ by (1).

## 2. The central ratio $k=3g$

Here $T=L t^6$ with $L=\lambda^{2m}$, since $T/t^6$ is a totally
positive unit. We have $L<8$ and
$$
 L^{-1}=t^6/T=t^4 w_i w_j/w_b^2<8^4\cdot8\cdot10<\lambda^{16}.
$$
Thus $-7\le m\le1$ and $\max(L,L^{-1})<230000$.
Take $J(s)=1+s/2-s^2/8$ and
$$
             V=16(\delta U-TJ(s)+T^{-1}J(1/s)).
$$
This is trace-zero. Equation (2) and the next coefficient $1/16$
of the square-root series give
$$
              V\equiv T s^3=\epsilon L \pmod{p^{2g}}
$$
at the chosen place. Indeed $T^{-1}s^{-2}$ has order $2g$.
This proves integrality at this place and hence at both by
conjugation. Integrality away from $p$ is immediate.

As $t^2/T=w_iw_j/w_b^2<80$ and $t^4/T<5120$, each difference
in $T J(s)-T^{-1}J(1/s)$ is bounded by the larger of its two
positive magnitudes. Thus
$|V|<16(33+8+40+640)<12000$.
The algebraic integer $V-\epsilon L$ has nonzero trace and norm
divisible by $G^2$. Consequently
$$
 G^2\le |\operatorname{Nm}(V-\epsilon L)|
 <(12000+1)(12000+230000)<54000^2 .                              \tag{3}
$$

## 3. The finite ranges

Let $r=k/g$. The following table uses (3) and the
[one-row bounds](pade.md#2-one-row). In the last column we count
the individual necessary integer square conditions of §4.

| Range | Necessary bounds | Padé rows $(d,a)$ | Conditions |
| --- | --- | --- | ---: |
| $2<r<3$ | $p^{k-2g}<1300$, $p^g<152p^{3(k-2g)}$ | $(1,1)$ | 2,992 |
| $r=3$ | $p^g<54000$ | (3) above | 33,686 |
| $3<r<4$ | $p^{4g-k}<1300$, $p^{k-3g}<18000$ | $(1,1),(2,1)$ | 1,652 |
| $4\le r\le5$, $r\ne9/2$ | $p^g<18000$ | $(2,1)$ | 25,588 |
| $r=9/2$ | $p^{g/2}<11000$ | $(2,0)$ | 8,158 |
| $5<r<6$ | $p^{k-4g}<6000000$ | $(3,1)$ | 402 |
| $r=6$ | $p^g<1000000$ | $(3,0)$ | 480,522 |

In particular $p<10^6$ in every row. In the sixth row $k-4g>g$
and $g\ge2$. For the first row $p\ge7$ gives $g\le3(k-2g)+2$.
The six other ranges are finite directly from their bounds.

## 4. A finite norm obstruction

For each split $p<10^6$ the certificate supplies a positive
norm-one generator $\alpha=(a+b\sqrt2)/p$ with coprime coordinates
and $1<a/p<3$. It uses $a=R^2+2S^2$, $b=2RS$,
$|R^2-2S^2|=p$ and checks coverage of the entire prime list.
Choose $\alpha$ or its inverse according to the orders of $t$.
Comparing orders and real signs gives
$$
             t=\alpha^g\lambda^{2e},\qquad
             T=\alpha^{2k}\lambda^{2m}.
$$
For each of these powers $\alpha^j\lambda^{2l}$ it suffices to
take $-j\le l\le j+1$. Indeed $\lambda^{-2}<\alpha<\lambda^2$,
so $l\ge j+2$ would give a value above $\lambda^4>8$. Also
$t>1$ gives $e\ge1-g$. If $m\le-2k-1$, then $g-2k<0$ implies
$$
       t/T=\alpha^{g-2k}\lambda^{2(e-m)}
         >\lambda^{2(g-2k+e-m)}\ge\lambda^4 ,
$$
contrary to $t/T=w_j/w_b<w_*^2<10$. Within these ranges the
script allows trace below nine and retains $t>1$.

Write $t=(u+v\sqrt2)/G$, $T=(A+B\sqrt2)/P^2$, and put
$$
 D=\frac{B(u^2+2v^2)-2Auv}{G^2}.
$$
This is the integral $\sqrt2$ coefficient of $P^2 T/t^2$
by the orders above $p$. Expanding (1) now gives
$$
                 P^4 U^2=8\big(P^4+B(B+\epsilon D)\big).
$$
Since $U$ is trace-zero, the bracket is a rational square and
hence an integer square. For every case in the table and both
signs it is a nonsquare modulo at least one odd prime at most 109.
This check uses neither $Q$ nor any candidate grid. The table is
therefore excluded. Together with the [uniform estimate](pade.md#3-three-rows)
this proves the theorem.
