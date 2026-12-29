# A rank test on all 56 quartets containing the center

**Proposed computer-assisted proof, 2026-12-29. AI-generated and unrefereed.**
Use the nine labels in [coefficient order](reflected-progressions.md)
with $C=A+B$, $D=A-B$, primitive integer roots and
$$
 E=e^2,\quad H=\log E,\quad h=\gcd(A,B)>0,\qquad
 M=\max(|A|,|B|)/h<E/24.
$$
We use $H>40$ from the [completed scan through 500 million](../prime-support/center-relation-scan.md).
In fact $|A|,|B|,|A|+|B|$ are three distinct admissible offsets
forming a sum, and $500000000>\exp(20)$.

For $L=A,B,C,D$ write
$$
 d_L=\gcd(E,L),\qquad \rho_L=(\log d_L)/H,\qquad
 \Delta=E/(d_A d_B d_C d_D),\qquad \delta=(\log\Delta)/H .
$$
The four gcds are pairwise coprime. A prime of $E$ is odd and
cannot divide two different offsets by primitivity. Every exponent
in a gcd is even since a valuation below $v_p(E)$ equals that of
an entry. The five logarithmic shares sum to one.

For a quartet $I$ use the monic quartic of its labels, of which
one can be zero. There are two rational points $Q_\pm$ above
$X=\pm E$, using the grid and its reflection. Take any signs of
their ordinates. Each quartet contributes its elliptic rank
separately in [the slope Jacobian](README.md#rank-obstruction-at-every-height).

**Central test.** Suppose $I$ contains 0. Call an offset $L$
absent if neither $L$ nor $-L$ is a label of $I$. If
$$
                    \delta+\sum_{L\ {\rm absent}}\rho_L\ge0.21, \tag{1}
$$
then $Q_+,Q_-$ with origin the branch point at 0 are independent.
In particular $\Delta\ge E^{0.21}$ gives this result on **all 56**
quartets at once.

## 1. Height estimates for a pair

Use the [branch model](near-progression.md#1-a-local-condition-on-a-rank-one-quartet)
with any one label $\alpha$ as origin. Write the other three as
$\alpha+l,\alpha+m,\alpha+r$. The cubic has abscissa and roots
$$
 x=lm\,\frac{X-\alpha-r}{X-\alpha},\qquad 0,-m(r-l),-l(r-m).
$$
Divide $x$ by $h^2$, scaling the ordinate by $h^3$. For $Q_\pm$
the translated abscissas with denominator $X-\alpha$ have numerators
bounded by $32M^2 E$. Indeed each is a product of two of $l,m,r$
divided by $h^2$, times a difference $X-\lambda$ for one label.
The three differences between cubic roots are integers of absolute
value at most $16M^2$. Apply the
[duplication bound](pair-heights.md#1-height-comparison-on-an-integral-cubic)
and the Legendre formula. We have
$$
 2\widehat h(Q_\pm)\le\log(32M^2 E)+(\log9)/3<3H,\qquad
 h_{\rm Weil}(j)\le12\log M+\log(256\cdot384^3).
$$
For the second inequality use roots $0,u,v$ with
$u^2-uv+v^2=(u^2+v^2+(u-v)^2)/2\le384M^4$.

Suppose at primes $p\ge5$ in a nonempty set both points have formal
depths at least $b_p\ge1$ on integral monic cubics, allowing changes
of model over an extension. Write $U=\sum b_p\log p$.
If dependent they generate a torsion-free cyclic group on the
original rational model, say $Q_+=m_+G,\ Q_-=m_-G$.
Use [Baker–Petsche discrepancy on multiples](../slope-obstruction/README.md#2-a-height-cost-for-a-common-formal-subgroup)
with the present $j$ bound. For $2\le N\le17$ it gives
$$
 \widehat h(G)\ge\frac{6((N-1)U-1.09H)}{N(N^2-1)},\qquad
 (m_+^2+m_-^2)\widehat h(G)<3H.                              \tag{2}
$$
Indeed $h_{\rm Weil}(j)/12+16/5+(\log17)/2<1.09H$ for $H>40$.

| Lower bound on $2U/H$ | $N$ | Strict upper bound on $m_+^2+m_-^2$ |
| ---: | ---: | ---: |
| 0.21 | 17 | 4200 |
| 0.37 | 10 | 870 |
| 0.50 | 8 | 390 |
| 0.79 | 6 | 130 |

## 2. At the central branch

Use $\alpha=0$. Consider every $p\mid E$, writing
$w=v_p(E)$, $n=\max v_p(\lambda)$ over the three nonzero labels.
For $w>n$ put $j_p=w-n\ge2$. This gives
$$
      F=\prod_{w>n}p^{j_p}
        =\Delta\prod_{L\ {\rm absent}}d_L .
$$
At most two of $l,m,r$ are nonunits. Order them so that $r$
is a unit. If at most one is a nonunit, both cubic abscissas have
valuation $-j_p$. If there are two, they are opposite labels of
valuation $n$, and all the cubic roots are divisible by $p^n$.
Divide the abscissa by $p^n$, scaling the ordinate over an extension.
The same valuation $-j_p$ results and the model is integral.

In all cases the ratio of the two abscissas is $-1\bmod p^{j_p}$.
By the [formal logarithm comparison](../slope-obstruction/README.md#3-reflected-formal-points),
dependence would give
$$
                  F\mid m_+^2+m_-^2,\qquad U\ge(\log F)/2 .
$$
This contradicts the first line of (2) since (1) gives
$F\ge\exp(8.4)>4200$. This proves the test.

## 3. Away from the center with high offset valuations

Suppose now that a quartet avoids 0 and contains exactly one
of $L,-L$. Use that label as $\alpha$. Assume $d_L>1$ and
$$
       v_p(L)>v_p(E)\qquad\text{for every }p\mid d_L.          \tag{3}
$$
All three other labels are units at each such prime. The abscissas
have valuation $-w$ and ratio $-1\bmod p$ there. Thus if dependent,
$$
       \operatorname{rad}(d_L)\mid m_+^2+m_-^2,\qquad
                     2U/H\ge\rho_L.                           \tag{4}
$$
Here only precision one is needed, directly by the logarithm
expansion at depth $w/2\ge1$. We will use three consequences.

**An axis.** If $L=A$ and $\rho_A\ge0.79$, the points are
independent. In fact each prime power of $d_A$ is at most
$(4E)^{1/4}$ by [the sign divisibility](balanced-directions.md#2-divisibility).
That proof applies locally since $v_p(A)>v_p(E)$, regardless of
other primes of $E$. Hence at least three primes divide $d_A$,
and $5\cdot13\cdot17>130$ contradicts (4) and (2).
The same holds for $B$.

**A diagonal.** If $L=D$ and $\rho_D\ge0.50$, again the points
are independent. To see the prime count, the primes of $d_D$ are
$1\bmod8$. Both $A$ and $2A$ are nonzero squares there, and every
center prime is $1\bmod4$. Furthermore
$$
            p^{3w}\le2E\qquad(p\mid d_D).                      \tag{5}
$$
Here is a direct proof. Choose odd roots
$a^2=E+A,\ b^2=E-A,\ c^2=E+B,\ d^2=E-B$.
At the given prime put $n=v_p(A-B)>w$ and take signs making
$a\equiv c,\ b\equiv d\bmod p^n$. This is possible because all
four roots are units there. The integral vectors
$$
     P=\tfrac12(a+c,b+d),\qquad Q=\tfrac12(a-c,b-d)
$$
are orthogonal with $\|P\|^2+\|Q\|^2=2E$. Since $p^n\mid Q$,
we have $v_p(\|P\|^2)=w$. By orthogonality
$P_1^2\|Q\|^2=Q_2^2\|P\|^2$. The first coordinate of $P$
is a unit and $Q$ is nonzero, giving
$p^{2n+w}\le\|Q\|^2<2E$ and proving (5).

Already for $\rho_D\ge0.37$, (5) requires two primes since
$H>40$. Their product is at least $17\cdot41=697$.
For $\rho_D\ge0.50$ this suffices by the third line of (2).

**A particular pair.** For $\rho_D\ge0.37$ the same conclusion
holds for $0678$ and its reflection $0128$, with indices
[as in the progression table](reflected-progressions.md).
Indeed their first set of labels is $-C,D,A,C$. For $\alpha=D$
take $l=A-D=B,\ m=C-D=2B$. The abscissas at $\pm E$ are
twice nonzero rational squares by the formula in §1. Neither
point can be twice a rational point since the abscissa of a
double on this cubic is a square by duplication. Hence $m_+$
and $m_-$ are both odd. By (4) their squared sum is at least
$2\cdot697>870$, impossible by the second line of (2).
