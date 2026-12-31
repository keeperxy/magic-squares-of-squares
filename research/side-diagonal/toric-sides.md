# Bounded slopes in either order for agreement of 1 and 2

**Proposed elementary proof, AI-generated and unrefereed.**

Use the [side and diagonal hypotheses](README.md#1-the-three-patterns)
with agreement of lines 1 and 2. Put $\tau=2n-1$, $\nu=2m-1$.

**Theorem.** If $2<\tau,\nu\le10^6$, then
$$
       \log_2(AB)<10^{1000},\qquad \log\log x<2316 .
$$

Use Case II of the [bounded-exponent argument](toric.md).
By the [sign argument](README.md#1-the-three-patterns)
we have $B^2<A$ and $m>4$, so $\nu>7$. Suppose
$L_0=\log_2(AB)\ge10^{1000}$. By $A^4<(100/41)B^\nu$
and $B^2<A$, the estimate
$$
               \min(\log_2 A,\log_2 B)>L_0/600000              \tag{1}
$$
holds as in [the argument for agreement of 1 and 3](toric-extreme.md).

## 1. The degrees and branches

Use $Z,V,G$ and the places from (3), (4) of the
[bounded-exponent argument](toric.md#2-quartics-in-two-units).
Again let $X=Z$, $Y=VG$, $W=G$. The equation is
$$
             (1+X^2)(Y^2W^2+1)=W^2+6XYW+X^2Y^2 .
$$
Take $a=16\cdot10^6$, $b=\lceil a/\nu\rceil$,
$c=\lceil a/\tau\rceil$. Use the same
[Laurent columns](toric-extreme.md#2-a-separate-pole-degree-for-each-prime)
in $X,Y,W$ as in the other case. Their number remains
$8(ab+ac+bc)+2$ and the leading term argument still applies.

Use the formal expansions of
[Case II](toric.md#3-the-first-laurent-polynomial) and kill
all Laurent coefficients of weight less than one. At $p$
the weights of $Z,V$ are $1,\tau$ and
$$
   (Y,W)=\epsilon(\sqrt U,V^{-1}\sqrt U),\qquad
   U=\frac{1+6ZV+Z^2V^2}{1+Z^2}-V^2/U,\qquad U(0,0)=1.
$$
Use the actual sign at each place, inverting all variables
at the conjugate. As before the two sets of conditions cost
at most
$$
    \frac{(a+2+\tau(c+1))^2}{\tau}
          \le\frac{(2a+4\tau)^2}{\tau}<6a^2/\tau .
$$

At $q$ take $t^2=1+Z^2$ and weights $1,\nu-1$ on $t,V$.
Choose the sign of $t$ making $G/t$ reduce to one. Then
$$
  Z=\pm\iota\sqrt{1-t^2},\qquad W=t/\sqrt U,\qquad
  U=1+6ZV+Z^2V^2-t^4V^2/U,\qquad U(0,0)=1 ,
$$
where $\iota^2=-1$. The monomial $X^iY^jW^k$ is
$Z^i V^j t^{j+k}U^{-(j+k)/2}$. Its exponents in $t,V$
therefore start no lower than $(-b-c,-b)$. Separate
$1,\iota$ and again use the same rule for the inverses at
the conjugate. The four sets of conditions cost at most
$$
 \frac{2(b+c+2+(\nu-1)(b+1))^2}{\nu-1}
   =\frac{2(\nu b+c+\nu+1)^2}{\nu-1}<7a^2/\nu .
$$
Indeed $\nu b+c+\nu+1\le 3a/2+2\nu+1<5a/3$ and
$\nu/(\nu-1)<7/6$. Together with the two sets at $p$ this
is strictly below the number of columns.

## 2. Heights and elimination

All required total series degrees are below $10^8$ by the
same two triangle estimates. At $p$ use the denominator
and absolute value bounds of the other case. At $q$ a
coefficient of $t^rV^s$ in $Z^i U^{-(j+k)/2}$ has denominator
dividing $2^r4^s$ by the integral recursion after replacing
$t$ by $2t$, since $V$ divides $U-1$. Its absolute value is
at most $2^{2a}64^{r+s}$ by the same complex estimate on the
bidisk of radius $1/64$, using $|j+k|\le b+c\le a$.
Clearing with $2^{2\cdot10^8}$ suffices at both primes, and
the matrix entries have absolute value below $2^{10^9}$.

Thus the [maximal minor and norm argument](toric-extreme.md#2-a-separate-pole-degree-for-each-prime)
gives a nonzero auxiliary polynomial vanishing at the grid,
with coefficient absolute values below $2^{10^{26}}$.
The resultant $R(Z,V)$ remains nonzero by irreducibility in
Case II and the same leading term argument, since $1+Z^2$
and $1+6ZV+Z^2V^2$ are coprime. Its degree bounds and
coefficient bound remain
$$
      \deg_Z R\le12a,\qquad \deg_V R\le8a,\qquad
      |\text{coefficient}|\le2^{10^{32}} .
$$
Use the nonzero product $R(Z,V)R(-Z,V)$ written as a polynomial
in $1+Z^2,V$ at $q$. Its two degrees are at most $12a,16a$
respectively and its coefficient absolute values are below
$2^{10^{34}}$ by the binomial theorem.

We now obtain (7), (8) of the
[bounded-exponent argument](toric.md#4-a-rational-approximation-at-each-prime)
with $\omega=\tau$ at $p$ and $\omega=(\nu-1)/2$ at $q$.
The lower bound (1) suffices since both weights exceed two.
At $p$ the denominator of $n_0$ is at most twice the $V$-degree
of $R$. At $q$ the denominator of $m_0$ is at most the $V$-degree
of the product because $m=1+(\nu-1)/2$. Hence
$$
   U-u,\ v-w\le16a=256000000,\qquad
   \min\left(\frac{2\log_2 A}{U-u},\frac{2\log_2 B}{v-w}\right)
                   > L_0/10^{14}.
$$
The sizes of $U,u,v,w$ and the errors satisfy the bounds in
(8), so §5 there gives the same monomial and estimates (9)–(11).
The [section lemma](sections.md) has no exception for
$\sigma=1$. The [polygon argument](polygon.md) applies using
the displayed lower bound for its estimate (2), and gives the
contradiction. The final bound follows from $n,m<500001$.
