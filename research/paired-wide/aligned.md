# Two aligned ranges with different exceptions at the two primes

**Proposed computer-assisted proof, 2026-12-27. AI-generated and
unrefereed.** The finite bounds use only exact integer and rational
arithmetic. No bound on a center prime, its multiplicity or a weight
is assumed.

Consider a primitive magic square of nine distinct positive squares
with a Gaussian valuation relation of coprime absolute weights $m,m$
on the corners and $n,n$ on the edges. Suppose $m$ is even and $n$
is odd. Write $M=\min(m,n)$ and $N=\max(m,n)$.

**Theorem.** Suppose precisely two center primes have nonfull rows
and their exceptions are in different columns. Then
$$
                     4n/9 < m < 6n.
$$
The full primes can occur in either or both directions in any
numbers. In particular, subject to the [paired reduction](README.md),
outside this interval a relation of the specified parity and placement
would require **at least five center primes**.

The [paired determinant][pairs] is due to Christopher D. Long.
His [interval calculation][intervals] uses the same sign of a square
root at every pole. Here his root has **opposite** signs at the two
primes. We split its square into two factors following the [separate
square argument][separate]. One of the new roots has a common sign.
The approximants use an Euler operator as in the [one-row
construction][one]. Their determinant here is constant.

## 1. The underlying phase and its denominator

Individual column inversions make the coefficients positive. As in
the [paired reduction][reduction] the two light columns have the
same sign at a nonfull prime. If the center exponent there is $k b_p$,
where $k=N/\gcd(N,2)$, orient the row so the two light entries
are $k b_p$. The heavy entries are $-k b_p$ and
$(1-2M/N)k b_p$ in some order. A full row has opposite signs
within each weight pair.

Use square phases with real part $1\bmod 4$ as in the
[Gaussian normalization][normal]. This convention can be enforced
by negative conjugation, which preserves the imaginary part, and
is preserved by inversion. Orient $\pi_p$ over each nonfull prime
so that the light phases have poles at $\bar\pi_p$. Set
$$
 d=2/\gcd(N,2),\quad
 \beta=\prod_{p\ \mathrm{nonfull}}\pi_p^{d b_p},\quad
 L=\beta\bar\beta,\quad
 \xi=\beta/\bar\beta,\qquad q=\xi^2 .
$$
The light pair product is $q^N$, the heavy product $q^{-M}$.
Indeed the valuations agree and the phases are $1\bmod4$, which
fixes the Gaussian unit. The phase $q$ has infinite order, real
part $z\equiv1\bmod32$ and imaginary part $0\bmod8$. These
congruences follow by taking the fourth power of a Gaussian integer
of odd norm and dividing by its squared norm. Over each $p\mid L$
the pole order of $q$ is $2v_p(L)$.

We will use
$$
 L\ge L_0,\qquad
 L_0=\begin{cases}
 (73\cdot89)^2 & n=N,\\
 205 & m=N .
 \end{cases}                                                    \tag{1}
$$

To see this, at a nonfull prime orient the three ordinary phases
to have poles. Their ratios reduce to the ratios of the corresponding
ordinary offsets, up to fixed signs from the inversions. This follows
by using $2iD=W-W^{-1}$ for an offset in center-one units and
multiplying by $e^2$. The exceptional integer offset vanishes
modulo $p$, and the ordinary ones are units. In these phase ratios
a difference of even parity in any other row contributes a fourth
power, by Gaussian factorization. This applies to every full row.

* If $n=N$, the exceptions are edges. At either prime the ordinary
  multipliers have magnitudes $1,1,2$. Every index difference
  at the other nonfull prime is even since $d=2$. As the ordinary
  offsets are squares modulo $p$ and $p\equiv1\bmod4$, we have
  $p\equiv1\bmod8$. Thus $-1$ is a fourth power and so is 2.
  The two smallest possible primes are 73 and 89.
* If $m=N$, the exceptions are corners. The light edge ratio is
  a fourth power at both primes. Its prescribed signs are opposite
  since the two edges are equal at one corner exception and opposite
  at the other. The inversions to orient the light columns are the
  same at both primes. Thus at least one prime is $1\bmod8$.
  Below 205 the only remaining product of powers of two distinct
  split primes is $5\cdot17$. At 17 compare the ordinary heavy
  phase to either light phase, after orienting their poles.
  The difference at 5 is odd since $d=1$, $M$ odd and $b_5=1$.
  Thus $(\pi_5/\bar\pi_5)^2$ to an odd power must be a fourth
  power, since the prescribed ratio is $\pm1$ and the other
  contributions are fourth powers. But $\pi_5/\bar\pi_5=\pi_5^2/5$
  reduces to a nonsquare because 5 is a nonsquare modulo 17.
  This proves (1).

## 2. Two rational squares

Write $c_j=\Re q^j$ and $s_j=\Im q^j$. The signed corner and edge
cosines in Long's test are $x=\pm c_n$ and $y=\pm c_m$. More explicitly,
in each pair the relative sign of the inversions multiplies the
cosine of its product. Put $u=1-x^2$, $v=1-y^2$. With corner offsets
$a,b$ in center-one units, the equations are
$$
 a^2+2xab+b^2=u,\qquad 2(1+y)a^2+2(1-y)b^2=v .
$$
Eliminating the common value after division by $u,v$ gives
$K+2Jt+Ht^2=0$, where
$$
 t=b/a,\quad K=v-2u(1+y),\quad J=vx,\quad H=v-2u(1-y).
$$
It follows by expansion that
$$
 W=\frac{Ht+J}{s_n s_m}=-\frac{K/t+J}{s_n s_m},
 \qquad W^2=4c_n^2-s_m^2 .
$$

At the chosen poles of $q$ evaluate the leading coefficient of
$W/q^N$ in the residue field. If $n=N$, $y/x$ reduces to zero
and $t$ reduces to $1$ or $-1$ according to the exceptional edge.
The term $Ht$ dominates with leading term $-2x^2yt$.
If $m=N$, $x/y$ reduces to zero. At an exception at $b$ use the
first expression for $W$ and at an exception at $a$ the second.
In these expressions $Ht/J$ or $K/(tJ)$ respectively reduces
to zero, since $H/J,K/J$ are integral there. In either placement
the leading coefficients are opposite at the two primes, using
$s_j/q^j\equiv1/(2i)$ and $c_j/q^j\equiv1/2$ at both.

In fact the two rationals
$$
             F_\epsilon=(c_n+\epsilon s_m/2)/z,\qquad
             \epsilon=\pm1                                      \tag{2}
$$
are squares. Both are $1\bmod4$ at 2 and their product is a square.
At odd primes outside $L$, $c_n,s_m$ generate the same ideal locally
as $z$. In the Laurent ring these three functions are unit multiples
of $(q^2)^n+1,(q^2)^m-1,q^2+1$ respectively. The last divides
both others by parity. For the reverse inclusion take integers
$r,s$ with $rn+sm=1$, so $r$ is odd. Reducing the monomial
$(q^2)^{rn+sm}$ modulo the first two functions gives $-1$.
Consequently (2) is integral and the two values are coprime
there. At $p\mid L$ their valuations are even because the distinct
pole orders are even. Thus both values are positive rational
squares, with the sign fixed by their residue modulo four.

For a root of $F_\epsilon$, the leading coefficient relative to
$\xi^{N-1}$ at a chosen pole is one of $\pm c$, where
$$
     c=1\quad(n=N),\qquad c=(1-\epsilon i)/2\quad(m=N).
$$
Indeed $c^2$ is the leading coefficient in (2) relative to $q^{N-1}$.
The product of the two roots is $\pm W/(2z)$, with opposite leading
signs at the two primes. Thus **exactly one** of the two roots has
the same sign at both chosen poles. Use that $\epsilon$ and choose
its root $R$ with leading coefficient $c$ at both. The proof from
this point only requires this common sign.

## 3. The approximation problem

Put $H=(N-1)/2$ from now on, $g=N-M$ and $t=q^{-1}$. Interpret
$t^{1/2}=\xi^{-1}$. At a chosen pole over $p\mid L$ measure orders
in units of $2v_p(L)$, so $t$ has order one. Write $O_p(j)$ for
order at least $j$. For $F(t)=(1+t^2)^{-1/2}$ with constant term one,
$$
 R=c\,t^{-H}F(t)+O_p(g-H).                                      \tag{3}
$$
In (2) the numerator after removing its leading term has relative
error of order at least $g$, and $z=(1+t^2)/(2t)$. This proves
(3) by factoring the difference of squares. The binomial coefficients
are dyadic, and the leading sign has just been fixed. The conjugate
places have the conjugate expansion in $t^{-1}$.

On the complex unit circle,
$$
 |R|^2\le n+m/2.
$$
Indeed $|c_n/z|\le n$ and $|s_m/z|\le m$ by the geometric series
after division by $q^2+1$. In the excluded ranges this gives
$|R/c|\le\sqrt{3N/2}$. The number $1/c$ is a Gaussian integer.

Choose integers $\ell\ge1,\ J\ge\ell$ and put
$$
 r=2\ell,\quad b=2J-r,\qquad
 \kappa=\min(H-b,\ b+2\ell-H,\ g-H-r)>0 .
$$
We will use three triples of Laurent polynomials $A,B,D$ with
integer coefficients such that
$$
 \begin{split}
 \operatorname{supp} A&\subset[-r,r],\quad
 \operatorname{supp} B\subset[-r,b],\quad
 \operatorname{supp} D\subset[-b,r],\\
 AF(t)-B&=O(t^{b+2\ell})\quad(t\to0),\\
 AF(1/t)-D&=O(t^{-b-2\ell})\quad(t\to\infty).
 \end{split}                                                     \tag{4}
$$
Then the Gaussian rational
$$
 E=A(t)R/c-t^{-H}B(t)-(\bar c/c)t^H D(t)
$$
belongs to $L^{2\kappa}\mathbf Z[i]$. At the chosen poles this
follows from (3) and (4). At the other places over $L$ conjugate
(3) and use the second approximation. All other primes see integral
values by (2). Here $2\kappa$ is an integer. In particular
$$
    \sqrt{3N/2}\,\|A\|_1+\|B\|_1+\|D\|_1 < L_0^{2\kappa}          \tag{5}
$$
forces $E=0$, where the norm denotes the sum of absolute coefficients.

## 4. A constant determinant

Set $h=\ell-1$, $\delta=t\,d/dt$, $\Lambda=(\delta+r)/2$, and
$$
 \begin{split}
 U(t)&=t^{-r}(1+t^2)^{r-1/2},\\
 P_\nu(w)&=\binom{w-J-1}{h}\binom{r-1/2-w-J-1}{h}\,p_\nu(2w-r),\\
 (p_0(x),p_1(x),p_2(x))&=(1,x,x(x+1)/2).
 \end{split}
$$
The three rows are obtained before clearing denominators by
$$
 A_\nu=(1+t^2)^{1/2}P_\nu(\Lambda)U .
$$
Each $A_\nu$ is Laurent on $[-r,r]$. The degree of $P_\nu$ is at
most $r$, and applying $\delta$ at most $r$ times to $U$ leaves,
after multiplication by $(1+t^2)^{1/2}$, a sum of
$t^{-r+2j}(1+t^2)^{r-j}$ for $0\le j\le r$.

For $A=A_\nu$ the coefficients at $t^{2j-r}$ in $AF(t)$ and
$A(1/t)F(t)$ at zero are respectively
$$
 \binom{r-1/2}{j}P_\nu(j),\qquad
 \binom{r-1/2}{j}P_\nu(r-1/2-j).                                \tag{6}
$$
For the second formula use $U(1/t)=tU(t)$, with the square-root
identity on the positive real axis, and transport $\delta$ to
$-\delta$. Both coefficients vanish when $J<j<J+\ell$.
Keep $0\le j\le J$ in these two series to define $B(t)$ and $D(1/t)$.
This gives (4).

The determinant of the three rows $(A,B,D)$ is a nonzero constant.
At zero subtract $FA$ from the second column. The three orders
are at least $-r,b+2\ell,-b$ respectively, with sum zero.
At infinity subtract $F(1/t)A$ from the last column to get the
same lower bound on the determinant order. Thus the Laurent
determinant is constant. Its coefficient at zero is given, up
to nonzero column factors, by the three polynomials $p_\nu(2w-r)$
evaluated at
$$
                w=0,\quad J+\ell,\quad r-1/2-J.
$$
Indeed use (6) at $j=0,J+\ell,J$ respectively. None of the
binomial factors vanishes, and the three evaluation points are
distinct. The evaluation matrix is invertible by polynomial
interpolation. Scaling each row to primitive integer coefficients
preserves invertibility. It is therefore impossible to have (5)
for all three rows, since their common null vector would have
second coordinate $-t^{-H}\ne0$.

## 5. Bounds on the rows

### Finite range

The [calculation](aligned.py) uses the common scale $4^{J+h}$
for each row. Indeed $4^j\binom{a/2}{j}$ is integral for each
integer $a$, by the central binomial series and its product with
integer powers. For $0\le j\le J$ the two binomial factors of
$P_\nu$ in (6) have product
$$
 \binom{J-j+h}{h}\binom{J+j-\ell-1/2}{h}
$$
by reversing the negative upper indices. Thus the scaled coefficients
in (6) are integers divisible by $4^{J-j}$. Multiplication by
$(1+t^2)^{1/2}$ gives integral coefficients of the scaled $A$
from either end up to $j=\ell$, since $J\ge\ell$. The script uses
the center coefficient just once. It divides all three scaled
polynomials by their joint gcd and verifies (5) with an integer
upper bound on $\sqrt{3N/2}$.

| Larger weight | Range | Values of $N$ |
| --- | --- | ---: |
| $m=N$ even | $12\le N<1080$ | 534 |
| $n=N$ odd | $101\le N<1080$ | 490 |

Only the greatest allowed $M$ of the required parity is needed
for each $N$, since decreasing $M$ only increases $g$. No
coprimality is required for this bound. The parameters tried are
$\ell=\lfloor(g-H)/3\rfloor$ and its two neighbors, with $J$ rounded
either way from $(H+\ell)/2$. For each $N$ one choice works for
all three rows.

### All larger indices

For $N\ge1080$ take $\ell=\lfloor N/a\rfloor$ and $J$ a nearest
integer to $(H+\ell)/2$. Use these constants.

| Larger weight | $a$ | $s$ | $c_0$ |
| --- | ---: | ---: | ---: |
| $m=N$ even | 9 | $11/4$ | 3 |
| $n=N$ odd | 54 | 14 | 14 |

Then $g-H\ge3\ell$, $\kappa\ge\ell-1$ and
$2\ell\le J\le s\ell+c_0$. To see the first bound use $M\le N/6$
or $M\le4N/9$, respectively.

For $0\le j\le J$ the two binomial factors of $P_\nu$ above have
product at most $\binom{J}{\ell}^2$. The upper indices have mean
$J-3/4$ and are at least $h$, so use log concavity in the upper
index and $J\ge2\ell$. Also $|\binom{r-1/2}{j}|\le4^\ell$ by
comparison with $\binom rj$ through $r$ and the decreasing magnitudes
thereafter. The absolute multiplier from $p_\nu$ is at most $(2J)^2$.
The sum of absolute coefficients of $(1+t^2)^{1/2}$ is two, by the
binomial expansion of $1-\sqrt{1-x}$ at $x=1$.
Consequently the left side of (5), even before dividing out the
common gcd, is at most
$$
 (4\sqrt{3N/2}+2)(2J)^2(J+1)\,4^{J+2\ell}\binom J\ell^2 .
$$
Put $z_0=s/(s-1)$. The binomial theorem gives
$\binom J\ell\le z_0^J(s-1)^\ell$. Since $N<a(\ell+1)$, the last
bound is at most $C\ell^4 G^\ell$ for
$$
 \begin{split}
 C&=4(s+c_0)^2(8a+2)(s+c_0+1)\,4^{c_0}z_0^{2c_0},\\
 G&=4^{s+2}z_0^{2s}(s-1)^2 .
 \end{split}
$$
For each row the script checks $C\ell^4G^\ell<L_0^{2\ell-2}$
at $\ell=1080/a$ and $G(1+1/\ell)^4<L_0^2$ there. Taking
fourth powers makes all comparisons rational. This proves (5)
by induction.

## 6. Small indices by truncation

For $n=N$ odd, $5\le N\le99$, let $j=\lfloor H/2\rfloor$,
$f_k=(-1)^k\binom{2k}{k}/4^k$. Approximate $R$ by the rational
number
$$
 T=\sum_{0\le k\le j} f_k(t^{2k-H}+t^{H-2k})
       -[2j=H] f_j .
$$
Here $g>H$ and $c=1$. At every pole, (3) and its conjugate give
order at least one for $R-T$. If $S$ clears the $f_k$ through $j$,
then $S(R-T)$ belongs to $L^2\mathbf Z$. With the least such $S$
the script checks
$$
 S\left(1+\lfloor\sqrt{11N/9}\rfloor+2\sum_{k=0}^j|f_k|
       -[2j=H]|f_j|\right)<L_0^2 .
$$
Since $|R|^2\le N+M/2\le11N/9$, we have $R=T$.

This equality contradicts the first unmatched coefficient in
the expansion at a chosen pole.

* If $H=2j+1$, $g-H$ is even and positive. The coefficient at
  $t$ is $f_{j+1}-f_j$.
* If $H=2j$ and $g-H=1$, the coefficient at $t$ is
  $\epsilon/(4i)$, by the next numerator term in (2).
  Otherwise $g-H\ge3$, and the coefficient at $t^2$ is
  $f_{j+1}-f_{j-1}$.

The two differences equal $-(4j+3)f_j/(2j+2)$ and
$-(4j+1)f_{j-1}/(4j(j+1))$, respectively. At any $p\mid L$
we have $p\ge73$, $j\le24$, so the leading coefficient has
valuation at most one. All later powers are separated by at least
$2v_p(L)\ge2$, and the series coefficients are dyadic.
Thus the difference cannot vanish.

For $m=N$ even, $N=6,8,10$, only $M=1$ is in the claimed range.
Now $H$ is half-integral. Take
$$
 T=\sum_{k=0}^j f_k(c\,t^{2k-H}+\bar c\,t^{H-2k}).
$$
The order of $R-T$ is at least $1/2$ at both ends, so
$2S(R-T)\in L\mathbf Z$. The script checks
$2S(1+\lfloor\sqrt{N/2+1}\rfloor+2\sum_{k=0}^j|f_k|)<205$.
At a chosen pole the coefficient of $t^{1/2}$ in $R-T$ is
$-\bar c f_1,c f_2,-\bar c f_2$ respectively. These are units
at every prime over $L$, and $g-H>1/2$. This gives the same
contradiction and completes the proof.

## Reproduction

From the repository root with Python 3.11 or newer, run

~~~sh
python3 -B research/paired-wide/aligned.py
~~~

The script verifies the two base bounds, 51 direct truncation
bounds, the two finite ranges and the two induction steps.

[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
[intervals]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-intervals.md
[one]: ../one-wide-row/aligned.md
[separate]: ../one-wide-row/reciprocity.md#1-two-separate-squares
[normal]: ../endpoints/README.md#1-four-phases
[reduction]: ../one-wide-row/more-rows.md#3-paired-weights
