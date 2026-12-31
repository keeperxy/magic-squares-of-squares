# Bounding the large-index coefficients on the diagonal

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

With the notation of [the single-diagonal approximation](../diagonal-series/height.md)
we prove
$$
                   n=k/g\ge10^6\quad\Longrightarrow\quad
                              \log G<190 .                       \tag{1}
$$
All notation in this note is local to that approximation.
In particular $n$ here is the exponent ratio, $z=X^2$, and
$F$ is its nonzero auxiliary element. We use the block sizes of
[the small-share estimate](../side-diagonal/small-share.md#2-the-norm-estimate).
The main gain in the real estimate comes from using individual
coefficient bounds when an exponent of $z$ is large.

## 1. The four gaps

Repeat the [four-gap construction](../diagonal-series/height.md#4-four-gaps-for-all-larger-ratios)
with
$$
  m=\lfloor n/2\rfloor,\qquad l=10n/181,\qquad
  J=\lceil l\rceil+4,\qquad h=3\lceil\log_2(5n)\rceil+6,
                         \qquad d=8J+h .
$$
Use the same four $k_{\sigma,r}=d+\lfloor rn-\sigma m\rfloor-J$
for $\sigma=\pm1$, $r=3,1$ and $k_0=k_{-,3}$.
The four blocks of length $2J$ start just after the corresponding
indices. The extra block of length $h$ ends just before $k_0$.
We have
$$
     0.441n<d<0.443n,\qquad d+l+3<n/2,\qquad
             k_0+2J<4n .
$$
Indeed $d\le80n/181+46+3\lceil\log_2(5n)\rceil$, and the
upper bounds follow already at $10^6$ after replacing the
ceiling by the logarithm plus one, with increasing margins.
The centers are separated by at least $n-2$ and $2J+h<n/2$.
These inequalities ensure the four truncation conditions and
the isolated dyadic coefficient exactly as in the cited
construction. In particular the nonvanishing proof applies
for any nonzero common multiplier clearing the required
coefficients.

Let $P$ be the reciprocal polynomial from the
[Newton lemma](../side-diagonal/newton.md), using its five-block
extension in the four-gap construction. Since the indices
are below $4n$ we may take its size parameter to be $2n$.
Thus
$$
             \|P\|_1\le(4d+1)2^{5d}\exp(2n)<2^{5.11n}.         \tag{2}
$$

## 2. A smaller common multiplier

Write $P(z)/\sqrt{1+z}=\sum_{j\ge0} b_j z^j$.
At odd primes the denominator from the five-block extension is
cleared by
$$
      \mathcal D=\prod_{i=1}^{10}\operatorname{lcm}
           (1,\ldots,\lfloor4d/(2i-1)\rfloor).
$$
The logarithm of each least common multiple is the Chebyshev
function $\psi$ of its upper endpoint. By
[Rosser and Schoenfeld, Theorem 12](https://denisevellachemla.eu/Rosser-Schoenfeld-1962.pdf#page=8)
we have $\psi(x)<1.03883x$ for $x>0$. Hence
$$
    \log_2\mathcal D\le
       \frac{4\cdot1.03883}{\log2}\left(\sum_{i=1}^{10}
                                    \frac1{2i-1}\right)d
                                  <12.79d .
$$

Put $K_0=\lceil\log_2(5n)\rceil$. The valuation formula of
the Newton lemma gives, through index $k_0$,
$$
   v_2(b_j)\ge d-j-v_2(j!)+\sum_{I}v_2(|I|!)
                      \ge 2d-2j-5K_0,
$$
where $I$ runs over the five blocks. In fact a product of
$|I|$ consecutive integers has at least the valuation of
$|I|!$, and $v_2(r!)\ge r-K_0$ for the lengths here.
The polynomial $P$ is already integral at two. Thus the
integer
$$
          D_0=2^{2(k_0-d)+5K_0}\mathcal D
$$
clears $P$ and every truncated coefficient. Since
$k_0-d\le3.5n-l$,
$$
                   \log_2 D_0<12.57n .                         \tag{3}
$$
The complete error series after multiplication by $D_0$
is integral at $p$ since $D_0P$ is integral and the binomial
series has only dyadic denominators.

## 3. The last coefficients

Define $c=2d-1/2$ and $f(t)=t(t-c)$. For $j\ge2n$,
the formula in the Newton lemma gives
$$
        |b_j|=\frac{(1/2)_{j-2d}}{j!}
                     \prod_{\alpha\text{ in the blocks}}
                                |f(\alpha)-f(j)| .
$$
The prefactor is at most $f(j)^{-d}$. Indeed
$(1/2)_{j-2d}\le(j-2d)!$, and pairing the $2d$ descending
factors starting at $j$ gives a product at least
$[j(j-2d+1)]^d\ge f(j)^d$.
Throughout the blocks $-0.2n^2<f(\alpha)<12.5n^2$ since
$0.881n<c<0.886n$ and $0<\alpha<4n$.
For $j\ge2n$ we have $f(j)>2.22n^2$ and for $j\ge2.7n$
we have $f(j)>4.89n^2$. Thus
$$
   \frac{|f(\alpha)-f(j)|}{f(j)}
           \le\max\left(1+\frac{0.2n^2}{f(j)},
                                  \frac{12.5n^2}{f(j)}-1\right)
$$
is less than $4.64$ and $1.56$ in these respective ranges.
Together with $d<0.443n$ and (2) this gives
$$
 |b_j|\le
 \begin{cases}
   2^{5.11n} & 0\le j<2n,\\
   2^n       & 2n\le j<2.7n,\\
   2^{0.30n} & j\ge2.7n .
 \end{cases}                                                     \tag{4}
$$
For the first range use that the coefficients of
$(1+z)^{-1/2}$ have absolute value at most one.

## 4. The norm

At both real embeddings
$$
    |z^{\pm1}|\le
          \big((1+\sqrt2)(\sqrt2+\sqrt3)\big)^2<2^{5.86}
$$
by the [corner bounds](../diagonal-series/README.md#1-two-ratios-supported-at-one-prime).
In the [shifted truncations](../diagonal-series/height.md#2-a-common-truncation-rule)
the exponent of $z$ attached to $b_j$ is
$\sigma m-d+j+b$ with $-2\le b\le3$, or its negative after
conjugation. In absolute value this is at most $2.059n$ in
the first range of (4), $2.759n$ in the second and
$3n-l$ in the third. The first two follow using
$d\ge80n/181$, and the third follows from the cutoff
$k_{\sigma,r}$ and $J\ge l+4$.
Consequently the product of $|b_j|$ with the corresponding
absolute power of $z$ is below $2^{17.56n}$ in all cases,
since
$$
   \max\{5.11+5.86\cdot2.059,\ 1+5.86\cdot2.759,\
                    0.30+5.86(3-10/181)\}<17.56 .
$$
With the [real bounds on the remaining factors](../diagonal-series/height.md#5-real-sizes)
we obtain at both embeddings
$$
   |F|\le D_0\big(2^{36}2^{5.11n+5.86(d+m)}
            +4\cdot6^3\cdot512(4n+3)2^{17.56n}\big)
                  <2^{30.2n}
$$
by (3) and $n\ge10^6$. The nonzero norm estimate gives
$G^{2l}<2^{30.2n}$, whence
$\log G<(30.2\cdot181/20)\log2<190$ as claimed.
