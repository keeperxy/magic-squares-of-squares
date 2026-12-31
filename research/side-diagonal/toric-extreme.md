# Bounded slopes in either order for agreement of 1 and 3

**Proposed elementary proof, AI-generated and unrefereed.**

Use the [side and diagonal hypotheses](README.md#1-the-three-patterns)
with agreement of lines 1 and 3. Put $\tau=2n-1$, $\nu=2m-1$.

**Theorem.** If $2<\tau,\nu\le10^6$, then
$$
       \log_2(AB)<10^{1000},\qquad \log\log x<2316 .
$$
In particular there is no restriction on the ratio of these
slopes within the given range.

Use Case I of the [bounded-exponent argument](toric.md).
We change its first auxiliary polynomial to give the two primes
separate pole degrees. In the comparable range we retain its
original construction for the stronger specialization property.
The [section lemma](sections.md) and [polygon argument](polygon.md)
will apply without changing their numerical bounds.

## 1. The variables

Suppose $L_0=\log_2(AB)\ge10^{1000}$. By (2), (3) of the
[sign argument](README.md#2-two-ratios-and-a-signed-norm),
$B^2<A^\tau$ and $A^4<(100/41)B^\nu$, hence
$$
              \min(\log_2 A,\log_2 B)>L_0/600000 .              \tag{1}
$$
Use $Z,V,G$ and the places from (3), (4) of the
[bounded-exponent argument](toric.md#2-quartics-in-two-units).
Let
$$
                 X=Z,\qquad Y=VG,\qquad W=G .
$$
The quartic becomes
$$
             (1-X^2)(Y^2W^2-1)=W^2-6XYW+X^2Y^2.                \tag{2}
$$
The orders of $X,Y,W$ are $(1,0,-\tau)$ in units of $g$
at $p$ and $(1,\nu,0)$ in units of $h$ at $q$. The
conjugate places reverse the three orders. Each variable and
its inverse is bounded by $10^4$ at both real embeddings.

## 2. A separate pole degree for each prime

Suppose $\max(\tau,\nu)>\tfrac32\min(\tau,\nu)$. Take
$$
             a=16\cdot10^6,\quad b=\lceil a/\nu\rceil,
             \quad c=\lceil a/\tau\rceil .
$$
Use an integral Laurent polynomial $F$ supported on
$X^iY^jW^k$ with $|i|\le a$, $|j|\le b$, $|k|\le c$.
Retain only columns satisfying at least one of
$i<-a+2$, $j<-b+2$, $k<-c+2$. Their number is
$$
 (2a+1)(2b+1)(2c+1)-(2a-1)(2b-1)(2c-1)
                       =8(ab+ac+bc)+2.                          \tag{3}
$$
No nonzero combination of the retained columns is a Laurent
multiple of (2). Indeed the minima in each coordinate add under
multiplication. A multiplier would have minima at least
$-a,-b,-c$, respectively. Its lexicographically leading monomial
times $X^2Y^2W^2$ would give a leading term outside the retained
columns, since that is the leading monomial of (2).

Use the same formal branches as in
[§3 of the bounded-exponent argument](toric.md#3-the-first-laurent-polynomial).
With $U=(1-6ZV+Z^2V^2)/(1-Z^2)+V^2/U$, $U(0,0)=1$, they read
$$
 \begin{aligned}
  p:\quad &(Y,W)=\epsilon(\sqrt U,V^{-1}\sqrt U),\\
  q:\quad &(Y,W)=\iota(V/\sqrt U,1/\sqrt U),\quad\iota^2=-1 .
 \end{aligned}
$$
Use the actual sign at $p$ and separate $1,\iota$ at $q$.
At the conjugates apply the same rules to the inverses of all
variables. Kill all Laurent coefficients of weight less than one
on each branch for weights $(1,\tau)$ or $(1,\nu)$ on $Z,V$.
The exponents start no lower than $(-a,-c)$ or $(-a,-b)$,
respectively. By covering the shifted nonnegative lattice
points with unit squares the two sets at $p$ and four at $q$
cost at most
$$
 \frac{(a+2+\tau(c+1))^2}{\tau}+
 2\frac{(a+2+\nu(b+1))^2}{\nu}
 \le
 \frac{4a^2}{\tau}+\frac{8a^2}{\nu}+48a+16\tau+32\nu .
$$
Indeed each numerator before squaring is at most $2a+4w$
for the corresponding weight $w$. The last three terms sum
to at most $51a$, while $4a^2/\tau\ge64a$. Thus (3) exceeds
the number of conditions.

The row and column counts are below $10^{16}$ since $b,c\le a/2$.
The series coefficients used have total degree below $10^8$.
They come from $U^{r/2}$ with $|r|\le b+c\le a$. As before,
at degree $l$ their denominators divide $2^l$ and their
absolute values are at most $2^a64^l$ by the complex estimate
on the bidisk of radius $1/64$. Clearing by $2^{10^8}$ gives
integer entries of absolute value below $2^{10^9}$. Maximal
minors give a nonzero $F$ with coefficients of absolute value
below $2^{10^{26}}$. The real absolute values at the grid are
below $2^{10^{27}}$. The orders at both places over $p,q$
are at least $g,h$ respectively by the same convergence argument,
with integrality elsewhere. Hence $F$ vanishes by the norm.

Return to $Z,V,G$ and multiply by $Z^a V^b G^{b+c}$. The
resulting polynomial has degrees at most $2a,2b,2(b+c)$.
Its resultant $R(Z,V)$ against the quartic is nonzero.
Indeed the quartic is irreducible over $\mathbf Q(Z,V)$
as in §2 there, and primitive over the Laurent coefficient
ring since $1-Z^2$ and $1-6ZV+Z^2V^2$ are coprime.
Gauss's lemma and the invertible Laurent change of variables
would otherwise contradict the leading term argument.
The resultant vanishes at the grid. Its degrees satisfy
$$
       \deg_Z R\le8a+4(b+c)\le12a<10^9,\qquad
       \deg_V R\le8b+4(b+c)\le8a .
$$
The determinant has size at most $2a+4$, with only four rows
from $F$ and the remaining rows from the quartic. Even allowing
$10^{16}$ monomials per entry gives coefficient absolute values
below $2^{10^{32}}$.

## 3. Comparable slopes

For $2/3\le\tau/\nu\le3/2$ use (5) of the
[bounded-exponent argument](toric.md#3-the-first-laurent-polynomial)
with $b=32$, $a=\lceil32\tau\rceil$. For either weight $w$,
$a+4+w(b+3)\le35(\tau+w)$ since $\tau>2$. Thus the row count
is at most $35^2(4+25/3)\tau<16384\tau$, strictly below
the number of columns. Both counts are below $2\cdot10^{10}$.
The total series degree is below $10^8$, and as in §2 the
matrix can be cleared to integer entries below $2^{10^9}$
in absolute value. The maximal minor bound is $2^{10^{20}}$.

Apply the [common factor removal](weighted.md#3-common-factors-and-specialization)
as in Case I of the bounded-exponent argument. The univariate
substitution there gives degree at most $(2a+1)(2b+1)-1<10^{10}$,
so the resulting coefficient bound is $2^{10^{31}}$. Thus
the real values are below $2^{10^{32}}$, and the same norm
argument forces vanishing. Its resultant against the quartic
has degrees at most $8a+6<10^9$ and $8b+6=262$ in $Z,V$
respectively, and coefficient absolute values below $2^{10^{32}}$
by the determinant of size at most seven. It obeys the binomial
specialization condition (6) in the bounded-exponent argument.

## 4. The second polynomial

Both constructions give (7), (8) of the
[bounded-exponent argument](toric.md#4-a-rational-approximation-at-each-prime).
Indeed (1) suffices to ensure that the two exponent differences
are nonzero with opposite signs, with the approximated slopes
both above one. The denominators $U-u,v-w$ of $n_0,m_0$
are each at most $2\deg_V R\le256000000$. Thus
$$
   \min\left(\frac{2\log_2 A}{U-u},\frac{2\log_2 B}{v-w}\right)
                   > L_0/10^{14}.                              \tag{4}
$$

If $n_0=m_0$, the slopes differ by less than one by (1) and
(8) of that argument, so §3 applies. The binomial argument
from §4 there is unchanged. In its final norm comparison the
reduced denominator $d$ of $2n_0-1$ is at most $262$ by the
$V$-degree in §3, so $\log_2 A/(2d)>L_0/10^{14}$ by (1).

Otherwise §5 there gives the same monomial and estimates
(9)–(11), since the size limits on $U,u,v,w$ and the errors
(8) are unchanged. The exception of the [section lemma](sections.md)
would require $n_0=m_0$. Apply the [polygon argument](polygon.md)
using (4) for its estimate (2). All subsequent bounds are
unchanged. This contradicts $L_0\ge10^{1000}$. Finally
$n,m<500001$ gives
$\log\log x<\log(500001\cdot10^{1000}\log2)<2316$.
