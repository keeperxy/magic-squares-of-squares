# Complementary jet orders for up to six classes

**2026-12-31. Proposed proof, AI-generated and unrefereed.**

Use the [multiple-prime setting](README.md#1-statement), including
the common orientation (1). Put
$\omega=\min_p\omega_p$ and $\bar\omega=2\log x/\log G$.
We allow more sign classes by using different levels at the two
ends of the parameter curve.

**Theorem.** Suppose
$$
                 \omega\ge10^{14},\qquad
                       \bar\omega\le1.01\omega .                 \tag{1}
$$
Write $b_+,b_-$ for the numbers of different midpoint sign
pairs $(\epsilon,\eta)$ occurring at the respective values of
$\lambda$. If either
$$
               \max(b_+,b_-)\le3
                \qquad\text{or}\qquad \min(b_+,b_-)=1,
$$
then $\log_2 G<10^{11}$ and there are effectively only finitely
many such grids.

Both $\lambda$ groups are nonempty by
[§2 of the main argument](README.md#2-two-signs-at-each-end).
Thus for **up to five distinct prime divisors** no restriction
on the midpoint signs is needed under (1). Six classes with
three in each orientation are also allowed. A sufficient
condition for the average bound in (1) is
$\max_p\omega_p\le1.01\min_p\omega_p$.

**Separate ratios for the two orientations.** When
$\max(b_+,b_-)\le3$, the second inequality in (1) can be
replaced by
$$
          (1/\omega_++1/\omega_-)\bar\omega\le2.02,
      \qquad \omega_\pm=\min_{\lambda_p=\pm1}\omega_p .          \tag{1a}
$$
In particular, no comparison between the two orientation ratios
is required if the ratios are constant within each orientation.
Even a spread up to $1.009$ separately within
each orientation suffices, as shown in §3.

## 1. Ordering the two sets of conditions

Keep the curves, the table of marked points and $L=128$ from
[§3](README.md#3-the-fixed-curve-and-its-marked-points). For now
select a nonempty collection of classes with at most three
in each orientation. For each selected orientation $\lambda$
give its selected classes weights
$a_{\lambda j}=\lceil N-j\omega_\lambda\rceil$ and impose
no conditions for the other classes. The scalar target remains
the first $r$ Taylor coefficients at $P$ in the main proof.

Use **level $k$ at zero and level $N+1-k$ at infinity** to
estimate the sum of intersection dimensions in the Wronskian
inequality. This permutation does not affect the sum over
levels. At zero, a marked point contributes initial rows of
length $\lceil(N-k+1)/\omega_\lambda\rceil$. At infinity the
length is $\lceil k/\omega_\lambda\rceil$. For each selected orientation there
are at most eight distinct points at each end as the eight
parameter branches vary. Let $S_0$ be the sum of $1/\omega_\lambda$
over the $a$ selected orientations. The union, counting distinct
rows only, has length at most
$$
                         8((N+1)S_0+2a) .
$$
Take $N=\lfloor3.8L/S_0\rfloor$. This length is less
than 4063, so the distinct rows are independent.

For a particular marked point and a particular class of its
orientation, the first two signs in the parameter table are
determined and the omitted radical sign is free. Hence any row
occurs in at most $2b$ of the subspaces at the paired levels,
where $b$ is the maximum number of selected classes in one
orientation. The sign of $R_1$ is part of the marked point.

If a family of subspaces is spanned by subsets of independent
rows, and every row occurs at most $m$ times, then the sum of
their intersection dimensions with any $w$-dimensional space
$W$ is at most $mw$. Indeed extend the rows to a basis and
project onto $w$ coordinate positions giving an injection on
$W$. For any subspace in the family the intersection dimension
is bounded by the number of its row positions in this projection.
Summing proves the bound.

Consequently the
[Wronskian inequality](README.md#4-pairing-the-branches-and-interpolation)
for failure of surjectivity becomes
$$
             8Tw\le rw+2bNw+17w(w-1)/2+8w(w+1).
$$
With $r=\lfloor N/128\rfloor$ and
$T=\lfloor(b/4+0.04)N\rfloor$ this is impossible for
$N>10^{16}$, as holds here. The interpolation conclusion follows.

## 2. The product estimate

Let $H=\log_2 G$ and let $q_0$ be the fraction of $H$ coming
from the selected primes. In the
[arithmetic argument](arithmetic.md) we have $T\le0.79N$ and
$N/\omega_\lambda\le3.8L<973$ for each selected orientation,
so all matrix, coefficient and
archimedean estimates hold unchanged. In (2) there use
$\omega_p\ge\omega_{\lambda_p}$, also for the tail. The selected primes
give the gains $2N-1946$ in the final product estimate.
At unselected primes we have the same losses from the frame,
regularization and derivative and no gain, exactly as in the
[exceptional-prime calculation](exceptions.md#2-a-weighted-criterion-for-arbitrary-exceptional-sets)
with $g_p'=g_p$. Thus
$$
     \big((2N-1946)q_0-T-8r-2L\bar\omega\big)H
                            \le2^{30}N+2^{46}H .                 \tag{2}
$$

If $\max(b_+,b_-)\le3$, select all classes. Then $a=2$,
$b\le3$, $q_0=1$, and $2L\bar\omega<1.064(N+1)$ by (1a),
which itself follows from (1) if that stronger bound holds.
The coefficient on the left of (2) exceeds $0.08N$, proving
the asserted bound.

Otherwise choose just the orientation with one class, so
$a=b=1$. To bound its weight write
$$
 T_\pm=\sum_{\lambda_p=\pm1} 2k_p\log p,\qquad T_0=T_++T_- .
$$
The [biquadratic height comparison](exceptions.md#3-proof-of-the-corollary)
with $R=1$ gives $|T_+-T_-|<0.0002T_0$. That comparison through
the difference estimate uses only $T_0\ge10^{14}\log G$ and
the height bounds, with no condition on the ratios within an
orientation. The unselected orientation contributes at most
$0.5001 T_0/\omega$ to $\log G$, whereas
$\log G=T_0/\bar\omega\ge T_0/(1.01\omega)$.
Hence $q_0\ge1-0.5001\cdot1.01>0.494$.
We have $T\le0.29N$ and $2L\bar\omega<0.532(N+1)$.
Now the coefficient in (2) exceeds $0.10N$, proving the same
bound. The [fixed quartic](README.md#5-effective-finiteness)
again gives effective finiteness.

## 3. Verifying (1a) from two separate spreads

The height comparison in §2 applies independently of the
number of classes. If $\omega_p\le1.009\omega_{\lambda_p}$
at every prime, then
$$
  \log G=\sum_p\frac{2k_p\log p}{\omega_p}
          \ge\frac{0.4999T_0}{1.009}
                    (1/\omega_++1/\omega_-).
$$
As $\bar\omega=T_0/\log G$ and $1.009/0.4999<2.02$, this gives
(1a) without comparing the two orientations.
