# A side carrying both primes gives an absolute height bound

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the [seven distinct positive roots](README.md) at a corner
$x=p^kq^\ell$, with $z_3<x$. Suppose the gcd on one side is
$G=AB$, $A=p^g\ge B=q^h>1$, and both other lines are primitive.

**Theorem.** With natural logarithms,
$$
                        \boxed{\log\log x<600.}
$$
This includes every pair of shares, with no assumption on the
primes, the exponents or the height. The bound gives effective
finiteness of the seven roots and is far too large for practical
enumeration. We use neither of the remaining two midpoints.

We first make the two truncations closer in degree and combine
the two norm estimates before bounding either prime. For bounded
gcd we adapt the idea of applying a finite-place logarithm bound
at the opposite prime from
[Christian (keeperxy), §2 for two separate sides](https://github.com/keeperxy/magic-squares-of-squares/blob/fd2f263aa1e1be6cb2e2a0e385a92179272fbb7c/research/asymmetric-sides/direct-height.md).
Here we can use both finite places with the same multiplier.

## 1. The range of bounded exponent ratio

If $G=x$ then $z_t$ is a positive multiple of $x$ below
$\sqrt2 x$, contradicting distinctness. If just one power in $G$
is full, the [signed trace division](../full-double-support/README.md#2-a-side)
excludes the case using seven roots. Thus $0<g<k$ and $0<h<\ell$.

Write $a_0=\log A$, $b_0=\log B$, $\rho=2k/g$, $\sigma=2\ell/h$.
If $\rho<10^7$, use $R=5000000$ in the
[finite reduction](../double-reduction/) with its original
thresholds, and the [boundary theorem](../double-boundary/).
The [height estimate](../double-boundary/height.md#4-substitution-of-the-reduction-bounds)
gives
$$
        \log x<512N^{23},\qquad N=7200(4R+20)<1.45\cdot10^{11}.
$$
Thus $\log\log x<600$. This requires no upper bound on $\sigma$.

## 2. Combining the two norm estimates for large ratios

Suppose $\rho\ge10^7$ and $a_0\ge400$. The recurrence in
[§1 of the series proof](README.md#1-the-common-variable-and-height-recurrence)
still gives
$$
                 |\sigma b_0/(\rho a_0)-1|<0.01 .
$$
Indeed, with $N=1000$, the upper bound for this difference is
$$
  \frac1N+
  \frac{(N+1)(8(a_0+\log16)+\log432)+4\log16}{\rho a_0}
   <0.002 .
$$
In particular $\sigma\ge0.99\rho$. The three rows of
[§2](README.md#2-the-larger-prime-power-cannot-dominate-on-a-side)
do not require a lower bound on the ratio $b_0/a_0$ and give
$$
  (1-12/\rho)a_0\le(2+6/\rho)b_0+(1+3/\rho)64\log2,\qquad
                 b_0>0.49999 a_0-23.                           \tag{1}
$$

Repeat [§§3–4](README.md#3-a-second-expansion-at-both-primes)
with the following adjusted indices:
$$
 d=\lfloor0.495\rho\rfloor,\quad b=\lceil0.366\rho\rceil,\quad
 a=\lfloor0.126\rho\rfloor\ \text{or}\ \lfloor0.128\rho\rfloor .
$$
Keep $k_0=d+a$, $m=d-2(b-a)-1$. The three intervals there are
positive and disjoint, of total length $d$, since
$0.014\rho<m<0.020\rho<2a$. The largest index is below $\rho$
and $2d<\rho$. The dyadic argument only needs
$m>14\lceil\log_2(2\rho)\rceil+10$ and a difference between
the two choices of $a$ greater than $7\lceil\log_2(2\rho)\rceil$.
Both hold. The same nonvanishing conclusion follows.

For the new indices, the estimates
$M\le2^{10\rho}$, $\|P\|_1\le2^{5\rho}$ and
$|F|<2^{24\rho}$ are unchanged. Indeed $2k_0+17d<10\rho$
and $2d<\rho$. The five order bounds in §3 now all exceed
$0.73\rho$, using only $\omega\ge0.99\rho$.
For the nonzero form the norm therefore gives
$$
     48\log2>1.46(a_0+b_0)-a_0-\sigma b_0/\rho
             \ge 1.46 b_0-0.55a_0 .
$$
By (1) the right side exceeds $0.17998a_0-33.58$, which
is impossible for $a_0\ge400$. Hence $\log A<400$.

## 3. Two finite places

Here is a bound applicable to **either** a side or a diagonal
with both powers strictly partial, independently of the midpoint
signs. Use $X,u,v,z$ of [the common-variable setup](README.md).
For $400\le L\le10000$ we claim
$$
        \log A\le L\qquad\Longrightarrow\qquad
                         \log\log x<L+100 .                    \tag{2}
$$
Take $C=1+\epsilon z$ for a side or $C=z-1$ for a diagonal.
In the respective equations (1) and (2) there, $C$ is a unit at
both chosen places. At $p$ the equation for $u^2-C$ has a term
$\pm6uv$ of order $2k$. The remaining terms have orders at least
$4k-2g>2k$. The transposed argument works at $q$. Consequently
$$
  \operatorname{ord}_{\mathfrak p}(C^{-1}u^2-1)=2k,\qquad
  \operatorname{ord}_{\mathfrak q}(C^{-1}v^2-1)=2\ell .          \tag{3}
$$
In particular these quantities being measured are nonzero.

Put $T=\log x$. In either expression write $y=u$ or $v$,
let $l$ be the prime at which the order is taken and $r$ the
other prime. Choose a totally positive norm-one element $\pi$
with orders $1,-1$ above $r$ oriented like $y$, and
$1<\pi<\eta=3+2\sqrt2$. This is possible by dividing a
generator of a prime above $r$ by its conjugate, adjusting the
sign and multiplying by a power of $\eta$. The ring is norm
Euclidean and its totally positive units are the powers of $\eta$.
Thus $y=\pi^j\eta^t$, with $j=2\ell$ or $2k$ respectively.
Since $1/16<y<16$, $|t|<j+2$, and $j\le2T/\log 7$,
we have $\max(3,2j,2|t|)<5T$. The absolute logarithmic heights
of $C^{-1},\pi,\eta$ are bounded respectively by
$$
      2h(X)+\log 2\le 2L+7,\qquad
      (\log r+\log\pi)/2<L+2,\qquad \log(1+\sqrt2)<1 .
$$

Apply [Bérczes, Evertse and Győry, Proposition 3.10](https://arxiv.org/pdf/1301.7168#page=12)
to $C^{-1}\pi^{2j}\eta^{2t}-1$. For three factors and degree two
their constant is $12(32e)^{11}<\exp(52)$, the minimum height
parameter is below one and the residue norm is $l$.
At a split prime the negative logarithm of the absolute value
is the order times $\log l$. As $l/\log l<e^L$, each side of
(3), multiplied by $\log l$, is below
$$
               \exp(52+L)(2L+7)(L+2)\log(5T) .
$$
The sum of the two left sides after that multiplication is $2T$.
Thus $T/\log(5T)<\exp(52+L)(2L+7)(L+2)$.
This fails at $T=\exp(L+100)$, since
$(2L+7)(L+2)(L+100+\log5)<e^{48}$ on the stated interval.
The left side increases for $T\ge1$, proving (2).

With $L=400$ we have $\log\log x<500$ in the large-ratio case.
Together with §1 this proves the theorem. Each remaining root
is below $2x$ by the corner inequalities, giving the asserted
finiteness of the septuples.
