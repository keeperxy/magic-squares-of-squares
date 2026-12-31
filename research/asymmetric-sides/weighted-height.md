# Weighted estimates for the four Padé rows

**Proposed proof, AI-generated and unrefereed.**

Under the hypotheses of [the seven-root bound](seven-bound.md),
$$
                        \boxed{x<10^{10^{29}}}.
$$
We sharpen the estimate in [the finite-place argument](direct-height.md).
The only new ingredients are a binomial normalization and a simultaneous
bound on the two real values of each Padé row. The [optional
check](weighted_height.gp) tests the identities, integrality at small
degrees and numerical inequalities.

## 1. Normalization

Keep the notation and four rows of [the boundary argument](boundary.md).
Here $h=h_0=2n-d$, $g=g_0=3n-d-1$, $M=d-n$, $d=(7n+2)/4$.
In this section $g,h$ are row parameters. We prove that, for $n\ge4998$
with $n\equiv2\pmod4$,
$$
                   f_n(\rho)a+f_n(\sigma)b<24n,               \tag{1}
$$
where $a=\log_2 A$, $b=\log_2 B$.

In (6) of the boundary argument use
$$
          P_i(k)=\binom{k-d-1}g\binom{2n-1-2k}{2h}\binom{k}i,
           \qquad i=0,1,2,3 .
$$
Indeed pairing consecutive factors proves the polynomial identity
$$
 4^h\binom{k-M}h\binom{n-1/2-k}h
           =(-1)^h\binom{2h}h\binom{2n-1-2k}{2h}.
$$
This changes the rows by a common nonzero factor only. Scale by
$d!\binom{2d}d4^{h+1}$. In the coefficient formula of §3 there use
$$
       \frac{\binom{2d}d\binom dk}{\binom{2d-2k}{d-k}}
                 =4^k\binom{d-1/2}{k}.
$$
Thus the coefficients at indices $0\le k\le d$ of $S b_{\rm row}$
and $S b_{\rm row}^*$ respectively are
$$
 (-1)^d4^{2n+1}\binom{d-1/2}k P_i(k),\qquad
 (-1)^d4^{2n+1}\binom{d-1/2}k P_i(d-1/2-k).                   \tag{2}
$$
Here $b_{\rm row}$ is the first column of the Padé row.
The first coefficient is an integer multiple of $4^{d-k}$, by
integrality of $4^k\binom{d-1/2}k$. Thus $a_{\rm row},l,b_{\rm row}$
are integral, using the convolution with $\sqrt{1+U}$ through degree
$d$. For $r$ we need the second coefficient only for $k<M$.
The middle binomial of $P_i$ has integer argument at the reflected
index, and the other two cost at most $4^{g+3}$. Now
$k+g+3\le M-1+g+3=2n+1$, proving integrality also for $r$.

## 2. Simultaneous real estimates

Put $C(t,j)=\binom tj$ when $t\ge j$, zero otherwise for integer $t$.
Consider the polynomial with nonnegative coefficients
$$
 B(W)=\sum_{k=0}^d B_k W^k,\qquad
 B_k=\binom dk\binom{3n-k}g
          \left(C(2n-2k,2h)+C(2k-2M,2h)\right).
$$
The first coefficient in (2) at $k$, and the second one at $d-k$,
are both bounded in absolute value by $4^{2n+1}(d+1)^3 B_k$.
Indeed the arguments of $P_i$ in these two cases are $k,k-1/2$.
In the first binomial use
$|\binom{-t}g|=\binom{t+g-1}g$ for $t>0$. For the middle one use
the same conversion for negative arguments. The resulting integer
top argument is then $2k-2M$ or $2k-2M-1$. Otherwise the top
argument is at most $2n-2k$. The final binomial costs at most
$(d+1)^3$.

At any real $W>0$, the values of $a_{\rm row},l,r$ at $W$
are therefore at most $4^{2n+1}(d+1)^3 B(W)$ in absolute value.
For $b_{\rm row}$ we allow one extra factor $d+1$.
For $W\le1$ convolve the first series in (2) with $\sqrt{1+U}$
through degree $d$. For $W\ge1$ do the same with the second
series at $1/W$ and multiply by $W^d$. Each coefficient of the
square root has absolute value at most one.

At the two embeddings the values of $U$ are reciprocal and less
than 36. Using $|Y|<32$, $|Z|<36$, $|C(X)|<55$ in the form $F$
of the boundary argument, we get
$$
 |F\bar F|\le
     \left(2049\cdot4^{2n+1}(d+1)^4\right)^2 B(36)B(1/36).    \tag{3}
$$
Indeed $B(W)B(1/W)$ increases on $W\ge1$ by pairing powers
$W^j$ with $W^{-j}$.

For positive $c,z$ the binomial theorem gives
$$
 B(W)\le\frac{(1+c)^{3n}}{c^g z^{2h}}
  \sum_{e=\pm1}(1+z)^{m_e}
        \left(1+\frac{W(1+z)^{-2e}}{1+c}\right)^d ,
       \qquad m_1=2n,\quad m_{-1}=-2M .
$$
The two choices below bound each summand including the prefactor.

| $W$ | $c$ | $z$ | Bound |
|---:|---:|---:|---:|
| $1/36$ | $3/4$ | $1/3$ | $32\cdot2^{23n/5}$ |
| $36$ | $7$ | $1/2$ | $32\cdot2^{56n/5}$ |

To check the entries exactly, put $D=1+W(1+z)^{-2e}/(1+c)$,
$u_1=2$, $u_{-1}=-3/2$. For the respective exponents
$v=23/5,56/5$ one has
$$
   (1+c)^{60}(1+z)^{20u_e} D^{35}<2^{20v} c^{25} z^{10},
   \qquad c^3 z^2 D\le32^2 .
$$
These are the twentieth power of the exponential estimate and
the square of the remaining constant. Hence (3) gives
$$
           |F\bar F|<2^{(119/5)n+40}(d+1)^8<2^{24n}.
$$
For the last inequality use $d+1<2n$, check
$2^{200}(2n)^{40}<2^n$ at $n=4998$ and note that
$(1+1/n)^{40}<2$ thereafter. The determinant and finite-place
bounds of the boundary argument are unchanged, proving (1).

## 3. Application to the height

Return to the notation of [the finite-place argument](direct-height.md).
When $\rho<10^8$, equation (1) there with $a<32768$ gives
$T=\log x<\exp(30)$. For $\rho\ge10^8$ the one-change case
still satisfies $a<15$ and $T<2(2k\log p)$ as before.
For two changes we claim
$$
           a<71,\qquad b<29,\qquad T<1.01(2\ell\log q).        \tag{4}
$$
Take $m=8000$ in (5) of the seven-root bound in both directions.
Using $a\ge b$ and $a>2.8$ gives
$0.9995\rho a<\sigma b<1.0005\rho a$, proving the last bound.

In the two-change discriminant estimate of
[the numerical Padé argument](numerical.md), §1,
take $C_1=2^{25/2}$ at degree $D_0=\lfloor\rho/3\rfloor$
and $D_0+1$. Indeed the coordinate used there is $X=w_1/w_2$,
and $X+1/X<6$. Writing $w_i=s_i+\sqrt{1+s_i^2}$ gives
$$
 X+1/X=2\sqrt{1+s_1^2}\sqrt{1+s_2^2}-2s_1s_2
         \le 2+2(s_1^2+s_2^2)<6
$$
by $s_i^2=z_i^2/x^2$ and $z_3<x$. Thus the factor $(81/36)^{D_0}$
is unnecessary in that argument, and its bound becomes
$$
       416\cdot240(D_0+1)5632^{D_0}<2^{25D_0/2}.
$$
Check at $D_0=10^4$ and compare successive ratios thereafter.
Consequently
$$
 (\rho/3-5)a\le(2\rho/3+3)b+(25/2)(\rho/3+1),\qquad
                 b>0.499a-6.251 .
$$

Choose $n\equiv2\pmod4$ with $|n-\rho/2|\le2$.
Now $1.998a<\sigma b/n<2.002a$, so
$$
 f_n(\rho)>0.499n,\qquad
 f_n(\sigma)b/n>\min(0.495b,4.499b-2.002a)
$$
by the same calculation as in the finite-place argument.
By (1) either $0.499a+0.495b<24$ or $4.499b<24+1.503a$.
The first case gives (4) by $a\ge b$. In the second,
$$
           (4.499\cdot0.499-1.503)a<24+4.499\cdot6.251 ,
$$
so $a<70.5$ and $4.499b<24+1.503\cdot70.5<4.499\cdot29$.
This proves (4).

Use §§2–3 of the finite-place argument with
$H(\pi)<26$, $H(\gamma)<72$, since
$\log r<71\log2$ and $\log(AB)<100\log2$.
The prime $l$ satisfies $l<2^{29}$ for two changes and
$l<2^{15}$ for one change. The same estimate of Yu gives
$$
      \frac{T}{\log(4T)}
       <1.01\cdot6\cdot10^{16}
         \frac{2^{29}}{29\log2}\cdot26\cdot72\cdot0.89
       <2.8\cdot10^{27}.
$$
Here $2\cdot2^{15}/\log(2^{15})<1.01\cdot 2^{29}/\log(2^{29})$.
At $T_0=10^{29}\log10$ we have $\log(4T_0)<70$ and
$T_0>70\cdot2.8\cdot10^{27}$. Monotonicity gives $T<T_0$,
as claimed.

## 4. Checking the refinement

Run the following command from the repository root, after the checks
in [the finite-place argument](direct-height.md).

~~~sh
gp -fq -s256M research/asymmetric-sides/weighted_height.gp
~~~

The two success lines report the inequalities and the eleven row
tests respectively. As before, comparisons involving transcendental
functions are numerical cross-checks at 60 decimal digits.
