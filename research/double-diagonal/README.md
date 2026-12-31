# Two primes shared on the diagonal, opposite midpoint signs

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the diagonal case of the
[common-variable setup](../double-series/README.md#1-the-common-variable-and-height-recurrence).
Thus the only incident progression with a nontrivial gcd at the large
corner $x$ is the diagonal, and
$$
 x=p^k q^\ell,\qquad G=AB,\quad A=p^g\ge B=q^h,\qquad
 \rho=2k/g,\quad \sigma=2\ell/h,\quad \theta=\log B/\log A .
$$
Use the additional midpoint $2r_i^2=z_i^2+z_t^2$ between the
neighbor $i$ and the opposite corner $t$. Write
$E=\pm2\sqrt2\,r_i/(xw_i)$. Its square reduces to one at both
chosen places. Here we assume the two reductions are **opposite**.
The [common-sign argument](../double-series/README.md#3-a-second-expansion-at-both-primes)
treats the other case.

**Theorem.** If $\rho\ge10^7$ and $\theta\ge0.62$, then
$$
                 \log A<10^4,\qquad \log\log x<10^{10}.
$$
Moreover, along any sequence with $A,\rho\to\infty$ and opposite
signs,
$$
                   \limsup\theta\le\frac{2}{\sqrt{19}-1}.
$$
The latter bound is about $0.59543$. This leaves smaller ratios open.
The proof uses the three progressions through $x$ and just the one
additional midpoint.

## 1. Correcting the sign

Keep $X=w_t/w_i$, $u=1/(w_iw_j)$, $v=w_j/w_i$, $D=uv=w_i^{-2}$
and $z=X^2$. Conjugation in $K=\mathbf Q(\sqrt2)$ inverts these
five elements. Divide orders by $g,h$ at the chosen places above
$p,q$, respectively. The orders of $(z,u,v)$ are $(2,0,\rho)$ and
$(2,\sigma,0)$. Put $\omega=\rho,\sigma$ at these places and use
$O_{\ge a}$ for order at least $a$ on the corresponding scale.
Choose the sign of $E$ giving reductions $+1,-1$ in that order.

Let $C=1+z$, $L=z-1$, $J=u^2+v^2$, $\Delta=u^2-v^2$. The
corner and midpoint identities of the common-variable setup give
$$
 J=L+6D-LD^2/z,\qquad \Delta^2=J^2-4D^2,\qquad
 E^2=C-4D+CD^2/z .
$$
Thus $\Delta$ reduces to $-1,+1$ respectively. The two signs
cancel in
$$
              Y=E\Delta/D,\qquad \bar Y=-Y/D ,
$$
since $\bar E=E/D$ and $\bar\Delta=-\Delta/D^2$.

With $s=\sqrt C$ the series branch at one, the expansions at both
places are
$$
 \begin{aligned}
 \pm E&=s^{-1}\left(C-2D+\frac{L^2}{2zC}D^2
                          +\frac{L^2}{zC^2}D^3\right)
                         +O_{\ge4\omega-4},\\
 \pm\Delta&=L+6D+(-L/z-2/L)D^2+(12/L^2)D^3
                         +O_{\ge4\omega-4}.
 \end{aligned}
$$
Use both upper signs at $p$ and both lower signs at $q$. Squaring
each truncated expression matches the displayed squares through
degree three in $D$ by $C^2-4z=L^2$. All residual coefficients
have order at least $-4$, and each sum with the actual signed root
is a unit. Multiplication gives
$$
             Y=s^{-1}\sum_{t=-1}^2 B_t D^t+O_{\ge3\omega-4},      \tag{1}
$$
where the summation index $t$ is now independent of the corner label,
and
$$
 \begin{aligned}
 B_{-1}&=CL,& B_0&=4(z+2),\\
 B_1&=L^3/(2zC)-12-CL/z-2C/L,\\
 B_2&=L^3/(zC^2)+3L^2/(zC)+2L/z+4/L+12C/L^2 .
 \end{aligned}
$$
The reciprocal multiplier $R=2C^2L^2/z^2$ clears these denominators.
Each $R B_t$ is an integral Laurent polynomial in $z$ supported in
$[-5,5]$. We have $L\ne0$ by the order of $z$.

## 2. Four truncations

Suppose for a contradiction that $\rho\ge10^7$, $\theta\ge0.62$
and $\log A\ge10^4$. By the
[height recurrence](../double-series/README.md#1-the-common-variable-and-height-recurrence),
$$
 |\sigma\theta/\rho-1|<0.01,\qquad
 N=\min(\rho,\sigma)\ge0.99\rho,\qquad
                 N\le\omega\le1.63N .
$$
We seek order at least $aN$ at both places, with $a=0.63$.
For each $t$ put
$$
 \gamma_t=\tfrac12\min_{1\le y\le1.63}((1-t)y-a),\qquad
 \eta_t=\tfrac12\max_{1\le y\le1.63}(a-ty).
$$
Here $\gamma_t$ controls the reflected truncation and $\eta_t$
the error before reflection.

| $t$ | $\gamma_t$ | $\eta_t$ |
| --- | ---: | ---: |
| $-1$ | $0.685$ | $1.130$ |
| $0$ | $0.185$ | $0.315$ |
| $1$ | $-0.315$ | $-0.185$ |
| $2$ | $-1.130$ | $-0.685$ |

Put $H=\lfloor N/1000\rfloor$ and $I=\lfloor N/10000\rfloor$.
For each truncation choice $m=0,\ldots,6$, independently of
the neighbor label $i$, take
$$
 \begin{aligned}
 j_t&=\lfloor(\gamma_t-0.001)N\rfloor-(t+1)m I,&
 l_t&=\lceil(\eta_t+0.001)N\rceil,\\
 d&=\sum_{t=-1}^2(l_t-j_t-1+H),&
 k_t&=d+j_t .
 \end{aligned}
$$
Use the union $\mathcal B$ of the eight intervals
$$
            [k_t-H,k_t-1],\qquad [k_t+1,d+l_t-1] .             \tag{2}
$$
In fact $1.16N<d<1.17N$ since the four unpadded widths sum to
$1.15N$ and the total displacement due to $m$ is at most $36 I$.
Thus all intervals are positive, disjoint, below $2.31N$, and
$k_{-1}<2N$. Their combined length is $d$.

Apply the [Newton lemma](../side-diagonal/newton.md) with
parameter $3N$. For eight intervals use the same proof with the
product in its denominator formula extended through $j=16$.
Indeed the sum of fractional parts is below eight, so the deficit
is at most sixteen, with the same test for a deficit at least $j$.
The resulting denominator satisfies
$\mathcal D_d\le2^{20d}$ since
$8\sum_{j=1}^{16}1/(2j-1)<20$.
Take the reciprocal polynomial and truncations
$$
 \begin{gathered}
 P(z)/s=\sum_{k\ge0}b_k z^k,\qquad b_k=0\quad(k\in\mathcal B),\\
 P_*=z^{-d}P(z),\qquad T_t=z^{-d}\sum_{k=0}^{k_t} b_k z^k,
 \qquad M=2^{2k_{-1}}\mathcal D_d .
 \end{gathered}
$$
The polynomial $P$ has degree $2d$. All coefficients in $M P_*$
and $M T_t$ are integral. Define
$$
        Q=\sum_{t=-1}^2 B_t D^t T_t,\qquad
        F= M R\left(P_*Y-Q+D\bar Q\right).                    \tag{3}
$$
Then $\bar F=-F/D$ and $F$ is integral away from $p,q$.

At either chosen place the $t$-th remainder from (1) and the
corresponding reflected term have orders at least
$$
            2l_t+t\omega-10,\qquad
           -2j_t+(1-t)\omega-10 ,
$$
respectively, by (2) and the supports of $R B_t$. The omitted
series coefficients after multiplication by $M$ are integral at
these odd primes, as $1/s$ has dyadic coefficients. Both bounds
exceed $aN$ by the padding in $j_t,l_t$. The error term in (1)
contributes at order at least $3\omega-8-2d>aN$.

Consequently if $F\ne0$, its norm has
$$
 \begin{aligned}
 \log|\operatorname{Nm} F|
 &\ge \{2aN(1+\theta)-\rho-\sigma\theta\}\log A\\
 &\ge (2\cdot0.63\cdot1.62-2.01/0.99)N\log A
 >100N .
 \end{aligned}                                                 \tag{4}
$$
Yet $M<2^{28N}$ and the lemma gives
$\|P\|_1\le(4d+1)2^{5d}\exp(3N)<2^{11N}$.
All four $T_t$ have coefficient sums below $2^{12N}$, since
$|b_k|\le\|P\|_1$. Their absolute exponents in $z$ and those of
$P_*$ are at most $d$. At both real places $|z^{\pm1}|<256$ and
$|D^{\pm1}|,|u^{\pm1}|,|v^{\pm1}|<16$, with $|E|<32$.
The coefficient sums of $R$ and $R B_t$ are below $2^{14}$
by the displayed formulas. These bounds in (3) give $|F|<2^{60N}$
at either embedding, contradicting (4) since $120\log 2<100$.

## 3. A unique dyadic minimum

Write $\nu(2)=1$ at the dyadic place and $\mu=\nu(z-1)$.
The [dyadic facts](../double-series/README.md#4-nonvanishing-even-when-1s-is-small-at-2)
give
$$
 \mu\ge5/2,\qquad \nu(C)=1,\qquad
              \nu(D-1)=1,\qquad \nu(D+1)=3/2 .
$$
The Newton basis with $R_0=1$ gives $\nu(P_*)=0$.
Also $\nu(E)=3/2$ and
$\nu(\Delta)=\nu(w_j^4-1)=5/2$, since $u/v=w_j^{-2}$ and
the two valuations for $D\pm1$ apply to $w_j^{-2}$ as well.
Thus $\nu(P_*Y)=4$.

Put $J_0=\lceil\log_2(8N)\rceil$. For any $k\le k_{-1}$
outside the prescribed zeros, the Newton formula gives
$$
 \nu(b_k)=d-k-\nu(k!)+\sum_{\alpha\in\mathcal B}\nu(\alpha-k),
 \qquad |\nu(b_k)-2(d-k)|\le 17J_0 .
$$
Indeed each interval of length $l$ contributes between
$\nu(l!)$ and $\nu(l!)+J_0$ by counting multiples of powers
of two, with $l-J_0\le\nu(l!)\le l$. Thus in each $T_t$ the
last coefficient has strictly least valuation, by a margin
greater than 10 since other nonzero coefficients are at least
$H+1$ positions earlier.

For the four reflected pairs in $Q-D\bar Q$, their valuations are
$$
             V_t=\nu(b_{k_t})+c_t,\qquad
 (c_{-1},c_0,c_1,c_2)=(\mu+5/2,\ 3,\ 7/2-\mu,\ 4-2\mu).      \tag{5}
$$
To check this, the factor multiplying the last coefficient after
removing $B_tD^t z^{j_t}$ is
$$
                1-D^{1-2t}z^{-2j_t}\bar B_t/B_t .
$$
The ratios $\bar B_t/B_t$ for $t=-1,0,1,2$ differ from
$-1,1,-1,1$ by terms of valuation at least
$\mu,\mu,\mu,\mu-1$, respectively.
For $t=-1,0$ this follows from the formulas directly. In $B_1$
the leading term $-2C/L$ has valuation $2-\mu$ and negates
under reflection, with every other term of valuation at least two.
In $B_2$ the leading term $12C/L^2$ has valuation $3-2\mu$
and gains the factor $z$ under reflection, with every other term of
valuation at least $2-\mu$. As $D$ has residue one, its odd
powers retain the valuations of $D\pm1$. The displayed factor
therefore has valuation $3/2,1,3/2,1$ respectively. In each case
this is less than the margin to all earlier terms, proving (5).

Now $V_0<4$, so the algebraic term cannot attain the minimum.
For two distinct indices $t,t'$ the difference $V_t-V_{t'}$
differs from
$$
           c_t-c_{t'}-2(j_t-j_{t'})
$$
by at most $34J_0$. This last expression varies linearly with
$m$ with absolute step at least $2I>68J_0$. Hence a given pair
can tie for at most one $m$. There are six pairs and seven choices.
For at least one choice the minimum is unique, so $F\ne0$.
This completes the bound on $A$. The
[degree-four estimate](../double-series/README.md#5-bounding-the-full-corner)
now gives the stated bound on $x$.

## 4. The limiting constant

If $A,\rho\to\infty$, the height recurrence gives
$\sigma\theta/\rho\to1$ by first taking any fixed number of
steps and then letting this number grow. Suppose a subsequence
has $\theta\to\theta_*>2/(\sqrt{19}-1)$ and put $r=1/\theta_*$.
Then $N/\rho\to1$ and $\max(\rho,\sigma)/N\to r$.
Choose $r'>r$ and $a>r/(1+r)$ sufficiently close to their
lower endpoints that both inequalities hold,
$$
            4a+r'-3<(3-a)/2,\qquad (a+r')/2<(3-a)/2 .
$$
At the lower endpoints the first inequality reduces to
$2r^2+2r<9$, which holds by the choice of $r$. The second
reduces to $r^2<3$, which follows from
$r<(\sqrt{19}-1)/2<\sqrt3$. Both inequalities persist by continuity.

Use $r'$ in place of $1.63$ in the definitions of $\gamma_t,\eta_t$.
The four widths now sum to $4a+r'-3$. The unpadded intervals are
disjoint since $a<1$, and lie in $[-(a+r')/2,(a+r')/2]$.
Choose $d/N$ strictly
between $\max(4a+r'-3,(a+r')/2)$ and $(3-a)/2$. Use sufficiently
small positive fixed fractions for the padding, the lengths
$H/N$ and the step $I/N$, rounding to integers. Fill the remaining
degree by adding a block of zeros **after** the four truncated
ranges, starting beyond $d+\max_t l_t$. This ninth block does
not meet any $k_t$ or affect the four gaps. The Newton lemma still
applies with a larger fixed parameter multiple of $N$ and eighteen
denominator factors. In the dyadic bound replace $17J_0$ by
$19\lceil\log_2(C_0N)\rceil$ for a sufficiently large fixed $C_0$.

The proof gives a nonzero $F$ with $\log|\operatorname{Nm} F|=O(N)$
and lower bound $(2a(1+\theta_*)-2+o(1))N\log A$, a contradiction.
