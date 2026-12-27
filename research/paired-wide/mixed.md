# A mixed interval with different exceptional columns

**Proposed computer-assisted proof, 2026-12-27. AI-generated and
unrefereed.** [The checker](mixed.py) uses integer and rational
arithmetic.

**Theorem.** Use the [mixed placement and notation](factors.md).
Suppose there are exactly two nonfull primes with different
exceptional columns and $h=1$. Then
$$
             N\ge1000M\qquad\Longrightarrow\qquad L<365^2 .
$$
In particular, for **odd** $N$, **even** $M$ and
$\tau=(-1)^{M/2}$ the ratio satisfies $N<1000M$.

Indeed one exception is at the edge $a-b$. At its prime $p$, the
ordinary light offsets $a,a+b$ have ratio $1:2$ modulo $p$ in
integer units. Both are squares modulo $p$ so $p\equiv1\bmod8$.
The ratio of the two light phases is a fourth power since their
indices coincide in every nonfull row and differ by even numbers
in every full row. At the pole this gives the same ratio up to signs
as for the ordinary offsets, and $-1$ is a fourth power. Thus 2 is a
fourth power modulo $p$, forcing $p\ge73$ as in
[the aligned calculation](aligned.md#1-the-underlying-phase-and-its-denominator).
The other prime is at least 5, so for $d=2$ we have $L\ge365^2$.

## 1. Four terms near a pole

Assume $N\ge1000M$, $L\ge365^2$. Use the [common leading sign](factors.md#2-local-consequences-and-common-signs)
of a Gaussian root $R$ of $D/z$. Write
$$
 H=N-1,\qquad g=N-M,\qquad t=\xi^{-1},\qquad Y=t^H R/c,\qquad c^2=\sigma.
$$
Here $t$ has positive order at the Gaussian primes dividing
$\bar\beta$, where $Y$ reduces to 1. In this note $O(t^a)$ at
these primes means order at least $a v_p(L)$. Put
$$
 \lambda=\frac{i}{\sigma\sqrt\sigma\sqrt{-\tau}},\qquad
 U=\lambda t^g(1-\tau t^{2M}),\qquad F(y)=(1+y)^{-1/2}.
$$
The signs in $\lambda$ are the ones used for $D$, so $\lambda^2=\sigma\tau$.
Direct expansion gives
$$
 G(t)=Y^2=\frac{1+t^{4N}-U^2+2U(1+\sigma t^{2N})}{1+t^4}.       \tag{1}
$$
This is a Gaussian integer polynomial of degree at most $4H$ by
the common factor at $\xi^4=-1$. Its coefficient norm is at most
$14N$, by summing absolute coefficients in the numerator and
multiplying by the first $N$ terms of $(1+t^4)^{-1}$. In particular
$|Y|\le4\sqrt N$ on the complex unit circle.

At the chosen poles we have
$$
 Y=F(t^4)\sum_{\nu=0}^3 V_\nu+O(t^{4g}),\qquad
 (V_0,V_1,V_2,V_3)=(1,U,-U^2,U^3+\sigma t^{2N}U).               \tag{2}
$$
Squaring verifies the congruence by (1), and the leading sign
chooses the indicated root. The binomial series has only dyadic
denominators. The support of $V_\nu$ lies in $[\nu g,\nu(N+M)]$
and the four coefficient norms are bounded by $1,2,4,10$.

## 2. Simultaneous truncations of one series

Set
$$
 \ell=\lfloor(N+M)/10\rfloor,\quad r=4\ell,\quad B=2H+4r,\quad
 K=4\ell-6M-3,\quad
 J_\nu=\lfloor (B-\nu(N+M))/4\rfloor .
$$
Thus $\ell\ge100$ and $1001M\le10\ell+9$. The inequalities
$$
 4g\ge B+K,\qquad 4(J_\nu+\ell)+\nu g\ge B+K                 \tag{3}
$$
follow by $20\ell\le2N+2M$ and rounding down by at most $3/4$.
For later use put $(c_0,c_1,c_2,c_3)=(9,6.5,4,1.5)$. Then
$$
 |J_\nu/\ell-c_\nu|\le \eta,\qquad
 \eta=\begin{cases}0.05&100\le\ell<1000,\\0.01&\ell\ge1000.\end{cases} \tag{4}
$$
Indeed $J_\nu=r+\lfloor(2-\nu)(N+M)/4-(M+1)/2\rfloor$.
In particular $J_2\le r$ and $J_0\le9\ell+4$.

We produce five polynomial rows $(A,B_0,B_1,B_2,B_3)$ of degrees
at most $r,J_0,J_1,J_2,J_3$ such that
$$
                    AF-B_\nu=O(y^{J_\nu+\ell}).
$$
For $w=0,\ldots,4$ let
$$
 P_w(x)=x^w\prod_{\nu=0}^3\binom{x-J_\nu-1}{\ell-1},\qquad
 A=(1+y)^{1/2}P_w(y\,d/dy)(1+y)^{r-1/2}.
$$
As in the [aligned argument](aligned.md), $\deg P_w\le r$
makes $A$ polynomial of degree at most $r$. Write
$$
            a_j=[y^j]AF=\binom{r-1/2}{j}P_w(j).                \tag{5}
$$
For each $\nu$ these coefficients vanish when $J_\nu<j<J_\nu+\ell$.
Truncate $AF$ at $J_\nu$ to obtain $B_\nu$.

The determinant of the five rows is a nonzero constant times
$y^{r+\sum J_\nu}$. For the vanishing order subtract $AF$ from
each of the four truncation columns, and use $r=4\ell$. The
upper degree bound is the same. The initial coefficient is nonzero
by the Vandermonde determinant at $0,J_0+\ell,\ldots,J_3+\ell$ in
(5). These indices are distinct and avoid all four vanishing
windows by (4).

## 3. A common odd divisor

Let $T$ be the product of primes $p$ for which $p/\ell$ belongs
to the following union, each interval open at the left.
$$
 (1,1.19]\ \cup\ (1.30,2.37]\ \cup\ (3.13,3.38]\
 \cup\ (4.12,4.19]\ \cup\ (6.56,6.87].                        \tag{6}
$$
Every $a_j$ is divisible by $T$ in $\mathbf Z[1/2]$. To see this,
fix such a prime. For $j\bmod p>(r-1/2)\bmod p$ the binomial
coefficient in (5) is divisible by $p$. In the falling product
of length $j$ there is an extra factor of $p$ compared with $j!$,
and for each higher power $p^a$ the numerator contains at least
$\lfloor j/p^a\rfloor$ multiples.

For all remaining residues $j\bmod p$ some translate by a multiple
of $p$ lies strictly between $J_\nu$ and $J_\nu+\ell$ for some $\nu$.
Then that factor in $P_w(j)$ is divisible by $p$, since $p>\ell$.
Here are exact details of the interval check in
[the script](mixed.py). Divide (6) into cells
$[a/1000,(a+1)/1000]$ including both endpoints for safety. Let
$b$ be the largest positive odd integer with $b(a+1)\le7990$.
Then $4\ell-(bp+1)/2\ge0$ is a lift of $r-1/2\bmod p$.
Consequently $1000(j\bmod p)/\ell$ lies in $[0,4000-ba/2]$.
The checker covers this closed segment by the open intervals
$$
 \big(1000c_\nu+50-la,\;1000c_\nu+950-l(a+1)\big),
 \qquad 0\le l\le10,\quad 0\le\nu\le3.
$$
Membership guarantees that the translate by $lp$ is in the
required window throughout the cell by (4).

Multiplying each row by $4^{J_0}/T$ gives integer coefficients.
Indeed $4^j$ clears the denominator in (5) by the binomial
expansion of $(1+y)^r F(y)$. The same divisibility and denominator
bounds hold for the coefficients of $A$ through degree $r\le J_0$
by multiplication by $(1+y)^{1/2}$.

## 4. A nonzero Gaussian number

For at least one of the rows the following value is nonzero, by
the determinant in §2 and $V_0=1$.
$$
 E=\frac{4^{J_0}}{T}
       \left(A(t^4)Y-\sum_{\nu=0}^3 V_\nu B_\nu(t^4)\right).
$$
At every prime of $\bar\beta$ the order is at least
$(B+K)v_p(L)$ by (2), (3) and the four approximations. This holds
even if the prime divides $T$, since after row scaling the
polynomials are integral and $F$ has only dyadic denominators.
At primes of $\beta$ the loss is at most $Bv_p(L)$ by the degree
bounds and (1). Elsewhere $E$ is integral, including at 2 by (1).
Thus $E\beta^B/\bar\beta^{B+K}$ is a nonzero Gaussian integer,
so
$$
                            |E|\ge L^{K/2}\ge365^K.             \tag{7}
$$

## 5. Upper bounds

The sum of absolute coefficients of $(1+y)^{1/2}$ is two, by the
binomial expansion at $-1$. Thus
$$
 |E|\le (2|Y|+17)\frac{4^{J_0}}{T}\sum_{j=0}^{J_0}|a_j| .
$$
We bound the sum by
$$
 4(10\ell)^5\,2^{b_0\ell},\qquad
 b_0=\begin{cases}16.65&100\le\ell<1000,\\16.55&\ell\ge1000.\end{cases} \tag{8}
$$

Discard zero terms. A factor indexed by $i$ in $P_w$ is called
crossed at $j$ if $j\ge J_i+\ell$. Apart from the power $j^w$,
the absolute values in (5) use four binomials
$\binom{u_i}{\ell-1}$, with $u_i=j-J_i-1$ for crossed factors
and $u_i=J_i+\ell-1-j$ otherwise. For two crossed factors
$\sum u_i\le12.2\ell$, and for three $\sum u_i\le16.3\ell$ by
(4) and $j\le J_0$. Here $j>r$, so
$|\binom{r-1/2}{j}|\le1$. Use $2^{u_i}$ for each binomial.
Four crossed factors are impossible.

For zero or one crossed factor we have $j\le J_2\le r$, so use
$\binom rj$ for the half-integral binomial. For each of the four
others apply
$$
             \binom{u_i}{\ell-1}
         \le \alpha_i^{u_i}/(\alpha_i-1)^{\ell-1}.
$$
Take $(\alpha_0,\alpha_1,\alpha_2,\alpha_3)$ equal to
$(1.12,1.17,1.31,2.40)$ with no crossing, or
$(1.16,1.26,1.78,5.50)$ when index 3 has crossed.
Write $I$ for the set of crossed indices and
$s=\prod_{i\in I}\alpha_i/\prod_{i\notin I}\alpha_i$.
Summing the bound by the binomial theorem gives, after dropping
$j^w$, at most the $\ell$th power of
$$
 (1+s)^4
 \prod_{i\notin I}\frac{\alpha_i^{c_i+1+\eta}}{\alpha_i-1}
 \prod_{i\in I}\frac{\alpha_i^{-c_i+\eta}}{\alpha_i-1}.
$$
The omitted constant factors $(\alpha_i-1)/\alpha_i$ are below one.
The checker verifies this base is less than $2^{b_0}$ by taking
200th powers. Since $j^w\le(10\ell)^4$ and $J_0+1\le10\ell$,
the four cases prove (8).

Now $2|Y|+17\le300\ell$ and $J_0\le9\ell+4$. Set
$P(\ell)=1200\ell(10\ell)^5\,2^8$. We conclude that
$$
            |E|\le P(\ell)\,2^{(18+b_0)\ell}/T .              \tag{9}
$$
For $100\le\ell<1000$ the script verifies that (9) is smaller
than (7), using $M\le\lfloor(10\ell+9)/1001\rfloor$ and rounding
the exponent in (9) up.

For $\ell\ge1000$ we have $K\ge3.93\ell$. By
[Rosser and Schoenfeld, Theorems 4 and 9][theta],
$\vartheta(x)>0.92x$ for $x\ge2370$ and
$\vartheta(x)<1.01624x$ for $x>0$. Just the second interval
in (6) gives
$$
 \log T\ge\vartheta(2.37\ell)-\vartheta(1.30\ell)
         >1.2\ell\log2 .
$$
Finally the checker proves
$P(\ell)2^{33.35\ell}<365^{3.93\ell}$ at $\ell=1000$
and that the ratio of successive left sides is smaller than the
corresponding ratio on the right, using the decreasing factor
$(1+1/\ell)^6$. This contradicts (7) for all $\ell$.

## Reproduction

From the repository root run

~~~sh
python3 -B research/paired-wide/mixed.py
~~~

The calculation covers 1,890 cells, verifies the four growth
factors and the prime estimate, checks 900 finite bounds and
verifies the induction.

[theta]: https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=7
