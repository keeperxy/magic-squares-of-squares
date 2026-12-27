# Explicit simultaneous approximations for the aligned pairs

**Proposed proof, 2026-12-27.** The finite integer comparisons are in
[aligned.py](aligned.py). This argument is unrefereed.

Use the notation of the [one-wide-row reduction](README.md).
In an **aligned** pattern the two corners have opposite pairs of
narrow signs, as do the two edges. Write $n=k-m$, $C=P^n$, $H=k/n$.

**Theorem.** For $H\ge 50$ the following bounds hold, including for
disjoint groups of split primes.

| Exceptional slot | $C$ |
| --- | ---: |
| Corner | $<256$ |
| Edge | $<2^{23}$ |

Christopher D. Long's [paired Wronskian argument][long] gave
$C<2^{300}$. We use his square condition and the idea of transporting
Taylor coefficients. The new ingredient is a three-row construction
using the Fibonacci recurrence, with a determinant controlled by
three ordinary or half-integral binomial coefficients. This gives
stronger bounds without a zero estimate for an arbitrary approximant.

## 1. The square condition

Here $a,b$ are the normalized corner offsets, and $a+b,a-b$ the
edges. Include the signs of the offsets in their phases. Let $U,V$
be the products of the two corner phases and of the two edge phases
respectively. Up to signs these are $X^{2k},X^{k+m}$ in some order.
Write $x=\Re U$, $y=\Re V$, $u=1-x^2$, $v=1-y^2$. Both $u,v$ are
nonzero rational squares. As in [Long's paired determinant][pairs],
the two forms taking value one at $(a,b)$ have matrices

$$
 \frac1u\begin{pmatrix}1&x\\x&1\end{pmatrix},
 \qquad
 \frac1v\begin{pmatrix}2(1+y)&0\\0&2(1-y)\end{pmatrix}.
$$

Indeed two sines $c,d$ with cosine $x$ of their angle sum satisfy
$c^2+2xcd+d^2=1-x^2$. Subtract the matrices and multiply by $uv$.
The lower diagonal entry is $L=v-2u(1-y)$, the off-diagonal entry
is $M=vx$ and the negative determinant is $uv(4x^2+y^2-1)$.
Consequently

$$
 W=\pm\frac{2(L b/a+M)}{\Im U\,\Im V},\qquad
 W^2=4(4x^2+y^2-1),\qquad |W|\le4 .
$$

Put $\Xi=X^{2k}$, $t_0=X^{-2n}$, $f(t)=a_0+b_0t$, $g(t)=f(1/t)$,
$F=\sqrt f$ with $F(0)>0$, and $G(t)=F(1/t)$. Use
$(a_0,b_0)=(1,4)$ for a corner exception and $(4,1)$ for an edge.
Then

$$
 W^2=\Xi^2 f(t_0)+6+\Xi^{-2}g(t_0).
$$

Thus $W$ is integral outside $P$. For every $p^l\parallel P$ take
the place at which $X$ has a pole and measure orders in units of
$4nl$. Then $t_0,\Xi$ have orders $1,-H$. We can choose one global
sign of $W$ so that at every such place

$$
 W=\Xi F(t_0)+O_p(H), \tag{1}
$$

where $O_p(j)$ means order at least $j$ in these units. For a corner
exception, arrange the exceptional corner at $b$ by an exchange.
Then $b/a$ and $x/y$ have positive order and $M$ dominates in the
numerator. Thus $W/\Xi$ for the plus sign reduces to $V/\Xi=\pm1$.
For an edge exception $b/a$ reduces to $1$ or $-1$ according to
the exceptional edge, $y/x$ has positive order and $L b/a$ dominates.
Now $W/\Xi$ reduces to $2(U/\Xi)b/a=\pm2$. These signs are independent
of the divisor prime. Choosing the sign for the positive constant
of $F$, subtract the squares and divide by the sum to obtain (1).
The series converges at each pole since its coefficients are dyadic.

## 2. Three rows

Write

$$
 h=\lfloor H\rfloor,\quad K=\lfloor(h-3)/6\rfloor,\quad
 d=2K,\quad r=h-K .
$$

Thus $K\ge7$ and $5d+6\le2r\le5d+16$. We construct three triples
$(A,B,D)$ of Laurent polynomials supported on $[-r,r]$ satisfying

$$
 AF-B=O(t^{r+d+1})\quad(t\to0),\qquad
 AG-D=O(t^{-r-d-1})\quad(t\to\infty). \tag{2}
$$

The row parameters are

| Row | $M$ | $I$ | $\epsilon$ | Last step |
| ---: | ---: | ---: | ---: | --- |
| 1 | $d$ | $r+1$ | 0 | None |
| 2 | $d$ | $r+1$ | 1 | None |
| 3 | $d+1$ | $r$ | 0 | Reverse |

Set $L=2M+d$, $N=2L+1+\epsilon$, $\lambda=-r+3M+d+\epsilon$,
$c=b_0/(4a_0)$ and form

$$
 T=t^\lambda\sum_{i=0}^L \binom{N-1-i}{i}(c/t)^i
  =t^\lambda\frac{\ell_+^N-\ell_-^N}{\sqrt{1+4c/t}},
 \qquad \ell_\pm=\frac{1\pm\sqrt{1+4c/t}}2 .
$$

The equality follows from the recurrence with characteristic equation
$z^2=z+c/t$. At infinity,

$$
 GT=\sqrt{a_0}\,t^\lambda
       (\ell_+^N+\ell_-^N-2\ell_-^N).
$$

The sum of the two powers is a polynomial in $c/t$ of degree
$\lfloor N/2\rfloor$ with nonnegative integer coefficients by the
same recurrence. For even $N$ its leading coefficient is two.
The last term begins at $t^{-N}$ before the shift. It follows that
$GT$ vanishes in the whole range of exponents

$$
 [-r-d-M,-r+M-1]. \tag{3}
$$

The first coefficient just below this gap is
$-2\sqrt{a_0}(-c)^N$. Just above it the coefficient for
$\epsilon=1$ is $2\sqrt{a_0} c^{L+1}$.

With $\delta=t\,d/dt$ put

$$
 C_0=(fg)^M T,\qquad
 A=F^{-1}\binom{\delta-I}{M}(F C_0)
   =[z^M](1+z)^{-I}\frac{F(t(1+z))}{F(t)}\,C_0(t(1+z)).
$$

This is a Laurent polynomial. In the first expression, derivatives of
$f^{M+1/2}$ up to order $M$ leave at least a factor $F$.
The support is contained in

$$
 [\lambda-L-M,\lambda+M]=[-r+\epsilon,-r+4M+d+\epsilon]
 \subset [-r,r-1].
$$

For example, the differentiated $f^{M+1/2}$ divided by $F$ has
degree at most $M$ under any of these Euler derivatives. Define
$B,D$ by retaining the terms in $[-r,r]$ of $AF$ at zero and of
$AG$ at infinity respectively. The coefficients of $AF$ in
$[I,I+M-1]$ vanish by the differential operator.

For the other end use the coefficient identity

$$
 [t^j]GA=[t^j]H_j(t)GT,\qquad
 H_j=[z^M](1+z)^{j-I}(fg)^M
   \frac{G(t/(1+z))}{G(t)}
   \frac{F(t)}{F(t/(1+z))}. \tag{4}
$$

It follows by changing $t$ to $t/(1+z)$ in coefficient extraction.
Ratios here are expanded with constant term one in $z$, with the
chosen square root at the end under consideration. For instance the
two ratios in (4) are

$$
 (1+(b_0/(t g))z)^{1/2},\qquad
 (1-(b_0t/f)z/(1+z))^{-1/2}.
$$

Hence $H_j$ is a Laurent polynomial on $[-M,M]$ and both extreme
coefficients equal $(a_0b_0)^M\binom{j-I+1/2}M$. By (3) and (4),
$GA$ vanishes at $[-r-d,-r-1]$. This proves (2). For row three finally
replace $(A,B,D)$ by $(A(1/t),D(1/t),B(1/t))$, which preserves (2).

## 3. The first coefficient of the determinant

Order the three columns as $A,D,B$ and subtract $FA$ from the last.
At zero their orders are at least $-r,-r,r+d+1$. The matrix of
coefficients at these three exponents is upper triangular.

* In the first column only row one reaches $-r$. Its coefficient
  comes from the lowest term of $C_0$ and the Euler operator.
* In the second column, row two at $-r$ comes only from the term
  of $H_{-r}$ at $-d$ and the coefficient just above (3).
  Row three vanishes by the extra zero at $I=r$ before reversal.
* The third entry of the last column comes, up to sign, from
  $[t^{-r-d-1}]GA$ before reversal. Only the term at $M$ of
  $H_{-r-d-1}$ and the coefficient just below (3) contribute.

Consequently the determinant is nonzero with lowest coefficient,
up to sign and a power of two,

$$
 T_*=
 \binom{-2r-1}d
 \binom{-2r-1+1/2}d
 \binom{-2r-d-1+1/2}{d+1}. \tag{5}
$$

For odd $p$ each binomial has valuation between zero and
$\lfloor\log_p(8h)\rfloor$. For each prime power one counts a
progression of step one or two of length equal to the lower index,
and subtracts the number of multiples in the corresponding factorial.
This leaves zero or one and all numerators after clearing twos are
bounded by $8h$.

## 4. Transport and divisibility

For each row $U=(A,B,D)$ let $V=(1,F,G)$ and form the transported
row for $j\ge0$ componentwise,

$$
 U_{i,j}=(4fg)^j[z^j]\,U_i(t(1+z))\frac{V_i(t)}{V_i(t(1+z))}.
$$

Let $S$ clear the coefficients of $U$. Then $S U_{i,j}$ has integral
Laurent coefficients supported in $[-r-j,r+j]$. Indeed each
half-integral binomial of index $b$ has denominator dividing $4^b$,
by the central binomial series and its product with integer powers.
The ratios have the same form as in (4) with inverted powers or a
factor $1/(1+z)$ inside. Their denominators in $t$ divide $(fg)^j$.

The error orders of (2) lose at most $j$ under transport. For example
at zero the difference of the transported terms comes from
$(AF-B)(t(1+z)) F(t)/F(t(1+z))$, with the multiplier $(4fg)^j$.
The expansion at infinity works with $G$. Set

$$
 E_j=S\big(U_{1,j}(t_0)W-\Xi U_{2,j}(t_0)-\Xi^{-1}U_{3,j}(t_0)\big).
$$

At the chosen poles (1) gives order at least
$\min(r+d+1-H,H-r)-j\ge K-j$. The other places above $P$ use
the conjugate expansion with $G$. All remaining primes see integral
values. Hence

$$
 E_j\in C^{4(K-j)}\mathbb Z[i]\qquad (0\le j\le K). \tag{6}
$$

If all three rows have $E_j=0$ for $0\le j\le J$, the determinant
has order at least $J+1$ at $t_0$. Indeed in the analytic local ring
at $t_0$ multiply the rows by the column

$$
 \left(W,-\Xi F(t_0)/F(t),-\Xi^{-1}G(t_0)/G(t)\right)^{\mathsf T}.
$$

Every product vanishes to that order by Taylor expansion and $fg$
does not vanish there. The second component is a unit. The minimal
polynomial of $t_0$ has primitive integral form with constant and
leading coefficients $C^4$. This follows from
$t_0=\bar\alpha^{8n}/P^{4n}$ and the opposite nonzero valuations at
each split prime. Clear powers of $t$ and dyadic denominators in the
determinant. Gauss's lemma and (5) now give

$$
 C^{4(J+1)}\mid T_* \quad\text{at every odd prime}. \tag{7}
$$

## 5. Coefficient bounds

### Dyadic factors

For a corner exception take $S=1$. The factor $b_0=4$ in every
square-root ratio clears half-integral binomial denominators. In
particular, changing variables as for (4) gives

$$
 [t^j]A=[t^j]T [z^M](1+z)^{j-I}(fg)^M F(t)/F(t/(1+z)).
$$

This proves integrality for $A$, and the series $F,G$ at their
respective ends are integral too.

For an edge exception one may take

$$
 S=2^{4L+8r-2M}.
$$

Indeed $T$ has denominator dividing $16^L$ and the displayed
coefficient formula for $A$ costs at most a further $4^M$.
For $B$ we use

$$
 [t^j]B=\binom{j-I}M[t^j] f^{M+1/2}g^M T,\qquad -r\le j\le r .
$$

Here $g^M T$ starts no lower than $-r$. We need terms only to degree
$2r$ of $2\cdot4^M(1+t/4)^{M+1/2}$, so $16^{2r}/4^M$ suffices for
this factor. For $D$, (4) costs at most $4^M$ times the denominator
of the upper part of $GT$, which divides $16^{L+1}$. The lower part
cannot contribute by (3). All these denominators divide $S$.
Reversal has no cost.

### Archimedean bounds

Use $\Phi=81/50$ for a corner exception or $53/50$ for an edge.
In either case $\Phi>(1+\sqrt{1+4c})/2$. Set

$$
 B_*=150^M (6/5)^{2r+1}\Phi^N .
$$

On the unit circle the sum of absolute coefficients of $T$ is at
most $2\Phi^N$ by the recurrence. The same norm for the upper part
of $GT$ is at most $4\Phi^N$. On $|z|=1/6$, $|t|=1$ the two ratios
in (4) are bounded by two each. Both arguments have moduli in
$[5/6,6/5]$, where $7/3\le |f|,|g|\le29/5$. Also $|fg|\le25$ at $|t|=1$ and
$|(1+z)^{j-I}|\le(6/5)^{2r+1}$ for $-r\le j\le r$. Thus the
coefficient formula for $A$ and (4) for $D$ give bounds $4B_*$ and
$16B_*$ by Cauchy's estimate, using the gap (3).

For $B$ use the last coefficient formula in the dyadic calculation.
The binomial is at most $6^M(6/5)^{2r+1}$ in absolute value by the
same circle estimate. The contribution at $|t|=1$ is at most $6B_*$.
For an edge exception the square root is regular inside, which
finishes this case. For a corner exception deform the small circle
to the unit circle slit along $[-1,-1/4]$. The integrand tends to
zero at the branch point. On the slit,

$$
 |T(-x)|\le N x^{\lambda-(N-1)/2}\le N x^{-r+M},
 \quad 1/4\le x\le1,
$$

since both characteristic roots have modulus $x^{-1/2}$ and the
divided difference contains $N$ terms. With $q=r-j\ge0$, the extra
contribution from both banks of the slit is bounded by

$$
 8N\max_{1/4\le x\le1}
 \left((4x-1)(4-x)\right)^M x^{-2r}x^q\binom{q+M}M .
$$

Here the constant covers the two banks, $1/x\le4$ and $|F|\le2$.
We have $5M+1\le 2r\le5M+16$.

* On $[1/4,1/2]$, $x^q\binom{q+M}M\le2^{M+1}$ by summing the
  series. Also $x^{-5}(4x-1)(4-x)\le(16/5)^5<336$ by maximizing
  $4x^{-5}(4x-1)$. This gives at most $16N\,2^{32}672^M$.
* On $[1/2,1]$ the same expression $x^{-5}(4x-1)(4-x)$ decreases
  from $112$. Bound the binomial by $6^M(6/5)^{2r+1}$. This gives
  at most $8N\,2^{16}112^M6^M(6/5)^{2r+1}$.

Each bound is below $B_*$. Indeed $6M-1\le N\le6M+2$, and the
ratios to $B_*$ are at most

$$
 \frac{16(6M+2)2^{32}672^M}{150^M(6/5)^{5M+2}(81/50)^{6M-1}},
 \qquad
 \frac{8(6M+2)2^{16}112^M}{25^M(81/50)^{6M-1}} .
$$

At $M=14$ they are below $1/10$ and $1/4$ respectively, and each
decreases thereafter by the ratio of successive terms. Thus for
each of the three polynomials the sum of absolute coefficients is
at most $20(2r+1)B_*$, also after reversal.

In the transported row use $|z|=1/100$ and $|t_0|=1$. The ratios
are again at most two and $|4fg|\le100$. Since $|W|\le4$, this gives

$$
 |E_j|\le 240(2r+1)(100/99)^r\,10000^j S B_* . \tag{8}
$$

For all rows in (8) we may use the common upper estimates given by
$M=d+1$, $L=3d+2$, $N=6d+6$.

## 6. The final integer comparisons

Let $C_*=256$ for a corner exception and $2^{23}$ for an edge.
Assume $C\ge C_*$. It suffices to find $0\le J<K$ with

$$
 \prod_{p\equiv1\bmod4} p^{\lfloor v_p(T_*)/(4(J+1))\rfloor}< C_*,
 \qquad
 240(2r+1)(100/99)^r\,10000^J S B_* < C_*^{4(K-J)} . \tag{9}
$$

Indeed (6) and (8) then force all $E_j$ to vanish through $J$,
contradicting (7).

For $50\le h\le770$, [aligned.py](aligned.py) chooses the smallest
$J$ meeting the product condition and verifies the second inequality
by integer arithmetic. For (5) at odd primes it uses
$\binom{2r+d}d$ times the product of odd integers from $4r+1$ to
$4r+4d+1$ divided by $d!(d+1)!$. The maximum $J$ is one for the
corner and zero for the edge.

For $K\ge128$ take $J=\lfloor K/16\rfloor$. Then
$5^{K/4}>(8(6K+8))^3\ge(8h)^3$ so the product in (9) is one by
the valuation bound in Section 3. We also have

$$
 240(2r+1)<2^{K/4},\qquad (100/99)^r<2^{K/10},\qquad
 10000^J\le 2^{14K/16}.
$$

For the common upper estimates use $r\le5K+8$ to get

| Exception | $B_*$ upper bound | $S$ upper bound | Lower bound on $C_*^{4(K-J)}$ |
| --- | ---: | ---: | ---: |
| Corner | $2^{26K}$ | 1 | $2^{30K}$ |
| Edge | $2^{19K}$ | $2^{60K+70}$ | $2^{(345/4)K}$ |

The checker verifies the starting comparisons and growth ratios for
these exponential bounds. For the linear factors the ratios decrease
with $K$. This proves (9) throughout the remaining range.

## Reproduction

Run from the repository root with Python 3.11 or newer.

~~~sh
python3 -B research/one-wide-row/aligned.py
~~~

[pairs]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/rank-three-pairs.md
[long]: https://github.com/long-mathematics/magic-square-of-squares/blob/01c62e5f24f399e4736a58a921f142bb3e7bd4d3/notes/paired-wronskian.md
