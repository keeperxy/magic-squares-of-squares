# Reciprocal polynomials with several prescribed gaps

**2026-12-31. Proposed elementary proof, AI-generated and unrefereed.**
This is the coefficient lemma for [the common branch](common-branch.md).
It extends the [single block construction](../paired-pade/polynomials.md)
to an arbitrary union of at most four disjoint blocks, with a
common denominator that grows at most exponentially in the degree.

Let $\mathcal B$ be such a union of intervals of nonnegative
integers, of total size $d\ge1$, and let $\max\mathcal B<2\rho$
with $2d<\rho$. The rising factorial $(a)_r$ for $r<0$ means
$1/(a+r)_{-r}$.

**Lemma.** There is a reciprocal polynomial of formal degree $2d$,
$$
        P(s)=\sum_{i=0}^d R_i s^{d-i}(1+s)^{2i},\qquad R_0=1,
$$
with the following coefficients:
$$
 \begin{aligned}
 \frac{P(s)}{\sqrt{1+s}}&=\sum_{k\ge0}b_k s^k,\\
 b_k&=\frac{(-1)^k(1/2)_{k-2d}}{k!}
                \prod_{\alpha\in\mathcal B}
                       (\alpha-k)(\alpha+k-2d+1/2).              \tag{1}
 \end{aligned}
$$
Reciprocity means $P(s)=s^{2d}P(1/s)$. If $t$ is the least
nonnegative integer outside $\mathcal B$, then (1) gives order
$t$ at zero, hence actual degree $2d-t$.
In particular $b_k=0$ for $k\in\mathcal B$ and for other $k$
$$
              v_2(b_k)=d-k-v_2(k!)+
                       \sum_{\alpha\in\mathcal B}v_2(\alpha-k).
$$
All $R_i$ are integral at 2. A common denominator for $P$ is
$$
  \mathcal D_d=\prod_{j=1}^8
       \operatorname{lcm}\left(1,\ldots,
                    \left\lfloor\frac{4d}{2j-1}\right\rfloor\right)
             \le 2^{17d},                                        \tag{2}
$$
where an empty factor is one. For the coefficients through
$b_k$ use $2^{2k}\mathcal D_d$. Finally the sum of the absolute
coefficients satisfies
$$
                    \|P\|_1\le(4d+1)2^{5d}\exp(\rho).
                                                                    \tag{3}
$$

## 1. Newton expansion

Write $c=2d-1/2$, $f(y)=y(y-c)$, and
$E_j(Y)=\prod_{t=0}^{j-1}(f(t)-Y)$. Use the Newton basis to define
the $R_i$ by the identity
$$
   \prod_{\alpha\in\mathcal B}(f(\alpha)-Y)
       =\sum_{j=0}^d R_{d-j}(1/2)_{2(d-j)} E_j(Y).               \tag{4}
$$
Comparison of the leading terms gives $R_0=1$. The coefficient
of $s^k$ in $s^j(1+s)^{2(d-j)-1/2}$ equals
$$
        \frac{(-1)^k(1/2)_{k-2d}}{k!}
                   (1/2)_{2(d-j)} E_j(f(k)).
$$
This follows from the binomial series and
$f(t)-f(k)=-(k-t)(k-c+t)$, including the zero when $k<j$.
Evaluating (4) at $f(k)$ proves (1). The valuation formula
follows since $v_2((1/2)_r)=-r$ for every integer $r$.

For a block starting at $A$ of length $m$, the multiplication
rule is
$$
 E_r(Y)\prod_{\alpha=A}^{A+m-1}(f(\alpha)-Y)=
     \sum_{j=0}^m \binom mj (A-r)_{m-j}(A-c+r+j)_{m-j} E_{r+j}(Y).
                                                                    \tag{5}
$$
Induct on $m$ using
$(f(A+m)-Y)E_l=E_{l+1}+(A+m-l)(A+m+l-c)E_l$.
For clarity, in the coefficient at $E_{r+j}$ the new factors
after removing the two common rising products of length $m-j$
are
$$
 (A-r+m-j)
 \left[\binom mj(A+m+r+j-c)+\binom m{j-1}(A-c+r+j-1)\right].
$$
The bracket equals $\binom{m+1}j(A-c+r+m)$ by Pascal's identity.
The two boundary terms also follow directly.

## 2. Denominators

Apply (5) successively to the blocks. In each summand of
$R_i(1/2)_{2i}$ write $l_b=m_b-j_b$, so $\sum_b l_b=i$.
The half-integer products have total length $i$ and the
other products are integral, so $v_2(R_i)\ge i$.

At any odd prime power $m$ the two rising products for block
$b$ together contribute at least $2\lfloor l_b/m\rfloor$
multiples of $m$, counting the odd numerators for half-integers.
In the denominator $(1/2)_{2i}$ the count is
$\lfloor4i/m\rfloor-\lfloor2i/m\rfloor$.
The possible deficit is at most
$$
 \left\lfloor4x\right\rfloor-\left\lfloor2x\right\rfloor,
 \qquad x=\sum_b\{l_b/m\}<4 ,
$$
where braces denote fractional parts. This is at most eight,
and is at least $j$ only if $x\ge(2j-1)/4$. In that event
$m\le 4d/(2j-1)$ since $x\le i/m$. This proves that (2) clears
every summand, on adding the counts over powers of each prime.
The extra denominator for the $b_k$ follows from the binomial
series for $(1+s)^{-1/2}$.

For the size in (2) use $\operatorname{lcm}(1,\ldots,n)\le4^n$.
Indeed the least common multiple divides the corresponding one
at $\lceil n/2\rceil$ times $\binom{n}{\lfloor n/2\rfloor}$,
by counting prime powers larger than $\lceil n/2\rceil$.
The binomial coefficient is at most $2^n$ for even $n$ and
$2^{n-1}$ for odd $n$, proving the bound by induction. Now
$8\sum_{j=1}^8(2j-1)^{-1}<17$.

## 3. Absolute sizes

In (5) every factor of the two rising products has absolute
value at most $2\rho$. For the second product use
$r+j\le d$ and $A+m-1<2\rho$. Summing the products of the
binomial coefficients over $\sum l_b=i$ gives $\binom di$.
Thus
$$
         |R_i|\le\binom di\frac{(2\rho)^{2i}}{(1/2)_{2i}}.
$$
The central binomial bound gives
$(1/2)_{2i}\ge(2i)!/(4i+1)$. Consequently
$$
 \|P\|_1\le\sum_i4^i |R_i|
          \le (4d+1)2^d\sum_i\frac{(4\rho)^{2i}}{(2i)!}
          \le (4d+1)2^d 4^{2d}\exp(\rho),
$$
as claimed.
