# A prime bound from the two singleton directions

**Proposed proof, 2026-12-29. AI-generated and unrefereed.**

Use the two [six-prime models](six.md#2-statement-for-moving-weights)
above their effective thresholds. Write $H=\log e$, and pin **either**
repeated row $q_1$ of width $b$. Call the other row $q_2$. Equality
of entries below means equality of the two actual interior coordinates
in the displayed orientations, even if they occupy different slots.

**Theorem.** For effective absolute $C,A$ we have
$$
                         H\le C b^A p                         \tag{1}
$$
for each of the following rational primes $p$.

* Both primes at $q_1$, always.
* Both primes at $q_2$ if neither singleton is full.
* The prime at a full singleton, if present.
* **Every** center prime if the entries differ and neither
  singleton is full.

In particular, a repeated prime $\le H^{1-\epsilon}$ forces its
own width to be $\gg H^{\epsilon/A}$. In the last case this holds
for **both widths** as soon as any of the six primes is that small.
In the small-width alternative of the proof every nonfull singleton
and, for different entries, the other repeated row have widths
$\ge H/(C b^A)$. This last assertion includes an omission of the
zero-weight slot in the three-weight model.

The [previous width alternative](moving-geometry-widths.md) gives
a polynomial upper bound in $b$ on the logarithms of primes seen by
a pinned character. We use that character together with a second
character at each singleton to obtain (1), including for primes
invisible to the first character. A [companion argument](simultaneous-powers.md)
gives large common powers. The bounds still allow the primes
in (1) to grow faster than $H$.

## 1. The three characters

Throughout, $P(b)$ denotes a bound $C_0 b^{A_0}$ with effective
absolute constants that can increase finitely often. We may assume
$H$ larger than any such bounds needed below. Write
$\tau=(1-r_{q_1,o})/2=m/n$ in lowest terms, so $b\le n\le2b$.
In the paired case put the pinned omission in slot three and label
the singletons $s_1=s_+,s_2=s_-$. In the other case let $\sigma$
be the fourth sign at $q_1$, and use $s_1=s_\sigma,s_2=s_{-\sigma}$.
Use one-based indices throughout.

Take the following exponent vectors, writing $E_j$ for coordinate
vectors. As usual the switched $Z_j$ have modulus one.
$$
\begin{array}{c|ccc}
 & h & R & D\\ \hline
 \text{paired} &(m,m,n,n)& E_1-E_2 & E_1+E_4\\
 \text{three-weight} &(n,m,n-m,0)&E_2+E_3&E_2-\sigma E_4
\end{array}
$$
Thus $y=Z^h$ is $(Z_1Z_2)^m(Z_3Z_4)^n$ or
$(Z_1Z_3)^n(Z_2/Z_3)^m$, respectively. By the
[width alternative and its logarithmic consequence](moving-geometry-widths.md),
$$
              0<2h_{\rm abs}(y)\le P(b),\qquad \log H\le P(b).
                                                               \tag{2}
$$
All three vectors kill $q_1$. Also $R$ kills $q_2$ and has value
2 on both ideal singletons. The vectors $T_1=D,T_2=R-D$ kill
their respective ideal singletons and have value 2 on the other.
Each of $R,T_1,T_2$ is a signed sum of two different coordinate
vectors supported among the three ordinary slots of $q_1$.

At any prime seen by $y$ (nonzero valuation), $\log p\le P(b)$.
In fact for the integer pole row $M_p=k_p r_p$,
$$
                  |h\cdot M_p|\log p\le P(b).
$$
If the row has width $b_p$, then $k_p/b_p$ divides the integer
on the left before multiplication by $\log p$. Since each
$k_p\log p\gg H$, this gives $b_p\ge H/P(b)$ for seen primes.
The other repeated row is seen exactly when the entries differ.
A singleton with gap $g=k_p-\min_j |M_{pj}|>0$ in a slot $o$
has $|h\cdot M_p|=g h_o$.

There is one more case where the prime is small on the logarithmic
scale. If slot four of the three-weight model is omitted, the three
ordinary ratios at this singleton give
$$
                   v_p(y^4-2^a)\ge 2g,\qquad |a|\ll n
$$
for an integer $a$. Indeed $h$ kills the ideal sign row and
$h_4=0$, so $y$ is a monomial of ordinary oriented ratios.
Their squared leading terms are signed powers of two to precision
$2g$ by the [ordinary comparison](arithmetic-powers.md#1-a-fixed-odd-prime-divisor).
Here and below we use the appropriate split Gaussian place with
$v_p(p)=1$. The difference cannot vanish since $y$ has modulus one
and is a nonunit. Its height gives $g\log p\le P(b)$, and
$k_p/b_p$ divides $g$. This proves all the width assertions and
$$
              g\log p\le P(b)\quad\text{at both singletons}.  \tag{3}
$$

The only groups still allowed primes with logarithms greater than
$P(b)$ are $q_1$, also $q_2$ for equal entries, and any full
singleton. The last two possibilities cannot occur together.
For equal entries the two repeated equations force equal edge
weights in the paired case or fourth weight zero in the other.
A full singleton then gives exact model weights, already excluded
by [the six-prime result](six.md).

## 2. A local estimate with an algebraic target

We use the following direct consequence of
[Yu, *Linear forms in p-adic logarithms III*, §0.1, pp. 241–242](https://www.numdam.org/article/CM_1994__91_3_241_0.pdf#page=2).
Suppose $U=Z^v$ for a vector of bounded integer entries killing
every group still allowed large prime logarithms in §1. Suppose
$\beta\ne0$ has degree and absolute logarithmic height at most
$P(b)$ and belongs to $\mathbf Q_p$ in the chosen embedding, with
$$
          U\ne\beta,\qquad
          v_p(U/\beta-1)\log p\ge H/P(b).
                                                               \tag{4}
$$
Then $H\le p P(b)$.

Indeed assume $p\le H$. By Gaussian factorization $U/\beta$ is a
product of boundedly many algebraic numbers of heights $\le P(b)$
to integer exponents $O(H)$, using $\beta^{-1}$, a unit and
the ratios of Gaussian primes to their conjugates from the
remaining groups. The field has degree $\le P(b)$ and residue
degree **one** at this place since $p$ splits and $\beta\in
\mathbf Q_p$. Yu's bound for the valuation is $\le p P(b)$.
In detail the factor $p^{f_p}-1$ is $p-1$, the number of logarithms
is bounded, the auxiliary heights may all be taken $\le P(b)$
since $\log p\le\log H$, and the logarithm of the exponent bound
is $\le P(b)$ by (2). One can include a term with exponent zero
to have at least two numbers. The bound in §0.1 does not require
individual local units, which matters at the singleton primes.
Multiplying by $\log p$ proves the assertion.

## 3. Either repeated row

With no full singleton take $U=Z^{4R}$. It kills both repeated
rows. With a full singleton $s_i$ take $U=Z^{4T_i}$ and test
only $q_1$. In each case at the tested repeated row the two slots
are ordinary and the character before the fourth power is a
ratio of oriented ordinary roots or its inverse. Thus its fourth
power differs from some $\beta=2^a$ with bounded integer $a$
to order at least twice the actual gap. Equality is impossible
by modulus one and the nonzero order of $U$ at a singleton
where the exponent vector takes a nonzero ideal value.

The pinned gap fraction is at least $1/b$. The other gap
fraction is at least $1/(2b)$ by the
[power saving on the difference of the two entries](moving-geometry.md#5-conclusion)
and the standing assumption on $H$. This gives (4), proving
the repeated-prime claims.

## 4. A singleton and the leading equation

For a full singleton $s_i$, or either singleton when the entries
differ and neither singleton is full, take $U=Z^{T_i}$. It kills
every group still allowed large prime logarithms. Its height is
$\gg H$ by its order at the opposite singleton. The pole signs
$s$ at the tested singleton agree with the ideal signs. Write
$k=k_p$. In the following calculation the gap $g$ can be zero.

For $L_j$ the physical offset forms in the chosen slot order
write $D_j=L_j(a,b_{\rm off})$, where $b_{\rm off}$ denotes
the second offset. With $W_j=Z_j^{s_j}$ we have
$$
              W_j^2=2\mathrm i s_j D_j(1+\varepsilon_j),
              \qquad v_p(\varepsilon_j)\ge4(k-g).
$$
This follows directly from $Z_j^2-Z_j^{-2}=2\mathrm iD_j$.
For any vector $v$ killing $s$ put
$$
                  f_v=\prod_j(s_j L_j)^{s_j v_j}
$$
on the projective offset line. Then $Z^{2v}$ agrees with
$f_v$ at the actual direction to relative precision $4(k-g)$.
The function $f_{T_i}$ is a fractional linear coordinate, as it
is a signed ratio of distinct forms. Write
$$
                  f_h=F(f_{T_i})/G(f_{T_i})
$$
in lowest terms. Here $F,G$ are coprime integer polynomials of
degree $O(n)$ and logarithmic coefficient size $O(n)$, up to
an immaterial $O(n\log(2n))$ bound. Indeed each form can be
written in the two forms defining $f_{T_i}$ with fixed dyadic
coefficients. The powers sum to zero and the four forms have
distinct zeros. In particular $f_h$ is nonconstant.

It follows that
$$
                  v_p(F(U^2)-y^2 G(U^2))\ge4k-P(b).          \tag{5}
$$
For details, the two squared character values and their leading
substitutes have absolute valuations $\le P(b)$ by (2), (3)
and the vanishing on $s$. In substituting in the polynomials
the precision loss is at most the degree times this bound
plus $O(P(b))$. At the leading substitutes the equation is exact.

The polynomial $F(X^2)-y^2 G(X^2)$ is nonzero and has degree
and logarithmic height at most $P(b)$. Its value at $U$ is
nonzero by the univariate root bound and $h_{\rm abs}(U)\gg H$.
Factor over $\overline{\mathbf Q}_p$. All roots have degree
and height $\le P(b)$, so distinct ones have separation in
valuation at most $P(b)$ by the height of their difference.
The leading coefficient likewise has absolute valuation at most
$P(b)$. Thus (5) gives one root $\beta$ with
$v_p(U-\beta)\log p\ge H/P(b)$, using $p\le H$ as in §2.
It is nonzero by (3). Every local conjugate of this root is
equally close to $U\in\mathbf Q_p$, so by separation it belongs
to $\mathbf Q_p$, even if the polynomial has repeated roots.
Dividing by $\beta$ still gives (4). This finishes (1).
